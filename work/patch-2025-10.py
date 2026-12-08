#!/usr/bin/env python3
import os
R = "content/posts"
ADD = {
"a-peace-prize-goes-to-a-laureate-who-cannot-leave-her-country": [
 (6, " The committee has invited her to give the lecture that laureates traditionally deliver, and the invitation is the only part of the December programme that requires nothing from the government that has been looking for her."),
],
"twenty-hostages-walk-out-as-a-ceasefire-holds": [
 (2, " Several of those released had spent more than 20 years inside, and the youngest was a child who had been taken at four."),
 (6, " The mediators met in Cairo on 25 October and left without a schedule for the second phase, and the Palestinian committee that the plan describes had not been named."),
],
"japan-elects-its-first-woman-prime-minister-on-a-thin-coalition": [
 (6, " The budget must pass before the fiscal year ends in March, and the Democratic Party for the People has said its support would depend on a cut in the consumption tax on food."),
],
"a-hundred-minutes-in-busan-produce-a-one-year-truce": [
 (4, " The price of dysprosium oxide, which had doubled between March and September, has fallen by a third since the announcement."),
 (6, " An April visit, if it happens, would be the first by an American president since 2017, and it would follow the midterms that will decide how much of the truce the next Congress chooses to keep."),
],
}
REP = {
"a-peace-prize-goes-to-a-laureate-who-cannot-leave-her-country": [
 ("The political record behind the prize is contested inside Venezuela and documented outside it.", "Contested inside Venezuela, the political record behind the prize is documented outside it."),
],
"twenty-hostages-walk-out-as-a-ceasefire-holds": [
 ("The plan's later stages are the ones that have not been agreed.", "Later stages are the ones that have not been agreed."),
],
"japan-elects-its-first-woman-prime-minister-on-a-thin-coalition": [
 ("its price was a list of policies rather than portfolios", "its price was a list of policies in place of portfolios"),
 ("she has said the shrine is a place of remembrance rather than a statement about the war", "she has said the shrine is a place of remembrance and not a statement about the war"),
 ("replaced it with an agreement rather than a cabinet seat", "replaced it with an outside agreement and no cabinet seat"),
],
"a-hundred-minutes-in-busan-produce-a-one-year-truce": [
 ("The purchase figures were the ones the American side put numbers on.", "Purchase figures were the ones the American side put numbers on."),
 ("The truce buys a year, and the calendar is the point.", "A truce buys a year, and the calendar is the point."),
],
}
for slug, items in ADD.items():
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    for old, new in REP.get(slug, []):
        if old not in t:
            print("MISS-REP", slug[:30], old[:40])
            continue
        t = t.replace(old, new, 1)
    head, sep, body = t.partition("\n---\n")
    paras = body.strip().split("\n\n")
    for idx, s in items:
        if idx > len(paras):
            print("MISS-ADD", slug[:30], idx)
            continue
        paras[idx-1] = paras[idx-1].rstrip() + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    print("%-58s %4d" % (slug[:58], len(" ".join(paras).split())))
