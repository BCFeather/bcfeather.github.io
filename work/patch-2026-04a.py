#!/usr/bin/env python3
"""Patch April 2026 batch A: add sentences, then drop excess 'The' openers."""
import os
R = "content/posts"
ADD = {
"a-hantavirus-outbreak-turns-a-cruise-ship-into-a-ward": [
 (2, " The port state's health authority has asked the operator for the cabin manifest, and the nine countries are working from the same list."),
 (6, " The report is due within a month, and the operator has said it will publish the findings without waiting for the review."),
],
"india-counts-its-castes-for-the-first-time-since-1931": [
 (3, " The parties that demanded the count grew out of the movements of the 1980s, and their argument is that a share estimated from a colonial table cannot justify a quota in a republic."),
 (4, " The enumerators work in pairs with a supervisor, and the tablet records the location so that a skipped household can be found again."),
 (6, " The results of the house-listing phase will be published in the autumn, and the count proper follows in February."),
],
"a-two-week-ceasefire-buys-time-in-a-war-nobody-has-named": [
 (4, " The energy ministry has said the exports through the northern terminals are running at a fifth of the volume of January."),
 (6, " The mediators have said they will try again in May, and the delegations have left Islamabad with the instructions they arrived with."),
],
"to-lam-adds-the-presidency-to-the-party": [
 (2, " The congress in January had already settled the succession, and the assembly's vote was the formality that the constitution requires."),
 (5, " The plan also promises to raise the share of manufacturing in output to 30 per cent by the end of the term."),
 (6, " The term ends in 2031, and the party's programme for it is the document that the congress approved in January."),
],
"ten-minutes-of-bombing-kills-more-than-three-hundred-in-lebanon": [
 (3, " The health ministry's count does not separate fighters from civilians, and the organisations that will verify it have said the figure is likely to rise as the missing are found."),
 (6, " The committee that monitors the pause has three officers from the mediating countries and no Lebanese members, which is the arrangement that the government accepted under protest."),
],
}
REP = {
"india-counts-its-castes-for-the-first-time-since-1931": [
 ("with a reference date that the registrar has set for March", "with a reference date that the registrar has set for February"),
],
}
for slug, items in ADD.items():
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    for old, new in REP.get(slug, []):
        if old not in t:
            print("MISS-REP", slug[:30], old[:40])
            continue
        t = t.replace(old, new, 1)
    head, sep, body = t.partition("\n---\n")
    paras = body.strip().split("\n\n")
    for idx, s in items:
        paras[idx-1] = paras[idx-1].rstrip() + s
    # drop excess 'The' openers, keeping the first two
    seen = 0
    for i, p_ in enumerate(paras):
        if p_.startswith("The "):
            seen += 1
            if seen > 2:
                paras[i] = p_[4:]
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    print("==", slug[:44], len(" ".join(paras).split()))
    for i, p_ in enumerate(paras, 1):
        print("  %d %s" % (i, p_[:58]))
