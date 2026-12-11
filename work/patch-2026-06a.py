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

edit("fujimori-wins-the-third-runoff-she-fought", [
 ("The economic inheritance is not the one her father left.", "Economic inheritance is not the one her father left."),
 ("The regional consequence is a shift in the alignment that the previous government built.", "Regionally the result shifts an alignment that the previous government built."),
], [])

edit("pashinyan-holds-armenia-with-just-under-half", [], [
 (2, " The exchange of prisoners was completed in the spring, and the families who received them are the government's strongest argument."),
])

edit("kurti-wins-kosovo-with-a-narrower-mandate", [
 ("The coalition arithmetic is the constraint.", "Coalition arithmetic is the constraint."),
 ("The international relationship has cooled and it is measurable.", "International relationship has cooled and it is measurable."),
], [
 (1, " The commission put the turnout at 41 per cent, four points below December."),
 (6, " The municipal round in October is where the north will be tested again."),
])

edit("two-governments-change-hands-in-one-week", [
 ("The politics that follow is the part the analysts watch.", "Politics that follows is the part the analysts watch."),
 ("a return rather than a turn", "a return and not a turn"),
 ("with the commission rather than with the voters", "with the commission before they meet the voters"),
], [
 (1, " Both appointments were confirmed by the presidents of the two states within a day."),
 (4, " Romania's energy bill rose by a third in the spring, and the price cap that the previous cabinet set expires in July."),
 (6, " Neither government has said when the first review will be held."),
])

edit("three-crew-die-when-a-merlin-comes-down-in-devon", [
 ("The record of the type is not unblemished.", "Its record is not unblemished."),
 ("The human cost is the one the service counts in names.", "Human cost is what the service counts in names."),
], [
 (3, " The range is used for the night training that the squadrons complete before a deployment."),
 (6, " The board's preliminary report is due in eight weeks."),
])
