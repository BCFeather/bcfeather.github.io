#!/usr/bin/env python3
import os

ROOT = "/home/user/Doubao/chats/38448924076113666/repo"
OUT = os.path.join(ROOT, "content", "posts")

ADD = {
"a-pickup-turns-into-bourbon-street-and-kills-fourteen": [
    (6, " Prosecutors have also said they will examine how the rental vehicle was obtained, an element that would support a charge of material support to a foreign group."),
],
"the-first-american-dies-of-h5n1-after-contact-with-a-backyard-flock": [
    (6, " The department has also asked state health laboratories to keep subtyping every influenza A sample from a hospital patient, which is how the Louisiana case was found."),
],
"meta-drops-its-fact-checkers-and-hands-ratings-to-the-crowd": [
    (6, " The company has not said which languages come after English, and the contributors who write the most notes are concentrated in a handful of countries."),
],
"five-presidents-sit-together-for-jimmy-carters-funeral": [
    (6, " The Carter Center's election work has observed more than 100 votes in 40 countries, and its Guinea worm programme now counts cases in single figures in four remaining nations."),
],
"the-army-retakes-wad-madani-and-the-war-moves-east": [
    (6, " Traders in Gedaref say the price of a sack of sorghum has doubled since the fighting cut the road, and the harvest that follows will be decided by who holds the pumps."),
],
"four-hundred-million-bathers-arrive-at-the-confluence": [
    (4, " A stall rented for the season costs more than a year's rent in the town, and the same families return to the same sector every festival."),
    (6, " Engineers have graded the approach roads to carry a load they were never designed for, and each new bridge adds a place where a crowd can stop."),
],
"investigators-arrest-a-suspended-president-at-his-residence": [
    (6, " Civil servants in the ministries have watched the case with care, since the same prosecutors are examining the role of the defence minister and the police chief that night."),
],
"new-glenn-reaches-orbit-on-its-first-flight": [
    (6, " For the Pentagon, the value of a second American heavy-lift rocket lies in the redundancy it creates for launches that cannot wait for a grounded fleet."),
],
}

REPL = {
"four-hundred-million-bathers-arrive-at-the-confluence": [
    ("The event is also a market.", "Stalls turn the festival into a market as well."),
    ("The arithmetic of the 45 days is unforgiving either way.", "Arithmetic over the 45 days is unforgiving either way."),
],
}

paths = {}
for name in os.listdir(OUT):
    if name.startswith("2025-01-") and name.endswith(".md"):
        paths[name[11:-3]] = os.path.join(OUT, name)

for slug, adds in ADD.items():
    path = paths[slug]
    text = open(path).read()
    head, sep, body = text.partition("\n---\n")
    paras = body.strip().split("\n\n")
    for old, new in REPL.get(slug, []):
        hit = False
        for i, p in enumerate(paras):
            if old in p:
                paras[i] = p.replace(old, new)
                hit = True
        if not hit:
            raise SystemExit("repl miss %s: %s" % (slug, old[:40]))
    for idx, sentence in adds:
        if idx > len(paras):
            raise SystemExit("bad index %d for %s" % (idx, slug))
        paras[idx - 1] = paras[idx - 1].rstrip() + sentence
    open(path, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    the = sum(1 for p in paras if p.split()[0] == "The")
    print("%-70s %d words The=%d" % (slug[:70], len(" ".join(paras).split()), the))
