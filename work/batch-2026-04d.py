#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-04-21T22:00:00+08:00",
"slug": "a-ceasefire-that-has-no-end-date",
"title": "A ceasefire that has no end date",
"cat": "World",
"description": "Washington extended the pause with Iran past the two weeks it had agreed, put the talks on a new footing in Pakistan, and kept the blockade in place, which is the part Tehran reads as a deadline.",
"body": """Washington extended the ceasefire with Iran past the two weeks that had been agreed, and it did so without naming an end date. The announcement came on 21 April from the president's account, phrased as a favour to the mediators, and it arrived hours before the earlier deadline expired.

The structure of the arrangement is the interesting part. A pause that has no end date is one that continues until somebody ends it, which puts the initiative with whichever side wants to resume. The Iranians had asked for an extension in writing and the Americans gave one verbally, and the two documents do not say the same thing about the conditions.

The talks have moved to Pakistan, which brokered the original two weeks on 7 April. The second round was convened in Islamabad with the foreign ministers of the two countries in separate rooms and the Pakistani army chief moving between them, and the agenda that the hosts published listed the strait, the sanctions and the uranium in that order.

What the extension does not cover is the blockade. The notice from the 13th that closed the Iranian ports to commercial traffic was left in force, the carriers were told it would stay, and the Iranians said again that a strait reopened under a blockade is a strait that is closed. The two sides have been operating on different definitions since the first day.

The domestic politics on each side pull in opposite directions. The American president needs the price of petrol below four dollars in the summer, which is the reason for the extension, and his opponents need a reason to say that he has been played by Tehran, which is the reason for the blockade. The Iranian government needs the sanctions lifted before the parliamentary elections in the autumn, and it cannot be seen to trade the waterway for them.

The fleet that is enforcing the blockade is the same fleet that fought in February. Two carriers are in the Arabian Sea, the escort group is at 11 ships, and the crews have been at sea since the middle of March. An open-ended pause means an open-ended deployment, and the navy has begun rotating squadrons earlier than its schedule allows.""",
},
{
"date": "2026-04-24T22:00:00+08:00",
"slug": "the-hunger-numbers-get-worse-while-the-strait-is-shut",
"title": "The hunger numbers get worse while the strait is shut",
"cat": "economy",
"description": "The agencies that count acute hunger added 14 million people to their tally this spring, and the fertiliser and fuel that the waterway carries are the reason the count keeps rising in countries that never see a tanker.",
"body": """The agencies that count acute hunger published their spring update on 24 April and added 14 million people to the tally, which now stands at 331 million in the 42 countries they survey. The report does not blame the war in the Gulf for all of it, and it does identify the cost of fuel and fertiliser as the mechanism that carries the war into places where no tanker has ever docked.

The chain is short and it is documented. Urea rose from 390 dollars a tonne in January to 690 in April, the ammonia that is its feedstock is made from gas that is priced off the same contracts as the crude, and the freight for a bag of it from the Gulf to Mombasa has tripled. A farmer in Malawi who buys fertiliser at planting pays about 40 per cent more than last season for the same harvest.

The cereal markets have adjusted in a way that hides the damage. Wheat futures are 6 per cent below their February level, because the harvest in the Black Sea region was good and because the importers have bought less, and the same is true of maize. The prices that the poor pay are the retail prices, and those have not fallen, because the millers and the transporters absorb the fuel cost and pass it on at the counter.

The food agencies have asked for 22 billion dollars for the year and have received 6.4 billion of it. The American contribution was cut in the budget that passed in March, the European share has been redirected to the reconstruction of Ukraine, and the Gulf states, which had been the fastest-growing donors, have their own budgets to defend. The gap is the largest the agencies have reported.

What the strait adds is the second half of the year. The planting season in the Horn of Africa begins in June, the fertiliser for it must be ordered in May, and the credit that the cooperatives use to buy it is priced against a benchmark that has moved 300 basis points since January. A harvest that is 20 per cent smaller in a country where 30 per cent of the children are already stunted is the arithmetic the report is trying to put in front of the donors.

The report's own recommendation is the one nobody has adopted. It asks the belligerents to exempt food, fertiliser and fuel from the blockade, which is a narrower carve-out than the one the Iranians want and a wider one than the Americans have offered. The next review is in July, after the planting, and the numbers in it will be the first test of whether the exemption was granted.""",
},
{
"date": "2026-04-24T22:00:00+08:00",
"slug": "obstacles-on-the-road-that-lead-nowhere",
"title": "Obstacles on the road that lead nowhere",
"cat": "World",
"description": "The barriers that Israeli troops have put across the West Bank roads have doubled in number this spring, and the villages behind them are cut off from clinics, from work and from the olive groves that pay for both.",
"body": """The barriers that Israeli troops have placed across the roads of the occupied West Bank have doubled in number since the beginning of the year, according to the count that the humanitarian office published on 24 April. The figures record 908 obstacles, of which 70 are gates that open twice a day and 44 are mounds of earth that never open.

The effect is measured in minutes that turn into hours. A journey from a village south of Hebron to the hospital in the city takes 25 minutes on the main road and three hours on the track that the villagers use when the barrier is shut, and the ambulances have recorded 41 delays this year that ended with a patient arriving too late to be treated.

The economic damage is the one the villagers describe first. The olive harvest is the income of the families in the hill villages, it happens in October over four weeks, and the gates that the army closes for the duration determine whether the groves can be reached at all. The association of the olive growers has estimated that a quarter of the trees were not picked last season.

The settlements behind the barriers have their own logic. The roads that the army closes are the ones that pass the outposts that were built without authorisation, the soldiers say the barriers are there to prevent attacks, and the attacks have continued, which is the argument each side makes with the same evidence. The army's own figures record 27 Israelis killed in the West Bank and East Jerusalem since October 2023.

The legal frame is the one the international court set out in its opinion of 2024. The court held that the settlements and the associated infrastructure are contrary to the fourth convention, that the occupation must end, and that the obligations fall on the power that holds the territory. The barriers are infrastructure in that sense, and the states that fund the Palestinian authority have not acted on the opinion.

The money is where the pressure would have to come. The Palestinian authority pays the salaries of 30,000 employees with the revenue that Israel collects on its behalf, the clearance has been withheld for months at a time, and the authority has borrowed from the banks to keep the payments going. The barriers cost the economy an estimated 1.4 billion dollars a year, which is 9 per cent of the output that the territory would otherwise produce.""",
},
{
"date": "2026-04-06T22:00:00+08:00",
"slug": "artemis-ii-sets-a-distance-record-on-the-way-home",
"title": "Artemis II sets a distance record on the way home",
"cat": "Science",
"description": "The crew of four passed 407,000 kilometres from Earth on the return leg, further than any human has been, and the heat shield that carried them back was the part the engineers had worried about.",
"body": """The crew of Artemis II passed 407,000 kilometres from Earth on the return leg of its flight, which is further than any human being has travelled, and the four astronauts splashed down in the Pacific on 6 April after a mission of nine days. The figure was confirmed by the tracking network once the spacecraft had separated from its upper stage.

The distance is a byproduct of the trajectory and not of a decision. The free-return path that the mission flew takes the spacecraft around the far side of the Moon and brings it back without a burn, and the loop that it traces reaches further out when the launch window is early in the month. The previous record of 400,171 kilometres was set by Apollo 13 in 1970, on a path that was improvised after an explosion.

The part of the flight that the engineers watched was the re-entry. The capsule came back at 2,500 degrees Celsius on the surface of its shield, the shield is the same ablative design that flew on the uncrewed test in 2022, and the analysis of that flight had found charred material inside the layer that the team could not explain. The agency rebuilt the shield's manufacture and flew this mission with the instrumented version.

The life-support record is the one that matters for the next flight. The crew ran the carbon dioxide scrubbers for nine days, the water recovery system returned 98 per cent of the condensate, and the four astronauts slept through the transit without the sleep aids that the earlier missions relied on. The data go to the contractors that are building the habitat for the lunar surface.

The political context has changed since the mission was planned. The programme has been restructured twice in three years, the lunar landing has slipped to 2028, and the administration that inherited the schedule has kept the crewed flights and cut the science that was going to fly with them. The agency's administrator said the mission proved the architecture and did not promise a date for the next one.

The science that was done on the way is modest and it is real. The crew photographed the Moon's far side at a resolution that the orbiters cannot reach, took radiation readings inside the capsule for the whole flight, and deployed two cubesats that will map the plasma environment. The samples are of the pictures, which the geologists will compare with the orbital data for a year.""",
},
]

if __name__ == "__main__":
    run(POSTS)
