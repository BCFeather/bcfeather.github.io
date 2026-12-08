#!/usr/bin/env python3
import os
R = "content/posts"
FIX = {
"a-court-suspends-thailands-prime-minister-over-a-leaked-call": [
 ("The suspension is procedural rather than a verdict.", "Suspension is procedural rather than a verdict."),
 ("The court reserved both cases and set dates in late August.", "Both cases were reserved, with dates set in late August."),
 ("The economy is the stake that the coalition's opponents have in mind.", "Economics is the stake the coalition's opponents have in mind."),
],
"vietnam-accepts-twenty-per-cent-and-a-forty-per-cent-transshipment-rule": [
 ("The second rate is the one that matters.", "The second rate matters most."),
 ("The agreement defines transshipment loosely.", "Transshipment is defined loosely."),
 ("The apparel industry is where the effect lands first.", "Apparel is where the effect lands first."),
 ("The currency question was left out of the text.", "Currency was left out of the text."),
],
"a-camp-on-the-guadalupe-takes-the-brunt-of-a-night-flood": [
 ("The gauge at Comfort recorded a rise from 3 feet to 29 feet", "A gauge at Comfort recorded a rise from 3 feet to 29 feet"),
 ("The warning system was the subject of the first questions.", "Warnings became the subject of the first questions."),
 ("The camp's director said the decision to shelter in place had been taken because the evacuation route crossed a creek that was already running.", "Sheltering in place, the camp's director said, was chosen because the evacuation route crossed a creek that was already running."),
 ("The death toll reached 136 by the weekend", "Deaths reached 136 by the weekend"),
],
"a-third-party-starts-with-two-senate-seats-in-mind": [
 ("The legal path is more difficult than the announcement suggests.", "Legal qualification is harder than the announcement suggests."),
],
"eleven-members-meet-in-rio-and-answer-a-tariff-threat": [
 ("The American response came before the summit closed.", "An American response came before the summit closed."),
 ("The economic content of the summit was thin.", "Economic content was thin."),
 ("The currency question was raised and then set aside.", "Currency was raised and then set aside."),
],
"a-law-that-curtails-an-anticorruption-agency-draws-a-crowd": [
 ("The protests began the same evening in Kyiv and spread to Lviv, Odesa and Dnipro,", "Protests began the same evening in Kyiv and spread to Lviv, Odesa and Dnipro,"),
 ("The timing made the law expensive abroad.", "Timing made the law expensive abroad."),
 ("The episode is the second confrontation of the summer.", "This is the summer's second confrontation."),
],
"artillery-along-the-thai-cambodian-border-kills-forty-three": [
 ("The fighting is about a 1962 ruling.", "A 1962 ruling is what the fighting is about."),
],
"twenty-four-recall-votes-fail-and-the-majority-holds": [
 ("The result leaves the chamber as it was and moves the contest to the second round, in which seven more recalls are scheduled for 23 August.", "The chamber stays as it was, and the contest moves to the second round, in which seven more recalls are scheduled for 23 August."),
],
"korea-agrees-fifteen-per-cent-and-a-fund-of-three-hundred-and-fifty-billion": [
 ("The shipbuilding component has a strategic purpose.", "Shipbuilding carries a strategic purpose."),
 ("The fund's structure is the detail that Korean officials were asked about.", "Fund structure is the detail Korean officials were asked about."),
 ("The 15 per cent rate ends a negotiation that had run since April, when Korean goods faced 25 per cent.", "A 15 per cent rate ends a negotiation that had run since April, when Korean goods faced 25 per cent."),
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
