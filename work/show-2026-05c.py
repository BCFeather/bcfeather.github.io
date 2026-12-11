import os
R = "content/posts"
SLUGS = ["nine-miners-die-in-a-mine-that-had-been-warned", "a-group-that-changed-its-name-is-banned-anyway",
         "a-strike-lands-on-a-church-compound-in-papua", "the-war-reaches-the-southern-states",
         "zanardi-dies-at-fifty-nine-after-a-second-accident", "a-cargo-of-rice-arrives-in-havana",
         "a-general-warns-about-the-settlers"]
for s in SLUGS:
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + s + ".md")][0]
    print("==", s)
    for i, x in enumerate(open(p).read().partition("\n---\n")[2].strip().split("\n\n"), 1):
        print("  %d %s" % (i, " ".join(x.split()[:10])))
