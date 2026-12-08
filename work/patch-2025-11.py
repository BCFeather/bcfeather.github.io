#!/usr/bin/env python3
import os
R = "content/posts"
ADD = {
"a-thirty-four-year-old-socialist-wins-the-new-york-mayoralty": [
 (4, " The council's finance committee has asked for a costed version of all four before the budget in April."),
 (6, " The party's left wing has already begun to organise for the council primaries in June, and the mayor's appointments will be read as the first sign of how far he intends to go."),
],
"forty-three-days-later-the-government-reopens": [
 (4, " The parks that had closed reopened without the seasonal staff, who had been let go in October."),
 (6, " The scorekeeper has said the fourth quarter will show about half a point of lost growth in the first estimate, and most of it will return in the second."),
],
"belem-closes-with-a-package-and-no-roadmap": [
 (3, " The paragraph has been inserted in the cover decision of every conference since Glasgow, and removed in the final hours of every one."),
 (6, " The presidency has said it will convene a leaders' meeting in the spring, and the troika that takes over next year has not endorsed the voluntary pledge."),
],
"a-fire-climbs-seven-towers-in-tai-po": [
 (2, " Bamboo is the traditional material of the trade in Hong Kong, and the code that governs its use was last revised in 2019."),
 (6, " The estate's owners have asked for the blocks to be rebuilt on the same site, and the housing authority has not said whether the land will hold flats again."),
],
"a-corruption-case-reaches-the-presidents-office": [
 (2, " The contracts that the bureau has described run through a company registered in Cyprus, and the money moved in dollars through two banks in Dubai."),
 (6, " The bureau's director has said the next stage will take months, and the parliament's hearing has been set for the week before Christmas."),
],
}
REP = {
"a-thirty-four-year-old-socialist-wins-the-new-york-mayoralty": [
 ("the race was called late in the evening rather than at the close of the polls", "the race was called late in the evening and not at the close of the polls"),
 ("The platform is the most ambitious any candidate has carried into the office in decades.", "No candidate has carried a platform this ambitious into the office in decades."),
 ("The constraint is Albany and the bond market.", "Albany and the bond market are the constraint."),
],
"forty-three-days-later-the-government-reopens": [
 ("The bill is a straight continuation.", "A straight continuation is what the bill is."),
 ("The vote that unlocked it came in the Senate on the Sunday before,", "One vote unlocked it, in the Senate on the Sunday before,"),
 ("The costs accumulated in ways that the scorekeepers had not counted.", "Costs accumulated in ways that the scorekeepers had not counted."),
 ("The political reckoning is the one both parties will carry into next year.", "A political reckoning is what both parties will carry into next year."),
],
"belem-closes-with-a-package-and-no-roadmap": [
 ("The money was the hardest number in the room.", "Money was the hardest number in the room."),
 ("adopts the figure as a goal rather than an obligation", "adopts the figure as a goal and not an obligation"),
 ("The other achievement is procedural and may matter more than it looks.", "One achievement is procedural and may matter more than it looks."),
],
"a-fire-climbs-seven-towers-in-tai-po": [
 ("The alarm system is the detail that has caused the most anger.", "Alarms are the detail that has caused the most anger."),
 ("The response was large and it was late.", "Response was large and it was late."),
 ("The victims were mostly elderly.", "Most of the victims were elderly."),
],
"a-corruption-case-reaches-the-presidents-office": [
 ("The timing is what makes it a political event.", "Timing is what makes it a political event."),
 ("The reaction from the partners was quick.", "Reaction from the partners was quick."),
],
}
for slug, items in ADD.items():
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    for old, new in REP.get(slug, []):
        if old not in t:
            print("MISS-REP", slug[:28], old[:40])
            continue
        t = t.replace(old, new, 1)
    head, sep, body = t.partition("\n---\n")
    paras = body.strip().split("\n\n")
    for idx, s in items:
        paras[idx-1] = paras[idx-1].rstrip() + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    print("%-56s %4d" % (slug[:56], len(" ".join(paras).split())))
