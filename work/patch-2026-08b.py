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

edit("one-hundred-and-thirteen-projectiles-in-a-day", [
 ("The United Nations mission in Lebanon recorded 113 projectiles", "Its peacekeepers in Lebanon recorded 113 projectiles"),
 ("The target of the operations is the village of Al Mansuri and the ground around it.", "Al Mansuri and the ground around it are the target of the operations."),
 ("The casualty reports are the ones that the two sides describe differently.", "Casualty reports are the ones the two sides describe differently."),
 ("The mission's own position is the part that the reports have emphasised.", "Its own position is the part the reports have emphasised."),
], [
 (1, " The figures were given to the Security Council in the weekly note."),
 (2, " The text ran to 12 pages and the annexes were never published."),
 (4, " The health ministry counts the wounded village by village."),
 (6, " The Qatari and the Egyptian mediators have kept the channels open."),
])

edit("hungary-elects-the-opposition-candidate", [
 ("The office that Baka inherits is the one the amendment cut.", "Office that Baka inherits is the one the amendment cut."),
 ("The candidate is the part of the story that explains the vote.", "Candidate is the part of the story that explains the vote."),
 ("The government's response was to accept the result and to describe it as the parliament's choice.", "Its response was to accept the result and to describe it as the parliament's choice."),
], [
 (1, " The ballot was held in the chamber in the afternoon."),
 (2, " Two of the government's members had said they would abstain."),
 (3, " The court case against the amendment is still pending."),
 (5, " The foreign ministry has said nothing about the vote."),
 (6, " The commission's next report is due in the autumn."),
])

edit("zambia-re-elects-its-president-and-charges-his-rival", [
 ("The treason charge is the instrument that the case has turned on.", "Treason is the instrument the case has turned on."),
 ("The election itself was the one the economy decided.", "Its election was the one the economy decided."),
 ("The institutional sequence is the one that the regional bodies will have to judge.", "Institutionally the sequence is what the regional bodies will judge."),
], [
 (1, " The commission published the results district by district."),
 (2, " The raid was filmed by the neighbours and the footage circulated for days."),
 (3, " The bail hearing is set for September."),
 (4, " The copper price has risen since the restructuring."),
 (6, " The creditors have kept the disbursements on schedule."),
])

edit("flores-shakes-and-the-coast-is-warned", [
 ("The tsunami warning is the part that worked and the part that the public judges.", "Tsunami warning is the part that worked and the part the public judges."),
 ("The damage is the one that the building stock decides.", "Damage is the one that the building stock decides."),
 ("The response is the one the national agency has rehearsed since 2018.", "Its response is the one the national agency has rehearsed since 2018."),
], [
 (1, " The island's airport reopened on the second day."),
 (2, " The arc has produced three events above 7.5 since 2004."),
 (3, " The sirens reach the towns and not the villages."),
 (4, " The district has 40,000 households and one hospital."),
 (6, " The state's reconstruction agency has been rebuilt since 2018."),
])

edit("rojava-dissolves-itself-into-the-syrian-state", [
 ("The autonomous administration of north and east Syria announced on 19 August that it had completed", "Rojava announced on 19 August that the autonomous administration of north and east Syria had completed"),
 ("The bargain is the one that the Kurdish leadership has been weighing since the government in Damascus changed.", "Bargain is the one the Kurdish leadership has been weighing since the government in Damascus changed."),
 ("The American role is the part that the agreement depends on.", "Its American guarantee is the part the agreement depends on."),
 ("The prisoners are the file that the integration will transfer.", "Prisoners are the file the integration will transfer."),
], [
 (1, " The ceremony was held in Qamishli."),
 (2, " The Kurdish language was taught in the schools that the administration ran."),
 (4, " The troops at the border crossings are a fraction of the 2019 numbers."),
])
