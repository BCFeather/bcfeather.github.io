#!/usr/bin/env python3
import glob, os, re, time
now = time.time()
for p in sorted(p for p in glob.glob("content/posts/2025-05-*.md") if now - os.path.getmtime(p) < 5400):
    paras = open(p).read().partition("\n---\n")[2].strip().split("\n\n")
    print(p.split('/')[-1][:50])
    for i, x in enumerate(paras, 1):
        if x.startswith("The "):
            print("   %d %s" % (i, x.split(".")[0]))
