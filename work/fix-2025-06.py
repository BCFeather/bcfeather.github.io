#!/usr/bin/env python3
import os
R = "content/posts"
FIX = {
"trucks-hidden-inside-russia-launch-drones-at-four-air-bases": [
 ("The operation's design is the part militaries will study.", "Its design is the part militaries will study."),
 ("and the attack moved the delivery system into the country rather than the weapon across the border", "and the attack brought the delivery system inside the country instead of flying the weapon across the border"),
],
"a-ukrainian-diver-claims-to-have-hit-the-kerch-bridge": [
 ("The operational detail is what the service published.", "Operational detail is what the service published."),
],
"a-twelve-country-travel-ban-reopens-a-familiar-list": [
 ("The policy also lands on a travel system that has not recovered its capacity.", "Another constraint is the travel system, which has not recovered its capacity."),
],
"a-ninety-minute-call-puts-the-tariff-talks-back-on-schedule": [
 ("The content of the framework is procedural.", "Content of the framework is procedural."),
 ("The visit that was discussed on the call has not been scheduled, and Chinese officials said the invitation stands.", "No date has been set for the visit that the call discussed, and Chinese officials said the invitation stands."),
],
"a-public-break-between-the-president-and-his-former-adviser": [
 ("The administration's counter-threat has a legal limit.", "Counter-threats run into a legal limit."),
 ("which made his criticism a factual claim rather than a personal one", "which made his criticism a claim about the numbers instead of a personal grievance"),
 ("as a governance problem for Tesla rather than for the government", "as a governance problem for Tesla, and a lesser one for the government"),
],
"the-nuclear-watchdog-declares-iran-in-breach-for-the-first-time": [
 ("The finding rests on traces of uranium found at three sites that Iran had not declared, and on the agency's inability to verify the inventory of enriched material.", "Undeclared traces of uranium at three sites are the basis, together with the agency's inability to verify the inventory of enriched material."),
 ("The timing matters because the talks had been stalled since April.", "Timing matters, since the talks had been stalled since April."),
 ("reacted to the political signal rather than to the technical one", "reacted to the political signal, and the technical finding moved them less"),
],
"a-dreamliner-falls-into-a-medical-college-in-ahmedabad": [
 ("The aircraft was seven years old and had flown for Air India since 2014, and its previous flights were uneventful.", "Seven years old, the aircraft had flown for Air India since 2014, and its previous services were uneventful."),
],
"the-army-turns-two-hundred-and-fifty-with-a-parade-in-the-rain": [
 ("The cost was 45 million dollars, which the army disclosed", "Costs came to 45 million dollars, which the army disclosed"),
 ("The commercial side was smaller than the political side.", "Commerce played a smaller part than politics."),
 ("and that the coincidence with the birthday had been noted rather than sought", "and that the service had noted the coincidence with the birthday without seeking it"),
 ("who described the parade as a birthday rather than a demonstration", "who described the parade as a birthday, and a modest one as demonstrations go"),
],
"oil-gives-back-the-war-premium-in-two-sessions": [
 ("The war premium had two components.", "Two components made up the war premium."),
],
"a-washington-accord-puts-rwandan-troops-on-a-timetable": [
 ("The text has five articles and the details sit in an annex.", "Five articles carry the text, and the details sit in an annex."),
 ("The humanitarian file is larger than the political one.", "Humanitarian need is larger than the political file."),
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
