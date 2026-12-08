#!/usr/bin/env python3
import sys
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import run

POSTS = [
{
"slug": "a-court-suspends-thailands-prime-minister-over-a-leaked-call",
"title": "A court suspends Thailand's prime minister over a leaked call",
"date": "2025-07-01T23:30:00+08:00",
"cat": "news",
"description": "The Constitutional Court suspended Paetongtarn Shinawatra by seven votes to two while it hears a case about her telephone call with Cambodia's former leader, and heard closing arguments on her father's case the same morning.",
"body": """Thailand's Constitutional Court suspended Prime Minister Paetongtarn Shinawatra on 1 July by seven votes to two, pending a ruling on whether she breached the ethics rules of the constitution. The petition was filed by 36 senators who argued that her handling of a border dispute with Cambodia had put the country's interests second.

The evidence is a 17-minute recording published in June, in which she spoke with Hun Sen, then Cambodia's prime minister, and addressed him as uncle. She was heard describing a Thai regional commander as an opponent, and she apologised at a press conference the day after the tape circulated.

The suspension is procedural rather than a verdict. She keeps her cabinet post in name and loses the power to act as prime minister, and the deputy prime minister took over the daily business of government on the same afternoon.

Another case was heard in the same building that morning. Her father, Thaksin Shinawatra, returned from exile in 2023 and spent six months in a police hospital ward instead of a prison cell, and the prosecutors argue that the arrangement was a fiction arranged by the prison service.

The court reserved both cases and set dates in late August. If the prime minister is found to have breached the ethics rules she loses the office and may face a five-year ban from politics, and her party would have to nominate a replacement from its list.

The economy is the stake that the coalition's opponents have in mind. Growth has lagged its neighbours for a decade, household debt is near 90 per cent of output, and the 36 per cent tariff rate that Washington set in July would hit exports that are already the weakest part of the picture."""
},
{
"slug": "vietnam-accepts-twenty-per-cent-and-a-forty-per-cent-transshipment-rule",
"title": "Vietnam accepts twenty per cent and a forty per cent transshipment rule",
"date": "2025-07-02T23:20:00+08:00",
"cat": "economy",
"description": "The agreement announced on 2 July gives Vietnamese goods a 20 per cent rate, doubles it for cargo that started in China, and opens the Vietnamese market to American goods without a duty.",
"body": """The American and Vietnamese governments announced a trade agreement on 2 July, three days before the tariff letters were due to arrive. Vietnamese goods will enter the United States at 20 per cent, and goods that were transshipped from a third country will pay 40 per cent.

The second rate is the one that matters. Vietnam's exports to the United States have grown by a fifth in two years, and a large share of that growth is Chinese components assembled in Vietnamese factories with enough local work to change the origin of the product.

The agreement defines transshipment loosely. American officials said the 40 per cent rate would apply to goods that had not been substantially transformed in Vietnam, and the two governments agreed to a joint inspection arrangement at the ports that handle the largest volumes.

Vietnam's side of the bargain is market access. American goods enter without a duty, and the government promised to buy more aircraft,液化 gas and farm products, and to remove the technical barriers that have kept American pork and corn out for a decade.

The apparel industry is where the effect lands first. Vietnam is the second largest supplier of clothing to the American market after China, and the brands that moved production there in 2018 now face a rate that is still lower than the 55 per cent that Chinese goods carry.

The currency question was left out of the text. The treasury had been examining Vietnam's exchange rate management for three years, and the agreement says only that the two will consult before either takes a measure that affects the other's exports."""
},
{
"slug": "a-camp-on-the-guadalupe-takes-the-brunt-of-a-night-flood",
"title": "A camp on the Guadalupe takes the brunt of a night flood",
"date": "2025-07-06T23:40:00+08:00",
"cat": "news",
"description": "The river rose 26 feet before dawn on 4 July, a girls' camp lost 27 campers and their counsellors, and the death toll across the Hill Country passed 130 within three days.",
"body": """The Guadalupe river rose 26 feet in less than an hour before dawn on 4 July, and the first warning from the weather service reached Kerr County at 1:14 in the morning, after the water had already started to rise. Camp Mystic, a girls' camp on the riverbank that has operated since 1926, lost 27 campers and counsellors.

The gauge at Comfort recorded a rise from 3 feet to 29 feet between midnight and five in the morning, which is the fastest rise that the instrument has recorded in its 40 years of service. The storm that produced it dropped 8 inches of rain on ground that had been saturated by a week of previous storms.

The warning system was the subject of the first questions. The weather service's office in New Braunfels had lost two positions in the staffing reductions of the spring, and the county's own alert system sent its first message at 4:00, by which time the road to the camp was under water.

The camp's director said the decision to shelter in place had been taken because the evacuation route crossed a creek that was already running. The survivors were taken out by helicopter from a ridge above the cabins, and 750 campers were at the site that night.

The death toll reached 136 by the weekend and the number of missing fell as the searches went downstream. The county's emergency management coordinator said 40 bridges had been damaged and that the river's channel had moved in three places.

Texas has built its flood warning system county by county, and the result is a patchwork. Kerr County had no siren network, its neighbours had one installed in 2020, and the state's climatologist said the rainfall that produced the flood was a one in 500 year event for that catchment."""
},
{
"slug": "a-third-party-starts-with-two-senate-seats-in-mind",
"title": "A third party starts with two Senate seats in mind",
"date": "2025-07-06T22:50:00+08:00",
"cat": "business",
"description": "Elon Musk announced an America Party on 5 July with a target of two or three Senate seats and ten House districts, a strategy built on the narrowest margins in modern Congresses.",
"body": """Elon Musk announced on 5 July that he would found a party to contest next year's midterm elections, and he described it as the America Party. The plan he outlined on his platform is small in numbers and aimed at the places where a handful of votes decides control.

The target is two or three Senate seats and eight to ten House districts, chosen from the roughly 20 constituencies that were decided by fewer than two points in 2024. American elections have been decided by such margins before, and the arithmetic of a 53 to 47 Senate makes three seats a decisive block.

Tesla's shares fell 6.8 per cent on the Monday after the announcement, which extended a decline that had begun in June. Investors have treated the chief executive's political activity as a distraction from a car business that is losing share in China and Europe.

The legal path is more difficult than the announcement suggests. A new party has to qualify for the ballot state by state, with signature thresholds that range from 5,000 in some states to 100,000 in others, and the deadlines for next year's primaries fall between November and March.

Third parties in American politics have a record of influencing outcomes without winning seats. The Reform Party took 19 per cent of the presidential vote in 1992, and it never held more than a handful of seats in Congress, which is the precedent that the new party's critics cite.

The Republican response was immediate and dismissive, and the Democratic one was quieter. Both establishments have reason to worry about a party that draws its support from the same voters who provided the margin in 2024, and both have begun to model a three-way race."""
},
{
"slug": "eleven-members-meet-in-rio-and-answer-a-tariff-threat",
"title": "Eleven members meet in Rio and answer a tariff threat",
"date": "2025-07-07T23:10:00+08:00",
"cat": "economy",
"description": "The BRICS summit in Rio produced a declaration against unilateral tariffs, and the American president answered it with a threat of an extra ten per cent on any country that joined the bloc's line.",
"body": """The BRICS group held its summit in Rio de Janeiro on 6 and 7 July with 11 members and 10 partner countries at the table, its largest meeting since the expansion of 2024. The joint declaration criticised unilateral tariffs and called for reform of the lending institutions that the group has complained about for a decade.

The American response came before the summit closed. The president wrote on his platform that any country that aligned with the group's anti-American policy would pay an additional 10 per cent on its exports, and that the measure would apply without exception.

Brazil's president, who chaired the meeting, said the group was not seeking confrontation and that its criticism was about the rules of trade. India's prime minister attended in person for the first time since 2019, and China's president spoke about a multipolar order without naming a country.

The economic content of the summit was thin. The group's members account for 40 per cent of the world's population and a quarter of its output, and their trade with each other has grown more slowly than their trade with the rest of the world.

The currency question was raised and then set aside. Brazil's finance minister had proposed a common settlement instrument, and the declaration mentions only local currency arrangements for bilateral trade, which exist already between China and several members.

The summit's diplomacy was more consequential than its economics. Egypt and Ethiopia used the meeting to press for a larger share of the group's lending, and Indonesia, which joined in 2024, asked for a mechanism to finance its energy transition."""
},
{
"slug": "a-law-that-curtails-an-anticorruption-agency-draws-a-crowd",
"title": "A law that curtails an anti-corruption agency draws a crowd",
"date": "2025-07-24T23:40:00+08:00",
"cat": "news",
"description": "A bill signed on 21 July stripped the anti-corruption bureau of its independence and brought tens of thousands into the streets, and a replacement law restored the powers three days later.",
"body": """The Ukrainian parliament passed a law on 21 July that placed the two anti-corruption bodies under the authority of the prosecutor general, and it was signed within hours. The National Anti-Corruption Bureau and the specialised prosecution service had been independent since 2015, and the change gave a political appointee the power to close their cases.

The protests began the same evening in Kyiv and spread to Lviv, Odesa and Dnipro, and by the third day the crowds in the capital were estimated at 30,000. The demonstrators were mostly young and included veterans, and the slogan that travelled was about the two agencies by name.

The timing made the law expensive abroad. The European Union had made the agencies' independence a condition of the accession chapter that was being assessed, and the G7 ambassadors issued a statement within 48 hours that described the law as a step backwards.

Parliament reversed course on 24 July. A new law restored the agencies' independence, removed the prosecutor general's power to reassign cases, and required a court order for any transfer, and it passed with 331 votes in a chamber of 450.

The episode is the second confrontation of the summer. The government had already replaced the prime minister on 17 July, appointing the economy minister Yulia Svyrydenko to the post, and the reshuffle was presented as a step towards efficiency rather than a response to the corruption file.

The agencies have opened cases against 12 sitting officials since 2023, and their caseload is the reason that the donors care. The recovery fund's disbursement for the fourth quarter is tied to the certification of the judicial and anti-corruption reforms, and the European Commission reviews them in October."""
},
{
"slug": "korea-agrees-fifteen-per-cent-and-a-fund-of-three-hundred-and-fifty-billion",
"title": "Korea agrees fifteen per cent and a fund of three hundred and fifty billion",
"date": "2025-07-30T23:50:00+08:00",
"cat": "economy",
"description": "The deal announced on 30 July sets a 15 per cent rate on Korean goods, matches Japan's terms and commits 350 billion dollars of investment, of which 150 billion is for shipbuilding.",
"body": """The American and Korean governments announced a trade agreement on 30 July that sets a 15 per cent tariff on Korean goods, the same rate that Japan accepted a week earlier. The deal also commits Korea to a fund of 350 billion dollars for American projects, with 150 billion of it directed to shipbuilding.

The shipbuilding component has a strategic purpose. Korean yards build about a third of the world's large commercial vessels, and the programme that the two governments agreed on would place Korean capacity at the service of American navy procurement, which has fallen behind on submarine and destroyer schedules.

The fund's structure is the detail that Korean officials were asked about. Of the total, 200 billion is to be provided as cash over eight years and 150 billion as loan guarantees and equity, and the government in Seoul said the cash portion would be raised through policy banks rather than from the budget.

The 15 per cent rate ends a negotiation that had run since April, when Korean goods faced 25 per cent. Korea's carmakers were the largest single exporter to the American market after Mexico, and the rate applies to vehicles that had been paying 25 per cent since the spring.

Semiconductors were left outside the agreement. Korean chips already enter without a duty under a separate arrangement, and the two governments said they would discuss a most-favoured-nation rate for memory in the autumn.

The politics at home are harder than the terms. The opposition called the fund a payment for access, and the government's own estimate is that the cash contribution adds 0.3 per cent of output to the annual deficit, which the national assembly has to approve."""
},
{
"slug": "artillery-along-the-thai-cambodian-border-kills-forty-three",
"title": "Artillery along the Thai-Cambodian border kills forty-three",
"date": "2025-07-25T23:30:00+08:00",
"cat": "news",
"description": "Fighting that began on 24 July over two temple complexes displaced 260,000 people in four days and ended with a ceasefire chaired in Kuala Lumpur.",
"body": """Thai and Cambodian troops exchanged artillery and rocket fire from 24 July along a stretch of border where the two countries have disputed a temple for 60 years. By the end of the fourth day, 43 people had been killed, most of them civilians, and 260,000 had left their homes on both sides.

The immediate trigger was a landmine that wounded Thai soldiers on 16 July, and the exchange that followed ran from small arms to BM-21 rockets. One of those rockets hit a petrol station in Sisaket province and killed eight people, which is the incident that made the conflict a domestic political question in Bangkok.

Both governments recalled their ambassadors and closed the crossings that carry about 4 billion dollars of trade a year. Cambodian workers in Thailand, estimated at 400,000, began to return home, and the factories that employ them reported stoppages within a week.

The fighting is about a 1962 ruling. The International Court of Justice awarded the temple of Preah Vihear to Cambodia and left the land around it undefined, and the two countries have argued about the survey line ever since, with skirmishes in 2008, 2011 and now.

Malaysia's prime minister chaired talks in Kuala Lumpur on 28 July and produced a ceasefire that took effect at midnight. The agreement provides for a joint military commission and for observers, and it does not address the survey line, which is the issue that will bring the armies back.

The economic pressure is external. Both countries were negotiating tariff rates with Washington through July, and both accepted 19 per cent in the first week of August, at a moment when their armed forces were fighting each other on a border that trade crosses daily."""
},
{
"slug": "twenty-four-recall-votes-fail-and-the-majority-holds",
"title": "Twenty-four recall votes fail and the majority holds",
"date": "2025-07-27T22:30:00+08:00",
"cat": "news",
"description": "Every one of the 24 recall ballots held on 26 July failed, with turnout around 56 per cent, leaving the opposition's legislative majority intact and a second round scheduled for August.",
"body": """Voters in 24 districts rejected the recall of their legislators on 26 July, and none of the ballots reached the two thresholds that Taiwanese law requires. A recall passes only if more than a quarter of the electorate votes and if the yes vote outnumbers the no vote, and the yes side fell short in every district.

Turnout was about 56 per cent, which is high for a special election and lower than the 75 per cent that the same districts produced in January 2024. The campaign had been organised by the party that lost the legislative majority last year, and it framed the vote as a check on a chamber that had blocked the budget.

The districts were chosen because their margins were narrow. The opposition holds 61 of 113 seats, and the recalls targeted the 24 seats that it had won by fewer than five points, which is the arithmetic that made the exercise worth attempting.

The result leaves the chamber as it was and moves the contest to the second round, in which seven more recalls are scheduled for 23 August. Two of the targeted legislators have already said they will not stand again next year regardless of the outcome.

The energy that the campaign consumed has a cost for both sides. The organisers raised about 100 million New Taiwan dollars, and the parties that spent it now have a month to explain a result that their own polling had put within reach.

For the government the outcome removes a threat to its budget and leaves the deeper problem. The chamber can still block appointments and the opposition has signalled that it will, and the two sides meet again in the autumn over the same spending bill."""
},
]
run(POSTS)
