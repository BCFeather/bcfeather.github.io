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

edit("sao-tome-keeps-the-president-it-had", [
 ("The economy of the islands is small, island-shaped and dependent.", "Its economy is small, island-shaped and dependent."),
 ("The oil that was expected to change the country has not.", "Oil was expected to change the country and it has not."),
 ("The campaign was fought on the cost of living and on the electricity.", "Its campaign was fought on the cost of living and on the electricity."),
], [
 (1, " The challenge came from a former prime minister who had the backing of the largest opposition party."),
 (4, " The gas that was found has not been developed either."),
 (5, " The utility has been importing from the mainland grid."),
])

edit("moldova-replaces-a-prime-minister-in-three-weeks", [
 ("The resignation was not a defeat at the polls.", "Resignation was not a defeat at the polls."),
 ("The energy file is the reason the timing matters.", "Energy is the file that makes the timing matter."),
 ("The accession process is the other half of the job.", "Accession is the other half of the job."),
 ("The political arithmetic inside the coalition is what the commentators have been reading.", "Coalition arithmetic is what the commentators have been reading."),
], [
 (1, " The parliament was in session for the confirmation."),
 (2, " The party's leadership had been discussing the change since the spring."),
 (3, " The tariff rose by a third in January and the subsidy covered the difference."),
 (4, " The commission's report in the autumn will decide the next tranche."),
 (5, " The mayors that it lost were the ones in the districts around the capital."),
])

edit("chad-leaves-the-court-that-tries-the-worst", [
 ("The army that the government is defending is the reason the sovereignty argument has weight.", "Its army is the reason the sovereignty argument has weight."),
 ("The precedent is the one that the other African states will weigh.", "Precedent is what the other African states will weigh."),
 ("The practical effect is small at first and it is not zero.", "Practically the effect is small at first and it is not zero."),
], [
 (1, " The notification was deposited with the secretary general's treaty office."),
 (3, " The Lake Chad force has been the mission that the four states fund together."),
 (6, " The assembly's budget committee has asked for the shortfall to be covered."),
])

edit("kumamoto-counts-a-shallow-shock", [
 ("The damage that the reports described is the pattern of a shallow inland event.", "Damage that the reports described is the pattern of a shallow inland event."),
 ("The response is the part that Japan has industrialised.", "Its response is the part that Japan has industrialised."),
 ("The economy of the prefecture is the other cost.", "Its economy is the other cost."),
], [
 (1, " The agency's first estimate put the focus at a depth of about ten kilometres."),
 (2, " The castle's keep was reopened in 2021 after the repairs."),
 (4, " The shelters held 4,000 people on the first night."),
 (5, " The clean rooms need a stable power supply for the inspection."),
 (6, " The prefecture has asked the state for the retrofit fund."),
])

edit("ceuta-sees-a-thousand-arrivals-in-a-week", [
 ("The push is the part that the two governments describe differently.", "Push factors are the part the two governments describe differently."),
 ("The political reaction in Spain is the one that the enclave's parties have been preparing for.", "Reaction in Spain is what the enclave's parties have been preparing for."),
 ("The European dimension is the one the agreements are about.", "Brussels is where the agreements are made and paid for."),
], [
 (1, " The Red Cross opened a second centre in the port district."),
 (5, " The pact's solidarity mechanism has not yet been used for the enclave."),
 (6, " The fence has been rebuilt twice since 2018."),
])

edit("a-bus-goes-over-the-edge-in-boumerdes", [
 ("The vehicle and the driver are the two things the inquiry will examine.", "Vehicle and driver are the two things the inquiry will examine."),
 ("The road safety numbers are the context that the government has been trying to change.", "Road safety numbers are the context the government has been trying to change."),
 ("The political reaction was immediate and it was local.", "Reaction was immediate and local."),
], [
 (1, " The wreck came to rest against the trees below the bend."),
 (2, " The province has been resurfacing the highway in sections since 2024."),
 (4, " The agency has a fraction of the cameras it was promised."),
 (6, " The inquiry will report to the transport ministry."),
])
