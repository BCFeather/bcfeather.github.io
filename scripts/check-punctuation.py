#!/usr/bin/env python3
"""Report colon and semicolon use against the ceilings of EDITORIAL.md 12.5.

Usage: python3 scripts/check-punctuation.py content/posts/2026-12-11-*.md

A paragraph carries at most one colon and one semicolon, and a post at most
three colons and two semicolons. Colons inside TeX, code spans, clock times and
the title's own colon are not counted.
"""

import re
import sys

CLOCK = re.compile(r'\b\d{1,2}:\d{2}')
CODE = re.compile(r'`[^`]*`|\$[^$]*\$|\\\([^)]*\\\)')
PARA_CAP = {"colon": 1, "semicolon": 1}
POST_CAP = {"colon": 3, "semicolon": 2}


def strip(line):
    line = CODE.sub("", line)
    line = CLOCK.sub("", line)
    return line


def counts(text):
    text = strip(text)
    return text.count(":"), text.count(";")


def audit(path):
    raw = open(path, encoding="utf-8").read()
    parts = raw.split("---", 2)
    body = parts[2] if len(parts) == 3 else raw
    paragraphs = [p for p in body.split("\n\n") if p.strip()]
    post_c, post_s = counts(body)
    problems = []
    for index, para in enumerate(paragraphs, 1):
        c, s = counts(para)
        if c > PARA_CAP["colon"] or s > PARA_CAP["semicolon"]:
            head = " ".join(para.split())[:60]
            problems.append((index, c, s, head))
    return post_c, post_s, problems


def main(paths):
    failed = 0
    for path in paths:
        post_c, post_s, problems = audit(path)
        flag = ""
        if post_c > POST_CAP["colon"] or post_s > POST_CAP["semicolon"]:
            flag = " POST-OVER"
            failed += 1
        if problems:
            failed += 1
        print(f"{path}: colon {post_c} semicolon {post_s}{flag}")
        for index, c, s, head in problems:
            print(f"  paragraph {index}: colon {c} semicolon {s} | {head}")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__.strip())
        sys.exit(2)
    sys.exit(main(sys.argv[1:]))