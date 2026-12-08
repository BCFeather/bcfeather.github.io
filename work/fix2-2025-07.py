#!/usr/bin/env python3
import os
R = "content/posts"
FIX = {
"a-court-suspends-thailands-prime-minister-over-a-leaked-call": [
 ("are appointed rather than elected", "are appointed, not elected"),
],
"vietnam-accepts-twenty-per-cent-and-a-forty-per-cent-transshipment-rule": [
 ("rather than a joint statement", "and not a joint statement"),
],
"a-camp-on-the-guadalupe-takes-the-brunt-of-a-night-flood": [
 ("The county's sheriff said his deputies had reached the camp at 3:40 and that the water was already too high for vehicles.", "Sheriff's deputies reached the camp at 3:40, when the water was already too high for vehicles, and 18 of the campers were taken out by boat."),
],
"a-law-that-curtails-an-anticorruption-agency-draws-a-crowd": [
 ("The agencies have opened cases against 12 sitting officials since 2023,", "Agencies have opened cases against 12 sitting officials since 2023,"),
],
"twenty-four-recall-votes-fail-and-the-majority-holds": [
 ("The energy that the campaign consumed has a cost for both sides.", "Energy that the campaign consumed has a cost for both sides."),
],
}
for slug, pairs in FIX.items():
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    for old, new in pairs:
        if old not in t:
            print("MISS", slug, old[:40])
            continue
        t = t.replace(old, new, 1)
    open(p, "w").write(t)
    print("%-52s %4d" % (slug[:52], len(" ".join(t.partition("\n---\n")[2].split()).split())))
