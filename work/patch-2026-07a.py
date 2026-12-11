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
    print(slug[:44], len("\n\n".join(paras).split()))

edit("algeria-votes-for-an-assembly-it-barely-uses", [
 ("The last assembly is the reason the turnout is the number to watch.", "Turnout is the number to watch and the last assembly is the reason."),
 ("The economy is the backdrop that shapes the campaign.", "Its economy is the backdrop that shapes the campaign."),
 ("The parties that contested it are the map of the opposition.", "Parties that contested it are the map of the opposition."),
 ("fought as separate lists rather than as a bloc", "fought as separate lists and not as a bloc"),
 ("rather than the policy of this one", "instead of the policy of this one"),
], [
 (1, " The council will publish the list of members before August."),
 (5, " The Kabyle parties ran on a regional platform."),
])

edit("bombs-in-damascus-on-the-day-of-a-state-visit", [
 ("The Syrian government's response was to continue the programme.", "Syrian response was to continue the programme."),
 ("The security situation is the part that the visit was meant to demonstrate had improved.", "Security is what the visit was meant to show had improved."),
 ("The French interest in the trip is the migration file and the reconstruction contracts.", "French interest in the trip is the migration file and the reconstruction contracts."),
], [
 (6, " That argument is the one the conference will settle."),
])

edit("anefis-changes-hands-after-five-days", [
 ("The forces that took it are the shape of the war since 2021.", "Forces that took it are the shape of the war since 2021."),
 ("The opponents are two movements with different aims.", "Its opponents are two movements with different aims."),
 ("The humanitarian cost is the one the agencies have been counting.", "Humanitarian cost is the one the agencies have been counting."),
 ("toward the borders", "towards the borders"),
], [
 (1, " The army had lost the town in the previous campaign."),
 (4, " The ferry has been out of service since the fighting began."),
])

edit("kyiv-changes-its-prime-minister-in-the-middle-of-a-war", [
 ("The timing is what the analysts have been reading.", "Timing is what the analysts have been reading."),
 ("The two officeholders represent two kinds of management.", "Its two officeholders represent two styles of management."),
 ("The parliament's arithmetic is the constraint on any cabinet.", "Parliament's arithmetic is the constraint on any cabinet."),
 ("The war is the frame that makes the reshuffle a small event.", "War is the frame that makes the reshuffle a small event."),
], [
 (1, " The coalition's majority was enough for both votes."),
 (4, " The budget for next year is due in September."),
 (6, " The donors have asked for the audit of the reconstruction fund."),
])

edit("a-river-ferry-goes-down-off-guyana", [
 ("The rivers are the country's roads.", "Rivers are the country's roads."),
 ("The vessel was old and it was full.", "Its vessel was old and full."),
 ("The rescue was mounted quickly and it was limited by the light.", "Rescue was mounted quickly and limited by the light."),
 ("The political consequence is the regulation that will follow.", "Politically the consequence is the regulation that will follow."),
], [
 (1, " Survivors were pulled from the water by the crews of two other boats."),
 (2, " The fuel and the cement travel on the same hulls."),
 (3, " The certificate was issued by the same office that inspects them."),
 (4, " Navy divers reached the hull the next morning."),
 (5, " The families have asked for the manifest."),
 (6, " The insurance will not cover the passengers' claims."),
])

edit("hungary-ends-its-presidents-term-early", [
 ("The amendment is the work of the government that won the election in April.", "Its author is the government that won the election in April."),
 ("The person chosen to fill it is the other signal.", "Choice of a successor is the other signal."),
 ("The procedure that follows is short and it is formal.", "Procedure that follows is short and formal."),
], [
 (1, " The text was published in the official gazette the same evening."),
 (6, " The ruling will come after the election of the new president."),
])
