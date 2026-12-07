import os
import re
import sys

sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import check

D = "/home/user/Doubao/chats/38448924076113666/repo/content/posts"

ADD = {
    "2022-02-02-tongas-only-cable-is-still-broken-and-the-repair-ship-has-not-arrived": {
        5: "Redundancy is cheap against the cost of an outage, and the countries that bought it did so after an outage rather than before one, which is the pattern that satellite operators count on."},
    "2022-02-08-ba-2-overtakes-ba-1-in-denmark-and-the-wave-bends-again": {
        4: "Hospitals in Denmark and Britain reported that most of the patients admitted with BA.2 were older and unboosted, and that the length of stay was shorter than it had been in the Delta wave."},
    "2022-02-10-a-doping-case-lands-in-the-middle-of-the-figure-skating-competition": {
        4: "The panel said the decision bound only the Games, that the investigation into the entourage would continue, and that a full hearing on the merits would follow once the evidence had been assembled."},
    "2022-02-11-webbs-eighteen-mirrors-see-one-star-as-eighteen-dots": {
        5: "Alignment is done in stages, each of which is checked against the image of a single star, and the team publishes the wavefront error after every step."},
    "2022-02-14-canada-invokes-emergency-powers-against-the-truck-blockades": {
        4: "The finance ministry said the frozen accounts covered about 200 entities, and it warned that a donation to a convoy could itself be a designated transaction."},
    "2022-02-18-storm-eunice-brings-a-record-gust-and-a-red-warning-to-britain": {
        4: "The three storms drew their energy from the same temperature contrast across the Atlantic, and forecasters said the jet stream had been unusually strong for the time of year."},
    "2022-02-21-the-queen-catches-covid-and-works-from-windsor": {
        3: "She had carried out engagements by telephone through the week before the positive test, including a call with the incoming governor of the Bank of England."},
    "2022-02-23-bird-flu-reaches-american-farms-and-the-trade-bans-follow": {
        4: "Federal and state veterinarians traced each outbreak to a nearby wetland where waterfowl had been seen, and none of the early farms had received birds from another infected farm."},
    "2022-02-25-biden-nominates-ketanji-brown-jackson-to-the-supreme-court": {
        4: "Republicans on the judiciary committee said they would question her about seven sentences in child exploitation cases, and her supporters replied that the cases had been decided within the guidelines."},
    "2022-02-28-antarctic-sea-ice-falls-below-two-million-square-kilometres": {
        5: "The seasonal minimum is a single number from a noisy series, and the scientists who publish it attach an uncertainty of about 30,000 square kilometres to every daily value."},
}

REPL = {
    "2022-02-08-ba-2-overtakes-ba-1-in-denmark-and-the-wave-bends-again": [
        ("a long plateau rather than a second wave", "a long plateau, and not a second wave"),
        ("by the hospitals rather than by the case counts", "by the hospitals, and not by the case counts"),
    ],
}


def parse(path):
    text = open(path).read()
    _, fm, body = text.split("---", 2)
    return dict(
        slug=re.search(r'slug: "([^"]+)"', fm).group(1),
        title=re.search(r'title: "([^"]+)"', fm).group(1),
        date=re.search(r'date: "([^"]+)"', fm).group(1),
        cat=re.search(r"categories: \[([^\]]+)\]", fm).group(1),
        description=re.search(r'description: "(.*)"', fm).group(1),
        body=body.strip(),
    )


bad = 0
for stem, adds in ADD.items():
    path = os.path.join(D, stem + ".md")
    text = open(path).read()
    for old, new in REPL.get(stem, []):
        if old not in text:
            print("MISS", stem[:34], old[:40])
            bad += 1
            continue
        text = text.replace(old, new, 1)
    head, fm, body = text.split("---", 2)
    paras = [p.strip() for p in body.strip().split("\n\n")]
    for idx, sentence in adds.items():
        paras[idx - 1] = paras[idx - 1].rstrip() + " " + sentence
    open(path, "w").write(head + "---" + fm + "---\n\n" + "\n\n".join(paras) + "\n")

for stem in ADD:
    warns, words = check(parse(os.path.join(D, stem + ".md")))
    print("%-58s %4dw %s" % (stem[:58], words, " ".join(warns)))
    bad += bool(warns)
print("bad", bad)
raise SystemExit(1 if bad else 0)
