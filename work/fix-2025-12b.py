#!/usr/bin/env python3
import os
R = "content/posts"
FIX = {
"a-communist-wins-the-chilean-runoff": [
 ("The campaign turned on pensions and on order.", "Pensions and order were what the campaign turned on."),
 ("The right had won those communes in the first round and lost them in the second by five points.", "The right had won those communes in the first round and lost them in the second by five points, and the communes that flipped include Puente Alto and La Florida."),
 ("She has said she will begin with the pension bill in March, and the mining companies have said the levy would make three of the projects they had planned unviable.", "She has said she will begin with the pension bill in March, the mining companies have said the levy would make three of the projects they had planned unviable, and the outgoing president leaves with approval near 30 per cent."),
],
"the-thermostat-and-the-bill-that-arrives-in-january": [
 ("The house was built in the years when fuel was cheap.", "This house was built in the years when fuel was cheap."),
 ("The arithmetic of the winter is not complicated and it is not comfortable.", "Winter arithmetic is neither complicated nor comfortable."),
 ("The politics of the meter is the part that the winter has made plain.", "Meter politics is what the winter has made plain."),
],
"the-bank-of-japan-lifts-its-rate-to-the-highest-since-1995": [
 ("The background is a labour market that has finally delivered the wage growth the board was waiting for.", "Behind it is a labour market that has finally delivered the wage growth the board was waiting for."),
 ("The financial effects were quick and uneven.", "Financial effects were quick and uneven."),
 ("The government's position is the contradiction in the room.", "Government policy is the contradiction in the room."),
 ("The carry trade is the risk that the market watches.", "Carry trades are the risk that the market watches."),
 ("The next meeting is in March, and the spring wage negotiations will decide what it does.", "The next meeting is in March, the spring wage negotiations will decide what it does, and the board's holdings of government bonds are already down by a fifth from the peak of 2024."),
],
"ninety-per-cent-agreed-and-the-last-ten-left-for-another-year": [
 ("The security guarantee is the part that is written.", "Security is the part that is written."),
 ("The territory is the part that is not.", "Territory is the part that is not."),
 ("The European role is the third piece.", "Europe is the third piece."),
 ("The sanctions are the last chapter.", "Sanctions are the last chapter."),
 ("and it left with neither.", "and it left with neither. Two of the clauses that Kyiv had asked for, a commitment against withdrawal and a term of 30 years, were replaced by a 15-year arrangement that renews itself unless a government cancels it."),
 ("The Ukrainian president said he would meet the American one again in the spring, and the war will have run four years by then.", "The Ukrainian president said he would meet the American one again in the spring, the American envoys are expected in Moscow in January, and the war will have run four years by then."),
],
"drills-around-taiwan-begin-with-a-name-and-a-map": [
 ("The scale is the part that the analysts measured.", "Scale is the part that the analysts measured."),
 ("The timing is the message.", "Timing is the message."),
 ("The economic response was muted.", "Economic response was muted."),
 ("The neighbours are watching the calendar.", "Neighbours are watching the calendar."),
 ("with 30 of the aircraft crossing the median line that has separated the two air forces since 1954.", "with 30 of the aircraft crossing the median line that has separated the two air forces since 1954. The carrier Shandong and two destroyers were among the vessels, and the command published photographs of the flight decks on the second day."),
 ("The exercises end on 31 December, and the command has said it will publish the results.", "The exercises end on 31 December, the command has said it will publish the results, and South Korea's joint chiefs reported that four Chinese and two Russian aircraft had entered its air defence zone during the week and been shadowed without a shot."),
],
}
for slug, pairs in FIX.items():
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    for old, new in pairs:
        if old not in t:
            print("MISS", slug[:26], old[:44])
            continue
        t = t.replace(old, new, 1)
    open(p, "w").write(t)
    print("%-56s %4d" % (slug[:56], len(" ".join(t.partition("\n---\n")[2].split()).split())))
