#!/usr/bin/env python3
"""Fail fast on post front matter that would break the Hugo build.

Checks every Markdown file in content/posts for the defects that have
actually stopped this site before:

  * an unparsable `date` (for example "2025-11-27T0900:00+08:00")
  * a missing slug, title, date, categories or description
  * two files claiming the same slug, which makes one article unreachable
  * an empty body

Exits 1 with one line per problem, so CI stops before Hugo wastes a build
and before a broken tree is force-pushed onto gh-pages.
"""

import datetime
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS = os.path.join(ROOT, "content", "posts")
REQUIRED = ("slug", "title", "date", "categories", "description")


def field(front, name):
    match = re.search(r"^%s:\s*(.+?)\s*$" % name, front, re.M)
    if not match:
        return None
    value = match.group(1).strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1]
    return value


def parse_date(value):
    text = value.strip().replace("Z", "+00:00")
    try:
        datetime.datetime.fromisoformat(text)
        return True
    except ValueError:
        pass
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
        try:
            datetime.datetime.strptime(text, fmt)
            return True
        except ValueError:
            continue
    return False


def main():
    problems = []
    seen = {}

    paths = [
        path
        for path in sorted(glob.glob(os.path.join(POSTS, "*.md")))
        if not os.path.basename(path).startswith("_index")
    ]
    for path in paths:
        name = os.path.basename(path)
        with open(path, encoding="utf-8") as handle:
            text = handle.read()

        parts = text.split("---")
        if not text.startswith("---") or len(parts) < 3:
            problems.append("%s: missing or unclosed front matter block" % name)
            continue

        front, body = parts[1], parts[2]
        for key in REQUIRED:
            if field(front, key) is None:
                problems.append("%s: missing front matter key '%s'" % (name, key))

        raw_date = field(front, "date")
        if raw_date and not parse_date(raw_date):
            problems.append("%s: unparsable date %r" % (name, raw_date))

        slug = field(front, "slug") or name[:-3]
        if slug in seen:
            problems.append(
                "%s: slug '%s' already used by %s" % (name, slug, seen[slug])
            )
        else:
            seen[slug] = name

        if not body.strip():
            problems.append("%s: empty body" % name)

        if re.search(r"^draft:\s*true\s*$", front, re.M):
            print("warning: %s is a draft and will not be published" % name)

    print("checked %d posts, unique slugs %d" % (len(paths), len(seen)))
    if problems:
        print("\n%d problem(s) found:" % len(problems))
        for problem in problems:
            print("  " + problem)
        return 1
    print("front matter is clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
