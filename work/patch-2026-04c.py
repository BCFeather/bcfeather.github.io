#!/usr/bin/env python3
import os
R = "content/posts"
ADD = {
"a-ten-day-pause-in-lebanon-reopens-the-strait": [
 (3, " The volume on the June contract was three times the average of the previous week."),
 (4, " It left the blockade in place and it made the uranium a condition of the reopening."),
 (6, " The ten days end on the 27th, and the committee will publish its report on the 28th."),
],
"iran-says-the-strait-is-back-under-its-control": [
 (2, " The two ports that the notice named, Bandar Abbas and Kharg, have had no tanker berth since the 14th."),
 (6, " The second round is tentatively set for the second week of May, and the Iranians have asked for the blockade to be lifted before it opens."),
],
"a-football-team-trains-while-a-special-envoy-argues-about-its-place": [
 (2, " The letter was sent on the 15th and it was answered on the 20th."),
 (6, " The group stage begins on 11 June."),
],
"japan-opens-the-door-to-lethal-exports": [
 (2, " The 1967 statement was made by a prime minister who had been asked to explain a shipment of rifles."),
 (6, " The ministry will publish the first approvals in July."),
],
}
REP = {
"four-visitors-in-beijing-and-one-subject": [
 ("The Emirati visit carried the Gulf's own arithmetic.", "Abu Dhabi's visit carried the Gulf's own arithmetic."),
 ("The Vietnamese and Russian visits were about the other half of the map.", "Vietnam and Russia covered the other half of the map."),
 ("The common subject was the waterway, and the positions that were restated are the ones that have not moved.", "Common subject was the waterway, and the positions restated are the ones that have not moved."),
 ("The diplomacy has a cost that the visitors understand.", "Diplomacy has a cost that the visitors understand."),
],
"a-ten-day-pause-in-lebanon-reopens-the-strait": [
 ("The American position was stated within the hour and it was narrower than the market assumed.", "Washington stated its position within the hour and it was narrower than the market assumed."),
 ("The pause itself is a monitoring arrangement and not a settlement.", "Pause itself is a monitoring arrangement and not a settlement."),
 ("The economics of the ten days are the reason the pause exists.", "Economics is the reason the pause exists, and ten days is its unit."),
],
"iran-says-the-strait-is-back-under-its-control": [
 ("The reversal was announced in the language of sovereignty rather than of shipping.", "Reversal was announced in the language of sovereignty, and not of shipping."),
 ("The market read the two statements in sequence.", "Markets read the two statements in sequence."),
 ("The legal argument is the one that will decide the traffic.", "Law will decide the traffic, and the argument is already drafted."),
 ("The next move belongs to the mediators.", "Mediators hold the next move."),
],
"a-football-team-trains-while-a-special-envoy-argues-about-its-place": [
 ("The governing body's answer was slow and it was procedural.", "Answering took a week, and the reasoning was procedural."),
 ("The Italian federation's response was carefully worded.", "Italy's federation chose its words carefully."),
],
"japan-opens-the-door-to-lethal-exports": [
 ("The commercial logic is about the industrial base.", "Commercial logic is about the industrial base."),
 ("The politics inside Japan are the part that the cabinet had to manage.", "Inside Japan, politics is the part the cabinet had to manage."),
 ("The neighbours' reaction was quick and it was not confined to the region.", "Reaction from the neighbours was quick and it did not stay in the region."),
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
