import os
R = "content/posts"

def edit(slug, adds):
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    head, sep, body = open(p).read().partition("\n---\n")
    paras = body.strip().split("\n\n")
    for idx, s in adds:
        paras[idx - 1] = paras[idx - 1].rstrip() + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    print(slug[:44], len("\n\n".join(paras).split()))

edit("two-shocks-forty-seconds-apart-on-the-bocon-fault", [(2, " The crews were still working the last floors on the second night.")])
edit("a-light-aircraft-hits-the-tower-in-the-capital", [(2, " The corridor that it should have used runs north of the city.")])
edit("ouagadougou-cuts-the-last-western-thread", [(2, " The ambassador had been recalled for consultations in March."), (4, " The confederation's summit is in July.")])
edit("pakistan-strikes-across-the-border-again", [(4, " The closures cost the traders on both sides."), (5, " The budget debate is in the same week.")])
