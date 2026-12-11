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

edit("a-win-in-bengal-reshapes-the-neighbourhood", [
 ("The river is the older file and the harder one.", "Water is the older file and the harder one."),
 ("The diplomatic repair has been running in parallel and it is measurable.", "Diplomatic repair has been running in parallel, and it is measurable."),
 ("The Rohingya file sits inside all of this.", "Rohingya file sits inside all of this."),
 ("The week after the result was the tell.", "Last week was the tell."),
], [])

edit("the-un-cuts-its-growth-forecast-again", [
 ("The inflation numbers are the ones that decide what the central banks do next.", "Inflation numbers decide what the central banks do next."),
 ("The fertiliser channel is where the report is most specific and where it is most worried.", "On fertiliser the report is at its most specific and its most worried."),
 ("The political consequence is in the last section.", "Political consequence is in the last section."),
], [])

edit("two-anniversaries-and-a-treaty-extended", [
 ("The energy file is the commercial core and it has grown because of the war.", "Energy is the commercial core, and it has grown because of the war."),
 ("The shipping clause is the new item and it points at the strait.", "Shipping is the new item, and it points at the strait."),
 ("The multilateral list in the statement is long and it is the part the analysts weigh.", "Multilateral commitments fill the statement, and they are the part the analysts weigh."),
 ("The visit's economic weight is real and it is asymmetric.", "Economic weight is real and asymmetric."),
], [])

edit("four-states-meet-over-ports-and-rare-earths", [
 ("The mineral file is the one with the clearest deadline.", "Minerals carry the clearest deadline."),
 ("The intelligence file is the least documented and the most consequential.", "Intelligence is the least documented file and the most consequential."),
 ("The Chinese answer has been consistent and dismissive.", "Beijing's answer has been consistent and dismissive."),
 ("The strategic question the meeting could not answer is what happens if the waterway stays shut for a year.", "One strategic question the meeting could not answer is what happens if the waterway stays shut for a year."),
 ("produces results in weeks rather than years", "produces results in weeks and not in years"),
], [
 (6, " The answer to that question is the one that the four have deferred to their next meeting, which is due in Tokyo."),
])

edit("lebanon-and-israel-sit-at-the-same-table", [
 ("The Lebanese government's position is that the withdrawal comes first", "Beirut's position is that the withdrawal comes first"),
 ("The armed group is not in the room and it is the party that decides the second item.", "Hezbollah is not in the room and it is the party that decides the second item."),
 ("The humanitarian file is the one that has moved fastest.", "Humanitarian file has moved fastest."),
 ("The wider war is the constraint on all of it.", "Wider war constrains all of it."),
], [])

edit("the-camps-lose-a-quarter-of-their-funding", [
 ("The funding arithmetic explains part of the violence.", "Funding arithmetic explains part of the violence."),
 ("The diplomatic file has been the more hopeful one.", "Diplomacy has been the more hopeful file."),
 ("The host government's calculation has changed with the election in West Bengal.", "Host government's calculation has changed with the election in West Bengal."),
 ("in the language of protection rather than of policing", "in the language of protection and not of policing"),
 ("a matter of arithmetic rather than of prediction", "a matter of arithmetic and not of prediction"),
], [])

edit("the-council-spends-its-presidency-on-the-charter", [
 ("The other statements were the measure of the room.", "Other statements measured the room."),
 ("The initiative behind the session is the group that the Chinese government has been assembling.", "Behind the session is a group the Chinese government has been assembling."),
 ("The practical result of the week is a text and a promise.", "Practical result of the week is a text and a promise."),
], [])

edit("a-foreign-minister-goes-to-ottawa-after-ten-years", [
 ("The vehicle duty is the harder half.", "Vehicle duty is the harder half."),
 ("The strategic context has moved since January.", "Strategic context has moved since January."),
 ("The political constraint on the Canadian side is the provinces.", "Domestic constraint on the Canadian side is the provinces."),
 ("The human files sit underneath the trade ones.", "Human files sit underneath the trade ones."),
 ("a quota rather than a repeal", "a quota instead of a repeal"),
 ("now rather than in a year", "now and not in a year"),
], [
 (2, " The canola crop is sold forward, and the growers have been pricing next season on the assumption that the duty stays."),
])
