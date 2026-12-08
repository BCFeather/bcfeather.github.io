#!/usr/bin/env python3
import sys
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import run

POSTS = [
{
"slug": "country-rates-arrive-on-a-schedule-and-a-price-list",
"title": "Country rates arrive on a schedule and a price list",
"date": "2025-08-07T23:30:00+08:00",
"cat": "economy",
"description": "The rates that the July letters announced took effect on 7 August, running from 10 per cent for Britain to 41 per cent for Syria, and the average American tariff reached its highest level since the 1930s.",
"body": """The country-specific tariffs that the July letters had announced took effect on 7 August, replacing the flat 10 per cent with a schedule that runs from 10 per cent for Britain to 41 per cent for Syria. The European Union, Japan and Korea settled at 15 per cent, Canada at 35 and Brazil at 50.

The average rate on American imports reached 17.4 per cent by the calculation of the budget laboratory at Yale, the highest since 1935. The revenue that the duties raise is running at about 300 billion dollars a year, which is a third of the corporate tax take.

The schedule was negotiated country by country through July, and each settlement came with a commitment. Japan and Korea agreed to investment funds, the European Union to purchases of American gas and aircraft, and Britain to a quota for its cars.

Companies have had three weeks to reprice. Retailers that had absorbed the first round of duties in the spring said they would pass on the second, and the shipping data show a jump in volumes through the last week of July as importers cleared warehouses before the rates changed.

The legal footing remains contested. The trade court's ruling in May that the emergency law did not authorize duties is under appeal, and the Supreme Court has scheduled arguments for November, which means the whole schedule could be refunded after it has been paid.

The macroeconomists' argument is about the price level. The duties add between 0.7 and 1.1 percentage points to consumer prices by the budget laboratory's estimate, and the July inflation report, published on the same day as the rates took effect, showed core prices rising at 3.1 per cent."""
},
{
"slug": "three-hours-in-anchorage-end-without-a-ceasefire",
"title": "Three hours in Anchorage end without a ceasefire",
"date": "2025-08-16T23:40:00+08:00",
"cat": "news",
"description": "The two presidents met at a military base in Alaska on 15 August, spoke for nearly three hours, and left with no truce and no agreement on the terms that Ukraine had set.",
"body": """The American and Russian presidents met at Joint Base Elmendorf-Richardson outside Anchorage on 15 August, the first summit between them since 2021 and the first visit by a Russian leader to American soil since 2015. They spoke for nearly three hours, most of it without aides.

No ceasefire came out of the meeting. The American president said the two had made progress on several points and that a deal would require Ukraine's consent, and his counterpart said the talks had addressed the causes of the war without naming a truce.

The Russian position has not moved on the territory that its army occupies. Its foreign ministry had said before the summit that the four regions annexed in 2022 were not negotiable, and the American side had said before it that territorial questions would be discussed only with Ukraine present.

Ukraine's president was not invited, and he spoke to the American president by telephone afterwards. European leaders met him in Washington three days later, and the format that emerged was a European guarantee of security that would depend on an American backstop.

The summit's choreography was the story for the cameras. The two leaders arrived in separate motorcades, walked a red carpet laid on the runway, and were photographed in a presidential limousine, and the Russian side described the setting as a sign of equality.

The market's reaction was small. Brent crude fell 1.8 per cent on the day in anticipation of a truce and recovered the whole of it when none came, and the rouble strengthened 1 per cent against the dollar, which traders attributed to the signal rather than to any substance."""
},
{
"slug": "a-famine-is-confirmed-in-gaza-city",
"title": "A famine is confirmed in Gaza City",
"date": "2025-08-23T23:20:00+08:00",
"cat": "news",
"description": "The food security classification body declared famine in Gaza governorate on 22 August, the first such confirmation in the Middle East, with 22 per cent of households at the highest phase.",
"body": """The Integrated Food Security Phase Classification declared a famine in Gaza governorate on 22 August, the first confirmation of famine in the Middle East and the fourth worldwide this century. The declaration covers Gaza City and the northern districts, where about 700,000 people live.

The threshold was met on all three criteria: more than 20 per cent of households at the catastrophe phase, acute malnutrition above 30 per cent among children, and deaths from hunger above two per 10,000 people a day. The body's own data put the third criterion at 27 deaths a day across the strip.

The declaration is a projection as much as a description. The classification projects that famine will reach Deir al-Balah by the end of September and Khan Younis in October if the current restrictions on food entry continue, and it assumes that the entry points stay as they are.

Israel's government rejected the finding and said the data came from organisations that were hostile to it. Its military said it had allowed more trucks in through August, and the aid agencies said the convoys that entered were looted or turned back at the crossings.

The word famine has a legal meaning that matters to donors and to courts. A confirmed famine triggers obligations under the genocide convention and the laws of war, and it gives the organisations that made the finding a status that governments have to answer in public.

The numbers behind the finding are the ones that aid workers have been reporting for months. About 1.5 million people are in need of food assistance, the bakeries that remain are working at a fifth of capacity, and the price of flour in the north has risen eightfold since March."""
},
{
"slug": "the-white-house-moves-to-remove-a-fed-governor",
"title": "The White House moves to remove a Fed governor",
"date": "2025-08-26T23:50:00+08:00",
"cat": "economy",
"description": "The president said he would dismiss Lisa Cook over mortgage documents, the first attempt to remove a sitting governor in the Fed's history, and she sued rather than resign.",
"body": """The president announced on 25 August that he would remove Lisa Cook from the Federal Reserve's board of governors, citing allegations that she had misstated her residence on mortgage documents. The action is the first attempt by a president to dismiss a governor in the institution's 112-year history.

Cook had been appointed in 2022 and her term runs to 2038. She said through her lawyers that she would not resign and that the allegations were a pretext, and she filed a suit on 28 August asking a court to declare the dismissal unlawful.

The legal question is the statute's phrase about cause. The Federal Reserve Act allows a president to remove a governor for cause, and no president has tested what the phrase covers, which is why the case is being treated as a constitutional question about the independence of the central bank.

The mortgage allegation came from a filing by an administration official and was referred to the justice department, and the inspector general of the Federal Housing Finance Agency opened a review. Cook's own account is that the second property was a vacation home and that the paperwork was prepared by a broker.

Markets moved in the way that a market moves when it prices a political risk rather than an economic one. The two-year yield fell 10 basis points on the day and the ten-year fell 5, and the dollar weakened against the euro, which is what traders do when they expect easier policy.

The board's other members have said nothing in public, and the chairman has said only that the institution's independence is protected by law. The Senate has no role in a removal, which is why the courts are the only forum where the question can be answered."""
},
{
"slug": "a-thai-court-removes-the-prime-minister-and-the-coalition-regroups",
"title": "A Thai court removes the prime minister and the coalition regroups",
"date": "2025-08-29T23:30:00+08:00",
"cat": "news",
"description": "The Constitutional Court ruled six to three that Paetongtarn Shinawatra had breached the ethics rules, ending a government that had lasted less than a year and opening a contest over the next premier.",
"body": """The Constitutional Court ruled on 29 August by six votes to three that Paetongtarn Shinawatra had breached the constitution's ethics rules in her handling of the border dispute with Cambodia. The ruling removed her from office with immediate effect, and her cabinet fell with her.

The judgment rests on the recording of her call with Hun Sen and on her description of a Thai army commander as an opponent. The court held that a prime minister who puts a foreign leader's interests above the armed forces' has failed the standard that the office requires.

The coalition now has to nominate a replacement from its parties' lists, and the largest partner has begun to negotiate. Its candidate is a veteran of three previous governments, and the arithmetic of the 322-seat coalition means that his nomination needs the consent of the party that has lost the most from the dispute.

The court's finding has a longer reach than one government. It is the fifth removal of a prime minister by the same court since 2008, and each one has followed a petition by senators or by defeated parties rather than a general election.

The economy enters the contest in poor condition. Growth has been revised down to 1.8 per cent for the year, household debt is at 89 per cent of output, and the 19 per cent tariff that Washington granted in August applies to exports that were already losing share.

The border dispute has not been settled either. The ceasefire of 28 July holds along most of the line, and the two armies have withdrawn from two of the four contested points, with the temple itself still garrisoned on both sides."""
},
]
run(POSTS)
