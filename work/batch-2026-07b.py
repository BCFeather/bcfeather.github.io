#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-07-20T22:00:00+08:00",
"slug": "sao-tome-keeps-the-president-it-had",
"title": "São Tomé keeps the president it had",
"cat": "World",
"description": "Carlos Vila Nova won the presidential election of São Tomé and Príncipe on 19 July with 55.94 per cent of the vote, a second term for a president whose first one was spent arguing with the assembly.",
"body": """Carlos Vila Nova won the presidential election of São Tomé and Príncipe on 19 July with 55.94 per cent of the vote, which gives the incumbent a second five-year term on an archipelago of about 220,000 people. The commission published the count on the night, the challenger conceded in the morning, and the observers described the polling as orderly.

The country's politics have been a long argument between the presidency and the assembly. The two offices have been held by different parties for most of the past decade, the governments have been changed by motions in the chamber, and the constitution gives the president the power to dissolve the assembly and to appoint the prime minister after the elections. A president who is re-elected while the assembly is held by the opposition is a president whose term begins with the same deadlock.

The economy of the islands is small, island-shaped and dependent. São Tomé imports nearly all of its fuel and its food, the revenue comes from cocoa and from the aid that the donors release when the budget is in order, and the currency is pegged to the euro through an arrangement that the central bank has kept for a decade. A state with those numbers is a state where the election is about which of the two offices controls the aid negotiations.

The oil that was expected to change the country has not. The blocks in the joint development zone with Nigeria were licensed in the 2000s, the exploration found gas rather than the volumes that the early surveys suggested, and the production that was going to finance the budget has not started. A country whose fiscal plan rested on a resource that did not arrive is a country whose politics is about the aid and the cocoa price.

The campaign was fought on the cost of living and on the electricity. The tariffs have risen with the fuel, the state's utility has been running the generators on imported diesel, and the households in the capital have had scheduled cuts in the dry season. A challenger who promised a renegotiation of the power contract and an incumbent who promised the donors' programme is a contest that the voters settled on continuity.

What the second term will be judged on is the budget and the assembly. The president has five years to appoint a government that can pass a budget, the opposition has the seats to block one, and the donors have said the next tranche depends on a programme that the two offices sign together. A re-elected president with a hostile chamber is a president whose mandate is a negotiation from the first week.""",
},
{
"date": "2026-07-21T22:00:00+08:00",
"slug": "moldova-replaces-a-prime-minister-in-three-weeks",
"title": "Moldova replaces a prime minister in three weeks",
"cat": "World",
"description": "The Moldovan prime minister resigned on 3 July and the parliament elected Vasile Tofan as his successor on 21 July, in a change that the governing party made without an election and in the middle of the country's energy talks.",
"body": """The Moldovan prime minister resigned on 3 July, the governing party nominated a successor within the week, and the parliament elected Vasile Tofan as prime minister on 21 July. The gap of three weeks was filled by a caretaker government that kept the ministries running, and the new cabinet was confirmed with the votes that the governing coalition holds.

The resignation was not a defeat at the polls. The party that has governed since 2021 has kept its majority, the president who leads it has kept the office, and the change was presented as a rotation after a term in which the government managed the energy crisis and the accession process. A prime minister who leaves without an election leaves because the party has decided that the next phase needs another manager.

The energy file is the reason the timing matters. Moldova has been buying gas on the European market since the Russian supply was cut, it has been importing electricity from the neighbouring grid, and the tariff that the households pay has been the most contested number in the budget. A government that changes in July changes before the winter contracts are signed, and the contracts are the ones that decide the tariff.

The accession process is the other half of the job. The European Union opened the negotiations in 2024, the commission's screening has been running through the chapters, and the reforms that it requires are the ones that the justice ministry and the anti-corruption bodies have been slow to deliver. A new prime minister inherits a file where the laws are passed and the institutions are the bottleneck.

The political arithmetic inside the coalition is what the commentators have been reading. The governing party has been losing support to the populist movements in the polls, the local elections of 2025 cost it the mayoralties in the smaller towns, and the presidency has been the office that holds the coalition together. A party that replaces its prime minister while its polling falls is a party that is trying to change the subject.

What the change does to the war next door is the question that the partners will ask. Moldova has taken in the largest number of Ukrainian refugees per head in the region, its territory has been used for the transit that the sanctions monitor, and the Russian pressure on the separatist region of Transnistria has continued. A small state that changes its government in that neighbourhood is a small state whose stability the chancelleries watch.""",
},
{
"date": "2026-07-27T22:00:00+08:00",
"slug": "chad-leaves-the-court-that-tries-the-worst",
"title": "Chad leaves the court that tries the worst",
"cat": "World",
"description": "Chad notified its withdrawal from the Rome Statute on 27 July, with the departure taking effect in July 2027, which removes from the International Criminal Court a state whose army has been fighting in three theatres.",
"body": """Chad notified the United Nations on 27 July that it was withdrawing from the Rome Statute, and the withdrawal becomes effective a year later, in July 2027, which is the timetable that the statute sets. The government gave no detailed reason beyond the sovereignty that every withdrawal statement cites, and the court's presidency said it regretted a decision taken by a state that had referred cases to it.

The court's work in the region is the context that makes the timing notable. The prosecutor has been investigating the war in the Sudanese Darfur region and the conflict in the Sahel, the cases have included the militias that operate across the Chadian border, and Chad has been the base from which the French and the regional forces have worked. A state that leaves the statute removes the legal channel that the court uses to reach the individuals on its territory.

The army that the government is defending is the reason the sovereignty argument has weight. Chadian troops have been fighting the insurgency in the Lake Chad basin, they have been deployed in the Sahel with the regional force, and they have been the backbone of the mission in Mali until the French withdrawal. A government whose army is in three theatres at once is a government that does not want a prosecutor reading its operations.

The precedent is the one that the other African states will weigh. South Africa and Burundi have threatened withdrawal and then stayed, the Gambia reversed a notification after a change of government, and the African Union has been pressing for a broader immunity for the peace operations. A withdrawal by a state in the middle of a war is the kind of signal that the court's constituency fears more than the loss of a member.

The practical effect is small at first and it is not zero. The court can continue the cases that it has opened, the cooperation requests that Chad has been answering will lapse in 2027, and the suspects who are Chadian nationals will be outside the reach of the warrants after that date. A state that leaves the statute does not close the file, and it does close the file's door.

What the withdrawal says about the court's standing is the larger question. The court has lost the trust of the governments that it has investigated, the African states have been the majority of its members and the majority of its cases, and the funding that the assembly approves has been flat for five years. A court that its own members leave is a court whose legitimacy is being decided in the capitals rather than in the chamber.""",
},
{
"date": "2026-07-28T22:00:00+08:00",
"slug": "kumamoto-counts-a-shallow-shock",
"title": "Kumamoto counts a shallow shock",
"cat": "World",
"description": "A magnitude 7.1 earthquake struck Kumamoto prefecture on 28 July, killing 34 people and injuring several hundred, in a region that has been rebuilding since the shocks of 2016.",
"body": """A magnitude 7.1 earthquake struck Kumamoto prefecture on Kyushu on 28 July, killing 34 people and injuring several hundred, and the meteorological agency recorded the shaking across the island. The epicentre was inland and shallow, the trains between Fukuoka and Kagoshima were stopped, and the prefecture asked for the self-defence forces to help with the search.

The region is the one that has been here before. The earthquakes of April 2016 killed 50 people, they brought down the castle walls and the houses of the old town, and the reconstruction that followed took five years and produced a stricter building code for the wooden houses. A shock of the same size ten years later is a test of whether the code was applied and whether the retrofits were finished.

The damage that the reports described is the pattern of a shallow inland event. The houses that collapsed were the older ones in the villages, the slopes that had been cut for the roads gave way, and the water mains broke in the towns where the pipes had not been replaced since the 1970s. A magnitude of 7.1 at a depth of a few kilometres is a shock whose damage is decided by the construction rather than by the energy.

The response is the part that Japan has industrialised. The agency issued the tsunami advisory within minutes, the prefecture opened the shelters in the schools, and the utilities sent the crews that restored the power to the hospitals first. A country that runs this sequence four times a decade is a country whose casualty count is decided by the first hour.

The economy of the prefecture is the other cost. Kumamoto makes the semiconductors and the car parts that the assembly plants in the north depend on, the plants stopped for the inspection, and the supply chain that runs from the port of Moji to the factories of Fukuoka is the one that the customers watch. A quake that stops a plant for a week is a quake that arrives in the invoice of a factory in another country.

What the shock adds to the national debate is the state of the building stock. Japan has been revising the code since 2011, the municipalities have been subsidising the retrofits of the wooden houses, and the progress has been slowest in the villages where the owners are old and the money is short. A prefecture that loses 34 people in houses that could have been strengthened is a prefecture that will be asked why.""",
},
{
"date": "2026-07-30T22:00:00+08:00",
"slug": "ceuta-sees-a-thousand-arrivals-in-a-week",
"title": "Ceuta sees more than a thousand arrivals in a week",
"cat": "World",
"description": "More than 1,500 people crossed from Morocco into the Spanish enclave of Ceuta in the last days of July, the army was deployed and the government blamed the networks that have been pushing the groups across the breakwater.",
"body": """More than 1,500 people entered the Spanish enclave of Ceuta from Morocco in the final days of July, several hundred of them on 30 July alone, and the government deployed the army to the perimeter while the police registered the new arrivals. The crossings were made along the breakwater and on the beaches, and the Moroccan authorities said they had intercepted other groups before they reached the water.

The enclave is the geography that produces the event. Ceuta sits on the African side of the strait, it is Spanish territory with a border that is a fence and a breakwater, and it has been the route of the migrants who cannot reach the mainland by boat. A city of 85,000 people that absorbs 1,500 arrivals in a week is a city whose reception centres fill in days.

The push is the part that the two governments describe differently. The Spanish government has blamed the trafficking networks that sell the crossing and the Moroccan police that it says allowed the groups through, and the Moroccan government has said it was a wave that its own forces could not stop. A border that is a few kilometres of breakwater is a border that is policed by the same units that the two states have been cooperating with for a decade.

The political reaction in Spain is the one that the enclave's parties have been preparing for. The conservative opposition has demanded a state of emergency and the closing of the reception centres, the government has said the arrivals will be distributed to the mainland and to the other regions, and the enclave's own assembly has asked for the money to expand the shelters. A wave of arrivals in the summer is a wave that arrives when the parliament is in recess and the cameras are few.

The European dimension is the one the agreements are about. Spain and Morocco have had a readmission arrangement since 1992, the European Union's migration pact requires the frontier states to register the arrivals within days, and the funds that the commission released for the Canaries and for Ceuta are the ones the government has been spending. A route that shifts from the Atlantic to the strait is a route that shifts the money with it.

What the crossings show is the durability of the pressure behind them. The push factors in the Sahel and in the Maghreb have not changed, the smuggling networks have adapted to every fence that has been built, and the two governments whose cooperation contained the traffic are the ones now blaming each other. A week that puts 1,500 people in an enclave is a week that the next fence will be designed against.""",
},
{
"date": "2026-07-31T22:00:00+08:00",
"slug": "a-bus-goes-over-the-edge-in-boumerdes",
"title": "A bus goes over the edge in Boumerdès",
"cat": "World",
"description": "A coach travelling from Sétif to Algiers left the road and fell into a ravine at El Karma on 31 July, killing 27 people and injuring 42, in the latest of a series of road accidents on Algeria's mountain routes.",
"body": """A coach travelling from Sétif to Algiers left the road at El Karma in the province of Boumerdès on 31 July and fell into a ravine, killing 27 people and injuring 42. The civil protection service reached the wreck with the ropes and the ladders, the gendarmerie closed the road for the recovery, and the injured were taken to the hospitals of Boumerdès and of Algiers.

The road is the part of the country that the accident maps point to. The highway that runs from the high plateau to the coast crosses the Atlas in a series of passes, the coach route is the one that the passengers who cannot afford the train use, and the barriers on the outer edge are missing at the sections that the maintenance has not reached. A ravine beside a mountain bend is the place where the coaches in Algeria go over.

The vehicle and the driver are the two things the inquiry will examine. The coaches on the intercity routes have been replaced since the 2010s with the models that the Turkish and the Chinese manufacturers sell, the inspection regime is the responsibility of the transport ministry, and the drivers work the long shifts that the fares require. A coach that leaves the road in daylight is a coach whose brakes or whose driver are the explanation.

The road safety numbers are the context that the government has been trying to change. Algeria records thousands of deaths a year, the toll rose with the number of the vehicles that the subsidies and the credit made affordable, and the national road safety agency has been running the campaigns and the speed cameras since 2017. A country with a young vehicle fleet and an old road network is a country whose toll is decided by the geometry.

The political reaction was immediate and it was local. The president sent his condolences, the transport minister travelled to the site, and the province's assembly announced the closure of the road pending the inspection. A tragedy on a mountain road in July is the kind of event that produces a promise of barriers and a new sign, and the promises are made every summer.

What the passengers' families will ask is the question the inquiry is designed to answer. The coach left Sétif in the morning, the route is seven hours, and the passengers were the students, the traders and the people going to the hospitals in the capital. A single vehicle and a single bend is a small event that the country counts by the hundred, and the count is the reason the barriers are promised.""",
},
]

if __name__ == "__main__":
    run(POSTS)
