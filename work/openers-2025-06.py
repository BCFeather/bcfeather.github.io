#!/usr/bin/env python3
import glob, os, re, time
now = time.time()
MINE = ["a-historian-wins", "trucks-hidden-inside", "a-dreamliner-falls", "a-twelve-country", "a-public-break", "the-national-guard", "the-nuclear-watchdog", "the-army-turns", "a-ukrainian-diver", "oil-gives-back", "a-ninety-minute", "a-washington-accord"]
for p in sorted(p for p in glob.glob("content/posts/2025-06-*.md") if now - os.path.getmtime(p) < 9000):
    if not any(k in p for k in MINE):
        continue
    paras = open(p).read().partition("\n---\n")[2].strip().split("\n\n")
    print("==", p.split('/')[-1][:44])
    for i, x in enumerate(paras, 1):
        if x.startswith("The "):
            print("   T%d %s" % (i, x.split(".")[0][:88]))
    for m in re.finditer(r"[^.]*rather than[^.]*\.", " ".join(paras)):
        print("   RT", m.group(0).strip()[:100])
