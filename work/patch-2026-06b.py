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

edit("a-permanent-ceasefire-is-announced-and-a-clock-starts", [
 ("The economic release has been immediate in the markets and slower in the ports.", "Economically the release has been immediate in the markets and slower in the ports."),
 ("The domestic politics in Washington are the reason the deal is narrower than the announcement.", "Washington's politics are the reason the deal is narrower than the announcement."),
 ("from the mediators rather than from either capital", "from the mediators instead of from either capital"),
 ("as items for the 60 days rather than as outcomes", "as items for the 60 days and not as outcomes"),
], [])

edit("seven-leaders-meet-and-publish-nothing", [
 ("The economic agenda was the one the communiqué would have carried.", "The agenda that the communiqué would have carried was economic."),
 ("The absence of the communiqué is the story that the capitals will read.", "Absence of the communiqué is the story the capitals will read."),
], [
 (1, " The seven had met in Canada in 2025 and failed to sign a text there as well."),
 (3, " The Ukrainian president left before the closing session and met the German chancellor separately."),
 (6, " The French presidency has said it will circulate the summary to the partners."),
])

edit("the-fed-holds-for-the-fourth-time-and-hints-at-a-rise", [
 ("The labour market is the argument against the increase.", "Labour market is the argument against the increase."),
 ("The projection is also a communication and it is doing work that the statement does not.", "Projection is also a communication and it does work that the statement does not."),
 ("The political context makes the communication harder than usual.", "Politics makes the communication harder than usual."),
], [
 (2, " The next meeting is in September."),
])

edit("a-hundred-and-eighty-drones-over-moscow", [
 ("The refinery is the target that matters for both.", "Refineries are the target that matters for both."),
 ("The ground war moved in the same week and in the Russian direction.", "On the ground the war moved in the same week and in the Russian direction."),
 ("The ceasefire that the mediators announced on 14 June does not cover this war.", "Ceasefire that the mediators announced on 14 June does not cover this war."),
 ("The winter that follows is the constraint on both.", "Winter is the constraint on both."),
], [
 (1, " No casualties were reported on the ground."),
 (4, " The Russian command has been pressing on that axis since March."),
])

edit("starmer-resigns-and-the-party-chooses-again", [
 ("The record that the contest will be argued over is short and it is fiscal.", "Record that the contest will be argued over is short and fiscal."),
 ("The economy that the next leader inherits is constrained by the war.", "Economy that the next leader inherits is constrained by the war."),
], [
 (2, " The party's rules give the MPs the final say between two candidates."),
 (5, " The defence budget is the one file that both have promised to protect."),
])
