#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-09-08T22:00:00+08:00",
"slug": "london-calls-settler-violence-ethnic-cleansing",
"name": "London calls settler violence ethnic cleansing",
"title": "London calls settler violence ethnic cleansing",
"cat": "World",
"description": "The British foreign secretary described the actions of Israeli settlers in the occupied West Bank as ethnic cleansing on 8 September and announced sanctions, and Israel responded by closing its consulate in Jerusalem.",
"body": """The British foreign secretary described the actions of Israeli settlers in the occupied West Bank as ethnic cleansing on 8 September and announced a package of sanctions against the individuals and the entities involved. The Israeli foreign minister answered within hours by ordering the closure of the British consulate in Jerusalem, and the two governments recalled their ambassadors for consultations.

The wording is the part that changed the file. The Foreign Office has used the language of the settler violence for a decade, the phrase ethnic cleansing has been used by the United Nations' rapporteurs and by the Palestinian organisations, and the British minister put it in an official statement. A government that adopts the term is one that has moved from the description of the incidents to the description of the policy.

The sanctions are the ones that the Europeans have been building. The list covers the settler organisations, the outposts that the law does not recognise, and the ministers who have been advancing the annexation, and the measures freeze the assets and bar the entry. A list that names the ministers is one that the Israeli government has to answer at the cabinet level.

The consulate is the oldest British post in the region. It has served as the consulate-general for the Palestinians in Jerusalem since the mandate, it issues the documents and handles the visas, and it has been the channel for the contacts with the Palestinian Authority. A closure that removes it is one that the Palestinians will experience as a service and the diplomats as a signal.

The timing is the one the campaign season produced. The British government has been under pressure from its own members since the summer, the recognition of the Palestinian state was announced in 2025, and the party's conference was two weeks away. A statement that lands before the conference is one that the leadership has decided to own.

The legal exposure is what the ministers will be asked about next. The International Court of Justice's opinion on the occupation, the arrest warrants against the Israeli ministers, and the review of the arms licences have all moved in the past year. A government that uses the term ethnic cleansing is one whose lawyers will be asked whether the obligations follow.""",
},
{
"date": "2026-09-20T22:00:00+08:00",
"slug": "the-largest-drone-attack-of-the-war-reaches-moscow",
"name": "The largest drone attack of the war reaches Moscow",
"title": "The largest drone attack of the war reaches Moscow",
"cat": "World",
"description": "Ukraine sent its largest drone attack of the war towards Moscow on 20 September, and the Russian defence ministry said it had destroyed most of the aircraft while the airports closed for the night.",
"body": """Ukraine sent its largest drone attack of the war towards Moscow on 20 September, and the Russian defence ministry said it had destroyed the aircraft over several regions while the capital's airports closed for the night. The city's mayor reported the debris in three districts, the emergency services attended the roofs, and the flights resumed in the morning.

The scale is the part that the numbers describe. The Russian side counts the drones it says it has intercepted, the Ukrainian side counts the ones it launched, and the gap between the two numbers is the part of the war that neither publishes. A raid that reaches the capital in that number is one that the air defence has been reorganised for.

The target set is the one the campaign has settled into. The refineries, the depots and the logistics hubs have been struck through the summer, the export terminals on the Black Sea have been hit repeatedly, and the fuel shortage has been showing in the retail prices. A drone that flies a thousand kilometres is one that the war has made cheap enough to send in the hundreds.

The Moscow angle is the political one. The capital has been the least exposed city of the war, the airports have closed for the drone alerts dozens of times, and the residents have learned the routine of the shelter in the metro. An attack of this size is one that the state media reports as an interruption of the schedule.

The Russian answer has been the strikes on the Ukrainian grid. The missiles and the drones have been aimed at the power stations since the autumn, the schedules of the blackouts have been published by the utilities, and the winter is the season the campaign targets. A war that exchanges the capital's airports for the cities' heating is one where each side is choosing the civilian system the other needs most.

What the raid shows about the production is the part the analysts will keep. The long-range drones are assembled in the workshops that the volunteers run, the components arrive through the supply chains that the smuggling has built, and the monthly output has been rising since 2024. A weapon that is made in a garage and flown to the capital is one that the defence industry cannot interdict at the source.""",
},
{
"date": "2026-09-20T22:00:00+08:00",
"slug": "washington-signs-a-security-deal-for-greenland",
"title": "Washington signs a security deal for Greenland",
"cat": "World",
"description": "The United States signed a security agreement with Greenland and Denmark on 22 September that provides for two American bases on the island, and the Danish government described the terms as a framework for the Arctic rather than a sale.",
"body": """The United States signed a security agreement with Greenland and Denmark in New York on 22 September that provides for two American bases on the island, and the Danish government described the terms as a framework for the Arctic. The signing took place during the United Nations' high-level week, and the Greenlandic government was a party to the text in its own right.

The bases are the ones the island has hosted before. The airfield at Thule has been American since the war, the space force has been using it for the radars and the tracking, and the new agreement adds a second site on the east coast with the port and the runway. A base on the east coast is one that covers the approaches the northern routes are opening.

The politics of the island is the part that makes the agreement unusual. Greenland has had a government of its own since 2009, the independence parties won the election in 2025, and the prime minister has said the minerals and the ports are not for sale. A treaty that the Greenlandic cabinet signed is one that the independence movement can sell as a recognition of the island's standing.

The Arctic is the theatre the agreement is about. The northern sea route has been opening for longer each summer, the Russian and the Chinese vessels have been using it, and the ice that remains is the cover the submarines need. A base on the east coast is one that watches the strait that the route passes through.

The Danish side is the one that has been managing the alliance's awkwardness. Copenhagen has been buying the Arctic patrol vessels and the drones, it has been arguing with the Americans about the surveillance of the island's interior, and the intelligence cooperation has been reviewed by the parliament. A deal that puts the American bases on a treaty footing is one that settles the legal question the Thule arrangement left open.

What the agreement does to the mineral file is the part the mining companies will read. The rare earths at Kvanefjeld and the uranium have been the subject of the bans and the reviews, the Chinese bids have been excluded on the security grounds, and the American export bank has been financing the surveys. A base agreement that arrives with the surveys is one where the security and the minerals are the same negotiation.""",
},
{
"date": "2026-09-23T22:00:00+08:00",
"slug": "a-chinese-state-visit-arrives-in-washington",
"name": "A Chinese state visit arrives in Washington",
"title": "A Chinese state visit arrives in Washington",
"cat": "World",
"description": "Xi Jinping arrived in Washington on 23 September for the first Chinese state visit in a decade, and both governments described the talks as a chance for the two countries to act as responsible powers on trade and on the wars.",
"body": """Xi Jinping arrived in Washington on 23 September for the first Chinese state visit in almost a decade, and the two governments described the talks as a chance for the two countries to act as responsible powers. The visit ran through the United Nations' high-level week, the delegations met at the White House and at the treasury, and the joint statement that followed ran to the trade and the export controls.

The agenda is the one the markets have been pricing. The tariffs that were suspended last year are due to be reviewed in the spring, the export controls on the advanced chips have been extended twice, and the Chinese side has been asking for the removal of the entity list. A visit at that moment is one where each delegation brought a list.

The wars are the part that the communique handled carefully. The Chinese side has been the largest buyer of the Russian crude and the Iranian oil, the American side has been asking for the pressure on both, and the language that came out was about the de-escalation and the shipping. A mediator that trades with both belligerents is one whose leverage the host has to describe in the abstract.

The technology file is the one that the visit did not settle. The rare earths, the gallium and the graphite have been subject to the export licences, the American bill on the chip subsidies has been paying the fabs to onshore, and the two systems have been separating since 2019. A meeting that produces the talks and not the deal is one that the companies will read as a pause.

The domestic politics on both sides is what limits the room. The American campaign season has been running since the summer, the Chinese party's plenum is due in the autumn, and the congressional hawks have already published their objections. A state visit is the form that both governments use when they need the appearance of the channel without the substance of the bargain.

What the visit leaves behind is the working group. The two sides agreed to a regular dialogue on the export controls and to a hotline between the customs agencies, and the next round is set for the winter. A framework of that kind is one that survives the visits, and the visits are the part that the press covers.""",
},
{
"date": "2026-09-23T22:00:00+08:00",
"slug": "a-series-of-mass-shootings-kills-more-than-twenty-five",
"name": "A series of mass shootings kills more than twenty-five",
"title": "A series of mass shootings kills more than twenty-five",
"cat": "World",
"description": "Two shootings in South Africa within a week killed at least 27 people, one of them at a house in the Eastern Cape where eleven were killed, and the police said the cases were being investigated as organised crime.",
"body": """Two shootings in South Africa within a week killed at least 27 people, one of them at a house where eleven were killed, and the police said the cases were being investigated as organised crime. The first attack came on the night of 23 September, the second followed on the 27th, and the survivors described the men arriving in the vehicles and shooting without a demand.

The pattern is the one the police have been recording for years. The country's murder rate has been above forty per thousand for a decade, the killings have clustered around the taxi associations and the extortion rackets, and the firearms that circulate in the townships come from the police's own stocks and from the border. A shooting at a house is the part of the market that the guns are hired for.

The extortion economy is the context of the second wave. The construction sites in the Cape have been paying the protection fees to the gangs, the spaza shops in the townships have been closed by the demands, and the cases that the police have opened have named the same families. A killing that follows a payment demand is one that the investigators treat as a debt.

The policing is the part the public will judge. The specialised units have been cut and rebuilt twice since 2018, the detective service has lost the experienced officers to the private sector, and the conviction rate for the murder cases has been under twenty per cent. A country with the murder rate and the clearance rate of South Africa is one where the courts are the bottleneck.

The political moment is the one the shootings arrived in. The coalition government has been in office for two years, the police minister has been under pressure over the station closures, and the local elections are due next year. A series of killings in an election cycle is one where the statistics become the campaign.

What the cases say about the region is the part the neighbours watch. The firearms move along the same routes as the stolen vehicles and the drugs, the Mozambican ports have been the entry point, and the regional police cooperation has been formal and slow. A gun that crosses three borders is one that the investigations have to cross as well.""",
},
]

if __name__ == "__main__":
    run(POSTS)
