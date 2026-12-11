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

edit("a-gunman-opens-fire-in-a-social-centre-in-stade", [
 ("The debate that follows every such event in Germany has two halves.", "Debate that follows every such event in Germany has two halves."),
 ("The hospitals in Hamburg took the wounded, three of them in a serious condition, and the town's schools were closed for the day as a precaution.", "Hospitals in Hamburg took the wounded, three of them in a serious condition, and the town's schools closed for the day as a precaution."),
 ("social workers rather than security personnel", "social workers and not security personnel"),
 ("comparisons of scale rather than of kind", "comparisons of scale instead of kind"),
], [
 (1, " A single weapon was used and the building was not evacuated before the shooting started."),
 (3, " The state's interior minister arrived in the afternoon."),
 (6, " The law that governs the register is federal and the checks are municipal."),
])

edit("six-million-people-and-a-fifth-of-the-money", [
 ("The cause is the same combination that has produced the last four emergencies.", "Its cause is the same combination that produced the last four emergencies."),
 ("The money is the constraint that the agencies can measure.", "Money is the constraint the agencies can measure."),
 ("The access is the constraint that is harder to describe.", "Access is the constraint that is harder to describe."),
 ("The politics of the aid is the part that has changed since the last famine.", "Aid politics is the part that has changed since the last famine."),
], [
 (2, " The herds are the household's bank account."),
 (3, " The donors have not answered the appeal in full since 2023."),
 (6, " The gap this time sits in the pipeline and not in the warning."),
])

edit("a-framework-for-lebanon-that-one-party-rejects", [
 ("The rejection came from the party that the framework is written against.", "Rejection came from the party the framework is written against."),
 ("The disarmament clause is the one that the text rests on.", "Disarmament is the clause the text rests on."),
 ("The border clause is the easier half.", "Border is the easier half."),
 ("The reconstruction is where the money is.", "Reconstruction is where the money is."),
], [
 (1, " The signature came three weeks after the talks in Beirut."),
 (4, " The UN force's mandate expires in August."),
 (6, " The army's budget is the other file in the cabinet."),
])

edit("ethiopia-votes-with-a-war-in-the-background", [
 ("The geography of the vote is the part that matters.", "Geography is the part that matters."),
 ("The economy is the argument that the government made to the voters.", "Economics is the argument the government made to the voters."),
 ("The observers are the part of the process that the donors watch.", "Observers are the part of the process the donors watch."),
], [
 (1, " The counting continued into the following week."),
 (2, " The postponed districts hold a large share of the seats."),
 (3, " The Pretoria agreement's monitoring has been thin."),
 (6, " The next budget will be the test."),
])

edit("colombia-chooses-the-candidate-of-the-right", [
 ("The campaign that produced the result was a campaign about order.", "Order was the theme of the campaign that produced the result."),
 ("The coalitions that will govern are the ones to watch.", "Coalitions are the ones to watch."),
 ("The external dimension is the one that the region will read.", "Regionally the external dimension is the one that will be read."),
 ("turns toward a harder line", "turns towards a harder line"),
], [
 (1, " Turnout was close to the first round."),
 (6, " The first test will be in the Cauca valley."),
])

edit("eleven-die-in-a-parachute-plane-in-lorraine", [
 ("The sequence that the investigators have described is short.", "Sequence that the investigators described is short."),
 ("The loading is the question that the inquiry will test.", "Loading is the question the inquiry will test."),
 ("moves toward the door", "moves towards the door"),
], [
 (1, " The airfield is the one that the Nancy clubs share."),
 (2, " The weather was clear and the wind was light."),
 (3, " Its engine is the turboprop that the Swiss manufacturer has built since 1959."),
 (5, " The prosecutor has asked the bureau for its technical file."),
 (6, " The federation's safety bulletin is published annually."),
])
