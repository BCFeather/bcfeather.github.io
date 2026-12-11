#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-05-01T22:00:00+08:00",
"slug": "abu-dhabi-leaves-the-quota-room-after-sixty-years",
"title": "Abu Dhabi leaves the quota room after sixty years",
"cat": "economy",
"description": "The Emirates left OPEC and OPEC+ on 1 May with 4.85 million barrels a day of capacity and a quota of about 3.5, and it chose a week when the strait was shut so that the exit would cost the market nothing.",
"body": """The Emirates left the Organisation of Petroleum Exporting Countries and the wider OPEC+ arrangement on 1 May, ending a membership that began in 1967 and making it the second Gulf state to walk out in seven years. The decision was announced on 28 April, three days before it took effect, and it had been prepared for about three years according to the president's diplomatic adviser.

The arithmetic explains most of it. Abu Dhabi National Oil Company has spent 150 billion dollars on upstream expansion over the past decade, its capacity reached 4.85 million barrels a day at the start of the year, and the company plans to reach 5 million by 2027. The quota that the alliance assigned it was about 3.5 million, which left more than a million barrels a day of idle capacity behind the taps.

The timing was chosen with care. The strait has been closed since February, the pipelines that reach the port of Fujairah carry only part of the volume that the Gulf terminals used to load, and a producer that cannot ship its oil cannot disturb a market by promising more of it. Announcing the exit in a week of blockade, the energy minister said, would hold the damage to the price and to the partners to a minimum.

The relationship with Riyadh had been deteriorating for years. The two quarrelled in public in 2021 over the baselines that set each country's quota, the Emirates leaked its intention to leave to the press in November 2024 and the price fell 5 per cent in a day, and the differences now run through Yemen, Sudan and the policy towards Iran. Leaving the alliance is the economic half of a dispute that has been political for a while.

The oil market's reaction was muted and its structure changed. The seven remaining members of the voluntary group met on 3 May and raised their June allowance by 188,000 barrels a day, a figure that one bank calculated as the old increment minus the share the Emirates would have taken. The alliance still coordinates, and it now does so without the producer that had the most room to grow.

The consequences will arrive with the reopening of the waterway. A producer with spare capacity and no quota is a producer that will use the capacity, and the consultants who model the market put the additional barrels at 1.2 million a day within two years. The alliance's cohesion was the main support under the price for a decade, and the member that left took a piece of it with it.""",
},
{
"date": "2026-05-01T22:00:00+08:00",
"slug": "fifty-three-african-countries-enter-china-duty-free",
"title": "Fifty-three African countries enter China duty free",
"cat": "economy",
"description": "China began charging no tariff on imports from every African state that recognises it, and the first cargo through the gate was 24 tonnes of South African apples that cleared after midnight.",
"body": """China began admitting goods from 53 African countries with no tariff on 1 May, a measure that the government describes as the first unilateral and complete arrangement of its kind offered by a major economy. The first consignment to clear under it was 24 tonnes of South African apples that arrived at a port in the south after midnight.

The list of products that have come through in the three weeks since is the argument the policy makes. Kenyan avocados, Egyptian oranges, Moroccan gypsum, Nigerian bone granules, South African wine and the pharmaceutical inputs that a Chinese generic maker buys from a plant in Cape Town have all entered at zero. The customs administration upgraded the green channel for African food and agricultural goods in the same week.

The arrangement is unilateral, which means that the African exporters do not have to reciprocate and that China can withdraw the treatment without negotiating. It covers the states that maintain diplomatic relations with Beijing, and the government has been explicit that the 53 are those that do. The Taiwanese ally in the south of the continent is not on the list.

The economics are small at the start and large in the direction they point. African exports to China were worth about 30 billion dollars last year, most of it minerals and crude, and the agricultural share was under a tenth. Removing the tariff does not remove the phytosanitary rules, the shipping cost or the cold chain, and those are the constraints that the exporters name first.

The politics are the part that the African Union has welcomed in public. Its chair said the decision had come at the right moment and thanked the Chinese president for what he called a fraternal gesture, and the presidents of South Africa, Kenya, Sierra Leone and Seychelles issued statements in the same week. The European Union's own tariff regime for the poorest countries has been in place since 2001, and it has never covered a continent this completely.

The reciprocal file is the one to watch. Beijing has said it will negotiate partnership agreements on development with each of the 53, which is the instrument that would make the tariff permanent rather than a policy of the current government. The first of those agreements is being drafted with a country in East Africa, and the text will show whether the zero tariff is a gift or the opening of a bargain.""",
},
{
"date": "2026-05-03T22:00:00+08:00",
"slug": "beijing-blocks-the-sanctions-on-its-refineries",
"title": "Beijing blocks the sanctions on its refineries",
"cat": "economy",
"description": "The commerce ministry used its blocking regulation for the first time, ordering Chinese firms to ignore American penalties on refineries that buy Iranian crude and giving them the right to sue anyone who complies.",
"body": """The commerce ministry issued a blocking order on 3 May that forbids Chinese companies to comply with American sanctions on a group of refineries, the first use of the regulation since it was published five years ago. The order names the measures, names the firms they hit, and gives any Chinese entity that suffers a loss the right to sue the party that caused it.

The instrument works by declaring a foreign measure to be an improper extraterritorial application of another state's law. Once a measure is blocked, Chinese firms may not obey it, must report any demand to comply to the ministry within 30 days, and may recover damages in a Chinese court from the person who terminated a contract in order to comply. The regulation sat unused through five years of secondary sanctions on shipping and on banks.

The target is the trade that has grown since the strait closed. The refineries in the north east have been buying Iranian crude at a discount for a decade, the terminals that receive it have been designated by the American treasury one by one, and the latest list added the buyers rather than the sellers. A refinery that is designated loses its access to the dollar system, and the blocking order tells it to keep buying.

The legal effect outside China is close to nothing. An American designation binds American persons wherever they are and it does not bind a Chinese refinery, and the treasury has said it will apply the measures to any bank that clears the payments. The blocking order cannot stop that, and it can make the choice inside China explicit, which is what the ministry wants.

The commercial effect is the one the refiners will weigh. A buyer that can be paid in yuan through a bank in the border city, that sells its petrol to the domestic market and that never touches a dollar correspondent has little to lose from a designation. A buyer that exports its products or borrows from a foreign bank has a great deal to lose, and the order does not change the calculation.

The message is aimed at the third parties. The order was published in the week that the treasury's envoy was in the region asking the banks to stop clearing the trade, and its text is addressed to any organisation or individual in China that has been asked to act on the foreign measures. The next round of designations will show whether the banks treat the blocking order as a shield or as a warning.""",
},
{
"date": "2026-05-05T22:00:00+08:00",
"slug": "a-grid-strike-lands-before-the-ceasefire-does",
"title": "A grid strike lands before the ceasefire does",
"cat": "World",
"description": "Russia hit the Ukrainian power system with drones and missiles in the first week of May, hours before the truce that the Americans had proposed was due to be discussed, and the repair crews began work under an alert.",
"body": """Russian forces struck the Ukrainian electricity system with drones and missiles on 5 May, in the hours before the ceasefire that the American side had proposed was due to be discussed. The air force reported waves of drones approaching from the east and the south, and the grid operator ordered emergency cuts in seven regions.

The pattern is the one that has been repeated each spring. The attacks target the substations that connect the nuclear plants to the network rather than the plants themselves, the transformers that take months to replace, and the gas that fires the district heating boilers. A campaign that begins in the shoulder season is a campaign aimed at the winter that follows.

The ceasefire proposal is a separate file and it has its own timetable. The American team has put a 30-day truce on the table, with a monitoring mission and a freeze along the line of contact, and the Russian side has said it will discuss it once the "root causes" are addressed, which is the formula it has used since the spring. The strike on the grid was read in Kyiv as an answer sent in advance.

The energy system's condition is the variable that decides how much the strike matters. Three of the nine nuclear units are down for scheduled maintenance, the import of electricity from the European network is at its seasonal low, and the gas storage that the country filled last autumn is at about a third. The repairs on the destroyed capacity have been running since 2022 and the spare transformers are the bottleneck.

The diplomatic track has moved to a second front. The Europeans have linked the truce to the next tranche of the reconstruction fund, the Americans have linked it to the minerals agreement that was signed in April, and the Ukrainians have linked it to the air defence that they have asked for since January. Each of the three conditions has a different counterpart across the table.

The timing of the strike is the part that the analysts read as a signal. An attack that lands in the week of a proposal is meant to be seen, and its target is the capacity that a ceasefire would leave the government responsible for repairing. The truce, if it comes, will begin with a grid that is weaker than it was when the proposal was written.""",
},
{
"date": "2026-05-08T22:00:00+08:00",
"slug": "the-emirates-shoot-down-missiles-over-the-strait",
"title": "The Emirates shoot down missiles over the strait",
"cat": "World",
"description": "Iranian missiles aimed at the Gulf states were intercepted over Emirati territory in the second week of May, and the exchange of fire that followed was the first since the pause was extended without a date.",
"body": """Emirati air defences intercepted Iranian missiles in the second week of May, and the exchange of fire that followed between American and Iranian forces in the strait was the first since the pause was extended without an end date. The defence ministry said the intercepts took place over the territory and over the water, and it named no casualties.

The target of the salvo is the part the Gulf states are watching. The missiles were aimed at the bases that host the American aircraft and at the ports that load the crude, which are the two assets that the Emirates have spent a decade building and the two that a war with Iran would put at risk. The interception was the first time the Emirati systems had been used against an Iranian missile in this conflict.

The American response came within hours and it was limited to the water. The destroyers that enforce the blockade fired at the launch sites on the Iranian coast, the Iranian navy fired back at a warship that had come within range, and the two sides described the exchange as a skirmish rather than a resumption of the war. Each of the three statements used a different word for the same 12 hours.

The pause survived the exchange on paper. The American side said the ceasefire was not over, the Iranians said they had responded to a violation of the blockade, and the mediators in Islamabad postponed the third round without cancelling it. A pause that both parties describe as intact after an exchange of missiles is a pause with a very wide definition.

The Gulf's own calculation has changed with the salvo. The Emirates had just left the oil alliance and had bet on the Fujairah terminal as the route that the blockade cannot touch, and an Iranian missile aimed at the coast puts that bet on the same footing as the strait. The foreign minister said the country would defend its infrastructure and would not be drawn into a war that is not its own.

The insurance market moved first. The war risk premium for the Gulf calls rose by a third in a day, three of the tanker owners that had returned in April withdrew their vessels for the summer, and the charter rates for the routes to Asia jumped. The physical market for the crude that the Gulf states can still load has now separated from the paper market entirely.""",
},
{
"date": "2026-05-11T22:00:00+08:00",
"slug": "aramco-earns-a-quarter-more-on-a-war-premium",
"title": "Aramco earns a quarter more on a war premium",
"cat": "economy",
"description": "The Saudi company reported a 25 per cent rise in quarterly profit, most of it from the price of the crude it could still ship, and it kept the dividend that its budget depends on unchanged.",
"body": """Saudi Aramco reported a 25 per cent rise in profit for the first quarter on 11 May, the increase coming almost entirely from the price of the barrels that the company could still load. The state spends against that dividend, and the company kept it unchanged.

The volumes tell the story behind the price. The company's exports run through the terminals at Ras Tanura and through the pipeline to the Red Sea, and the first of those loads into the strait. The war premium lifted the realised price by about a fifth, and the barrels that could not be lifted were stored or left in the ground, so the revenue grew while the volume fell.

The cost side has moved the other way. The insurance on each cargo has risen by a factor of four since February, the company has had to reroute a share of its sales through the Red Sea and around the Cape, and the fuel that it burns in its own operations is bought at the price it sells. The margin is wider and the logistics are worse.

The dividend is the reason the number matters to Riyadh. The government takes the bulk of the payout and it has budgeted against it at a price that the fund's own documents put near 90 dollars a barrel, and the war premium has covered the gap that the budget would otherwise have shown. The company's gearing has fallen and its capital spending is at the top of the range it guided to in March.

The investment plans answered the question the market had been asking. The company said it would keep the expansion of the gas system on schedule, that the petrochemical project on the Gulf coast would proceed, and that it had no plans to cut the dividend in order to fund either. The message to the rating agencies was that the war is a cash event and not a solvency one.

The windfall has a limit written into it. Every producer in the Gulf is earning the premium while the strait is closed, the customers are drawing on the stocks that they built in the spring, and the reopening that the Iranians keep announcing would take the price back to the level of January within a week. Aramco's quarter was the best argument the alliance had for keeping the quota system, and the alliance lost a member on the same day the results were prepared.""",
},
{
"date": "2026-05-13T22:00:00+08:00",
"slug": "a-hundred-and-twelve-states-back-the-hormuz-draft",
"title": "A hundred and twelve states back the Hormuz draft",
"cat": "World",
"description": "Bahrain and the United States tabled a second resolution on the strait and collected two thirds of the General Assembly as co-sponsors, while the two vetoes that killed the first draft signal what they will do again.",
"body": """Bahrain and the United States tabled a second draft resolution on the strait on 13 May and collected 112 co-sponsors, which is two thirds of the 193 member states and the widest support any text on this file has drawn. The text demands freedom of navigation, an end to the attacks on the Gulf states, and a stop to the mining and to the tolls that Iran has imposed on shipping.

The list of sponsors is the political content. Qatar, Saudi Arabia and Kuwait joined Bahrain and the United States as the core, and India, Japan, South Korea, Kenya, Argentina and most of the European Union signed as well. The Al Jazeera correspondent in New York said the list ran to three full pages, a detail that the Bahraini mission repeated to every journalist who asked.

The first draft failed on 7 April. It received 11 votes in favour, two against and two abstentions, and the vetoes of China and Russia blocked it after it had been narrowed to encourage only defensive coordination such as escorting merchant ships. The two explained their votes by saying the text did not address the origin of the war, which they described as the unauthorised strikes of February.

The earlier resolution is the legal floor that this draft builds on. Resolution 2817 of 11 March was adopted by 13 votes to none with China and Russia abstaining, it condemned the attacks on seven neighbours, and it held that obstructing transit through the strait is itself a threat to the peace. Its 135 co-sponsors were the largest number ever recorded for a Council text.

The Iranian answer was sent before the vote was even scheduled. The mission in New York called the draft biased and politically motivated, the deputy foreign minister said the sponsors wanted a surrender rather than a settlement, and the government restated the three conditions that any deal must meet. Those are compensation for the war, an end to the naval blockade, and a ceasefire on every front including Lebanon.

The votes that matter are still in the Council and not in the list. No date has been set for the vote, the two members that vetoed in April have signalled reservations, and the sponsors have said they will bring it to the floor only when they are sure of nine votes and no veto. The traffic that the text is about has fallen by four fifths since February, and more than 1,500 ships are waiting at anchor for a resolution that will not move them.""",
},
{
"date": "2026-05-14T22:00:00+08:00",
"slug": "two-leaders-define-a-stable-relationship-and-a-red-line",
"title": "Two leaders define a stable relationship and a red line",
"cat": "World",
"description": "The American president's state visit to Beijing produced a new name for the relationship, a list of files to cooperate on, and a warning from the Chinese side that Taiwan handled badly would push the two countries towards collision.",
"body": """The American president arrived in Beijing on 14 May for a state visit and left with a phrase that both governments have since used: a constructive and strategically stable relationship. The two leaders agreed to work on trade, on diplomacy, on agriculture and on tourism, and they agreed that the differences in technology and in security would be managed rather than resolved.

The Chinese side put the Taiwan question at the centre of the talks. The president said the issue is the most important in the relationship, that handling it well keeps the relationship steady, and that handling it badly would bring the two countries into collision and push the whole relationship into a dangerous place. He added that independence and peace across the water cannot coexist.

The visit was the first of three meetings between the two men this year. The second was held in Washington in September and the third in Shenzhen in November, on the margins of the Asia-Pacific summit, and the sequence is the one the Chinese commentary now presents as a mechanism for managing the risk rather than a series of separate events.

The economic files that were signed are the ones that the two systems could agree on. The purchases of American agricultural goods were resumed on a schedule, the tourist visas were restored to the volume of 2019, and a working group on the export controls was created without a mandate to lift any of them. The tariffs that were imposed in the spring were left in place and the two sides agreed to review them in the autumn.

The strategic context was the war in the Gulf and it entered every conversation. The Americans wanted the Chinese to use their purchases of Iranian crude as leverage, the Chinese wanted the Americans to lift the secondary sanctions that hit their own refineries, and the communiqué that was published mentioned neither. The two governments said they would keep the channels open, which is the formula they use when they have agreed to differ.

The visit closed with an invitation and a warning in the same paragraph. The American president said the relationship was the most important in the world and that he had been treated well, and the Chinese president said that the two countries must not let a single issue derail the whole. The officials who briefed afterwards described the meeting as an anchor, and the anchor was cast in a year when the water was rough.""",
},
]

if __name__ == "__main__":
    run(POSTS)
