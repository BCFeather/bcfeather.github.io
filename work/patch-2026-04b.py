#!/usr/bin/env python3
import os
R = "content/posts"
ADD = {
"a-blockade-replaces-the-ceasefire-in-the-strait": [
 (2, " The notice gave the masters 24 hours to leave the zone, and the boarding parties have been logging each vessel and the port it declared."),
 (6, " The prize cases that the cargo owners will file are already being prepared in London and in Singapore, and the first hearings are listed for the autumn."),
],
"france-writes-a-law-for-the-objects-it-took": [
 (3, " The commission will have nine members, five of them curators and four of them historians from outside the museums, and its rulings will be published in full."),
 (6, " The Senate is expected to take the text in June, and the first return under the new procedure is likely to be the 12 objects from Senegal that the museum has been negotiating since 2024."),
],
"a-rebel-brigade-takes-back-a-town-on-the-border": [
 (3, " The counties that received the displaced have no capacity left, and the agency has said it can reach the camps around Akobo only by air."),
 (5, " The pipeline fee that the government pays to its northern neighbour has risen twice since January, and the arrears on it are now about three months of revenue."),
],
"the-imf-cuts-its-forecast-and-prices-a-wider-war": [
 (4, " The fund's own measure of expectations has risen for four months, and the report says the pass-through from energy to wages has begun in three of the largest economies."),
 (6, " The managing director said the fund would revise again in July, and that the revision would depend on whether the waterway had reopened by then."),
],
"the-energy-agency-counts-the-barrels-the-strait-is-holding": [
 (3, " The agency has also cut its estimate for the growth in demand next year, and it puts the return to the 2025 level of consumption at 2027."),
 (6, " The report repeats the point that the inventories outside the region are the ones that matter, and it notes that the American commercial stocks are at the lowest level for a spring since 2008."),
],
}
REP = {
"a-blockade-replaces-the-ceasefire-in-the-strait": [
 ("The wider market took the blockade as a settlement of the question that the futures had been asking since February.", "Markets took the blockade as a settlement of the question that the futures had been asking since February."),
 ("The legal position is the one that the governments along the waterway will test.", "Law is the field on which the governments along the waterway will test it."),
],
"france-writes-a-law-for-the-objects-it-took": [
 ("The debate was brief and it was not unanimous in substance.", "Debate was brief and it was not unanimous in substance."),
 ("The museums are the constituency that will absorb the consequences.", "Museums are the constituency that will absorb the consequences."),
],
"a-rebel-brigade-takes-back-a-town-on-the-border": [
 ("The political track has moved in the opposite direction to the military one.", "Politics has moved in the opposite direction to the army."),
 ("The economy is behind both clocks.", "Economics sits behind both clocks."),
 ("The mediators have said the agreement can still be saved.", "Mediators have said the agreement can still be saved."),
],
"the-imf-cuts-its-forecast-and-prices-a-wider-war": [
 ("The regional numbers show where the war is being paid for.", "Regional numbers show where the war is being paid for."),
 ("The inflation forecast carries the warning that the fund has been repeating since the pandemic.", "Inflation carries the warning that the fund has repeated since the pandemic."),
 ("The fiscal arithmetic is the other constraint.", "Fiscal arithmetic is the other constraint."),
 ("The policy advice is directed at the strait rather than at the budgets.", "Policy advice points at the strait and not at the budgets."),
],
"the-energy-agency-counts-the-barrels-the-strait-is-holding": [
 ("The demand number is the mirror of the same event.", "Demand is the mirror of the same event."),
 ("The inventories are the buffer that is being spent.", "Inventories are the buffer that is being spent."),
 ("The price structure is the part that the physical market and the paper one disagree about.", "Prices are where the physical market and the paper one disagree."),
 ("The agency's conclusion is a warning about a recovery that is slow even if the shooting stops.", "A slow recovery is the agency's conclusion, even if the shooting stops."),
],
}
for slug, items in ADD.items():
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    for old, new in REP.get(slug, []):
        if old not in t:
            print("MISS-REP", slug[:28], old[:40])
            continue
        t = t.replace(old, new, 1)
    head, sep, body = t.partition("\n---\n")
    paras = body.strip().split("\n\n")
    for idx, s in items:
        paras[idx-1] = paras[idx-1].rstrip() + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    print("%-56s %4d" % (slug[:56], len(" ".join(paras).split())))
