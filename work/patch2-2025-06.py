#!/usr/bin/env python3
import os
R = "content/posts"
ADD = {
"a-historian-wins-the-polish-presidency-by-half-a-point": [
 (3, " The office also appoints the chief of the armed forces' command during war, a power that has not been used since 1989 and that the constitution leaves ambiguous."),
],
"trucks-hidden-inside-russia-launch-drones-at-four-air-bases": [
 (4, " Russia has a national guard of 340,000 troops and a border service that answers to the security ministry, and neither is organised for checkpoints on the Trans-Siberian highway."),
],
"a-dreamliner-falls-into-a-medical-college-in-ahmedabad": [
 (2, " The tail struck the roof of the hostel block and the fuselage broke into three sections, and the fire that followed burned for six hours."),
],
"a-twelve-country-travel-ban-reopens-a-familiar-list": [
 (3, " The waiver review produced refusal rates above 60 per cent in the first year of the 2018 version, which the courts treated as evidence that it was not a real exemption."),
],
"a-public-break-between-the-president-and-his-former-adviser": [
 (3, " The bill's supporters argue that the growth it produces pays for the borrowing, and the scorekeeper's dynamic estimate, which the office published in May, does not."),
 (5, " The space agency has a second crew vehicle in development, and it will not be certified before 2027, which is the constraint behind the adviser's threat."),
],
"the-national-guard-arrives-in-los-angeles-after-ice-raids": [
 (3, " The guard's role was traffic control and the protection of the federal courthouse, and its commander said the troops would not make arrests."),
 (6, " The city's garment industry employs about 40,000 people, and a third of them are undocumented, according to the industry's own survey."),
],
"the-nuclear-watchdog-declares-iran-in-breach-for-the-first-time": [
 (3, " The announcement did not name the site, and the agency's inspectors have not visited it, which limits what the finding can be applied to."),
],
"the-army-turns-two-hundred-and-fifty-with-a-parade-in-the-rain": [
 (2, " The flatbeds were hired from a civilian contractor, and the army said the tanks would be returned to Fort Bragg within a week."),
 (4, " The city's hotels reported a 4 per cent increase in occupancy for the weekend, and the transit authority carried 120,000 extra riders."),
],
"a-ukrainian-diver-claims-to-have-hit-the-kerch-bridge": [
 (3, " The diving would be done at night and the charges assembled underwater, and the service's video shows a pier with its casing intact."),
 (5, " The bridge has been rebuilt to a design that puts steel casings around the piers, which is the standard response to an underwater threat."),
],
"oil-gives-back-the-war-premium-in-two-sessions": [
 (3, " The insurance market also withdrew cover for the strait for three days, and the war-risk premium that shipowners pay doubled in the week of the strikes."),
 (6, " The producers' capital discipline has survived two price cycles, and the shale patch's response to price is now slower than it was in 2018."),
],
"a-ninety-minute-call-puts-the-tariff-talks-back-on-schedule": [
 (3, " The two sides also agreed on a working group for agricultural purchases, which the American side had asked for since March."),
 (6, " The yuan's move was reversed on the following day, and the currency has traded in a 2 per cent band since February."),
],
"a-washington-accord-puts-rwandan-troops-on-a-timetable": [
 (2, " The withdrawal is to be verified by satellite and by patrols, and the mission's first report is due 30 days after it deploys."),
 (6, " The United States has sanctioned two Rwandan generals and a mining company, and the sanctions remain in place under the accord."),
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
