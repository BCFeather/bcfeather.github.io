#!/usr/bin/env python3
"""Write a batch of posts and check them against the house rules."""
import os
import re
import sys

ROOT = "/home/user/Doubao/chats/38448924076113666/repo"
OUT = os.path.join(ROOT, "content", "posts")

FORBIDDEN_CHARS = [";", "\u2014", "\u2013", "\u2018", "\u2019", "\u201c", "\u201d", "^", "\\"]
FORBIDDEN_WORDS = ["aging", "toward"]


def check(post):
    warns = []
    paras = [p.strip() for p in post["body"].strip().split("\n\n") if p.strip()]
    if not (5 <= len(paras) <= 7):
        warns.append("paras=%d" % len(paras))
    words = len(post["body"].split())
    if not (480 <= words <= 665):
        warns.append("words=%d" % words)
    the = sum(1 for p in paras if p.split()[0] == "The")
    if the > 2:
        warns.append("The-openers=%d" % the)
    full = post["body"] + " " + post["description"] + " " + post["title"]
    for ch in FORBIDDEN_CHARS:
        if ch in full:
            warns.append("char %r x%d" % (ch, full.count(ch)))
    low = full.lower()
    for w in FORBIDDEN_WORDS:
        if re.search(r"\b%s\b" % w, low):
            warns.append("word %s" % w)
    if len(re.findall(r"\brather than\b", low)) > 1:
        warns.append("rather than x%d" % len(re.findall(r"\brather than\b", low)))
    if re.search(r"\bnot\b[^.]{0,40}\bbut\b", low):
        warns.append("not-but")
    if re.search(r"\bvol\.?\s*\d+\s*,?\s*(19|20)\d\d", low):
        warns.append("citation style")
    if len(post["description"]) > 260:
        warns.append("desc=%d" % len(post["description"]))
    return warns, words


def write(post):
    path = os.path.join(OUT, "%s-%s.md" % (post["date"][:10], post["slug"]))
    if os.path.exists(path):
        raise SystemExit("exists: " + path)
    fm = [
        "---",
        'slug: "%s"' % post["slug"],
        'title: "%s"' % post["title"],
        'date: "%s"' % post["date"],
        "categories: [%s]" % post["cat"],
        'description: "%s"' % post["description"],
        "---",
        "",
        post["body"].strip(),
        "",
    ]
    with open(path, "w") as f:
        f.write("\n".join(fm))
    return path


def run(posts):
    bad = 0
    for p in posts:
        warns, words = check(p)
        path = write(p)
        print("%-72s %4dw %s" % (os.path.basename(path)[:72], words, " ".join(warns)))
        bad += bool(warns)
    print("done %d posts, %d with warnings" % (len(posts), bad))
    return bad
