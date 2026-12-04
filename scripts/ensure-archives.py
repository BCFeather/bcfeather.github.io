#!/usr/bin/env python3
"""Create the archive index pages a post already implies but the repo lacks.

The month and year archive pages are ordinary content files under
content/archives, so a month with posts but without its stub page 404s even
though every post built fine. This runs before Hugo and fills the gap.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "content" / "posts"
ARCHIVES = ROOT / "content" / "archives"
FENCE = "---\n"

MONTH_STUB = FENCE + 'title: "Archive {key}"\nmonth: "{key}"\nlayout: "archive-month"\n' + FENCE
YEAR_STUB = FENCE + 'title: "Archive {key}"\nyear: {key}\nlayout: "archive-year"\n' + FENCE


def main() -> int:
    months, years = set(), set()
    for path in POSTS.glob("*.md"):
        match = re.match(r"(\d{4})-(\d{2})-\d{2}-", path.name)
        if match:
            years.add(match.group(1))
            months.add(match.group(1) + "-" + match.group(2))

    ARCHIVES.mkdir(parents=True, exist_ok=True)
    created = []
    for key in sorted(months):
        stub = ARCHIVES / (key + ".md")
        if not stub.exists():
            stub.write_text(MONTH_STUB.format(key=key), encoding="utf-8")
            created.append(stub)
    for key in sorted(years):
        stub = ARCHIVES / (key + ".md")
        if not stub.exists():
            stub.write_text(YEAR_STUB.format(key=key), encoding="utf-8")
            created.append(stub)

    for stub in created:
        print("created " + str(stub.relative_to(ROOT)))
    if not created:
        print("archive pages complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
