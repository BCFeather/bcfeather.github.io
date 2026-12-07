#!/usr/bin/env python3
import os
import re

ROOT = "/home/user/Doubao/chats/38448924076113666/repo"
OUT = os.path.join(ROOT, "content", "posts")

ADD = {
"a-pickup-turns-into-bourbon-street-and-kills-fourteen": [
    (2, " The vehicle had been hired in Houston through a peer-to-peer rental service a week earlier, and investigators recovered a rifle and a transmitter from the cab."),
    (3, " Federal agents took over the case within hours and opened a command post at a hotel on Canal Street, where more than 200 officers from a dozen agencies were assigned."),
    (5, " Carnival begins on 6 January with the Twelfth Night parades, and the police department had already asked for outside officers to cover both events back to back."),
    (6, " Defence lawyers in the federal case have said they will contest the terrorism counts on the ground that the truck, not a weapon, did the killing."),
],
"the-first-american-dies-of-h5n1-after-contact-with-a-backyard-flock": [
    (2, " Influenza viruses attach through a receptor whose shape differs between birds and people, and the swaps that let an avian strain enter human airways are few and well catalogued."),
    (3, " Two of the dairy-linked cases were in people who had no direct contact with animals, and both were traced to household contacts of farm workers."),
    (5, " Antigenic drift in seasonal influenza also matters, because a vaccine matched to a drifted strain leaves farm workers with less protection against the ordinary virus."),
    (6, " State agriculture departments have been paying for biosecurity audits on affected farms, and federal compensation covers culled birds at market value."),
],
"meta-drops-its-fact-checkers-and-hands-ratings-to-the-crowd": [
    (2, " The memo also announced that the company would concentrate its trust and safety staff on content involving child exploitation, terrorism and drugs, which carry legal exposure."),
    (3, " X's own experience is the closest evidence available. Its notes appear on a minority of posts and take hours to arrive, and the system has been shown to be more effective on topics where contributors hold expertise."),
    (4, " European regulators have asked platforms for details of their arrangements, and a change of method in the United States does not alter the obligations attached to the European service."),
    (5, " Advertisers have not commented, though brand safety teams track whether unrated claims appear beside their campaigns."),
    (6, " The programme's archive, eight years of rated claims, will stay online for a while and then most likely be retired with the site that hosted it."),
],
"five-presidents-sit-together-for-jimmy-carters-funeral": [
    (2, " The rotunda opened to the public at seven in the evening, and the line outside stretched for blocks through the night in temperatures below freezing."),
    (3, " Biden's remarks also covered the harder years, including the 1980 primary in which Carter lost to him and the frost between them that thawed only in the 1990s."),
    (4, " Trump, seated at the end of the row, spoke briefly with Obama before the service and said afterwards that the country had lost a good man."),
    (5, " The Carters had decided on the arrangements years before, down to the hymns and the plain pine coffin built by a family friend in Georgia."),
],
"the-army-retakes-wad-madani-and-the-war-moves-east": [
    (2, " Satellite imagery published by monitoring groups showed the main market and the teaching hospital burnt, and the university's medical faculty has not reopened."),
    (3, " Cholera outbreaks have been reported in Gedaref and Kassala, where the displaced population now exceeds the capacity of the water networks."),
    (4, " Regional mediators have proposed a humanitarian truce confined to Darfur, where the camps depend on cross-border deliveries from Chad."),
    (5, " The harvest that follows will be decided by who holds the pumps, the diesel and the canal gates when the rains begin in July."),
],
"four-hundred-million-bathers-arrive-at-the-confluence": [
    (2, " Sector numbers run into the hundreds across both banks, and each sector holds its own water tap, latrine block and first-aid post."),
    (3, " The state has also closed the river to commercial traffic for the duration and diverted trains that normally pass through the junction."),
    (5, " Divers, boats and a hospital ship are stationed at the main ghats, and the district has reserved beds in city hospitals for the peak days."),
    (6, " The festival closes on 26 February, after which the pontoon bridges come out and the floodplain returns to the river's jurisdiction."),
],
"investigators-arrest-a-suspended-president-at-his-residence": [
    (2, " The security service had resisted the earlier attempt with a wall of buses and a line of bodyguards, and this time it dismantled the barricade before dawn."),
    (4, " The Constitutional Court has eight justices and needs six votes to remove him, and it has been hearing witnesses since 14 January."),
    (5, " The finance ministry has cut its growth forecast for the year and the won has lost about a tenth of its value against the dollar since December."),
    (6, " A general election is not due until 2027, and the opposition has said it will press for an early vote once the court rules."),
],
"new-glenn-reaches-orbit-on-its-first-flight": [
    (2, " The company had flown a pathfinder tanker design on the ground for two years, and the orbital slot came free only after the coast demonstration was written into the licence."),
    (3, " Two of the seven engines were swapped after a ground test in December, and the countdown held for 40 minutes on the pad before the final poll."),
    (4, " Blue Origin has said it will fly New Glenn at least six times in 2025, a cadence that depends on the engines and on the second stage's production line in Florida."),
    (5, " Amazon has booked the rocket for its Kuiper constellation, which needs 3,236 satellites in orbit and has launched a fraction of that number on other vehicles."),
],
}


def slug_paths():
    out = {}
    for name in os.listdir(OUT):
        if name.startswith("2025-01-") and name.endswith(".md"):
            out[name[11:-3]] = os.path.join(OUT, name)
    return out


paths = slug_paths()
for slug, adds in ADD.items():
    path = paths[slug]
    text = open(path).read()
    head, sep, body = text.partition("\n---\n")
    paras = body.strip().split("\n\n")
    for idx, sentence in adds:
        if idx > len(paras):
            raise SystemExit("bad index %d for %s (has %d)" % (idx, slug, len(paras)))
        paras[idx - 1] = paras[idx - 1].rstrip() + sentence
    open(path, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    print("%-70s %d paras %d words" % (slug[:70], len(paras), len(" ".join(paras).split())))
