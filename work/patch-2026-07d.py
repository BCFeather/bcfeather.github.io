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
    print(slug[:44], len("\n\n".join(paras).split()))

edit("a-new-york-judge-sets-a-date-for-maduro", [
 ("The federal district court in Manhattan set 1 June 2027", "A federal judge in Manhattan set 1 June 2027"),
 ("The charges are the narcoterrorism counts that the prosecutors have carried since the first indictment.", "Charges are the narcoterrorism counts the prosecutors have carried since the first indictment."),
 ("The defence has been arguing jurisdiction and immunity.", "Defence has been arguing jurisdiction and immunity."),
 ("The politics in Venezuela is the context that the trial will not escape.", "Politics in Venezuela is the context the trial will not escape."),
], [
 (1, " The courtroom was closed to the public and the press was admitted by pool."),
 (2, " The indictment was unsealed again in January."),
 (3, " The witnesses are serving sentences in the same system."),
 (6, " The campaign has already begun in the exile press."),
])

edit("jingdezhen-joins-the-list-as-an-industrial-site", [
 ("The historic kilns and the workshop quarter of Jingdezhen were inscribed", "Its kilns and workshop quarter were inscribed"),
 ("The claim in the dossier is the industrial chain.", "Its claim in the dossier is the industrial chain."),
 ("The town is the problem that the inscription will have to manage.", "Managing the town is the problem the inscription will create."),
 ("The comparison with the other industrial inscriptions is the one the committee made.", "Comparisons with the other industrial inscriptions are the ones the committee made."),
], [
 (1, " The dossier had been submitted in 2024 and evaluated last year."),
 (2, " The cobalt that the blue came from was imported from Persia."),
 (3, " The buffer zone runs through four of the town's districts."),
 (5, " The criteria were revised in 2005 to admit the living sites."),
])

edit("an-indian-minister-resigns-and-the-protest-ends", [
 ("The education minister resigned on 25 July", "India's education minister resigned on 25 July"),
 ("The numbers behind the anger are the scale of the competition.", "Behind the anger is the scale of the competition."),
 ("The government's response has been the review and the replacement.", "Its response has been the review and the replacement."),
 ("The politics of the resignation is the coalition arithmetic.", "Coalition arithmetic is the politics of the resignation."),
], [
 (1, " The review will report before the next cycle."),
 (2, " The camp had been there since the middle of June."),
 (3, " The private colleges sell the seats that the scores do not reach."),
 (4, " The agency's director was replaced in June."),
 (6, " The autumn elections are in four states."),
])

edit("an-a400m-drops-water-on-a-real-fire", [
 ("The kit is the part that took the time.", "Its kit is the part that took the time."),
 ("The fires are the reason the capability is wanted.", "Fire seasons are the reason the capability is wanted."),
 ("The cost and the doctrine are the arguments against it.", "Cost and doctrine are the arguments against it."),
], [
 (1, " The crew included two pilots and a loadmaster."),
 (5, " The Canadair costs a fraction of the hourly rate."),
])

edit("the-phlegraean-fields-move-again", [
 ("The hazard is the one the scientists describe as the harder case.", "Its hazard is the one the scientists describe as the harder case."),
 ("The population is the constraint that the plans have to work with.", "Population is the constraint the plans have to work with."),
 ("The economy of the district is the other half.", "Its economy is the other half."),
 ("The fields are a caldera rather than a cone", "The fields are a caldera and not a cone"),
 ("spends on the instruments rather than on the response", "spends on the instruments and not on the response"),
], [
 (1, " The bulletin put the depth at about two kilometres."),
 (2, " The deformation is measured by the satellite radar every six days."),
 (4, " The evacuation would use the ferries and the coastal road."),
 (5, " The hotels on the bay have reported cancellations."),
])
