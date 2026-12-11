#!/usr/bin/env python3
"""Check the definite-article, coordination, What-clause and sentence-length ceilings of EDITORIAL 5.1, 5.7, 5.8 and 5.9.

usage: check-prose.py [file ...]     audit the named posts, or the whole archive
       check-prose.py --top N        rank the archive by `, and ` rate
exit status 1 when a named file breaks a ceiling; the archive sweep never fails.
"""
import glob
import re
import sys

CHAIN = re.compile(r",\s+and\s")
WHAT = re.compile(r"(?:^|[.!?]\s+)What\s[^.!?]{3,80}?\s(?:is|was)\s", re.M)
SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9'\"]|What\b|The\b)")
SHORT = 12


def wc(s):
    return len(s.split())


def sentence_lengths(text):
    out = []
    for s in SENT.split(text):
        s = s.strip()
        if s:
            out.append(wc(s))
    return out


def body(path):
    text = open(path, encoding="utf-8").read()
    parts = text.split("---", 2)
    return parts[2] if len(parts) == 3 else text


def measure(path):
    text = body(path)
    words = len(text.split())
    paras = [p for p in text.split("\n\n") if p.strip()]
    sentences = re.split(r"(?<=[.!?])\s+", text)
    chain = len(CHAIN.findall(text))
    lens = sentence_lengths(text)
    run = best = 0
    for n in lens:
        run = run + 1 if n <= SHORT else 0
        best = max(best, run)
    short_open = 0
    for p in paras:
        first = SENT.split(p.strip())[0]
        if wc(first) <= SHORT:
            short_open += 1
    the_open = sum(1 for p in paras if p.strip().startswith("The "))
    return {
        "mean_len": sum(lens) / len(lens) if lens else 0.0,
        "short_run": best,
        "short_open": short_open,
        "the_open": the_open,
        "path": path,
        "words": words,
        "chain": chain,
        "rate": chain / words * 100 if words else 0.0,
        "doubled": [s for s in sentences if len(CHAIN.findall(s)) >= 2],
        "per_para": max((len(CHAIN.findall(p)) for p in paras), default=0),
        "what": len(WHAT.findall(text)),
        "what_open": bool(WHAT.match(paras[0])) if paras else False,
    }


def faults(m):
    out = []
    if m["mean_len"] < 20.0:
        out.append("mean sentence %.1f words" % m["mean_len"])
    if m["short_run"] >= 3:
        out.append("%d consecutive sentences under %d words" % (m["short_run"], SHORT))
    if m["short_open"] > 2:
        out.append("%d paragraph openers under %d words" % (m["short_open"], SHORT))
    if m["the_open"] > 2:
        out.append("%d paragraphs open on `The`" % m["the_open"])
    if m["doubled"]:
        out.append("%d sentence(s) carrying two `, and `" % len(m["doubled"]))
    if m["per_para"] > 2:
        out.append("%d `, and ` in one paragraph" % m["per_para"])
    if m["rate"] >= 2.0:
        out.append("rate %.2f per hundred words" % m["rate"])
    if m["what"] > 1:
        out.append("%d subject `What` clauses" % m["what"])
    if m["what_open"]:
        out.append("subject `What` clause in the opening paragraph")
    return out


def main(argv):
    if argv[:1] == ["--top"]:
        rows = sorted((measure(f) for f in glob.glob("content/posts/*.md")),
                      key=lambda m: -m["rate"])
        for m in rows[: int(argv[1])]:
            print("%.2f  words=%d  chain=%d  what=%d  %s"
                  % (m["rate"], m["words"], m["chain"], m["what"], m["path"]))
        return 0
    files = argv or sorted(glob.glob("content/posts/*.md"))
    named = bool(argv)
    bad = 0
    for f in files:
        m = measure(f)
        if m["words"] < 50:
            continue
        f_ = faults(m)
        if f_:
            bad += 1
            if named:
                print("%s: %s" % (f, "; ".join(f_)))
    print("%d of %d posts break a ceiling" % (bad, len(files)))
    return 1 if named and bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
