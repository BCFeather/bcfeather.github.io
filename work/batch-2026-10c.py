#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-10-29T22:00:00+08:00",
"slug": "a-rock-column-falls-in-cappadocia",
"name": "A rock column falls in Cappadocia",
"title": "A rock column falls in Cappadocia",
"cat": "World",
"description": "One of the fairy chimneys at Cappadocia collapsed on 29 October and killed three people and injured five, in a valley where the tuff columns draw two million visitors a year and the erosion is accelerating.",
"body": """One of the rock columns that the tourists call the fairy chimneys collapsed in the Cappadocia valley on 29 October and killed three people, with five more injured, and the rescue teams worked under the remaining pillars. The column came down in the afternoon in the valley near Goreme, the visitors were walking the path beneath it, and the gendarmerie closed the trail for the day.

The columns are the product of the geology the region sells. The tuff was laid down by the eruptions of the volcanoes, it has been carved by the wind and the rain since, and the caps of the harder basalt are what keep a pillar standing. A pillar that stands because a metre of basalt sits on the top of it is one that the rainfall removes from below.

The erosion is the part the scientists have been measuring. The valleys have been losing the columns at a rate the surveys put at a few each decade, the frost cycles have been lengthening with the warmer winters, and the foot traffic compacts the paths and the drainage. A landscape that is being worn from both ends is one where the collapse is a matter of when.

The tourism is the economy the valley depends on. Cappadocia draws the visitors from the cities and from abroad, the balloons fly at dawn over the same valleys, and the hotels are cut into the rock of the same formation. A region whose product is the erosion is one where the safety of the paths is the cost of the income.

The protection is the part the ministry has been slow with. The valleys are a world heritage site, the conservation plans have been written since 1985, and the enforcement has run through the municipalities that license the hotels and the balloon operators. A site that is listed and loved is one where the maintenance competes with the visitors.

What the collapse adds to the record is the part the guides will say. The columns have fallen before, the paths have been rerouted, and the visitors have been kept off the slopes that the engineers have marked. A rock that falls on a walking path is one that turns the geology into an accident report.""",
},
{
"date": "2026-10-31T22:00:00+08:00",
"slug": "ebola-in-the-east-passes-ten-thousand-cases",
"name": "Ebola in the east passes ten thousand cases",
"title": "Ebola in the east passes ten thousand cases",
"cat": "World",
"description": "The Ebola outbreak in the eastern Democratic Republic of the Congo passed 10,000 confirmed cases and 4,887 deaths by 25 October, and the health ministry said the response was short of the workers and the beds the outbreak needs.",
"body": """The Ebola outbreak in the eastern Democratic Republic of the Congo passed ten thousand confirmed cases in the last week of October, and the ministry's bulletin put the deaths at 4,887 of the 10,060 recorded to 25 October. The count has been climbing through the autumn in Ituri and the neighbouring provinces, and the treatment centres have been reporting the new admissions daily.

The outbreak is the one the region has been fighting since the summer. The first cases were confirmed in the health zones along the roads that the armed groups control, the contacts have been traced through the markets and the mining camps, and the burial teams have been the front line of the transmission. An outbreak in a war zone is one where the tracing is a security operation.

The response is the part the ministry says is short. The vaccination has been ring-fenced around the confirmed cases, the therapeutic units have fewer beds than the protocols require, and the community health workers have been unpaid for two months. A campaign that depends on the volunteers is one where the outbreak outruns the roster.

The security is the constraint the responders work under. The armed groups have attacked the health centres before, the staff have been kidnapped, and the convoys have needed the escorts from the peacekeepers who are leaving. A response that needs the escorts is one where the drawdown is a public health decision.

The funding is the second constraint. The donors have committed less than the appeal, the agencies have been borrowing the staff from the other outbreaks in the region, and the vaccine stock has been the reserve that the manufacturers keep for the emergencies. An outbreak of ten thousand cases is one that the reserve is not sized for.

What the count means for the region is the part the neighbours will watch. The trade routes cross into Uganda and the South Sudan, the markets of the border towns are the same markets, and the surveillance has been shared through the regional network since 2018. An outbreak that passes ten thousand cases is one that the border is already inside.""",
},
{
"date": "2026-10-20T22:00:00+08:00",
"slug": "the-commission-publishes-an-arctic-strategy-for-a-warming-sea",
"name": "The commission publishes an Arctic strategy for a warming sea",
"title": "The commission publishes an Arctic strategy for a warming sea",
"cat": "World",
"description": "The European Commission set out a new Arctic strategy on 20 October that ties the security of the northern routes to the minerals, the cables and the ports, and offers Greenland a direct fibre link to the continent.",
"body": """The European Commission set out a new Arctic strategy on 20 October and the high representative signed it with the member states' foreign ministers, four priorities carrying the document: security, climate, prosperity and the communities. The text ties the northern routes to the minerals, the cables and the ports, and it proposes a direct fibre connection between Greenland and Europe.

The security chapter is the one the war has written. The Russian icebreakers have been escorting the tankers along the northern route, the Chinese survey vessels have been mapping the shelf, and the cables that carry the European traffic have been the target of the incidents in the Baltic and the Norwegian Sea. A strategy that names the infrastructure is one that treats the Arctic as a corridor rather than a frontier.

The minerals are the part the industry will read. The rare earths at Kvanefjeld and the graphite of the Swedish and the Norwegian deposits have been the subject of the licensing, the European critical raw materials act has set the targets, and the Chinese and the American buyers have been competing for the offtake. A document that promises the permits is one the mining companies will measure against the calendar.

The cable is the concrete proposal in the text. The Greenland connect project has been discussed since 2021, the satellite programme IRIS has been funded for the government traffic, and the fibre would land on the island's west coast within three years. A cable that lands on Greenland is one that the Danish and the American bases will be sharing.

The communities are the chapter that the Arctic states will judge the strategy by. The Inuit organisations have asked for the co-management of the fisheries, the Danish and the Greenlandic governments have been negotiating the competences, and the Chinese interest in the ports has been the security file in Nuuk. A strategy that promises the communities the say is one that the capitals have heard before.

What the strategy does to the Russian position is the closing question. The northern route has been the Russian revenue since the sanctions closed the Baltic, the icebreaker fleet has been the monopoly of the state, and the European insurers have been the gate the cargo needs. A European policy that builds the alternative corridor is one that the northern route's economics will answer in a decade.""",
},
{
"date": "2026-10-23T22:00:00+08:00",
"slug": "helium-becomes-a-critical-material",
"name": "Helium becomes a critical material",
"title": "Helium becomes a critical material",
"cat": "World",
"description": "The American energy department designated helium a critical material on 23 October, citing the chipmaking and the cryogenics that have no substitute, and the refining capacity that the permits have been slow to expand.",
"body": """The American energy department designated helium a critical material on 23 October, under the authority of the energy act of 2020, and added it to the list that governs the supply chain reviews. The designation cites the chipmaking, the cryogenics and the medical imaging that depend on the gas, and the absence of a substitute in most of those uses.

The supply is the part the designation is about. The helium is extracted from a handful of gas fields, the American reserves at the federal site have been sold to the private operators since 1996, and the refining has been the bottleneck that the permits have kept narrow. A gas that is found in a few basins is one that the supply chain review treats as a strategic input.

The chip file is the demand the designation has been written around. The lithography and the cooling of the fabs need the helium at the purity the electronics require, the advanced packaging uses the gas in the atmosphere of the process, and the fabs have been signing the long-term contracts since the shortage of 2022. A material without a substitute is one that the fab's cost model cannot hedge.

The medical file is the second demand. The magnetic resonance scanners need the liquid helium for the magnets, the hospitals have been retrofitting the machines that recover the gas, and the shortage has raised the service contracts. A hospital that cannot cool a scanner is one where the critical material becomes a clinical question.

The policy instruments are the ones the designation unlocks. The department can fund the demonstration plants, the permits can be moved to the front of the queue, and the defence stockpile rules apply to the material. A listing of that kind is one that the mining companies read as the subsidy they have been asking for.

What the designation does to the market is the part the traders will watch. The price has been set by the auctions that the federal reserve held until 2024, the supply has been concentrated in the four producers, and the new plants take six years from the permit to the first delivery. A market of four sellers and a six-year lead time is one where the listing changes the politics rather than the tonnage.""",
},
]

if __name__ == "__main__":
    run(POSTS)
