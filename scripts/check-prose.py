#!/usr/bin/env python3
"""Check the coordination and What-clause ceilings of EDITORIAL 5.7 and 5.8.

usage: check-prose.py [file ...]     audit the named posts, or the whole archive
       check-prose.py --top N        rank the archive by `, and ` rate
exit status 1 when a named file breaks a ceiling; the archive sweep never fails.
"""
import glob
import re
import sys

CHAIN = re.compile(r",\s+and\s")
WHAT = re.compile(r"(?:^|[.!?]\s+)What\s[^.!?]{3,80}?\s(?:is|was)\s", re.M)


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
    return {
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
