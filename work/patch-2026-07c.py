import os
R = "content/posts"

def edit(slug, reps, adds, desc=None):
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    for a, b in reps:
        if a not in t:
            print("MISS", slug[:24], a[:45])
            continue
        t = t.replace(a, b, 1)
    head, sep, body = t.partition("\n---\n")
    if desc:
        head = head.replace([l for l in head.split("\n") if l.startswith("description:")][0], "description: " + desc)
    paras = body.strip().split("\n\n")
    for idx, s in adds:
        paras[idx - 1] = paras[idx - 1].rstrip() + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    print(slug[:44], len("\n\n".join(paras).split()))

edit("ebola-crosses-a-thousand-deaths-and-is-still-climbing", [
 ("The Ebola outbreak that began", "Ebola outbreak that began"),
 ("The response has been the vaccination and the tracing.", "Response has been the vaccination and the tracing."),
 ("The treatment is the other part that has changed since 2014.", "Treatment is the other part that has changed since 2014."),
 ("about the response rather than about the virus", "about the response and not about the virus"),
 ("rather than along the rivers", "and not along the rivers"),
 ("decided by the security rather than by the medicine", "decided by the security and not by the medicine"),
], [
 (1, " The ministry's count was revised upward three times in the month."),
 (2, " The roads carry the trucks that supply the mining towns."),
 (4, " The camps hold 400,000 people and have no isolation capacity."),
 (6, " The vaccine's stockpile is held in three countries."),
])

edit("a-car-drives-into-the-crowd-at-berlin-pride", [
 ("The response was the one that the city has rehearsed.", "Response was the one the city has rehearsed."),
 ("The investigation is at the stage where the motive is the question.", "Investigation is at the stage where the motive is the question."),
 ("The political reaction was immediate in the senate and it was split in the country.", "Reaction was immediate in the senate and split in the country."),
], [
 (1, " The march had been under way for four hours."),
 (2, " The barriers are meant for the accidents and the crowds."),
 (4, " The footage from the cameras is being reviewed."),
 (5, " The federal parliament returns in September."),
 (6, " The bollards cost about a million euros a kilometre."),
])

edit("a-quake-in-the-andes-kills-five", [
 ("The response is the one that the institute runs from the coast.", "Response is the one the institute runs from the coast."),
 ("The reconstruction is the file that the last two events left open.", "Reconstruction is the file that the last two events left open."),
 ("The economy of the department is the other cost.", "Its economy is the other cost."),
], [
 (1, " The first bulletin put the depth at about 12 kilometres."),
 (2, " The villages above 3,500 metres are the ones with the oldest housing."),
 (3, " The shelters are the tents that the stockpile holds for the winter."),
 (4, " The regional government has spent a third of the transfer on the coastal works."),
 (5, " The potatoes are lifted in the same weeks."),
])

edit("an-el-nino-that-has-just-started", [
 ("The World Meteorological Organization published its outlook on 31 July", "WMO published its outlook on 31 July"),
 ("The food consequence is the one the agencies quantify.", "Food is the consequence the agencies quantify."),
 ("The monsoon is the regional half of the picture.", "Monsoon is the regional half of the picture."),
 ("The heat itself is the part that kills.", "Heat itself is the part that kills."),
], [
 (1, " Its regional office in Asia has issued the advisories."),
 (2, " The anomaly is measured against a baseline that the models share."),
 (5, " The cities that joined the heat initiative have cut the deaths."),
], desc="The meteorological organization's outlook at the end of July put Pacific sea-surface temperatures nearly three degrees above normal and forecast heat across almost every land area through October, with 45 million people at risk of acute hunger.")

edit("the-louvre-reopens-a-gallery-without-its-jewels", [
 ("The Louvre reopened the Apollo gallery", "Louvre reopened the Apollo gallery"),
 ("The robbery is the event that the display now refers to.", "Robbery is the event that the display now refers to."),
 ("The security review is the part that the visitors will notice.", "Security review is the part the visitors will notice."),
 ("The attendance is the measure that the museum watches.", "Attendance is the measure the museum watches."),
 ("built around the decoration of the gallery rather than around the objects", "built around the decoration of the gallery and not around the objects"),
 ("reviewing its security rather than only its displays", "reviewing its security and not only its displays"),
 ("is the Mona Lisa rather than the Apollo gallery", "is the Mona Lisa instead of the Apollo gallery"),
], [
 (1, " The room has been closed since 19 October."),
 (2, " The tapestries were cleaned during the closure."),
 (3, " The police have traced the vehicle that left the quai."),
 (5, " The tour operators have kept the group bookings."),
 (6, " The ministry has agreed to fund the new cases."),
])
