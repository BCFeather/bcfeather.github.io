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

edit("a-bomber-walks-into-a-peace-committee-rally", [
 ("The valley's recent history is the reason the attack carries weight.", "Its recent history is the reason the attack carries weight."),
 ("The target selection is the pattern of the campaign since the spring.", "Target selection is the pattern of the campaign since the spring."),
 ("The politics of the province is the constraint on the response.", "Provincial politics is the constraint on the response."),
 ("have to break rather than fight", "have to break and not fight"),
 ("rather than the state's buildings", "and not the state's buildings"),
], [
 (1, " The police cordoned the square and the ambulances came from Mingora."),
 (2, " The stipends have been paid since the revival began."),
 (3, " The tourism that returned in 2015 has been the province's argument."),
 (4, " The checkpoints have lost officers every month since the spring."),
 (5, " The elders of the two districts have been mediating since the spring."),
 (6, " The stipend is about the price of a rifle."),
])

edit("fifty-two-people-taken-from-a-village-at-night", [
 ("The numbers of the industry are the reason it persists.", "Economics is the reason it persists."),
 ("The security forces are the other part of the equation.", "Security forces are the other part of the equation."),
 ("The regional dimension is the one that the neighbours watch.", "Regionally the neighbours watch the same logistics."),
 ("on the state's absence rather than on its presence", "on the state's absence and not on its presence"),
 ("interrupt rather than deter", "interrupt and not deter"),
], [
 (1, " The village lies in the belt where the raids have been most frequent."),
 (2, " The motorcycles carry three men each and no plate."),
 (3, " The states have banned the cash payments and the families pay in cattle."),
 (4, " The police recruitment has added 20,000 officers since 2020."),
 (5, " The border posts are staffed by the customs and not by the army."),
 (6, " The vigilante groups are licensed by the governors."),
])

edit("a-drone-with-a-charge-hits-a-freighter-at-leipzig", [
 ("The device is the cheap end of the drone spectrum.", "Its device sits at the cheap end of the drone spectrum."),
 ("The airport's security is the part that the inquiry will examine.", "Security is the part the inquiry will examine."),
 ("The political reaction has been careful so far.", "Reaction has been careful so far."),
 ("damages rather than destroys", "damages and does not destroy"),
 ("covers the terminal rather than the perimeter", "covers the terminal and not the perimeter"),
], [
 (1, " The airport is 20 kilometres north of the city."),
 (2, " The terminal handles 1,500 tonnes on a working day."),
 (3, " The workshops that build them sit in the border regions."),
 (4, " The operator has asked for the military's counter-drone units."),
 (5, " The state's interior ministry has opened a file."),
 (6, " The commission's proposal has no budget line."),
])

edit("eight-die-in-a-school-in-nonthaburi", [
 ("The weapon is the part that the legislation is about.", "Its weapon is the part the legislation is about."),
 ("The response of the authorities was the evacuation and the review.", "Its response was the evacuation and the review."),
 ("The prevention is the file that the ministries have been avoiding.", "Prevention is the file the ministries have been avoiding."),
], [
 (1, " The school has 900 students and two gates."),
 (2, " The nursery attack was the deadliest in the country's history."),
 (3, " The registry requires a licence for the pistols and none for the parts."),
 (4, " The shooter's family has been interviewed by the police."),
 (5, " The referrals depend on the teachers who know the students."),
])

edit("three-armies-sign-a-pact-in-the-gulf", [
 ("a framework rather than an alliance", "a framework and not an alliance"),
 ("reinforced rather than withdrawn", "reinforced and not withdrawn"),
 ("decided by the politics of that bloc rather than by the price", "decided by the politics of that bloc and not by the price"),
], [
 (1, " The three had been negotiating the text since the spring."),
 (2, " The Pakistani army has 650,000 men under arms."),
 (3, " The Gulf states have been spending on the air defences since 2022."),
 (4, " The Saudi deposits have kept the Pakistani reserves afloat."),
 (5, " The Turkish drone sales to the Gulf have grown every year."),
 (6, " The joint exercises are scheduled for the winter."),
])
