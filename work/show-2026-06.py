import os
R = "content/posts"
for n in sorted(x for x in os.listdir(R) if x.startswith("2026-06")):
    p = os.path.join(R, n)
    paras = open(p).read().partition("\n---\n")[2].strip().split("\n\n")
    if len(paras) < 4:
        continue
    print("==", n[11:-3])
    for i, x in enumerate(paras, 1):
        print("  %d %s" % (i, " ".join(x.split()[:9])))
