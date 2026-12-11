#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-09-03T22:00:00+08:00",
"slug": "a-tapped-pipeline-kills-thirty-seven-in-rivers-state",
"title": "A tapped pipeline kills thirty-seven in Rivers State",
"cat": "World",
"description": "At least 37 people died on 3 September after breathing petrol vapour while siphoning fuel from an illegally tapped pipeline in Rivers State, Nigeria, the latest of the accidents that the Delta's theft has produced.",
"body": """At least 37 people died in Rivers State on 3 September after they inhaled the vapour of petrol while siphoning fuel from a pipeline that had been tapped illegally, and the local police said the toll could rise. The group had been working at the site in the evening, the container they were filling overflowed, and the vapour that accumulated in the hollow where they stood killed them before the fire did.

The practice is the one the Delta's economy has been organised around. The gangs tap the trunk lines that run from the wells to the terminals, they refine the stolen crude in the camps in the creeks, and the product is sold along the roads to the towns. A tap that is opened by hand on a pressurised line is the cheapest refinery in the country, and it is worked by the people who have no other employment.

The deaths are the ones that the record has been counting for two decades. The pipeline explosions at Abule-Ado, at Ijegun and at Jesse killed in the hundreds, the artisanal refining has poisoned the creeks, and the life expectancy in the communities near the flow stations is among the lowest in the country. A vapour that is invisible and heavier than the air is the hazard that the people who work these sites understand least.

The enforcement is the half that the state has been failing at. The pipelines are guarded by the contracts that the communities themselves supply, the Joint Task Force has been raiding the camps, and the prosecutions have reached the financiers rarely. A trade that employs thousands in a region with no formal jobs is one where the raids move the camps and the trade continues.

The oil company's response was the statement of the day. The operator confirmed that the line had been breached, it shut the flow while the fire was put out, and it said the spill had been contained to the right of way. A spill that is contained on paper is one that the groundwater will be carrying for years, and the community's water is drawn from the shallow wells.

What the incident says about the subsidy is the part the federal government will not want to argue. The petrol price was liberalised in 2023, the smuggling to the neighbours has grown since, and the difference between the pump price and the border price is the margin that the tappers are chasing. A line that is tapped because the price gap is wide is one where the deaths are a function of the subsidy's arithmetic.""",
},
{
"date": "2026-09-03T22:00:00+08:00",
"slug": "a-new-offensive-opens-in-yemen",
"title": "A new offensive opens in Yemen",
"cat": "World",
"description": "Fighting resumed across Yemen on 3 September as the Houthi forces opened an offensive that within weeks had brought the approaches to the Bab al-Mandab under their guns and drawn the Gulf states into urgent consultations.",
"body": """Fighting resumed across Yemen on 3 September as the Houthi forces opened an offensive that within weeks had brought the approaches to the Bab al-Mandab under their guns. The movement's units moved on the positions that the government holds along the coast, the drones and the missiles struck the rear areas, and the first reports from the front described the towns changing hands within days.

The geography is what makes the campaign matter beyond the country. The strait at the mouth of the Red Sea carries a tenth of the world's oil trade in ordinary years, the shipping has been rerouted round the Cape since 2024, and the insurance for the passage has been priced as a war risk. A gun that covers the channel is a gun that sets the price of the freight between Asia and Europe.

The Gulf states are the ones the offensive has been aimed at politically. The Houthis fired on the Saudi oil facilities in the first week, the kingdom's airlines suspended the flights to the south, and the Saudi, Turkish and Pakistani chiefs of staff held urgent talks on the conflict at the end of the month. A movement that can attack the refineries from the coast is one that the Gulf has to answer, and the answer is what the talks were about.

The Yemeni government is the party that the offensive has been dismantling. Its forces in the south have been paid irregularly, the units are divided between the factions of the 2018 split, and the front lines that held in 2025 were manned by the men who had not been rotated for a year. A defence that depends on the salaries is one that the offensive tests at the payday.

The humanitarian file is the one that will absorb the consequences. The camps in Marib and Aden hold the displaced from three wars, the food programme has been cutting the rations because of the funding, and the roads the convoys use run through the districts the front has moved into. A displacement that is counted in the hundreds of thousands is one that the agencies can describe but not house.

What the offensive does to the negotiations is the closing question. The talks with the Saudis had been inching towards the prisoner exchanges and the partial reopening of the ports, and the mediators expected another round in the autumn. A movement that takes ground while it talks is one that has decided the battlefield sets the terms of the table.""",
},
{
"date": "2026-09-06T22:00:00+08:00",
"slug": "the-afd-wins-saxony-anhalt-with-forty-three-point-eight",
"title": "The AfD wins Saxony-Anhalt with forty-three point eight",
"cat": "World",
"description": "The Alternative für Deutschland took 43.8 per cent in the Saxony-Anhalt state election on 6 September and 39 of the 83 seats in the Landtag, the best result for a far-right party in a German election since 1945.",
"body": """The Alternative für Deutschland took 43.8 per cent of the vote in Saxony-Anhalt on 6 September and 39 of the 83 seats in the Landtag, the best result that a far-right party has recorded in a German election since 1945. The Christian Democrats fell to the low twenties, the Social Democrats lost a third of their support, and the turnout rose against the national trend.

The state is the one where the party's base has been deepest. Saxony-Anhalt is the small Land of the chemical belt and the depopulated villages, it was the first state where the AfD entered a parliament in 2016, and its result then was 24 per cent. A party that doubles in a decade in a state of 2 million is one that has become the local default.

The arithmetic that the result produces is the uncomfortable part. The party holds 39 seats and the others hold 44, so the coalitions that the federal parties have been practising cannot reach a majority without the party, and the party cannot reach one without them. A chamber in that shape is one where a minority government or a grand coalition of the losers is the only formal option.

The national effect is the one the election was held against. The federal coalition has been polling in the twenties, the migration debate has been running since the summer, and the party's eastern branches have been the most radical in the country. A state result is the test that the federal parties will read as a forecast, and the forecast they will read is that the eastern states are gone.

The intelligence file is the part the institutions will have to settle. The state's domestic intelligence service has classified the party's youth wing as extremist, the surveillance has been contested in the courts, and a party that wins an election is one whose classification becomes a political question. A service that watches the largest party in a parliament is one that the next government will test.

What the result does to the firewall is the thing the other parties will debate through the autumn. The Christian Democrats have ruled out a coalition with the party at the federal level, the state's chapter has been less absolute, and the voters who moved to the party were the ones who had voted for the others for thirty years. A firewall that holds while a third of the electorate is behind it is one that is being asked to hold a shape rather than a line.""",
},
{
"date": "2026-09-06T22:00:00+08:00",
"slug": "a-prime-air-jet-leaves-the-runway-in-miami",
"title": "A Prime Air jet leaves the runway in Miami",
"cat": "World",
"description": "A Boeing 767 operated for Prime Air left the runway at Miami International Airport on 6 September, killing five people and injuring five, and closing one of the airport's runways for the day.",
"body": """A Boeing 767 operated for Prime Air left the runway at Miami International Airport on 6 September, killing five people and injuring five, and the airport closed the runway while the investigators worked. The aircraft was on the landing roll when it went off the paved surface, the wreckage came to rest beyond the runway end, and the fire that followed was put out by the airport's crews within the hour.

The operator is the cargo arm that the retailer built. Prime Air flies the converted 767 freighters between the hubs, its network has been growing by the year, and the flights are contracted to the carriers that hold the certificates. A freighter that goes off a runway is one where the question of the crew and the ground staff is the one the reports will answer.

The airport is the one that the region's traffic depends on. Miami is the busiest gateway for the freight between the United States and Latin America, its runways are long and the summer storms are the reason the crews train for the wet surface. A landing in the thunderstorm season is the operation that the reports of the last decade have been written about.

The record is the part that the regulators will look at. The type has been in service for forty years, the conversions have been done by the specialist houses, and the accident rate for the freighter operations has fallen since the crew rules were tightened. A runway excursion is the kind of accident that the data has been collecting without a public argument.

The airline economics is the context the incident will be read in. The cargo yields have been falling since the peak of 2021, the integrators have been shifting the volume to the road and the rail, and the aircraft that were ordered in the boom have been arriving into a softer market. A fleet that is being grown in a downturn is one where the safety investment competes with the utilisation.

What the airport does with the runway is the practical question of the week. The closed strip is the one the long-haul departures use, the diversions added an hour to the schedules, and the cargo ramps were backed up by the evening. A single accident at a single runway is one that the network feels within a day.""",
},
{
"date": "2026-09-07T22:00:00+08:00",
"slug": "a-road-bridge-joins-north-korea-to-russia",
"title": "A road bridge joins North Korea to Russia",
"cat": "World",
"description": "The Yakov Novichenko bridge opened on 7 September as the first road crossing between North Korea and Russia, giving the two states a link for lorries and military traffic that the railway alone could not carry.",
"body": """The Yakov Novichenko bridge opened on 7 September as the first road crossing between North Korea and Russia, and the two governments held the ceremony on the Tumen river. The span runs beside the railway bridge that has been the only land link since the war, and the lorries and the buses will use it in both directions.

The name is the one the Russians chose for the occasion. Yakov Novichenko was the Soviet soldier who covered a grenade with his body in the liberation of the region in 1945, and the memorial that stands near the crossing has carried his name for decades. A bridge named after a soldier of the last war is one that the ceremony was framing as a memory rather than a contract.

The logistics is the reason the crossing exists. The railway bridge has a single track and the gauge change at the border, the containers have to be transshipped, and the volume that the two states have been moving since 2024 has exceeded the line's capacity. A road that takes the lorries directly is one that doubles the throughput without laying a second track.

The traffic that has been moving is the one the governments do not describe in detail. The shells and the rockets have been shipped from the North to the Russian front, the fuel and the food have gone the other way, and the satellite images of the border warehouses have been published by the think tanks monthly. A road bridge is the part of that trade that the cameras will now see at the checkpoint.

The alliance is the frame that the neighbours will read the bridge in. The two states signed the treaty of partnership in 2024, the clause on the mutual assistance was written in the language of the alliance, and the North has sent the engineering units to the Russian region since the autumn. A crossing that can carry the lorries is one that the treaty's logistics chapter was written for.

What the bridge means for the sanctions is the question the capitals will argue. The resolutions prohibit the arms trade with the North, the road is a customs post like any other, and the enforcement depends on the inspections that the Russian side conducts. A border point that the two states control jointly is one where the inspections are the policy.""",
},
]

if __name__ == "__main__":
    run(POSTS)
