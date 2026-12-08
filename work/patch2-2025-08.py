#!/usr/bin/env python3
import os
R = "content/posts"
ADD = {
"country-rates-arrive-on-a-schedule-and-a-price-list": [
 (2, " The customs service's collection figures are published monthly, and the August total is the first one that covers the whole schedule."),
],
"three-hours-in-anchorage-end-without-a-ceasefire": [
 (2, " No document was signed, and the two sides said they would meet again without naming a place or a date."),
 (6, " The rouble's move was reversed within two sessions, and the currency has traded at about 80 to the dollar since the spring."),
],
"the-white-house-moves-to-remove-a-fed-governor": [
 (3, " The treasury secretary has said the administration would accept a court ruling against it, which is the position that the markets took as reassurance."),
],
"a-thai-court-removes-the-prime-minister-and-the-coalition-regroups": [
 (4, " The court's own record is 100 petitions since 2006, and it has accepted 40 of them and removed six prime ministers."),
 (6, " The economy's second quarter contracted 0.3 per cent, and the finance ministry has cut its export forecast for the year to 1.5 per cent growth."),
],
}
for slug, items in ADD.items():
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    head, sep, body = t.partition("\n---\n")
    paras = body.strip().split("\n\n")
    for idx, s in items:
        paras[idx-1] = paras[idx-1].rstrip() + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    print("%-56s %4d" % (slug[:56], len(" ".join(paras).split())))
