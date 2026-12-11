#!/usr/bin/env python3
"""Flag a post that says the same sentence twice.

A sentence is a repeat when most of its three-word sequences turn up inside
another sentence of the same post. Comparing whole sentences misses the common
case where the second copy carries an extra tail, so the test is containment of
the shorter sentence's trigrams in the longer one, at 0.7 or more.

    python3 scripts/check-dupes.py                # every post
    python3 scripts/check-dupes.py <file> [...]   # only what is named

Exit status is 1 when anything is flagged.
"""
import glob
import os
import re
import sys

THRESHOLD = 0.7
MIN_WORDS = 6


def words(sentence):
    return re.findall(r"[a-z0-9']+", sentence.lower())


def trigrams(tokens):
    return {tuple(tokens[i : i + 3]) for i in range(len(tokens) - 2)}


def sentences(paragraph):
    return [s for s in re.split(r"(?<=[.!?])\s+", paragraph.strip()) if s.strip()]


def overlaps(a, b):
    left, right = trigrams(words(a)), trigrams(words(b))
    smaller = min(len(left), len(right))
    if not smaller:
        return 0.0
    return len(left & right) / smaller


def check(path):
    try:
        text = open(path, encoding="utf-8").read()
    except FileNotFoundError:
        return []
    pieces = text.split("---", 2)
    body = pieces[2] if len(pieces) == 3 else text
    parts = [s for p in body.strip().split("\n\n") if p.strip() for s in sentences(p)]
    parts = [s for s in parts if len(words(s)) >= MIN_WORDS]
    hits = []
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            if overlaps(parts[i], parts[j]) >= THRESHOLD:
                hits.append((parts[i], parts[j]))
    return hits


def main(argv):
    targets = argv[1:] or ["content/posts"]
    files = []
    for target in targets:
        if os.path.isdir(target):
            files.extend(sorted(glob.glob(os.path.join(target, "*.md"))))
        elif any(ch in target for ch in "*?["):
            files.extend(sorted(glob.glob(target)))
        else:
            files.append(target)
    flagged = 0
    for path in [f for f in files if os.path.exists(f)]:
        for a, b in check(path):
            flagged += 1
            print(f"{path}: repeated")
            print(f"   kept: {a}")
            print(f"   also: {b}")
    print(f"{flagged} repeated sentence(s) in {len(files)} post(s)")
    return 1 if flagged else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
