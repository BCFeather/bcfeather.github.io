import os
R = "content/posts"
for slug in ["a-ceasefire-that-has-no-end-date",
             "the-hunger-numbers-get-worse-while-the-strait-is-shut",
             "obstacles-on-the-road-that-lead-nowhere",
             "artemis-ii-sets-a-distance-record-on-the-way-home"]:
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    paras = open(p).read().partition("\n---\n")[2].strip().split("\n\n")
    print("==", slug)
    for i, x in enumerate(paras, 1):
        print("  %d|%s" % (i, x[:70]))
