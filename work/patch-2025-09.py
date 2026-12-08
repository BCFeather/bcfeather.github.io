#!/usr/bin/env python3
import os
R = "content/posts"
ADD = {
"beijing-parades-eighty-minutes-of-new-hardware": [
 (1, " The parade is held every decade and the last one, in 2019, showed the first hypersonic glide vehicle that the country had acknowledged."),
 (2, " The display included a new airborne early warning aircraft and a family of ground-based radar, and the announcers described the formations as units that had been operational for a year."),
 (3, " The Russian president had arrived the day before for a bilateral meeting, and the North Korean leader travelled by train for the first time in six years."),
 (4, " The European Union sent its ambassador rather than a head of government, and Japan and the Philippines sent former officials rather than serving ministers."),
 (5, " The security arrangements closed 200 buildings along the route, and the police drafted 12,000 officers from neighbouring provinces."),
 (6, " The defence budget grew 7.2 per cent this year, and the stock of the three listed missile contractors has risen 40 per cent since January."),
],
"a-court-ruling-makes-social-insurance-mandatory-for-every-worker": [
 (1, " The interpretation has 21 articles and it applies to every sector, including the firms that hire workers through intermediaries."),
 (2, " The agreements are often written on a single page and notarised, and the workers who signed them were told that the money would be paid into a private account instead."),
 (3, " The employer's share is about 28 per cent and the worker's about 11, and the base is capped at three times the average wage in the city."),
 (4, " The claim can be brought at any time while the employment continues and for a year afterwards, and the compensation is calculated at the contributions that were not paid."),
 (5, " The platforms have begun to convert their subcontractors into employers, and two of the largest have said they will enrol their riders in the injury scheme that the province administers."),
 (6, " The pension fund's own projection shows a deficit in the workers' scheme by 2035 under current contribution rates, which is the reason that enforcement has become a fiscal question."),
],
"a-social-media-ban-turns-into-a-revolution-in-kathmandu": [
 (1, " The registration requirement had been announced in August and the platforms, most of them American, had not applied by the deadline."),
 (2, " The dead included 11 people who were shot in a single street near the parliament, and the hospitals said most of them were between 18 and 24."),
 (3, " The army's chief said the soldiers had been ordered to protect the airport and the radio station, and that they had not fired on the crowds."),
 (4, " The interim prime minister is a former chief justice who had ruled against the previous government in a case about the appointment of the police chief."),
 (5, " The tourism sector that the country depends on lost a week of the trekking season, and the agencies that operate in the Everest region reported cancellations of 40 per cent."),
 (6, " The commission's budget is 2 billion rupees and it has asked the European Union for observers, which the previous government had refused."),
],
"israel-strikes-a-negotiating-team-in-doha": [
 (1, " The compound sits in a district that hosts several diplomatic missions, and the Qatari government said the building had been used for the talks since July."),
 (2, " The dead included the delegation's liaison officer and three aides, and the movement's statement named them in a list that it published the following day."),
 (3, " The council's meeting produced a statement that described the attack as a violation of the mediation that the Gulf states had guaranteed."),
 (4, " The proposal's text had been circulated to the parties on 5 September, and its annex covered the number of prisoners that each side would release."),
 (5, " The approval at the political level is the detail that the mediators have seized on, and the Qatari prime minister said it showed that the talks had been used as cover."),
 (6, " The ceasefire in Gaza had held for eight months and its monitoring committee met weekly, and the attack's effect on that arrangement is the question that the mediators now face."),
],
"a-campus-event-ends-with-a-speaker-killed": [
 (1, " The event was the first of a tour of 15 campuses, and the organisers had booked an outdoor plaza because the hall they had reserved held only 500."),
 (2, " The suspect had been a student at the university for one semester in 2021, and the police said he had practised at a range in the weeks before."),
 (3, " The flags stayed at half staff for five days, and the two parties' leaders issued statements that differed only in their account of the motive."),
 (4, " The network's decision was reversed after six days, and the host returned with an apology that the network described as a condition."),
 (5, " The university's police chief said the roof of the building had been checked and that the access road had not been closed, which is the gap that the review will examine."),
 (6, " The state's statute allows the death penalty for a killing committed during a public event, and the prosecutors have said they will seek it, which would be the first such case in a decade."),
],
"nineteen-drones-cross-into-poland-and-nato-convenes": [
 (1, " The drones were Shahed types with a range of 1,500 kilometres, and the ones that were shot down carried a warhead of 50 kilograms."),
 (2, " The corridor along the Belarus border is 400 kilometres long and it is the route that the Russian waves have used to reach Ukraine's western districts."),
 (3, " The consultations lasted four hours and the alliance's response was to double the number of interceptor aircraft on rotation in the east."),
 (4, " The electronic warfare explanation is plausible for one or two aircraft and it does not cover a formation that flew 200 kilometres in a straight line."),
 (5, " The defence ministry has asked for 5 per cent of output by 2026, and the incursion gave the request a justification that the budget debate had lacked."),
 (6, " The European Union's package would target 40 companies in three countries, and its adoption is scheduled for the foreign affairs council in October."),
],
"four-governments-recognise-a-palestinian-state-in-one-week": [
 (1, " The five capitals coordinated the announcement over the summer, and the foreign ministers met twice in June and once in August to fix the date."),
 (2, " The conditions that Britain attached include a commitment to hold elections within a year and to reform the payments that the authority makes to prisoners' families."),
 (3, " The veto was used in April 2024 against a membership application, and the general assembly responded with a resolution that gave Palestine additional rights."),
 (4, " Britain's manifesto commitment was made in 2024 and its government had said the timing would depend on the war, which is the formula that the foreign secretary repeated."),
 (5, " The agreements that follow include air service arrangements and a framework for development finance, and three of the five capitals have begun to negotiate them."),
 (6, " The accords that followed Oslo require the parties to avoid unilateral steps, and Israel's reading is that recognition is one, which its lawyers have argued in two cases."),
],
"the-japanese-prime-minister-resigns-after-a-lost-chamber": [
 (1, " He had taken office in October 2024 and had called the upper house election in July as a test of his mandate, which is the calculation that failed."),
 (2, " The two parties that now hold the balance are the Democratic Party for the People and the Constitutional Democrats, and both have said they will not join a coalition."),
 (3, " The membership vote is weighted so that the party's 1.1 million members cast half of the ballots, and the prefectural organisations cast the other half."),
 (4, " The stimulus package was priced at 21 trillion yen in the spring, and the finance ministry has said the supplementary budget needs 15 trillion of new bonds."),
 (5, " The rice price has risen because of a harvest shortfall and because of the distribution rules that the agriculture ministry changed in 2024, and the government has released stock twice."),
 (6, " The investment commitment is to be disbursed through a fund that the two governments set up in July, and its first project is a gas terminal in the north."),
],
"thailand-swears-in-a-new-premier-with-a-four-month-clock": [
 (1, " He is 62 and leads a party that has been in every coalition since 2019, and his family owns a construction company that builds public works."),
 (2, " The memorandum sets four conditions, of which the dissolution date is the one the opposition has said it will hold him to."),
 (3, " The budget that was carried over includes a 40 billion baht cash handout that the previous government had promised, and the ministry has said it can be paid in two tranches."),
 (4, " The barred leader's party holds 130 seats and its members have said they will contest the election under the party's name, which the court has not dissolved."),
 (5, " The joint commission last met in 2023 and its maps date from 1907, and the new government has asked for a technical meeting in October."),
 (6, " The tourism authority has cut its forecast for the year to 33 million arrivals, and the Chinese market, which provided 11 million in 2019, has recovered to 4 million."),
],
"a-tiktok-framework-trades-control-for-a-fee": [
 (1, " The talks were the fourth round this year and they followed the Geneva meeting of May and the London framework of June."),
 (2, " The three investors would hold the equity and Oracle would run the cloud infrastructure, which is the arrangement that the 2020 proposal had also used."),
 (3, " The audit would be conducted by an American firm with access to the code, and the licence would run for 10 years with a renewal clause."),
 (4, " The payment to the treasury has no precedent in American law, and the lawyers who drafted the 2024 statute did not include a provision for one."),
 (5, " The courts have already heard one challenge to the divestiture law and they upheld it, which is the precedent that the parties will cite."),
 (6, " The Chinese government's approval is the other half of the transaction, and its commerce ministry said in August that any deal must comply with the export control rules on software."),
],
"saudi-arabia-and-pakistan-sign-a-mutual-defence-pact": [
 (1, " The ceremony followed a year of talks that began when the Saudi crown prince visited Islamabad in 2024 and the two governments signed 12 economic agreements."),
 (2, " The Qatari agreement of 2022 committed the parties to consult in a crisis, and the Saudi text uses the language of a joint response."),
 (3, " The Emirati and Saudi purchases of Chinese air defence systems in 2024 were the first sign that the Gulf capitals were hedging, and the shift has accelerated since the Doha strike."),
 (4, " Pakistan's arsenal is estimated at 170 warheads and its doctrine does not extend a guarantee to allies, which is the gap that the pact's critics have identified."),
 (5, " India and Pakistan signed a ceasefire along the line of control in May, and the agreement has held through the summer."),
 (6, " Reko Diq holds copper and gold worth an estimated 50 billion dollars, and the project's partners include a Canadian firm and the provincial government."),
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
