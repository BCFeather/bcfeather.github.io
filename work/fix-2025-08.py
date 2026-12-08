#!/usr/bin/env python3
import os
R = "content/posts"
FIX = {
"country-rates-arrive-on-a-schedule-and-a-price-list": [
 ("The average rate on American imports reached 17.4 per cent by the calculation of the budget laboratory at Yale", "American imports now face an average of 17.4 per cent by the calculation of the budget laboratory at Yale"),
 ("The schedule was negotiated country by country through July, and each settlement came with a commitment.", "Negotiation ran country by country through July, and each settlement came with a commitment."),
 ("The macroeconomists' argument is about the price level.", "Macroeconomics is where the argument lands, on the price level."),
],
"three-hours-in-anchorage-end-without-a-ceasefire": [
 ("The summit's choreography was the story for the cameras.", "Choreography was the story for the cameras."),
 ("The market's reaction was small.", "Reaction in the market was small."),
],
"a-famine-is-confirmed-in-gaza-city": [
 ("The threshold was met on all three criteria:", "All three criteria were met:"),
 ("The declaration is a projection as much as a description.", "A projection is what the declaration offers as much as a description."),
 ("The word famine has a legal meaning that matters to donors and to courts.", "Legally the word carries a meaning that matters to donors and to courts."),
],
"the-white-house-moves-to-remove-a-fed-governor": [
 ("The legal question is the statute's phrase about cause.", "Legally the question is the statute's phrase about cause."),
 ("The mortgage allegation came from a filing by an administration official and was referred to the justice department,", "A filing by an administration official produced the mortgage allegation, which was referred to the justice department,"),
],
"a-thai-court-removes-the-prime-minister-and-the-coalition-regroups": [
 ("The judgment rests on the recording of her call with Hun Sen and on her description", "Judgment rests on the recording of her call with Hun Sen and on her description"),
 ("The coalition now has to nominate a replacement from its parties' lists, and the largest partner has begun to negotiate.", "A replacement must now be nominated from the parties' lists, and the largest partner has begun to negotiate."),
 ("The court's finding has a longer reach than one government.", "Reach of the finding is longer than one government."),
 ("The economy enters the contest in poor condition.", "Economics enters the contest in poor condition."),
],
}
for slug, pairs in FIX.items():
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    for old, new in pairs:
        if old not in t:
            print("MISS", slug, old[:40])
            continue
        t = t.replace(old, new, 1)
    open(p, "w").write(t)
    print("%-52s %4d" % (slug[:52], len(" ".join(t.partition("\n---\n")[2].split()).split())))
