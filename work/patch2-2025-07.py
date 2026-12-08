#!/usr/bin/env python3
import os
R = "content/posts"
ADD = {
"a-court-suspends-thailands-prime-minister-over-a-leaked-call": [
 (3, " His lawyers argued that the hospital stay was ordered by a doctor and that the prison lacked the equipment to treat him."),
],
"vietnam-accepts-twenty-per-cent-and-a-forty-per-cent-transshipment-rule": [
 (2, " The rule's enforcement depends on certificates of origin that Vietnamese exporters now have to obtain from a single agency in Hanoi."),
 (6, " The dong has been managed within a band against the dollar since 2015, and the treasury's complaint was about the pace of the adjustment rather than the band."),
],
"a-camp-on-the-guadalupe-takes-the-brunt-of-a-night-flood": [
 (4, " The county's sheriff said his deputies had reached the camp at 3:40 and that the water was already too high for vehicles."),
],
"a-third-party-starts-with-two-senate-seats-in-mind": [
 (4, " The party's filing in Texas was submitted on 8 July, and the state's deadline for new parties is 1 December."),
 (5, " The 1992 campaign took 19 per cent of the vote and no state, and its organiser later wrote that the effort had cost him 60 million dollars."),
],
"eleven-members-meet-in-rio-and-answer-a-tariff-threat": [
 (2, " The treasury's letter to the group's finance ministries was dated 8 July and it asked for an explanation of the declaration's trade language."),
 (4, " The group's combined exports to the United States are about 600 billion dollars a year, of which China accounts for two thirds."),
],
"a-law-that-curtails-an-anticorruption-agency-draws-a-crowd": [
 (4, " The reversal was negotiated with the European Commission's directorate for enlargement, and its staff were in Kyiv that week."),
 (6, " The bureau's detectives have opened 4,700 cases since 2015, and 1,200 of them ended in a conviction."),
],
"korea-agrees-fifteen-per-cent-and-a-fund-of-three-hundred-and-fifty-billion": [
 (2, " The navy's submarine programme has been delayed by three years, and the first boat of the class was launched in 2018."),
 (3, " The guarantee would be counted as contingent liability, and the fiscal rules allow such guarantees up to 15 per cent of output."),
 (5, " The arrangement would run for five years, and the two sides have not agreed on a review mechanism."),
],
"artillery-along-the-thai-cambodian-border-kills-forty-three": [
 (3, " The Cambodian government said 13 of the dead were monks and children in a village that sits below the temple's cliff."),
 (5, " The commission's officers are colonels from both armies, and their first meeting was held at a border crossing on 30 July."),
],
"twenty-four-recall-votes-fail-and-the-majority-holds": [
 (4, " The commission's chairman said the inquiries concerned advertising bought abroad, which the law limits for foreign donors."),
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
