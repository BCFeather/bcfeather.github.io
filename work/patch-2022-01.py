import os
import re
import sys

sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import check

D = "/home/user/Doubao/chats/38448924076113666/repo/content/posts"

PATCH = {
    "2022-01-04-xian-locks-down-13-million-people-and-its-delivery-networks-buckle": [
        ("the last hundred metres.",
         "the last hundred metres. Residents began to describe the policy in the language of weather, as something that happened to them rather than something they could comply with."),
        ("confined alongside everyone else.",
         "confined alongside everyone else. Couriers who had carried meals through two winters were a hazard to be registered, and the app that had organised them sat idle."),
    ],
    "2022-01-07-a-pig-heart-with-ten-gene-edits-keeps-a-dying-man-alive-at-maryland": [
        ("a surface for antibodies to read.",
         "a surface for antibodies to read. The organ arrives with the history of another species written into every cell, and the immune system reads all of it."),
        ("those experiments ran for days rather than weeks.",
         "those experiments ran for days rather than weeks. A living patient adds a variable that no brain-dead body can supply, which is how the heart responds to the effort of waking and walking."),
        ("which the trial ahead will have to answer at scale.",
         "which the trial ahead will have to answer at scale. The regulatory route it took, an emergency authorisation for one named patient, leaves every future case to be argued again from scratch."),
    ],
    "2022-01-11-medicare-proposes-to-cover-aduhelm-only-inside-clinical-trials": [
        ("The approval itself was contested.", "Approval itself was contested."),
        ("a confirmatory trial that will not report for years.",
         "a confirmatory trial that will not report for years. Regulators had also narrowed the label to patients with mild cognitive impairment, which quietly shrank the population that the approval appeared to cover."),
        ("so that the missing evidence gets collected.",
         "so that the missing evidence gets collected. The mechanism has been used for years in cardiac devices and in some cancer drugs, and it usually produces a registry that clinicians find burdensome and that companies find slow."),
    ],
    "2022-01-12-the-whos-europe-office-sees-omicron-infecting-half-the-region-by-march": [
        ("rested on doubling times rather than on a model of behaviour",
         "rested on doubling times, not on a model of behaviour"),
        ("was about sequencing rather than about absolutes",
         "was about sequencing, and about the order in which instruments were spent"),
        ("The projection rested", "His projection rested"),
        ("trailing the Atlantic coast by a fortnight.",
         "trailing the Atlantic coast by a fortnight. The pattern had held for Delta in the autumn, and the office expected it to hold again, which gave eastern governments time to buy antivirals and to plan staffing."),
    ],
    "2022-01-14-north-korea-claims-a-hypersonic-glide-vehicle-and-seoul-disputes-it": [
        ("Washington answered with sanctions rather than with a launch of its own.",
         "Washington answered with sanctions, and its own missile tests stayed on the calendar."),
        ("designed against predictable ballistic paths.",
         "designed against predictable ballistic paths. A warhead that turns in the last minute can pass beside an interceptor that was aimed at where a ballistic calculation said it would be."),
        ("have blocked new sanctions since 2019.",
         "have blocked new sanctions since 2019, and the Security Council has met twice in three years without agreeing a statement. The designations announced in January therefore bound American banks and nobody else."),
        ("Two days later the country showed a third method.",
         "Two days later the country showed a third method, and a fourth followed at the end of the month with a ballistic missile fired on a lofted trajectory over the sea."),
    ],
    "2022-01-18-hong-kong-culls-two-thousand-hamsters-after-a-pet-shop-worker-catches-delta": [
        ("The cull extended beyond hamsters.", "Culling extended beyond hamsters."),
        ("cages and shelves came back positive.",
         "cages and shelves came back positive. The woman had served customers through a glass screen and had worn a mask, which made the animals the more likely source."),
        ("The episode left two marks.", "Two marks were left on the city's policy."),
        ("as the rest of the world changed strategy.",
         "as the rest of the world changed strategy. Virologists will spend longer on the shipping records than on the headlines, because the trade in small mammals is poorly sampled and runs through few airports."),
    ],
    "2022-01-20-avian-influenza-reaches-record-levels-in-europe-and-infects-one-person": [
        ("The case arrived in the middle", "That case arrived in the middle"),
        ("not because of shortages in the sheds but because of the logistics of moving flocks indoors",
         "because of the logistics of moving flocks indoors, and not because of shortages in the sheds"),
        ("along the Atlantic coast in January.",
         "along the Atlantic coast in January. American poultry producers began testing their flocks weekly, and the first commercial outbreak in the country followed in February."),
        ("across three continents.",
         "across three continents. Influenza viruses exchange segments when two of them infect one cell, and a farm where ducks and chickens share a yard is the usual place for that to happen."),
    ],
    "2022-01-22-bitcoin-falls-below-35-000-dollars-and-drags-the-market-down-with-it": [
        ("people who have other uses for their money.",
         "people who have other uses for their money. Mining companies that had ordered machines on credit found the collateral worth half what they had pledged, and the consolidation of an industry that had spent a year expanding began in the same week."),
        ("a sign that recent buyers were the ones selling.",
         "a sign that recent buyers were the ones selling. Spot volumes on the large exchanges rose as prices fell, the pattern of holders exiting rather than of new money arriving."),
    ],
    "2022-01-24-webb-fires-its-thrusters-and-settles-into-an-orbit-at-l2": [
        ("The journey had been a sequence of deployments", "Its journey had been a sequence of deployments"),
        ("The work ahead is alignment and cooling.", "What lies ahead is alignment and cooling."),
        ("station-keeping burns will be needed every few weeks for the life of the mission.",
         "station-keeping burns will be needed every few weeks for the life of the mission. The loop keeps the telescope out of the Earth's shadow, so its solar panels see the Sun without interruption."),
        ("more proposals than the Hubble telescope receives.",
         "more proposals than the Hubble telescope receives. Astronomers have been told to expect images of the same quality as the ones the agency released in the summer, and the first targets are galaxies whose light has travelled for thirteen billion years."),
    ],
    "2022-01-27-a-tankers-spill-coats-peruvian-beaches-and-repsol-blames-the-waves": [
        ("The volume is disputed.", "Volume is disputed."),
        ("hours after the first reports from fishermen.",
         "hours after the first reports from fishermen. Crews with booms arrived on the second day, and by then the swell had carried the crude into the rocky coves where skimmers cannot work."),
        ("which is why the anchovy fleet fishes there.",
         "which is why the anchovy fleet fishes there. The spill arrived in the season when juvenile fish shelter in the shallows, and biologists expect the effect on the next two year classes to show in the catch."),
        ("three weeks after the spill.",
         "three weeks after the spill. Payments to fishermen have been promised through a government fund that the company is supposed to reimburse, and the first disbursements had not arrived by the end of January."),
    ],
}


def parse(path):
    text = open(path).read()
    _, fm, body = text.split("---", 2)
    slug = re.search(r'slug: "([^"]+)"', fm).group(1)
    title = re.search(r'title: "([^"]+)"', fm).group(1)
    date = re.search(r'date: "([^"]+)"', fm).group(1)
    cat = re.search(r"categories: \[([^\]]+)\]", fm).group(1)
    desc = re.search(r'description: "(.*)"', fm).group(1)
    return dict(slug=slug, title=title, date=date, cat=cat, description=desc, body=body.strip())


bad = 0
for stem, reps in PATCH.items():
    path = os.path.join(D, stem + ".md")
    if not os.path.exists(path):
        print("missing", path)
        bad += 1
        continue
    text = open(path).read()
    for old, new in reps:
        if old not in text:
            print("MISS", stem[:40], "|", old[:50])
            bad += 1
            continue
        text = text.replace(old, new, 1)
    open(path, "w").write(text)

print("--- check ---")
for stem in PATCH:
    path = os.path.join(D, stem + ".md")
    warns, words = check(parse(path))
    print("%-64s %4dw %s" % (stem[:64], words, " ".join(warns)))
    bad += bool(warns)
print("bad", bad)
raise SystemExit(1 if bad else 0)
