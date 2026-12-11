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

edit("nine-miners-die-in-a-mine-that-had-been-warned", [
 ("The legal status of the pit is the detail that changes the story.", "Legal status changes the story."),
 ("The economics underneath are the reason the pit exists.", "Economics underneath explains why the pit exists."),
], [
 (1, " The pit is one of dozens in a municipality of 20,000 people."),
 (6, " A tonne of coal leaves the pithead at a price that the cement plant sets, and the margin is the part that pays for the ventilation."),
])

edit("a-group-that-changed-its-name-is-banned-anyway", [
 ("The evidence in the explanatory statement is specific and it is documentary.", "Evidence in the explanatory statement is specific and documentary."),
 ("The precedents are two in a year.", "Precedents number two in a year."),
 ("The effect on the movement is the question the analysts cannot settle.", "Effect on the movement is the question the analysts cannot settle."),
], [
 (1, " The listing covers the aliases that the group has used since 2025 and the ones it used before."),
 (4, " The regulation was registered on 15 May and it commenced on 16 May."),
])

edit("a-strike-lands-on-a-church-compound-in-papua", [
 ("The political frame in Jakarta has shifted towards a harder line.", "Jakarta's political frame has shifted towards a harder line."),
 ("The accountability question is the one that has no forum.", "Accountability has no forum in this case."),
], [
 (2, " The district has been under a security operation since 2020, and the road to the village is a track that the army controls."),
])

edit("the-war-reaches-the-southern-states", [
 ("The casualties are the ones the committee counts and the ones that no ministry confirms.", "Casualties are the ones the committee counts and no ministry confirms."),
 ("The humanitarian file is the one that has moved.", "Humanitarian file has moved."),
 ("The mediation has lost the thread that held it.", "Mediation has lost the thread that held it."),
 ("The wider consequence is the one the region feels.", "Wider consequence is the one the region feels."),
], [
 (3, " The committee's count is compiled from the hospitals that are still working."),
])

edit("zanardi-dies-at-fifty-nine-after-a-second-accident", [
 ("The accident at the Lausitzring in 2001 took both his legs and nearly his life, and the recovery is the part that everyone who knew him describes first.", "An accident at the Lausitzring in 2001 took both his legs and nearly his life, and the recovery is the part that everyone who knew him describes first."),
 ("The second accident was a road he had ridden a hundred times.", "A second accident came on a road he had ridden a hundred times."),
 ("The country's response was the measure of his standing.", "Italy's response measured his standing."),
 ("belong to the country rather than to a sport", "belong to the country and not to a sport"),
], [])

edit("a-cargo-of-rice-arrives-in-havana", [
 ("The structure of the aid is the part the economists read.", "Structure of the aid is the part the economists read."),
 ("The diplomatic context has moved with the crisis and it points in one direction.", "Diplomacy has moved with the crisis and it points in one direction."),
 ("The electricity system's problem is deeper than the parts.", "Electricity system's problem is deeper than the parts."),
 ("The political economy of the aid is the question the next year will answer.", "Political economy of the aid is the question the next year will answer."),
], [])

edit("a-general-warns-about-the-settlers", [
 ("The general's argument is institutional.", "His argument is institutional."),
 ("The legal frame is the one the international court set out in 2024 and it is still not applied.", "International law is the frame the court set out in 2024, and it is still not applied."),
 ("The economy that the closures strangle is the one nobody in the coalition counts.", "Economy that the closures strangle is the one nobody in the coalition counts."),
], [
 (4, " The coalition's majority depends on two parties that draw their voters from the settlements."),
])
