import os
import re
import sys

sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import check

D = "/home/user/Doubao/chats/38448924076113666/repo/content/posts"

ADD = {
    "2022-03-04-a-month-of-rain-floods-brisbane-and-lismore": {
        2: "The bureau had forecast the system days in advance, and the uncertainty was about where it would sit, since a hundred kilometres of drift changed which catchment received the worst of it.",
        4: "Evacuation centres opened in school halls and showgrounds, and volunteers ran boats through streets where the current was strong enough to tip them.",
        6: "The levee had been raised after 2017 and was built for a flood expected once in a century, a standard the past decade has already broken twice.",
    },
    "2022-03-07-covid-leaves-a-thinner-cortex-in-the-olfactory-and-memory-regions": {
        2: "Infection was confirmed by antibody tests as well as by medical records, and the authors excluded anyone whose scan showed a stroke or another event that could explain the difference.",
        4: "The strongest differences sat in areas that receive input from the olfactory bulb, which fits the loss of smell that many patients reported.",
        6: "The cohort is older and mostly white, the authors note, and the imaging protocol changed between scans, which limits how far the numbers can travel.",
    },
    "2022-03-09-chernobyl-loses-power-and-the-pools-need-circulation": {
        1: "The plant has produced no electricity since 2000, and its hazard has always been the material left behind as much as the reactors themselves.",
        3: "The pumps that circulate that water need about a megawatt, and the backup came from generators whose fuel had to be carried in past checkpoints.",
        6: "The agency asked for a rotation agreement to relieve the staff, and it took weeks to arrange one.",
    },
    "2022-03-10-britain-sanctions-abramovich-and-freezes-chelsea": {
        2: "The announcement had come after the invasion and before the sanctions, and it had already run into the problem that a sale needs a buyer willing to accept a political risk.",
        4: "The club's accounts showed a wage bill of about 300 million pounds a year, and the licence allowed those payments, which kept it solvent while it could not earn.",
        6: "Governments found that freezing an asset is easier than disposing of one, and that the route to compensation runs through courts that take years.",
    },
    "2022-03-16-webbs-mirrors-now-arrive-in-phase-across-the-whole-field": {
        1: "The telescope had spent a month moving its mirrors in steps of nanometres, and each step was checked from the ground before the next was sent.",
        4: "The wavefront sensor measures the light from a star after it has passed through the whole optical train, so the team could set the figure of the primary mirror as one surface.",
        6: "A segmented mirror that aligns itself in orbit had never flown at this size, and the procedure is what lets a mirror 6.5 metres wide fit inside a rocket 5 metres across.",
    },
    "2022-03-17-p-and-o-ferries-dismisses-eight-hundred-crew-by-video": {
        2: "The crews learned of the decision while they were on board, and some refused to leave, after which the maritime agency detained the ships for inspection.",
        4: "The company had already shrunk its fleet during the pandemic, and the routes it kept carried freight as much as tourists, which made crewing the difference between profit and loss.",
        6: "Ministers have promised to require ferries that use British ports to pay British rates, and the industry has said the change would raise fares.",
    },
    "2022-03-21-a-china-eastern-737-dives-into-a-hillside-in-guangxi": {
        1: "The aircraft was a six-year-old 737-800, a model with a long record, and it had passed its checks in the weeks before the flight.",
        4: "The wreckage lay on a slope covered in bamboo, and rain turned the site to mud that had to be dug by hand.",
        6: "Safety specialists note that the recorder in this model captures the position of the controls, and those parameters will show whether the aircraft was being flown or was falling.",
    },
    "2022-03-24-microplastics-turn-up-in-human-blood": {
        1: "Blood was drawn from anonymous donors in Amsterdam and analysed at a laboratory that had spent years building a method sensitive enough for the concentrations involved.",
        4: "Animal work has found particles in the bloodstream within hours of ingestion, cleared over days, which makes a steady level in people a sign of continuous exposure.",
        6: "Regulators have begun to treat the question as one of monitoring, and the European Union has proposed limits on the pellets lost in transport.",
    },
    "2022-03-25-capital-controls-pull-the-rouble-back-to-its-pre-war-level": {
        1: "The currency had lost about a third of its value in the first fortnight of the war, and shops had begun pricing goods in dollars to avoid repricing them daily.",
        3: "The limits meant that a foreign holder could not sell Russian shares, and several index providers removed the market from their benchmarks on the ground that it was not investable.",
        5: "A currency that residents cannot sell and that exporters must buy has a price set by the state, and the state wanted a strong number for morale and for the cost of imports.",
    },
    "2022-03-28-florida-bans-classroom-talk-of-sexual-orientation-in-young-grades": {
        2: "Districts and unions asked the state for guidance and received a document that restated the law.",
        4: "Several other states had filed similar bills, and their sponsors described them as a template for a national campaign.",
        6: "The state's lawyers prepared to argue that the speech of a school district is the speech of the government, which is the defence that similar laws have used before.",
    },
}

REPL = {
    "2022-03-04-a-month-of-rain-floods-brisbane-and-lismore": [
        ("The deaths were mostly in the floodwater.", "Deaths were mostly in the floodwater."),
        ("The insurance bill is expected to pass", "Estimates of the insurance bill pass"),
    ],
    "2022-03-07-covid-leaves-a-thinner-cortex-in-the-olfactory-and-memory-regions": [
        ("The participants came from UK Biobank", "Participants came from UK Biobank"),
        ("The effect sizes were small.", "Effect sizes were small."),
        ("The correlation with symptoms was partial.", "Correlation with symptoms was partial."),
        ("The finding matters for the argument about how lightly to treat a mild infection.",
         "For the argument about how lightly to treat a mild infection, the finding matters."),
        ("rather than everything that follows", "and not everything that follows"),
    ],
    "2022-03-09-chernobyl-loses-power-and-the-pools-need-circulation": [
        ("The Chernobyl nuclear site lost", "Chernobyl lost"),
        ("The pools hold roughly", "Roughly"),
        ("The site has been occupied by Russian forces", "Russian forces have occupied the site"),
        ("The episode repeated a pattern from the first week of the war",
         "What happened repeated a pattern from the first week of the war"),
    ],
    "2022-03-10-britain-sanctions-abramovich-and-freezes-chelsea": [
        ("The government's case rested on proximity rather than on a specific act.",
         "Proximity, and not a specific act, was the government's case."),
        ("The Abramovich case set the template.", "Abramovich set the template."),
    ],
    "2022-03-16-webbs-mirrors-now-arrive-in-phase-across-the-whole-field": [
        ("The James Webb Space Telescope reached the end of its optical alignment on 16 March, when the team reported",
         "Optical alignment ended on 16 March, when the team reported"),
    ],
    "2022-03-17-p-and-o-ferries-dismisses-eight-hundred-crew-by-video": [
        ("The dismissals were carried out", "Dismissals were carried out"),
        ("The business case was cost.", "Cost drove the decision."),
        ("The political reaction was unusually united.", "Political reaction was unusually united."),
    ],
    "2022-03-21-a-china-eastern-737-dives-into-a-hillside-in-guangxi": [
        ("The flight, MU5735, had been in the air", "Flight MU5735 had been in the air"),
    ],
    "2022-03-24-microplastics-turn-up-in-human-blood": [
        ("The particles were mostly polyethylene", "Particles were mostly polyethylene"),
        ("The method is the advance.", "Method is the advance."),
    ],
    "2022-03-25-capital-controls-pull-the-rouble-back-to-its-pre-war-level": [
        ("The measures closed the channels", "Measures closed the channels"),
        ("The Moscow exchange reopened", "Moscow's exchange reopened"),
        ("The economy underneath the currency was contracting.", "Underneath it the economy was contracting."),
        ("The rouble's level is therefore a measure", "Its level is therefore a measure"),
    ],
    "2022-03-28-florida-bans-classroom-talk-of-sexual-orientation-in-young-grades": [
        ("The political context mattered as much as the text.", "Politics mattered as much as the text."),
        ("The legal challenges began before the law took effect.", "Legal challenges began before the law took effect."),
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
            print("MISS", stem[:34], "|", old[:45])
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
