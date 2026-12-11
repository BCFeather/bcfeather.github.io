#!/usr/bin/env python3
"""Flag sentences that a post says twice inside one paragraph.

The rule is the one the rewrite queue was built on: two sentences in the same
paragraph are duplicates when they are at least eight words long, carry the
same numbers, and have a normalised similarity of 0.85 or more. With no
arguments the script walks content/posts; with arguments it checks only the
files or globs it is given, which is how a new draft should be tested:

    python3 scripts/check-dupes.py content/posts/2026-12-11-some-post.md

Exit status is 1 when anything is flagged.
"""
import collections
import difflib
import glob
import os
import re
import sys


def normalise(sentence):
    text = re.sub(r"[^a-z0-9 ]", "", sentence.lower())
    return re.sub(r"\s+", " ", text).strip()


def numbers(sentence):
    return collections.Counter(re.findall(r"\d+(?:[.,]\d+)*", sentence))


def sentences(paragraph):
    return [s for s in re.split(r"(?<=[.!?])\s+", paragraph.strip()) if s.strip()]


def duplicates(paragraph):
    found = []
    parts = sentences(paragraph)
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            a, b = parts[i], parts[j]
            if min(len(a.split()), len(b.split())) < 8:
                continue
            if numbers(a) != numbers(b):
                continue
            if difflib.SequenceMatcher(None, normalise(a), normalise(b)).ratio() >= 0.85:
                found.append((a, b))
    return found


def check(path):
    try:
        text = open(path, encoding="utf-8").read()
    except FileNotFoundError:
        return []
    pieces = text.split("---", 2)
    body = pieces[2] if len(pieces) == 3 else text
    paragraphs = [p for p in body.strip().split("\n\n") if p.strip()]
    hits = []
    for index, paragraph in enumerate(paragraphs, start=1):
        for a, b in duplicates(paragraph):
            hits.append((index, a, b))
    # A sentence repeated in a later paragraph is the same defect with a wider
    # reach, so exact repeats are reported too; near matches are left to the
    # paragraph rule because prose legitimately circles back on a subject.
    seen = {}
    for index, paragraph in enumerate(paragraphs, start=1):
        for sentence in sentences(paragraph):
            if len(sentence.split()) < 8:
                continue
            key = normalise(sentence)
            if key in seen and seen[key][0] != index:
                hits.append((index, sentence, seen[key][1]))
            else:
                seen.setdefault(key, (index, sentence))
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
    files = [f for f in files if os.path.exists(f)]
    for path in files:
        for paragraph, a, b in check(path):
            flagged += 1
            print(f"{path}: paragraph {paragraph}")
            print(f"   kept: {a}")
            print(f"   also: {b}")
    total = len(files)
    print(f"{flagged} repeated sentence(s) in {total} post(s)")
    return 1 if flagged else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
