#!/usr/bin/env python3
import os
R = "content/posts"
ADD = {
"a-court-suspends-thailands-prime-minister-over-a-leaked-call": [
 (1, " The senators who petitioned the court are appointed rather than elected, and their chamber has been the instrument of every prime minister's removal since 2008."),
 (2, " The recording ran for 17 minutes and its release came from a Cambodian account, and the government has not been able to establish who made it."),
 (3, " The court's nine judges heard the two cases on consecutive mornings, and the prime minister did not appear in person for either."),
 (4, " The deputy who took over is a coalition partner with 12 seats, and his appointment was described by the palace as temporary."),
 (5, " The party would have 30 days to nominate a replacement from its list, and the two candidates who have been discussed are both from the same family."),
 (6, " Tourism, which provides a fifth of output, has not recovered to its 2019 level, and the strong baht has made the country expensive for the visitors who do come."),
 (6, " The central bank has cut rates twice since October and its governor has said the fiscal side has to do more, which is a political statement in a country where the finance ministry answers to the prime minister."),
],
"vietnam-accepts-twenty-per-cent-and-a-forty-per-cent-transshipment-rule": [
 (1, " The announcement came in a social media post rather than a joint statement, and Hanoi confirmed the terms the following day."),
 (2, " The customs data show that Vietnam's imports from China and its exports to the United States rose together through 2024, which is the pattern that the rule is aimed at."),
 (3, " The ports that handle the largest volumes are Hai Phong and Cat Lai, and the inspection arrangement gives American officers a presence at both."),
 (4, " The purchases are to be spread over three years, and the aircraft order would be Vietnam's largest since 2019, when it bought 20 of the narrow-body jets."),
 (5, " The footwear and furniture sectors employ about 1.5 million people between them, and the rate applies to goods that left the factories after 5 July."),
 (6, " The two central banks have been in touch since 2023 about the dong's management, and the agreement's consultation clause is the first written acknowledgment of the dispute."),
 (6, " The rate of 20 per cent compares with 36 per cent that the July letters had set, and the difference is the concession that the negotiation produced."),
],
"a-camp-on-the-guadalupe-takes-the-brunt-of-a-night-flood": [
 (1, " The river's catchment is a limestone plateau that sheds rain quickly, and the storm stalled over it for six hours, which is the pattern that produces the region's flash floods."),
 (2, " The camp's cabins sat 12 feet above the normal river level, and the water reached the second floor of the main lodge before it began to fall."),
 (3, " The office's radar had shown the storm's rainfall rate at 4 inches an hour, and the warning that was issued at 1:14 covered a county of 20,000 people."),
 (4, " The campers were between 7 and 17 years old, and the counsellors who died were in their twenties and had been on the staff for two or three summers."),
 (5, " The state's emergency management agency opened 12 shelters, and the Red Cross said 4,000 volunteers had arrived by the weekend."),
 (6, " The county's flood plain maps were last revised in 2019, and the planning commission had approved 300 new homes in the corridor since then."),
],
"a-third-party-starts-with-two-senate-seats-in-mind": [
 (1, " The announcement came two weeks after the break with the administration, and it described the two parties as a single cartel."),
 (2, " The constituencies that he named are in Texas, Florida, Ohio and Pennsylvania, and the House districts there were decided by an average of 1.4 points."),
 (3, " The company's shares had already lost a quarter of their value since January, and the decline accelerated in the week after the party's launch."),
 (4, " The signature campaigns have to be run by volunteers who are registered in the state, and the party has not said who will lead them."),
 (5, " The ballot line in New York requires 15,000 signatures and in California 110,000, and a party that misses a deadline in one state loses its votes there entirely."),
 (6, " The donors who fund such efforts are few, and the federal limit for an individual is 2,900 dollars per candidate per election, which is why third parties in this country are usually self-financed."),
],
"eleven-members-meet-in-rio-and-answer-a-tariff-threat": [
 (1, " The venue was the modern art museum in Rio, and the agenda had been trimmed to three items after the June war in the Middle East dominated the group's previous meeting."),
 (2, " The threat was repeated by the treasury secretary the following day, and it named no country, which left the members to guess whether it applied to them."),
 (3, " The host had invited 20 heads of state and 10 arrived, and the group's own communique noted that the partners had been consulted rather than admitted."),
 (4, " The group's trade with itself is about 6 per cent of its members' total trade, and the share has not risen since 2015, which is the number that its critics use."),
 (5, " The local currency arrangements between China and Russia, Brazil and South Africa cover about 30 per cent of their bilateral trade, and their scope is limited to settlement."),
 (6, " The lending institution that the group founded in 2014 has disbursed 33 billion dollars, which is less than the World Bank lends in a year."),
 (6, " The next summit is scheduled for India in 2026, and the chairmanship will pass to a government that has been careful about the group's anti-American framing."),
],
"a-law-that-curtails-an-anticorruption-agency-draws-a-crowd": [
 (1, " The bill had been drafted in the president's office and it reached the chamber's agenda on the morning of the vote, which is the procedure that the opposition called a shortcut."),
 (2, " The crowd on the third evening stretched from the independence square to the opera house, and the police did not intervene."),
 (3, " The statement was signed by the ambassadors of the seven countries that fund the recovery programme, and it was published in Ukrainian and in English."),
 (4, " The vote on the replacement law was taken after a session that lasted 11 hours, and the president signed it the same night."),
 (5, " The new prime minister is 43 and had run the economy ministry since 2021, and her appointment made her the youngest head of government in the country's history."),
 (6, " The commission's October review covers seven benchmarks, and two of them concern the agencies that the July law had touched."),
 (6, " The donors have disbursed 38 billion dollars since 2022, and the quarterly tranches have been delayed twice over governance findings."),
],
"korea-agrees-fifteen-per-cent-and-a-fund-of-three-hundred-and-fifty-billion": [
 (1, " The announcement came after a 40-minute call between the two presidents, and it was the last of the four Asian deals concluded in July."),
 (2, " The programme is named after a Korean phrase for a shipbuilding renaissance, and its first phase covers three submarines and the design work for two destroyers."),
 (3, " The policy banks that would raise the cash are majority state-owned, and their lending would require a guarantee from the finance ministry that the assembly has to authorise."),
 (4, " Korea's car exports to the American market were 1.4 million vehicles in 2024, and a quarter of them came from factories in Ulsan and Asan."),
 (5, " The memory arrangement would set a ceiling on any future duty, and the two governments have not said what the ceiling is."),
 (6, " The fund's projects are to be chosen by a joint committee, and Korean construction companies have asked for a share of the天然气 and grid work that the agreement lists."),
],
"artillery-along-the-thai-cambodian-border-kills-forty-three": [
 (1, " The disputed stretch runs for 200 kilometres, and the two armies have faced each other across it since the last exchange in 2011."),
 (2, " The wounded soldiers were on a patrol route that the two sides had agreed to keep clear, and the Thai army said the mine was newly laid."),
 (3, " The crossings that were closed handle about 11 per cent of Thailand's border trade, and the fruit exporters who depend on them lost a week of the season."),
 (4, " The court's ruling was based on a map drawn by French surveyors in 1907, and Thailand has never accepted the map's line at the temple itself."),
 (5, " The ceasefire has no monitoring force of its own, and the joint commission is to meet within a week to fix the line that the patrols will keep."),
 (6, " Both governments' tariff rates were negotiated while the fighting continued, and the 19 per cent that each accepted in August was the same number."),
 (6, " The displaced families are in 300 temporary shelters, and the monsoon has made the roads to the camps impassable in three districts."),
],
"twenty-four-recall-votes-fail-and-the-majority-holds": [
 (1, " The threshold is unusual among democracies that allow recalls, and it was written in 2016 to prevent a minority from removing a legislator."),
 (2, " The districts that were targeted include the capital's eastern wards and the industrial cities of the west coast, and 10 of them had been held by the same party since 2012."),
 (3, " The chamber's 61 seats are held by two parties that disagree about everything except the budget, which is the coalition that has blocked the government's spending bills."),
 (4, " The second round covers seven districts in the north and centre, and three of the legislators there won by fewer than 2,000 votes."),
 (5, " The spending that the campaign consumed is disclosed only in the parties' annual accounts, and the electoral commission has opened two inquiries into the advertising."),
 (6, " The budget that the chamber blocked in May has been running on a continuing resolution since, and the government has said the autumn session will be its third attempt."),
 (6, " The parties' own polling, published in June, had put support for the recalls at 41 per cent, and the result was read as a sign that the swing voters had stayed home."),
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
    if "液化" in t:
        t = t.replace("液化 gas", "liquefied gas")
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
