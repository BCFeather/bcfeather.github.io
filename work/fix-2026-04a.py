#!/usr/bin/env python3
import os
R = "content/posts"
FIX = {
"a-hantavirus-outbreak-turns-a-cruise-ship-into-a-ward": [
 ("response has been coordinated through the international health regulations.", "Coordination has run through the international health regulations."),
 ("setting is what makes the outbreak instructive.", "What makes the outbreak instructive is the setting."),
 ("case count has held at 13, which is the number that the tracing has to explain.", "Thirteen cases is where the count has held, and that is the figure the tracing has to explain."),
],
"india-counts-its-castes-for-the-first-time-since-1931": [
 ("politics of the number are already being priced.", "Already the count's politics are being priced."),
 ("census also carries the questions that the states have been arguing about for a decade.", "Questions that the states have argued about for a decade are carried in the schedule as well."),
],
"a-two-week-ceasefire-buys-time-in-a-war-nobody-has-named": [
 ("military position on the day of the ceasefire was worse for Iran than it had been in March.", "On the day of the ceasefire the military position was worse for Iran than it had been in March."),
 ("economic position was worse for everyone.", "On the economic side, the position was worse for everyone."),
],
"to-lam-adds-the-presidency-to-the-party": [
 ("vote was unanimous in the way that these votes are.", "Unanimity was the form, in the way that these votes are always unanimous."),
 ("government that the new term will run is younger and more centralised.", "Younger and more centralised is the government that the new term will run."),
 ("economic file is the one the term will be judged on.", "Economics is the file the term will be judged on."),
 ("diplomatic calendar is full and it starts this month.", "A full diplomatic calendar starts this month."),
],
"ten-minutes-of-bombing-kills-more-than-three-hundred-in-lebanon": [
 ("political consequence was immediate.", "Reaction was immediate."),
 ("ceasefire that ended the wave was negotiated in nine days.", "Nine days of negotiation produced the ceasefire that ended the wave."),
 ("reckoning is now in the accounting.", "Now the reckoning is in the accounting."),
],
}
for slug, pairs in FIX.items():
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    for old, new in pairs:
        if old not in t:
            print("MISS", slug[:26], old[:40])
            continue
        t = t.replace(old, new, 1)
    open(p, "w").write(t)
    print("%-52s %4d" % (slug[:52], len(" ".join(t.partition("\n---\n")[2].split()).split())))
