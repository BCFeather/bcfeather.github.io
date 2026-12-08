#!/usr/bin/env python3
import glob, os, re, sys, time
sys.path.insert(0, "work")
from batch import check
now = time.time()
files = sorted(p for p in glob.glob("content/posts/2025-05-*.md") if now - os.path.getmtime(p) < 5400)
bad = 0
for p in files:
    fm, _, body = open(p).read().partition("\n---\n")
    t = re.search(r'^title:(.*)$', fm, re.M).group(1).strip().strip('"')
    d = re.search(r'^description:(.*)$', fm, re.M).group(1).strip().strip('"')
    w, words = check({"body": body, "description": d, "title": t})
    if w:
        bad += 1
        print(p.split('/')[-1][:56], words, " ".join(w))
print("files:", len(files), "warned:", bad)
print("2025-05 total:", len(glob.glob("content/posts/2025-05-*.md")))
