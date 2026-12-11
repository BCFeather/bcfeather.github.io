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

edit("abu-dhabi-leaves-the-quota-room-after-sixty-years", [
 ("The timing was chosen with care.", "Timing was chosen with care."),
 ("The relationship with Riyadh had been deteriorating for years.", "Relations with Riyadh had been deteriorating for years."),
 ("The oil market's reaction was muted and its structure changed.", "Oil market reaction was muted, and its structure changed."),
 ("The consequences will arrive with the reopening of the waterway.", "Consequences will arrive with the reopening of the waterway."),
 ("The arithmetic explains most of it. Abu Dhabi", "The arithmetic explains most. Abu Dhabi"),
], [
 (1, " The cartel counted it as its third largest producer, and it counted Saudi Arabia as the first."),
 (4, " The two also disagree on how fast the region should hedge against the end of the oil age, and the Emirates published a strategy in March that answers that question for itself."),
])

edit("fifty-three-african-countries-enter-china-duty-free", [
 ("The arrangement is unilateral, which means", "Arrangement is unilateral, which means"),
 ("The economics are small at the start", "Economics is small at the start"),
 ("The politics are the part that the African Union", "Politics is the part the African Union"),
 ("The reciprocal file is the one to watch.", "Reciprocity is the file to watch."),
], [
 (1, " The 53 are named on a customs list that the ministry published on the last evening of April."),
 (2, " Each of those shipments is small enough that a single buyer can change its terms."),
 (6, " The tariff is a policy that a customs notice can end, and a treaty is one that a court would have to interpret."),
])

edit("beijing-blocks-the-sanctions-on-its-refineries", [
 ("The target is the trade", "Targets are the trade"),
 ("The legal effect outside China is close to nothing.", "Legal effect outside China is close to nothing."),
 ("The message is aimed at the third parties.", "Message is aimed at third parties."),
], [
 (1, " The regulation has been on the books since January 2021 and had never been invoked."),
 (4, " A bank that is cut off from the dollar system loses its correspondent relationship and with it the trade finance that its clients depend on."),
 (6, " A designated refinery that keeps buying is a refinery that has accepted the cost of isolation."),
])

edit("a-grid-strike-lands-before-the-ceasefire-does", [
 ("The ceasefire proposal is a separate file and it has its own timetable.", "Ceasefire proposal is a separate file with its own timetable."),
 ("The energy system's condition is the variable that decides how much the strike matters.", "Energy system's condition decides how much the strike matters."),
 ("The diplomatic track has moved to a second front.", "Diplomacy has moved to a second front."),
 ("The timing of the strike is the part that the analysts read as a signal.", "Timing is the part analysts read as a signal."),
], [
 (2, " The operators have learned to move the transformers on rail flatbeds and to keep a stock of the bushings that the factories abroad no longer make in the sizes they need."),
 (4, " A strike that removes a substation for a week is a strike that removes a district from the network for the season."),
])

edit("the-emirates-shoot-down-missiles-over-the-strait", [
 ("The American response came within hours and it was limited to the water.", "American response came within hours and stayed over the water."),
 ("The pause survived the exchange on paper.", "On paper the pause survived the exchange."),
 ("The Gulf's own calculation has changed with the salvo.", "Gulf calculation has changed with the salvo."),
 ("The insurance market moved first.", "Insurance moved first."),
], [
 (1, " The salvo was the largest that Iran has aimed at the peninsula since February."),
 (4, " The mediators have said the third round will be held once the water is quiet, which is a condition that neither side can deliver alone."),
])

edit("aramco-earns-a-quarter-more-on-a-war-premium", [
 ("The cost side has moved the other way.", "Costs moved the other way."),
 ("The dividend is the reason the number matters to Riyadh.", "Dividend is the reason the number matters to Riyadh."),
 ("The investment plans answered the question the market had been asking.", "Investment plans answered the question the market had been asking."),
 ("The windfall has a limit written into it.", "Windfall has a limit written into it."),
], [
 (2, " The company lifted 9.4 million barrels a day in the quarter, and the difference between that and its capacity is the measure of what the closure took out of the system."),
 (5, " The rating agencies had been asking whether the war would force a cut in the capital programme, and the answer was no."),
])

edit("a-hundred-and-twelve-states-back-the-hormuz-draft", [
 ("The first draft failed on 7 April.", "First draft failed on 7 April."),
 ("The earlier resolution is the legal floor that this draft builds on.", "An earlier resolution is the legal floor that this draft builds on."),
 ("The votes that matter are still in the Council and not in the list.", "Votes that matter are still in the Council and not in the list."),
], [
 (2, " The breadth is the argument the sponsors will make in the chamber, and the two vetoes are the answer they already received."),
 (5, " The wording of those conditions has not changed since April, which the sponsors read as a demand for surrender dressed as a negotiation."),
])

edit("two-leaders-define-a-stable-relationship-and-a-red-line", [
 ("The visit was the first of three meetings", "Visit was the first of three meetings"),
 ("The economic files that were signed are the ones that the two systems could agree on.", "Economic files that were signed are the ones the two systems could agree on."),
 ("The strategic context was the war in the Gulf and it entered every conversation.", "Strategic context was the war in the Gulf, and it entered every conversation."),
 ("The visit closed with an invitation and a warning in the same paragraph.", "Visit closed with an invitation and a warning in the same paragraph."),
 ("managed rather than resolved.", "managed and contained."),
], [
 (3, " The sequence is the one the Chinese foreign ministry has cited in every briefing since, and it has used it to argue that the mechanism is working."),
 (4, " The export controls were the file that both sides described as unfinished, and the working group that was created has no power to lift a single licence."),
 (6, " The invitation was for a second visit next year, and the warning was about a file that neither delegation could settle in an afternoon."),
])
