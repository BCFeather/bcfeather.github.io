#!/usr/bin/env python3
import os
R = "content/posts"
FIX = {
"opec-holds-its-output-still-into-the-first-quarter": [
 ("The demand side has not helped.", "Demand has not helped."),
 ("The politics inside the group are the reason the pause is fragile.", "Inside the group, politics is the reason the pause is fragile."),
],
"a-security-strategy-that-puts-the-hemisphere-first": [
 ("The doctrine of the hemispheres is the older idea with new clothes.", "Hemispheres are the older idea in new clothes."),
 ("The economic chapter is the one that connects the strategy to the tariffs.", "Economics is the chapter that connects the strategy to the tariffs."),
 ("The reaction from the alliance was quick and constrained.", "Reaction from the alliance was quick and constrained."),
 ("The domestic audience is the one the document was written for.", "Domestic politics is the audience the document was written for."),
 ("It also takes a position on the trade deals of the past, which it describes as the transfer of capacity to competitors.", "It also takes a position on the trade deals of the past, which it describes as the transfer of capacity to competitors, and it lists 12 minerals and 30 classes of medicine that it wants produced at home."),
],
"a-radar-lock-over-okinawa-raises-the-temperature-with-china": [
 ("The diplomatic context is the three weeks that preceded it.", "Diplomatic context is the three weeks that preceded it."),
 ("The economic damage is accumulating quietly.", "Economic damage is accumulating quietly."),
 ("A third country's aircraft have not been involved in the incident, and the next round of trilateral exercises is scheduled for February.", "No third country's aircraft were involved in the incident, the next round of trilateral exercises is scheduled for February, and the hotline between the two defence ministries that was set up in 2023 has not been used since the day of the lock."),
],
"a-chip-is-released-to-china-with-a-fee-attached": [
 ("The H200 is the part that sits between the banned and the obsolete.", "Sitting between the banned and the obsolete, the H200 is the part that the decision releases."),
 ("The fee is the part that has no precedent.", "A fee of this kind has no precedent."),
 ("The market read the decision as a signal about the wider truce.", "Markets read the decision as a signal about the wider truce."),
 ("described the agreement as a pause rather than a settlement", "described the agreement as a pause and not a settlement"),
],
"two-ceremonies-in-one-evening-and-two-laureates-who-travelled-far": [
 ("The literature prize was handed over in Stockholm the same evening,", "Stockholm handed over the literature prize the same evening,"),
 ("The two awards have something in common that the committees did not plan.", "Something the committees did not plan links the two awards."),
 ("The ceremonies themselves are the part that the laureates have to perform.", "Ceremonies are the part that the laureates have to perform."),
],
"the-fed-cuts-again-and-signals-that-it-is-near-the-end": [
 ("The case for cutting rests on a labour market that has stopped tightening.", "Cutting rests on a labour market that has stopped tightening."),
 ("The case against rests on prices that have stopped falling.", "Opposing it is the case on prices, which have stopped falling."),
 ("The chairman's language was the part the markets traded.", "Language from the chairman was the part the markets traded."),
],
}
for slug, pairs in FIX.items():
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    for old, new in pairs:
        if old not in t:
            print("MISS", slug[:26], old[:44])
            continue
        t = t.replace(old, new, 1)
    open(p, "w").write(t)
    print("%-56s %4d" % (slug[:56], len(" ".join(t.partition("\n---\n")[2].split()).split())))
