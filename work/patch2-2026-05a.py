import os
R = "content/posts"

def edit(slug, reps, adds):
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    for a, b in reps:
        if a not in t:
            print("MISS", slug[:24], a[:45])
            continue
        t = t.replace(a, b, 1)
    head, sep, body = t.partition("\n---\n")
    paras = body.strip().split("\n\n")
    for idx, s in adds:
        paras[idx - 1] = paras[idx - 1].rstrip() + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    print(slug[:46], len("\n\n".join(paras).split()))

edit("abu-dhabi-leaves-the-quota-room-after-sixty-years", [], [
 (3, " The company had arranged the loading schedules for May in the week before the notice."),
 (6, " The alliance's own modelling had assumed the capacity would come back into the quota at some point, and that assumption has now expired."),
])

edit("fifty-three-african-countries-enter-china-duty-free", [], [
 (1, " The customs service published the tariff schedule for each of them in the same notice."),
 (2, " The smallest was a single container of shea butter that came through a port in the east on the third day."),
 (4, " The logistics cost is the constraint that the protocol on the green channel does not touch."),
])

edit("beijing-blocks-the-sanctions-on-its-refineries", [
 ("The commercial effect is the one the refiners will weigh.", "Commercial effect is the one the refiners will weigh."),
], [
 (3, " The list named refineries in two coastal provinces and one in the north east."),
])

edit("a-grid-strike-lands-before-the-ceasefire-does", [], [
 (1, " The interior ministry said two people had been killed and that the damage was being assessed."),
 (3, " The Russian foreign ministry restated the formula in the same week and added that the strikes were aimed at military infrastructure."),
 (5, " The Europeans have asked for a monitoring mission that would include the grid, which is an item the Russian side has refused to discuss."),
 (6, " The winter that follows is the one the campaign is aimed at, and the repair programme has a schedule that runs to October."),
])

edit("the-emirates-shoot-down-missiles-over-the-strait", [], [
 (2, " The ports at Jebel Ali and at Fujairah load most of what the country sells, and the bases at Al Dhafra host the aircraft that patrol the water."),
 (5, " The foreign ministry's statement was the first in which the country described the war as one that concerns it directly."),
])

edit("aramco-earns-a-quarter-more-on-a-war-premium", [], [
 (1, " The figure was the strongest quarter the company has reported since the price spike of 2022."),
 (3, " The company's own refining margin narrowed as the crude it processes became more expensive."),
 (6, " A producer that is paid for a premium has an interest in the blockade lasting a quarter, and a state that spends the proceeds has an interest in it ending."),
])

edit("a-hundred-and-twelve-states-back-the-hormuz-draft", [], [
 (1, " The text is the second that Bahrain has brought to the Council since February."),
 (3, " The sponsors cut the escort language to a mention of defensive coordination and still lost the vote."),
])
