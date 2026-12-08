#!/usr/bin/env python3
import os
R = "content/posts"
ADD = {
"a-dreamliner-falls-into-a-medical-college-in-ahmedabad": [
 (5, " The regulator gave the airline 14 days to report on the fleet's maintenance records, and it asked for the engine and landing gear logs of the crashed aircraft."),
],
"the-nuclear-watchdog-declares-iran-in-breach-for-the-first-time": [
 (6, " The stockpile grew by 90 kilograms in the three months to June, and the growth has continued while the inspections have been limited."),
],
"a-ukrainian-diver-claims-to-have-hit-the-kerch-bridge": [
 (5, " The Russian transport ministry said on the second day that the bridge was operating normally, and the ferry that carries trucks resumed within a week."),
],
"a-ninety-minute-call-puts-the-tariff-talks-back-on-schedule": [
 (2, " The teams that met in London were the same officials who had negotiated in Geneva, and the framework repeated the language of that joint statement."),
],
"a-washington-accord-puts-rwandan-troops-on-a-timetable": [
 (5, " The agencies' appeal for 400 million dollars for eastern Congo was 22 per cent funded in June, the lowest of any response plan in the world."),
],
}
for slug, items in ADD.items():
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    head, sep, body = t.partition("\n---\n")
    paras = body.strip().split("\n\n")
    for idx, s in items:
        paras[idx-1] = paras[idx-1].rstrip() + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    print("%-56s %4d" % (slug[:56], len(" ".join(paras).split())))
