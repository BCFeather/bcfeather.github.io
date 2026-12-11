import os
R = "content/posts"
def edit(slug, pairs, extra=None):
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    for a, b in pairs:
        if a not in t:
            print("MISS", slug[:20], a[:40])
            continue
        t = t.replace(a, b, 1)
    head, sep, body = t.partition("\n---\n")
    paras = body.strip().split("\n\n")
    if extra:
        idx, s = extra
        paras[idx - 1] = paras[idx - 1].rstrip() + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    body = "\n\n".join(paras)
    print(slug[:40], len(body.split()))

edit("four-visitors-in-beijing-and-one-subject", [
 ("The four visits did not produce a settlement, and they did produce the impression that Beijing intends to be in the room when one is drafted.",
  "The four visits settled nothing, and they left the impression that Beijing intends to be in the room when a settlement is drafted."),
], extra=(6, " The next session on the file is in Geneva in May."))

edit("iran-says-the-strait-is-back-under-its-control", [], extra=(2, " The two tankers that turned away on the 17th are still at anchor off Fujairah."))

edit("a-football-team-trains-while-a-special-envoy-argues-about-its-place", [], extra=(1, " The staff list has 34 names."))
