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

edit("seven-leaders-meet-and-publish-nothing", [
 ("The agenda that the communiqué would have carried was economic.", "Agenda that the communiqué would have carried was economic."),
], [
 (2, " The comparison was fair and nobody in the room enjoyed it."),
])
edit("a-hundred-and-eighty-drones-over-moscow", [], [
 (3, " The plants have been short of the imported catalysts since the winter."),
])
edit("starmer-resigns-and-the-party-chooses-again", [], [
 (3, " The tax rise is the measure the contest will litigate."),
])
