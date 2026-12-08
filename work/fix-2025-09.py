#!/usr/bin/env python3
import os
R = "content/posts"
FIX = {
"a-court-ruling-makes-social-insurance-mandatory-for-every-worker": [
 ("The cost of compliance is the reason the practice spread.", "Compliance costs are the reason the practice spread."),
 ("The ruling's enforcement is the question that employers have asked.", "Enforcement is what employers have asked about."),
 ("The platform economy is the sector that the ruling reaches furthest into.", "Platform work is the sector the ruling reaches furthest into."),
],
"beijing-parades-eighty-minutes-of-new-hardware": [
 ("The political message was layered.", "Politics carried a layered message."),
 ("The cost of the event is not disclosed, and the logistics were on the scale of a campaign.", "Costs are not disclosed, and the logistics were on the scale of a campaign."),
 ("The European Union sent its ambassador rather than a head of government, and Japan and the Philippines sent former officials rather than serving ministers.", "The European Union sent its ambassador and not a head of government, and Japan and the Philippines sent former officials while their serving ministers stayed home."),
],
"thailand-swears-in-a-new-premier-with-a-four-month-clock": [
 ("The new government inherits a caretaker's budget.", "A caretaker's budget is what the new government inherits."),
 ("The court's ruling has also narrowed the field.", "Parties face a narrower field after the ruling."),
 ("The border dispute with Cambodia has not disappeared.", "Cambodia's border dispute has not disappeared."),
 ("The economy's numbers are the ones that the election will be fought on.", "Numbers from the economy are what the election will be fought on."),
],
"the-japanese-prime-minister-resigns-after-a-lost-chamber": [
 ("The resignation opens a leadership race that the party's factions have been preparing for a year.", "A leadership race opens that the party's factions have been preparing for a year."),
 ("The policy consequence is fiscal.", "Fiscal policy is the consequence."),
 ("The economy's condition is the backdrop.", "Economic conditions are the backdrop."),
 ("The trade file is the one that the next leader inherits without a choice.", "Trade is the file the next leader inherits without a choice."),
],
"a-social-media-ban-turns-into-a-revolution-in-kathmandu": [
 ("The interim government's task is to hold an election by March.", "Holding an election by March is the interim government's task."),
],
"israel-strikes-a-negotiating-team-in-doha": [
 ("The timing undercut a process that had been close to a result.", "Timing undercut a process that had been close to a result."),
],
"a-campus-event-ends-with-a-speaker-killed": [
 ("The response from the political system was immediate and it was about speech.", "Response from the political system was immediate and it was about speech."),
 ("The institutional aftermath lasted longer than the mourning.", "Aftermath lasted longer than the mourning."),
],
"nineteen-drones-cross-into-poland-and-nato-convenes": [
 ("The question of intent is unresolved.", "Intent remains unresolved."),
],
"a-tiktok-framework-trades-control-for-a-fee": [
 ("The Chinese side's concession is the algorithm.", "Algorithm is the Chinese side's concession."),
 ("The American side's concession is the fee.", "Fee is the American side's concession."),
],
"saudi-arabia-and-pakistan-sign-a-mutual-defence-pact": [
 ("The pact arrives after a year of regional realignment.", "A year of regional realignment precedes the pact."),
],
}
for slug, pairs in FIX.items():
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md") and n.startswith("2025-09")][0]
    t = open(p).read()
    for old, new in pairs:
        if old not in t:
            print("MISS", slug, old[:38])
            continue
        t = t.replace(old, new, 1)
    open(p, "w").write(t)
    print("%-52s %4d" % (slug[:52], len(" ".join(t.partition("\n---\n")[2].split()).split())))
