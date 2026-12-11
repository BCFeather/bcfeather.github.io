#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-03-02T20:00:00+08:00",
"slug": "an-attack-on-villages-and-markets-kills-one-hundred-and-seventy",
"name": "An attack on villages and markets kills 170",
"title": "An attack on villages and markets kills 170",
"cat": "World",
"description": "An armed attack on homes and markets in South Sudan killed at least 170 people and wounded about 50 on 2 March, one of the deadliest single incidents since the civil war ended in 2018.",
"body": """An armed attack on the homes and the markets of a rural county in South Sudan killed at least 170 people and wounded about 50 on 2 March, one of the deadliest single incidents since the peace agreement of 2018. The assailants came at dawn on the motorcycles and the horses, the market was full for the weekly trade, and the county hospital received the wounded through the afternoon.

The motive is the one the local officials have given. The raid followed the dispute over the grazing and the water between the communities of the two states, the cattle camps have been moving south with the dry season, and the armed youth have been the instrument of the competition. A raid on a market is one that the economy of the county loses for a season.

The state is the part the peace has not reached. The unified army has been formed on paper, the presidential guard still answers to the two rival factions, and the elections that were due have been postponed twice. A peace agreement without the disarmament is one where the local militias keep the weapons.

The geography is what makes the response slow. The county sits four hours by road from the capital of the state, the rains have closed the tracks, and the helicopters of the mission arrived the next morning. A country the size of France with a thousand kilometres of the dirt roads is one where the help comes after the counting.

The mission is the one the government has asked to stay. The United Nations force has 17,000 peacekeepers, the mandate has been renewed under the pressure of the American administration, and the patrols have been reduced to the static bases. A mission without the patrols is one that the villages see on the map and not on the road.

The oil is the revenue the state lives on. The pipeline through the Sudan has been running below the capacity since the war there, the salaries of the soldiers have been late, and the currency has lost most of its value. A state whose budget rests on one pipeline is one where the violence is cheaper than the reform.

What the attack shows is the disarmament that has not been done. The communities have been arming since the 1990s, the civilian disarmament campaigns have collected a fraction of the rifles, and the cattle raids have continued through every peace. A country of the armed herders is one where the market is the target and the rifle is the capital.""",
},
{
"date": "2026-03-04T20:00:00+08:00",
"slug": "a-submarine-sinks-an-iranian-warship-in-the-indian-ocean",
"name": "A submarine sinks an Iranian warship",
"title": "A submarine sinks an Iranian warship",
"cat": "World",
"description": "A submarine of the United States Navy torpedoed the Iranian frigate IRIS Dena in the Indian Ocean on 4 March, and at least 87 of the crew died with dozens still missing.",
"body": """A submarine of the United States Navy torpedoed the Iranian frigate IRIS Dena in the Indian Ocean on 4 March, and at least 87 of the crew died with dozens still missing in the water. The ship was on the return passage from the exercises with the Russian navy, the attack came at night 300 kilometres off the coast, and the Indian navy sent the vessels that recovered the survivors.

The ship is the one the Iranian navy has been showing off. The Dena is a corvette of the class that the yards have built since 2010, it displaces 1,400 tonnes, and it has been the escort for the tankers in the Gulf of Aden. A warship of that size is one whose loss costs a trained crew rather than an hull.

The legality is the file the lawyers will open. The ship was outside the territorial waters, the two countries are at war since the strikes of the last week of February, and the attack on a naval vessel is the act that the law of the conflict permits. A submarine attack in the open sea is one that the neutral shipping in the ocean will be watching.

The Indian position is the delicate one. The coast guard and the navy rescued the Iranian sailors, the port of Kochi has received them, and the government has been asking the American side for the explanation while the refuelling agreement is under review. A rescue of the enemy of a partner is one that the neutrality of the Indian Ocean makes ordinary.

The oil route is the part the sinking changes. The tankers have been diverting east of the strait since the closure, the insurance for the hulls has been rewritten, and the naval escorts have been expanded to the shipping of the Indian Ocean. A war that reaches the ocean is one that the freight rates reflect within a week.

The signals are the ones the analysts read in the choice of the target. The Iranian navy has been the weaker of the two services, the strike hit the escort rather than the missile boats, and the message has been the reach rather than the destruction. A demonstration of the reach is one that the capitals negotiate around.

What the sinking shows is the war that has moved into the water. The Gulf has been closed to the insurers, the ocean is patrolled by the submarines, and the neutrality of the Indian Ocean has become the contested ground. A frigate on the seabed is one that the region will be measuring the escalation by.""",
},
{
"date": "2026-03-06T20:00:00+08:00",
"slug": "the-winter-paralympics-open-in-the-italian-alps",
"name": "The winter Paralympics open in the Italian Alps",
"title": "The winter Paralympics open in the Italian Alps",
"cat": "World",
"description": "The winter Paralympics opened in Milan and Cortina on 6 March and will run to the 15th with 600 athletes from 50 delegations competing in the six sports across the same venues as the Olympics.",
"body": """The winter Paralympics opened in Milan and Cortina on 6 March and will run to the 15th, with about 600 athletes from 50 delegations competing in the six sports on the same courses as the Olympics. The ceremony was held in the arena in Milan, the flame travelled from the San Siro on the relay, and the competition began the next morning at the Alpine centre in Cortina.

The classification is the part the sport has been refining. The athletes compete in the classes set by the degree of the impairment, the classes are reviewed by the medical panel at each Games, and the disputes over the placement have been the appeals that the federations hear in the evenings. A system of the classes is one where the fairness is the technical work.

The venues are the ones the Olympics built. The downhill runs at Cortina have been adapted with the guides and the chairs, the sliding track has the bobsleigh for the athletes with the vision impairment, and the ice halls in Milan have the para ice hockey. A Games that shares the facilities is one where the accessibility was designed rather than added.

The money is the constraint the sport has been living with. The broadcast rights have been the fraction of the Olympic ones, the national committees fund the teams from the grants, and the athletes have been paying for the equipment and the travel between the cycles. A Paralympics of 600 athletes is one that the budgets of the smaller nations barely reach.

The politics is the part the war has brought in. The Russian and the Belarusian athletes are the neutrals, the Iranian delegation withdrew after the strikes on the capital, and the Ukrainian team has been training in the camps in the west. A Games in the war year is one where the anthems are the disputed question.

The people are the ones the classification numbers hide. The athletes in the sitting classes have been the skiers of the last decade, the guides have been the former racers, and the coaches have been the volunteers of the clubs. A sport of the classes is one where the community is small enough to be a family.

What the fortnight shows is the slope that has been made accessible. The runs have been homologated for the chairs, the lifts have been adapted, and the resorts have been left with the equipment that the season will use. A Paralympics on the alpine courses is one that the resorts will be measuring the winter by.""",
},
{
"date": "2026-03-08T20:00:00+08:00",
"slug": "the-experts-name-mojtaba-khamenei-as-supreme-leader",
"name": "The experts name Mojtaba Khamenei as supreme leader",
"title": "The experts name Mojtaba Khamenei as supreme leader",
"cat": "World",
"description": "The Assembly of Experts chose Mojtaba Khamenei, the son of the killed leader, as the third Supreme Leader of Iran on 8 March with 59 votes of the 88 members.",
"body": """The Assembly of Experts chose Mojtaba Khamenei, the son of the leader killed in the strikes of 28 February, as the third Supreme Leader of Iran on 8 March with 59 votes of its 88 members. The session was held in the assembly's hall in Tehran, the ballot was counted in the morning, and the new leader was presented to the state television in the afternoon.

The office is the one the constitution gives the final word. The leader commands the armed forces and the judiciary, sets the direction of the foreign policy, and holds the power over the nuclear file, and the assembly has been the body that chooses him. An office of that reach is one where the succession is the whole political question.

The choice is the one the circles around the office favoured. The son has been the interlocutor of the Revolutionary Guards, he has been in the office of the leader since the 1990s, and he has never held an elected post. A leader chosen from the family is one that the republic's founding generation has left to the inheritance.

The legitimacy is the part the vote cannot settle. The turnout of the assembly was reported as complete, the reformist members have been excluded from the chamber since 2024, and the street has been quiet since the strikes. A succession during a war is one where the dissent has no place to speak.

The war is the frame the new leader inherits. The strait is closed, the strikes have continued on the missile sites, and the front with the Israeli air force has been the daily exchange. A leader who takes the office in the third week of a war is one whose first speech is the war's.

The nuclear file is the one the negotiations were about. The programme has been the reason for the strikes in the American argument, the inspectors have left, and the new leader has been the one who has called the bomb the insurance of the state. A programme in the hands of the war is one where the diplomacy restarts from the damage.

What the succession means for the region is the question the capitals will be reading. The office has passed twice before, in 1989 and in the strikes of this year, and both times the transition was the moment the system was tested. A third leader chosen in a war is one that the republic will be defining itself around.""",
},
{
"date": "2026-03-09T20:00:00+08:00",
"slug": "seguro-is-sworn-in-as-president-of-portugal",
"name": "Seguro is sworn in as president of Portugal",
"title": "Seguro is sworn in as president of Portugal",
"cat": "World",
"description": "António José Seguro was sworn in as the twenty-first president of Portugal on 9 March, after winning the election of February on a platform of the stability and the European commitment.",
"body": """António José Seguro was sworn in as the twenty-first president of Portugal on 9 March in the parliament in Lisbon, and the office passed from the outgoing president in the ceremony of the morning. The election in February gave him the majority in the first round, the campaign ran on the stability and the European commitment, and the new president took the residence in Belem the same day.

The office is the one the Portuguese system arms lightly. The president can dissolve the parliament, appoints the prime minister after the election, and holds the veto over the legislation that the government proposes, and the ceremonial role has grown with the crises since 2010. A president with the reserve power is one that the minority governments have been negotiating with.

The career is the one the voters knew. Seguro has been the secretary general of the Socialist Party, the member of the European Parliament, and the minister in the governments of the 2000s, and he left the party leadership after the internal defeat of 2015. A president with the party history is one that the Socialists have been claiming as their own.

The economy is the one the new term begins with. The growth has been the strongest in the euro area for three years, the tourism has recovered, and the housing costs have been the household complaint. A country of the low wages and the rising rents is one where the presidency is asked for the social voice.

The parliament is the part the stability depends on. The chamber has been without a majority since 2024, the government has been the minority, and the budget has been passed with the votes of the opposition on the case by case. A president who can dissolve is one that the government will be keeping content.

The Europe is the frame the campaign put around the office. The country has been the net beneficiary of the funds, the migration has been the file of the border agency, and the war in the east has been the security debate. A presidency of the small state is one where the European alignment is the first commitment.

What the term will test is the patience of the electorate. The wages have been rising slower than the rents, the young have been leaving for the north, and the coalition arithmetic has been fragile. A president sworn in on the stability is one that the instability will be measuring.""",
},
]

if __name__ == "__main__":
    run(POSTS)
