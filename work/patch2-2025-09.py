#!/usr/bin/env python3
import os
R = "content/posts"
ADD = {
"beijing-parades-eighty-minutes-of-new-hardware": [
 (2, " The announcer described the missiles as capable of manoeuvring at hypersonic speed, and the launchers carried two canisters each."),
 (5, " The city's transport commission published a map of the closures on the Monday before, and the schools along the route were given the day off."),
 (6, " The exchange's defence index has outperformed the broad market by 30 percentage points since April, and the parade added little to a rise that had already happened."),
],
"a-court-ruling-makes-social-insurance-mandatory-for-every-worker": [
 (2, " The notarised waivers were accepted by the labour arbitration panels until 2023, when the court began to reverse them in individual cases."),
 (6, " The contribution base is the wage rather than the reported wage, and the gap between the two is what the enforcement campaign is designed to close."),
],
"a-social-media-ban-turns-into-a-revolution-in-kathmandu": [
 (1, " The platforms included Facebook, Instagram, X and YouTube, and the ministry said they had ignored three notices sent since July."),
 (4, " The parties that had alternated in office lost their headquarters, and the buildings of two of them were burned along with the records inside."),
 (5, " The government's own survey put youth unemployment at 23 per cent, and the labour ministry has said the figure understates the problem because it excludes the informal sector."),
],
"israel-strikes-a-negotiating-team-in-doha": [
 (3, " The council's six members met in Riyadh, and their statement was the first that named Israel as the party that had broken the mediation."),
 (6, " The committee's mandate was renewed in June and its members were the Qatari, Egyptian and American envoys, and the American one was not in the room when the aircraft struck."),
],
"a-campus-event-ends-with-a-speaker-killed": [
 (2, " The police recovered a notebook with 12 pages of writing, and the state's filing says the route to the roof had been scouted twice."),
 (6, " The university has since closed the plaza and installed 14 cameras, and its board has voted to keep the tour's remaining dates."),
],
"nineteen-drones-cross-into-poland-and-nato-convenes": [
 (2, " The 40,000 troops that were moved include the two divisions that Poland had committed to the eastern border under a bilateral arrangement with the United States."),
 (6, " The drone supply chain is the target that the package is built around, and its list includes the factories in the Tatarstan republic that assemble the airframes."),
],
"four-governments-recognise-a-palestinian-state-in-one-week": [
 (2, " The authority has said it will hold elections when the war ends, and it has not named a date since 2006."),
 (4, " Australia's government was the first to announce, and its foreign minister said the step reflected a judgment that the two-state formula needed a state to exist."),
 (6, " The ambassadors who were recalled were five of the 30 that Israel keeps in the European capitals, and three of them had been in place for less than a year."),
],
"the-japanese-prime-minister-resigns-after-a-lost-chamber": [
 (2, " The chamber's 248 seats are half elected every three years, and the coalition's loss was in the class that was contested this summer."),
 (5, " The central bank raised its policy rate in January and again in June, and the governor has said the next move depends on the rice harvest."),
],
"thailand-swears-in-a-new-premier-with-a-four-month-clock": [
 (2, " The memorandum was published on the parliament's website, which is the step that the opposition had demanded before the vote."),
 (4, " The election commission has said it can deliver a poll in 60 days if the decree is issued in January, and the parties have begun to nominate candidates."),
 (6, " The baht has strengthened 3 per cent against the dollar this year, which has made the country dearer for the visitors it needs."),
],
"a-tiktok-framework-trades-control-for-a-fee": [
 (1, " The Madrid meeting was held at the foreign ministry and it ran for 12 hours across two days, with the technical teams meeting separately."),
 (3, " The licence would exclude the training data, which is the asset that the Chinese side has said it will not transfer."),
 (6, " The American user base has grown by 20 million since the law passed, and the app's share of the teenage market is 48 per cent."),
],
"saudi-arabia-and-pakistan-sign-a-mutual-defence-pact": [
 (1, " The 12 agreements covered energy, mining and a scholarship programme, and the visit was the first by a Saudi crown prince in seven years."),
 (3, " The Doha strike gave the argument a concrete case, and the Gulf capitals have asked Washington for clearer terms on what its protection covers."),
 (5, " The Indian army's summer exercises were held 60 kilometres from the border, and their scale was larger than in previous years."),
],
}
MISS = []
for slug, items in ADD.items():
    p = None
    for n in sorted(os.listdir(R)):
        if n.endswith("-" + slug + ".md"):
            p = os.path.join(R, n)
    if not p:
        MISS.append(slug)
        continue
    t = open(p).read()
    head, sep, body = t.partition("\n---\n")
    paras = body.strip().split("\n\n")
    for idx, s in items:
        if idx > len(paras):
            MISS.append((slug, idx))
            continue
        paras[idx-1] = paras[idx-1].rstrip() + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    print("%-56s %4d" % (slug[:56], len(" ".join(paras).split())))
print("miss:", MISS)
