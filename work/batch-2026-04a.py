#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-04-01T22:00:00+08:00",
"slug": "a-hantavirus-outbreak-turns-a-cruise-ship-into-a-ward",
"title": "A hantavirus outbreak turns a cruise ship into a ward",
"cat": "health",
"description": "Twelve confirmed cases and one suspected were counted aboard the expedition vessel MV Hondius, three patients died, and the tracing reached passengers who had already flown home to nine countries.",
"body": """Twelve confirmed cases of hantavirus and one suspected case were counted aboard the expedition ship MV Hondius by the first week of April, and three of the patients had died. The vessel was held at its berth while the health authorities worked through the passenger list, and the people who had already flown home were being contacted in nine countries.

The virus is carried by rodents and the strain that spreads between people is the one from the southern Andes. Its incubation runs from one to six weeks, which is the property that made the ship's passenger list the most important document in the investigation. Someone who boarded in one port and left the vessel in another had already been infectious for days before the fever appeared, and the cabins that share a ventilation duct are the kind of closed space in which a respiratory route does its work.

The chronology is still being assembled. The ship's doctor treated a passenger for fever and muscle pain at the end of March, and the hospital that received the patient ran the panel that identified the virus. The patient was evacuated, two more followed within days, and the ship's operator cancelled the remaining itinerary and asked the ports on it to prepare for a vessel that would not be disembarking anyone.

The response has been coordinated through the international health regulations. The operator notified the flag state, the flag state notified the world health organization, and the organisation's regional office began the work of finding the passengers who had left. That work is slow because the manifests are held by the operator and the contact details are often a booking agent's address, and because the people who are being sought have no reason to expect a call about a virus they have never heard of.

The setting is what makes the outbreak instructive. A cruise ship is a town with one hospital, a shared water system and a population that changes every two weeks, and the epidemics of the last two decades have used it as a laboratory. The Diamond Princess in 2020 showed how fast a respiratory virus moves through cabins, and the same arithmetic applies here with a slower clock and a smaller denominator.

The case count has held at 13, which is the number that the tracing has to explain. A rodent-borne virus that reaches a ship usually arrives with one infected passenger and stops there, and the fact that it did not stop is the finding that the epidemiological report will have to establish. The ship is still at its berth, the remaining crew are in quarantine, and the operator has said the next voyage is cancelled.""",
},
{
"date": "2026-04-01T23:00:00+08:00",
"slug": "india-counts-its-castes-for-the-first-time-since-1931",
"title": "India counts its castes for the first time since 1931",
"cat": "World",
"description": "The census that began on 1 April enumerates caste for the first time since the colonial count, and the question that the state has avoided for ninety years will now produce a number that every party wants.",
"body": """The house-listing phase of India's census began on 1 April, fifteen years after the last count, and it carries a question that the republic has not asked since 1931. The enumerators are recording caste alongside the usual schedule of household, housing and assets, and the count proper will follow next year with a reference date that the registrar has set for March.

The history of the question explains the delay. The colonial administration counted caste in every census from 1881 to 1931, and the numbers it produced became the basis of the quotas that the provinces introduced in the 1930s. After independence the census continued to collect some of the data but stopped publishing it, on the argument that a published count would harden the categories that the constitution had set out to abolish.

What changed the argument is the reservation system. Quotas in education and in public employment are fixed by the share of each group in the population, and the shares have been estimated from the 1931 tables and adjusted by extrapolation for ninety years. Every commission that has reviewed the system has asked for a fresh count, and the parties that represent the groups outside the quotas have made the demand their main electoral claim.

The mechanics are administrative and slow. About 340,000 enumerators are visiting households with a tablet and a schedule of 32 questions, and the caste field allows a free-text answer that will be coded afterwards against the official list. The coding is where the disputes will be, because the list has 1,200 entries and the answers will not match them, and every mismatch is a claim about which group a family belongs to.

The politics of the number are already being priced. A published count would show whether the groups that hold the quotas are a smaller share of the population than the 1931 tables suggest, which would favour the parties that want the system extended to new categories, or a larger share, which would favour the argument that the existing shares are too small. Both sides have said they will accept the count and both have begun to argue about the method.

The census also carries the questions that the states have been arguing about for a decade. It asks about the language spoken at home, about the year of birth of every member, and about the internet connection, and it will produce the first full picture of a population that has changed faster than any of the assumptions built into the plans that allocate seats and money.""",
},
{
"date": "2026-04-07T22:00:00+08:00",
"slug": "a-two-week-ceasefire-buys-time-in-a-war-nobody-has-named",
"title": "A two-week ceasefire buys time in a war nobody has named",
"cat": "World",
"description": "The United States and Iran agreed to a fortnight of quiet under Pakistani mediation, the first pause since the strikes began, and the talks that were meant to follow it opened in Islamabad and produced nothing.",
"body": """The United States and Iran agreed on 7 April to a ceasefire of two weeks, mediated by Pakistan, and the arrangement took effect the following morning. It was the first pause since the American and Israeli strikes on Iranian facilities began, and it was announced by the mediating government rather than by either of the parties.

The terms were narrow and they were verbal. Iran undertook not to target shipping in the strait, the American side undertook to stop the strikes, and both sides said the arrangement could be extended if the talks produced a framework. No text was published, no monitoring mechanism was described, and the only enforcement was the interest that each side had in the talks continuing.

The talks opened in Islamabad on 12 April with the delegations in separate rooms and the Pakistani foreign minister moving between them. They ended that day without an agreement, and the gap that closed them was the one that has closed every round since January, which is the programme and the sanctions. The American side wanted the stockpile of enriched uranium shipped out and the facilities opened to inspection, and the Iranian side wanted the oil sanctions lifted and the frozen reserves released before anything was dismantled.

The military position on the day of the ceasefire was worse for Iran than it had been in March. The strikes had taken out the air defence around three of the facilities, the nuclear sites at Natanz and Fordow had lost their power supply, and the government had confirmed that the enrichment halls were no longer operating. The American assessment, which leaked to the press in the same week, was that the programme had been set back by two to three years.

The economic position was worse for everyone. The strait had been closed to most tankers since February, the spot price of crude had reached 140 dollars, and the insurance rates for the hulls that still sailed had risen to a level at which the voyage is not worth taking. The pause on 7 April produced a fall in the futures price of about 6 per cent, and the physical market did not move at all.

What the fortnight bought was a calendar. The American president said the ceasefire would be extended if the talks were serious, the Iranian foreign minister said the talks could not succeed while the blockade continued, and the two-week clock became the thing that both governments were watching. The pause expired in the third week of April with the talks suspended and the strait still closed.""",
},
{
"date": "2026-04-07T23:00:00+08:00",
"slug": "to-lam-adds-the-presidency-to-the-party",
"title": "Tô Lâm adds the presidency to the party",
"cat": "World",
"description": "The National Assembly elected the general secretary as state president for a term to 2031, which restores the arrangement of two offices in one hand that Vietnam had abandoned in 2024.",
"body": """The National Assembly elected Tô Lâm as state president on 7 April, at the first session of its sixteenth term, and the term runs to 2031. He is already the general secretary of the party, and the vote restores the arrangement in which the two offices sit in one hand.

The arrangement has a history in Hanoi. The party's rules allow a general secretary to hold the presidency, and the practice for most of the past three decades was to separate them, with the presidency going to a senior figure who was not the party's first official. The congress of 2024 broke the pattern when it gave both to one man, and the assembly has now formalised it for the full term.

The vote was unanimous in the way that these votes are. The assembly's 500 deputies cast their ballots with the delegation's recommendation in front of them, and the result was announced within the hour. The presidency is largely ceremonial in the constitution and it becomes consequential when the office holder is also the party's chief, because the signature on treaties and the reception of foreign delegations is then the same hand that sets the policy.

The government that the new term will run is younger and more centralised. The congress in January replaced four of the five members of the standing board, and the assembly has approved a cabinet in which the ministries of finance and of public security are held by officials who came up through the party's anti-corruption machinery. The campaign that began in 2022 has closed 30 provincial administrations and removed three members of the politburo.

The economic file is the one the term will be judged on. Growth was 7.1 per cent last year, the exports of electronics and footwear reached a record, and the American tariff that was imposed in 2025 was settled at 20 per cent with a 40 per cent rate on goods that transship. The party's plan for the term targets 8 per cent growth and the completion of the high-speed rail line between Hanoi and Ho Chi Minh City by 2035.

The diplomatic calendar is full and it starts this month. The general secretary received the Chinese party chief in Hanoi in the autumn, the American president is expected in the region in the summer, and the assembly's session closed with a communiqué that named the South China Sea for the first time in three years. The presidency gives the office holder the seat at those tables, and the party gives him the instruction.""",
},
{
"date": "2026-04-08T22:00:00+08:00",
"slug": "ten-minutes-of-bombing-kills-more-than-three-hundred-in-lebanon",
"title": "Ten minutes of bombing kills more than three hundred in Lebanon",
"cat": "World",
"description": "Israeli aircraft struck Hezbollah positions across the south and the Bekaa in a single wave, the deadliest day in Lebanon since 2006, and the ceasefire that followed was negotiated while the rubble was still being searched.",
"body": """Israeli aircraft struck targets across southern Lebanon and the Bekaa valley on 8 April in a wave that the Lebanese health ministry said killed more than 300 people and injured about 1,200. The bombing lasted about ten minutes, it hit more than 60 towns in one afternoon, and the rescue teams worked through the night in the districts where the buildings had collapsed.

The targets were described by the Israeli military as the infrastructure of Hezbollah, including the launchers that had fired across the border in the preceding weeks, the warehouses, and the command posts that the organisation had rebuilt since the last war. The strikes also hit the bridges on the Litani and the roads that the ambulances use, which is the pattern that the human rights organisations have documented in every round since 2006.

The casualties were concentrated where the towns had not been emptied. The south has been partly evacuated since March, and the people who stayed are the ones who could not afford to leave, the elderly, the shepherds, and the families who had returned during the previous lull. The hospitals in Tyre and Nabatieh took the wounded until their generators ran short of fuel, and the Red Cross convoy that reached the border villages on the following morning found survivors who had been under the rubble for 14 hours.

The political consequence was immediate. The Lebanese government, which had been trying to keep the country out of the war, called the strikes a declaration and asked the mediating governments to stop them. Hezbollah's statement promised a response, and its fighters fired rockets at the settlements in the Galilee on the following day, which killed three people and wounded a dozen.

The ceasefire that ended the wave was negotiated in nine days. The American envoy worked with the Qataris and the Turks, the formula that emerged was a ten-day pause with a monitoring committee, and it took effect at dawn on 17 April. The bombing had achieved the military aim of the operation, which was to push the launchers out of range of the border, and it had produced the political aim as well, which was to make the Lebanese state accept a committee that it had refused in the spring.

The reckoning is now in the accounting. The reconstruction of the 4,000 buildings that were damaged will take about 1.8 billion dollars, the money that the Gulf states pledged after the last war has not been disbursed, and the government that has no budget for it is the same government that has to negotiate the next phase. The south will be rebuilt by the organisations that the war was meant to weaken.""",
},
]

if __name__ == "__main__":
    run(POSTS)
