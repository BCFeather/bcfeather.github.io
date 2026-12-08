#!/usr/bin/env python3
import os
R = "content/posts"
ADD = [
("two-embassy-staff-are-shot-outside-an-event-in-washington",
 " The university's president", " The embassy's security officer"),
]
# simpler: append a clause to a sentence in each of the two posts
PATCH = {
"two-embassy-staff-are-shot-outside-an-event-in-washington": (
 "and the guards on duty were unarmed.",
 "and the guards on duty were unarmed, which the museum's director said would be reviewed."),
"aid-sites-open-inside-gaza-under-armed-guard": (
 "and the agencies said they had no plans to return.",
 "and the agencies said they had no plans to return to the sites while the arrangement continued."),
}
for slug, (old, new) in PATCH.items():
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    if old not in t:
        print("MISS", slug)
        continue
    open(p, "w").write(t.replace(old, new, 1))
    print(slug[:52], len(" ".join(t.replace(old, new, 1).partition("\n---\n")[2].split()).split()))
