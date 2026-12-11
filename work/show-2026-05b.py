import os
R = "content/posts"
SLUGS = ["a-win-in-bengal-reshapes-the-neighbourhood", "the-un-cuts-its-growth-forecast-again",
         "two-anniversaries-and-a-treaty-extended", "four-states-meet-over-ports-and-rare-earths",
         "lebanon-and-israel-sit-at-the-same-table", "the-camps-lose-a-quarter-of-their-funding",
         "the-council-spends-its-presidency-on-the-charter", "a-foreign-minister-goes-to-ottawa-after-ten-years"]
for s in SLUGS:
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + s + ".md")][0]
    print("==", s)
    for i, x in enumerate(open(p).read().partition("\n---\n")[2].strip().split("\n\n"), 1):
        print("  %d %s" % (i, " ".join(x.split()[:11])))
