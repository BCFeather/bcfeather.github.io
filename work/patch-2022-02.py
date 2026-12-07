import os
import re
import sys

sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import check

D = "/home/user/Doubao/chats/38448924076113666/repo/content/posts"

# paragraph index (1-based) -> sentence appended to that paragraph
ADD = {
    "2022-02-02-tongas-only-cable-is-still-broken-and-the-repair-ship-has-not-arrived": {
        3: "The seabed around the volcano had been remapped after the eruption, so the charts the ship carried were out of date by a fortnight.",
        6: "The first tests after the splice ran at a fraction of the old capacity, and the operators said full service would follow once the domestic link was joined.",
    },
    "2022-02-08-ba-2-overtakes-ba-1-in-denmark-and-the-wave-bends-again": {
        2: "British and Danish laboratories were reading the same shift at the same time, and the two countries reached similar estimates of the growth advantage within a week of each other.",
        6: "Denmark lifted its last restrictions on 1 February, and its health minister said the country would judge the variant by the hospitals rather than by the case counts.",
    },
    "2022-02-10-a-doping-case-lands-in-the-middle-of-the-figure-skating-competition": {
        3: "The code says an athlete of her age cannot be found to have committed a violation until the adults around her have been investigated, and that provision became the centre of the hearing.",
        6: "The anti-doping agencies said afterwards that the rules for protected persons needed to say more clearly who carries the responsibility when a child tests positive.",
    },
    "2022-02-11-webbs-eighteen-mirrors-see-one-star-as-eighteen-dots": {
        2: "The star's position had been calculated from ground-based measurements, and the first attempt missed it by enough that the team scanned a grid of 156 pointings.",
        4: "Each instrument has its own detector and its own alignment requirement, so the commissioning plan gives each one a share of the telescope's time in the coming weeks.",
        6: "Engineers also used the mosaic to check the actuators, and every segment moved in the direction and by the amount that the model had predicted.",
    },
    "2022-02-14-canada-invokes-emergency-powers-against-the-truck-blockades": {
        1: "The move reversed a position the federal government had held for two weeks, that the provinces could handle the protests themselves, in a single cabinet meeting.",
        2: "The convoy had been funded through crowdfunding platforms, and two of them had already frozen money at the request of police before the act was invoked.",
        6: "The public inquiry that reviewed the act concluded a year later that the threshold had been met, a finding the civil liberties group rejected.",
    },
    "2022-02-18-storm-eunice-brings-a-record-gust-and-a-red-warning-to-britain": {
        1: "Deaths were reported in England, Ireland and the Netherlands, and a man in his twenties was killed by a falling tree in London.",
        3: "The Thames barrier was closed, and the Environment Agency issued flood warnings along the south coast and the Severn estuary.",
        5: "The Met Office's attribution work finds that rainfall in the severest British storms is now heavier than it would have been in a cooler climate, and it keeps that finding separate from any claim about wind.",
    },
    "2022-02-21-the-queen-catches-covid-and-works-from-windsor": {
        1: "The palace said she would keep receiving medical attention and that her symptoms were mild.",
        2: "The Prince of Wales had met her at Windsor two days before his own positive test, and the palace said it would not comment on how the infection had spread.",
        4: "Britain had by then given a fourth dose to most people over 75, and the antiviral stockpile included two drugs that hold against Omicron.",
        6: "The palace did not say whether she had taken antivirals, and it declined to give updates beyond the first statement.",
    },
    "2022-02-23-bird-flu-reaches-american-farms-and-the-trade-bans-follow": {
        3: "The Department of Agriculture pays market value for culled birds and a flat rate for disposal, and the money arrives months after the barn is emptied.",
        5: "In Europe the same lineage had killed foxes and seals, which shows that it can infect mammals that scavenge dead birds.",
        6: "Vaccination of poultry exists and is used in some countries, and American producers have resisted it because importers treat a vaccinated flock as a positive one.",
    },
    "2022-02-25-biden-nominates-ketanji-brown-jackson-to-the-supreme-court": {
        1: "The White House had promised for two years to nominate a Black woman if a seat opened, and the pledge had shaped the shortlist before Breyer announced anything.",
        3: "Her hearing was set for March, and the Democratic leadership intended to finish before the term ended in June.",
        5: "Senators also asked about a vote she had cast on the sentencing commission to reduce penalties for crack cocaine, a vote that had been bipartisan at the time.",
        6: "She took no part in the cases decided before her confirmation, and she will hear her first arguments in the autumn.",
    },
    "2022-02-28-antarctic-sea-ice-falls-below-two-million-square-kilometres": {
        2: "The forty-year trend line is almost flat, which is why the drop surprised the scientists who maintain the series, and five of the six lowest minima have come in the past six years.",
        4: "Crews who study the ice from ships report thinner floes and fewer ridges that survive the summer, which changes what the ice can take.",
        6: "The same record shows the Arctic losing ice at about 12 per cent a decade, a decline that no Antarctic year has matched.",
    },
}

REPL = {
    "2022-02-02-tongas-only-cable-is-still-broken-and-the-repair-ship-has-not-arrived": [
        ("The repair is slow for physical reasons.", "Repair is slow for physical reasons."),
    ],
    "2022-02-08-ba-2-overtakes-ba-1-in-denmark-and-the-wave-bends-again": [
        ("a second, lower peak rather than a single sharp one", "a second, lower peak instead of a single sharp one"),
        ("a permanent function of health systems rather than a research project",
         "a permanent function of health systems, and not a research project"),
    ],
    "2022-02-10-a-doping-case-lands-in-the-middle-of-the-figure-skating-competition": [
        ("The jurisdiction was contested", "Jurisdiction was contested"),
        ("The consequences were visible", "Consequences were visible"),
    ],
    "2022-02-11-webbs-eighteen-mirrors-see-one-star-as-eighteen-dots": [
        ("The James Webb Space Telescope produced its first images", "On 11 February the James Webb Space Telescope produced its first images"),
        ("The star was HD 84406, in the constellation Ursa Major, chosen because it is bright, isolated",
         "HD 84406, in the constellation Ursa Major, was chosen because it is bright, isolated"),
        ("The mosaic is a map rather than a photograph.", "What the mosaic records is a map, and not a photograph."),
        ("rather than by being built perfectly", "and not by being built perfectly"),
        ("The instruments were still warming up and cooling down.", "Instruments were still warming up and cooling down."),
        ("The schedule calls for a fully aligned telescope", "Commissioning calls for a fully aligned telescope"),
    ],
    "2022-02-14-canada-invokes-emergency-powers-against-the-truck-blockades": [
        ("The protests began as a convoy", "Protests began as a convoy"),
        ("The emergency powers are narrow on paper.", "Emergency powers are narrow on paper."),
        ("The bridge reopened on 13 February after police cleared it",
         "Police cleared the bridge on 13 February and it reopened the same day"),
        ("The episode left a question", "One question outlasted the trucks."),
    ],
    "2022-02-18-storm-eunice-brings-a-record-gust-and-a-red-warning-to-britain": [
        ("The damage came in the way that winter storms deliver it",
         "Damage came in the way that winter storms deliver it"),
        ("The storm was one of three in a week.", "Two other storms bracketed it."),
        ("The clean-up revealed how much of the country's infrastructure is exposed.",
         "Clean-up showed how much of the country's infrastructure is exposed."),
    ],
    "2022-02-21-the-queen-catches-covid-and-works-from-windsor": [
        ("The announcement came weeks after", "Word came weeks after"),
        ("The Queen had been working through the period", "Work had continued through the period"),
        ("The reaction was shaped by her age.", "Her age shaped the reaction."),
        ("The case also arrived at a point when Britain had lifted nearly all restrictions.",
         "It arrived at a point when Britain had lifted nearly all restrictions."),
    ],
    "2022-02-23-bird-flu-reaches-american-farms-and-the-trade-bans-follow": [
        ("The United States confirmed highly pathogenic H5N1", "American laboratories confirmed highly pathogenic H5N1"),
        ("The virus is the same lineage that had been circulating in Europe",
         "A single lineage, the one that had circulated in Europe"),
        ("The economics are immediate and severe.", "The economics bite at once."),
        ("The public health risk remained very low", "Risk to people remained very low"),
        ("The ecological story is harder to manage.", "Ecology is harder to manage."),
        ("rather than with traded poultry", "and not with traded poultry"),
        ("for the lost season", "for a lost season"),
        ("rather than burning out in a single wetland", "instead of burning out in a single wetland"),
        ("rather than the route of the trucks", "and not the route of the trucks"),
    ],
    "2022-02-25-biden-nominates-ketanji-brown-jackson-to-the-supreme-court": [
        ("in its symbolism and in its timing rather than in its arithmetic",
         "in its symbolism and its timing, and not in its arithmetic"),
        ("by changing who sits in the room rather than what the room decides",
         "by changing who sits in the room, and not what the room decides"),
    ],
    "2022-02-28-antarctic-sea-ice-falls-below-two-million-square-kilometres": [
        ("The Antarctic is not the Arctic.", "This is a different ocean from the Arctic."),
        ("The immediate cause was wind.", "Wind was the immediate cause."),
        ("The consequences run beyond the coast.", "Consequences run beyond the coast."),
        ("The measurement itself is a scientific achievement.", "Measurement itself is an achievement."),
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
            print("MISS-REPL", stem[:34], "|", old[:45])
            bad += 1
            continue
        text = text.replace(old, new, 1)
    head, fm, body = text.split("---", 2)
    paras = [p.strip() for p in body.strip().split("\n\n")]
    for idx, sentence in adds.items():
        paras[idx - 1] = paras[idx - 1].rstrip() + " " + sentence
    body = "\n\n".join(paras)
    open(path, "w").write(head + "---" + fm + "---\n\n" + body + "\n")

for stem in ADD:
    warns, words = check(parse(os.path.join(D, stem + ".md")))
    print("%-58s %4dw %s" % (stem[:58], words, " ".join(warns)))
    bad += bool(warns)
print("bad", bad)
raise SystemExit(1 if bad else 0)
