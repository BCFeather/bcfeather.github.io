#!/usr/bin/env python3
"""Check the five format rules a post must keep before it is committed.

Usage:
    python3 scripts/check-format.py content/posts               # whole directory
    python3 scripts/check-format.py content/posts/2026-12-*.md  # named files
    python3 scripts/check-format.py --staged                    # files in the index

Rules, all taken from EDITORIAL.md 12.1 and 12.3 and from the front matter
conventions:

1. The date line reads YYYY-MM-DDTHH:MM:SS+08:00, parses, and carries the
   site's offset.
2. The filename prefix YYYY-MM-DD equals the date's calendar day.
3. The front matter opens and closes on its own `---` line, and the closing
   line is followed by a blank line, so the body never starts on the delimiter.
4. No clock time in the body or the description carries a leading zero:
   3:30 is right, 03:30 is not. Allele numbers such as HLA-DRB1*04:01 are not
   clock times and are skipped.
5. Spelling families follow 12.1: the -ize form for the -ise family and the
   -yse form for the -yze family, with the -ise form kept inside proper names.
   A whitelist of words whose -ise is not a suffix covers advise, promise,
   noise, expertise and the rest.

Two warnings, which do not fail the run unless --strict is given:

6. The dateline falls before 08:00 and the body names the dateline's own
   calendar day, which usually means the post was dated before the event it
   reports. Each one needs a reading.
7. The date lies in the future relative to today.

Exit status is 1 when an error is found, 0 otherwise.
"""

import argparse
import datetime
import os
import re
import subprocess
import sys
import time

DATE_LINE = re.compile(r'^date:\s*"([^"]*)"\s*$')
DATE_VALUE = re.compile(r'^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})\+08:00$')
FILENAME = re.compile(r'^(\d{4})-(\d{2})-(\d{2})-.+\.md$')
LEADING_ZERO = re.compile(r'(?<![\d:*])0\d:\d{2}(?!\d)')

# The -ise family that 12.1 sends to -ize. The suffix is anchored so the hint
# rewrites the ending and not an -is- inside the stem (discretisation).
ISE_TAIL = re.compile(r'\b(?P<word>[A-Za-z]+?(?:ise|ised|ises|ising|isation|isations|iser|isers))\b')
ISE_HINT = re.compile(r'(is)(e|ed|es|ing|ation|ations|er|ers)$')
YZE_TAIL = re.compile(r'\b(?P<word>[A-Za-z]+?(?:yze|yzed|yzes|yzing))\b')

# Words whose -ise/-yse ending is part of the stem or is a noun of its own.
ALLOW_PREFIXES = (
    "advis", "advertis", "appris", "aris", "bruis", "chastis", "circumcis",
    "compris", "compromis", "concis", "cruis", "demis", "despis", "devis",
    "disguis", "enterpris", "exercis", "excis", "expertis", "franchis",
    "cris", "guis", "improv", "incis", "merchandis", "mortis", "nois", "paradis",
    "pois", "practis", "prais", "precis", "premis", "promis", "rais",
    "revis", "ris", "sunris", "supervis", "surmis", "surpris", "televis",
    "tortois", "treatis", "wis", "clockwis", "counterclockwis", "likewis",
    "otherwis", "stepwis",
)
# Prefixes that sit in front of an innocent -ise stem: unsupervised, imprecise.
ALLOW_LEAD = ("un", "in", "im", "il", "ir", "non", "pre", "post", "over",
              "under", "re", "dis", "mis", "out", "co", "anti", "semi",
              "sub", "super")
# Whole words whose -ise is not a suffix; the leading prefix hides the stem.
ALLOW_WORDS = ("immunocompromised", "immunocompromise", "uncompromised",
               "braise", "braises", "braised", "braising", "anise", "malaise")
# Proper names that carry an -ise ending.
PROPER_NAMES = ("scalise", "madise", "moise", "qaiser", "gangdise",
                "insoumise", "camarguaise", "exomiser")


def stem_is_allowed(low):
    """True when the -ise ending belongs to the stem, not to a suffix."""
    if low in ALLOW_WORDS:
        return True
    if low.startswith(ALLOW_PREFIXES):
        return True
    for lead in ALLOW_LEAD:
        rest = low[len(lead):]
        if rest != low and rest.startswith(ALLOW_PREFIXES):
            return True
    return False


def spelling_notes(text):
    """Return errors for -ise and -yze forms that 12.1 rewrites."""
    out = []
    for m in ISE_TAIL.finditer(text):
        word = m.group("word")
        low = word.lower()
        if stem_is_allowed(low):
            continue
        # A capitalised Organisation is a proper name: European Cancer
        # Organisation, World Organisation for Animal Health.
        if word[0].isupper() and low.startswith("organisation"):
            continue
        if low in PROPER_NAMES:
            continue
        if low.endswith("wise"):
            continue
        fixed = ISE_HINT.sub(r"iz\2", word)
        if fixed == word:
            continue
        out.append("'%s' should be '%s' (12.1)" % (word, fixed))
    for m in YZE_TAIL.finditer(text):
        word = m.group("word")
        fixed = re.sub(r'(yz)(e|ed|es|ing)$', r'ys\2', word)
        out.append("'%s' should be '%s' (12.1)" % (word, fixed))
    return out
MONTHS = ["January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December"]


def split_front_matter(text):
    """Return (front matter lines, body lines, notes) but never raise."""
    notes = []
    lines = text.split("\n")
    if not lines or lines[0].rstrip("\r") != "---":
        notes.append("front matter does not open with --- on its own line")
        return [], lines[1:], notes
    for i in range(1, len(lines)):
        if lines[i].rstrip("\r") == "---":
            body = lines[i + 1:]
            if body and body[0].strip() != "":
                notes.append("closing --- is not followed by a blank line")
            return lines[1:i], body, notes
    notes.append("front matter has no closing --- on its own line")
    return lines[1:], [], notes


def check_file(path):
    errors, warnings = [], []
    text = open(path, encoding="utf-8").read()
    head, body, notes = split_front_matter(text)
    errors.extend(notes)

    date_line = next((l for l in head if l.startswith("date:")), None)
    stamp = None
    if date_line is None:
        errors.append("no date field in the front matter")
    else:
        m = DATE_LINE.match(date_line)
        if not m:
            errors.append("date line is not quoted as date: \"...\": %s" % date_line.strip())
        else:
            value = m.group(1)
            parsed = DATE_VALUE.match(value)
            if not parsed:
                errors.append("date is not YYYY-MM-DDTHH:MM:SS+08:00: %s" % value)
            else:
                try:
                    stamp = datetime.datetime(*(int(x) for x in parsed.groups()))
                except ValueError as exc:
                    errors.append("date does not parse: %s (%s)" % (value, exc))

    name = os.path.basename(path)
    fname = FILENAME.match(name)
    if not fname:
        errors.append("filename is not YYYY-MM-DD-<slug>.md")
    elif stamp is not None:
        if tuple(int(x) for x in fname.groups()) != (stamp.year, stamp.month, stamp.day):
            errors.append("filename day %s does not match date %s" % ("-".join(fname.groups()), stamp.date()))

    description = ""
    for line in head:
        if line.startswith("description:"):
            description = line
            break
    body_text = "\n".join(body)

    for label, chunk in (("body", body_text), ("description", description)):
        for m in LEADING_ZERO.finditer(chunk):
            around = chunk[max(0, m.start() - 24):m.end() + 8].replace("\n", " ")
            errors.append("%s has a leading-zero clock time %r in %r" % (label, m.group(0), around))
        for note in spelling_notes(chunk):
            errors.append("%s: %s" % (label, note))

    if stamp is not None:
        if stamp > datetime.datetime.now():
            warnings.append("date %s is in the future" % stamp.isoformat())
        if stamp.hour < 8:
            day, month = stamp.day, MONTHS[stamp.month - 1]
            forms = [f"{day} {month}", f"{month} {day}"]
            hit = [f for f in forms if f in body_text]
            if hit:
                warnings.append("dateline %s precedes content naming %s; read it"
                                % (stamp.strftime("%H:%M"), hit[0]))

    return errors, warnings


def staged_posts():
    out = subprocess.run(["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
                         capture_output=True, text=True, check=True).stdout
    return [p for p in out.split("\n") if p.endswith(".md") and p.startswith("content/posts/")]


def collect(targets):
    files = []
    for t in targets:
        if os.path.isdir(t):
            for root, _, names in os.walk(t):
                for n in sorted(names):
                    if n.endswith(".md") and n != "_index.md":
                        files.append(os.path.join(root, n))
        elif t.endswith(".md"):
            files.append(t)
    return files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("targets", nargs="*", default=[])
    ap.add_argument("--staged", action="store_true", help="check the files staged for commit")
    ap.add_argument("--strict", action="store_true", help="treat warnings as errors")
    args = ap.parse_args()

    targets = staged_posts() if args.staged else args.targets
    if not targets:
        print("nothing to check")
        return 0

    files = collect(targets)
    started = time.time()
    bad = 0
    err_total = warn_total = flagged = 0
    for path in files:
        errors, warnings = check_file(path)
        if errors or warnings:
            flagged += 1
            print("\n%s" % path)
            for e in errors:
                print("  error   %s" % e)
            for w in warnings:
                print("  warning %s" % w)
        err_total += len(errors)
        warn_total += len(warnings)
        if errors or (args.strict and warnings):
            bad += 1

    print("\nchecked %d post(s) in %.1fs: %d error(s), %d warning(s) in %d file(s)"
          % (len(files), time.time() - started, err_total, warn_total, flagged))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())