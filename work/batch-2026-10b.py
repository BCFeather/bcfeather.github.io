#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-10-22T22:00:00+08:00",
"slug": "a-seven-point-quake-hits-baqing-county-at-night",
"name": "A seven-point quake hits Baqing county at night",
"title": "A seven-point quake hits Baqing county at night",
"cat": "World",
"description": "A magnitude 7.0 earthquake struck Baqing county in Nagqu prefecture, Tibet, at 22.33 on 22 October, cracking and collapsing the herders' houses in a sparsely populated district at the start of the winter.",
"body": """A magnitude 7.0 earthquake struck Baqing county in the Nagqu prefecture of Tibet at 22.33 on 22 October, and the reports from the district described the walls of the herders' houses cracked and the roofs down. The epicentre lay in the high pasture country where the settlements are the size of a hamlet, the shaking was felt in Lhasa and in the neighbouring prefectures, and the rescue teams were on the road before midnight.

The housing is the part that decides the toll. The county's families live in the single-storey houses of stone and mud brick that the winter pasture requires, the walls carry the roof without the reinforcement that the towns use, and the reconstruction programme of the last decade has reached only part of the county. A house built of the local stone is one that the code for the seismic zone has been written against.

The season is the constraint on the rescue. The altitude is above 4,000 metres, the night temperature has been below freezing since the beginning of the month, and the tracks that link the settlements to the county road are the dirt roads that the snow closes. A rescue at that altitude in October is one where the exposure is the second disaster.

The response is the one the state has been rehearsing since 2008. The prefecture's fire and rescue brigade moved first, the army's units from the Lhasa garrison followed, and the regional government opened the warehouses of tents and blankets. A system that moved within hours of the quake is one that the last decade of disasters has built.

The geology is the one the plateau has been recording. The collision of the Indian and the Eurasian plates has been raising the plateau by millimetres a year, the faults along the Bangong-Nujiang suture have produced the earthquakes of the past century, and the seismographs of the regional network have been dense since 2015. A quake of 7.0 at that depth is one that the network will have recorded in full.

What the county needs next is the winter. The tents, the stoves and the fodder for the herds have to reach the pastures before the passes close, the herds are the household's capital, and the reconstruction will run into the spring. A district that loses its houses in October is one where the year is decided by the relief that arrives in the next six weeks.""",
},
{
"date": "2026-10-23T22:00:00+08:00",
"slug": "an-eighteen-storey-building-collapses-in-nairobi",
"name": "An eighteen-storey building collapses in Nairobi",
"title": "An eighteen-storey building collapses in Nairobi",
"cat": "World",
"description": "An eighteen-storey building under construction in Nairobi collapsed on the afternoon of 23 October with the workers inside, and the search continued for days as the county and the national agencies argued over the permits.",
"body": """An eighteen-storey building under construction in Nairobi collapsed on the afternoon of 23 October with the workers still on the floors, and the search went on for days under the slabs. The structure came down in the middle of the shift, the dust cloud closed the road, and the first rescue teams arrived from the county's fire service and the Red Cross.

The site is the pattern that the city's Building Authority has been warning about. The plot is in the high-density ward where the approvals are granted at the county level, the plans were approved for the fewer floors than the frame reached, and the developer has been named in the earlier complaints. A building that passes the inspection on the paper is one where the concrete is poured at the pace of the sale.

The workers are the ones the collapse has been counted in. The sites employ the casual crews from the estates and from the upcountry towns, the scaffolding and the formwork are hired by the day, and the safety officers exist on the payroll rather than the floor. A crew that is paid by the square metre is one that the inspection has to protect.

The county and the national government are the two authorities the inquiry will have to separate. The approvals sit with the county, the standards with the national construction authority, and the two have been arguing about the high-rise boom since the devolution. A collapse of this size is one where each authority has an interest in the other's file.

The legal aftermath is the one the families will be waiting for. The compensation claims will go through the courts, the insurance on the site is unlikely to cover the deaths, and the developer's assets have already been the subject of the earlier suits. A site that is mortgaged to the bank is one where the families will be queuing behind the lender.

What the collapse does to the skyline is the part the investors will read. Nairobi has been building the towers along the Upper Hill and the Westlands since the oil boom of the last decade, the rents have been falling as the supply arrives, and the county has been issuing the approvals to the developers who finance the campaigns. A city that grows by the tower is one where the safety is the price of the skyline.""",
},
{
"date": "2026-10-25T22:00:00+08:00",
"slug": "lula-wins-a-second-runoff-and-a-fourth-term",
"name": "Lula wins a second runoff and a fourth term",
"title": "Lula wins a second runoff and a fourth term",
"cat": "World",
"description": "Luiz Inácio Lula da Silva won the second round of Brazil's presidential election on 25 October against Flávio Bolsonaro, and the victory returns him to an office he has held twice before.",
"body": """Luiz Inácio Lula da Silva won the second round of the Brazilian presidential election on 25 October against Flávio Bolsonaro, the son of the former president, and the result was confirmed by the electoral court that night. The vote went to the incumbent after a first round on 4 October in which the two candidates had qualified with the field split behind them.

The campaign was the one the country has been running since 2022. The incumbent campaigned on the minimum wage, the food prices and the credit programmes of the last government, the challenger on the security and the family, and the two camps inherited the electorate that the last election had polarised. A runoff between the incumbent and an heir is one where the name carries the vote.

The congress is the part that the result leaves balanced. The Liberal Party has advanced in the chamber with the 121 deputies and the 28 senators, the governing coalition has kept its bench, and the two-thirds needed for the constitutional amendments will depend on the centre. A president with a fourth term and a divided congress is one whose legislative programme is the negotiation.

The economy is the constraint the second term begins with. The central bank has held the rates at the highest level in a decade, the debt has been rising on the interest bill, and the fiscal framework has been questioned by the rating agencies. A government that has promised the spending is one whose first budget will be written with the bond market watching.

The foreign policy is the part that the region will read. Brazil has been chairing the climate process, the Amazon fund has been the instrument the Europeans have financed, and the trade agreement with the European Union has been waiting for the ratification. A fourth term is one where the diplomacy resumes the file it left in 2022.

What the result says about the country is the closing part. The election has been fought on the memory of the last administration, the judicial cases of its leader, and the institutions that the campaign tested. A country that returns the same man to the office for a fourth time is one where the political system has been choosing the known over the new.""",
},
{
"date": "2026-10-27T22:00:00+08:00",
"slug": "israel-votes-for-a-parliament-for-the-first-time-since-2023",
"name": "Israel votes for a parliament for the first time since 2023",
"title": "Israel votes for a parliament for the first time since 2023",
"cat": "World",
"description": "Israel held its first parliamentary election since the war began on 27 October, with 120 seats in the Knesset to be filled and the parties of the right competing over the record of the campaign in Gaza.",
"body": """Israel held its first parliamentary election since the war began on 27 October, with the 120 seats of the Knesset to be filled and the parties competing over the record of the past three years. The polling stations opened in the morning, the president voted in Jerusalem, and the turnout was reported as the highest in a decade.

The campaign is the one the war has shaped. The parties of the right have campaigned on the security and on the settlements, the opposition on the hostages and the cost of the reservists, and the debates have been dominated by the inquiry that the state comptroller has been preparing. A country that votes during a war is one where the ballot is the referendum on the conduct of it.

The bloc structure is the part the result will turn on. The Knesset elects the government by the majority of the 120, the religious and the nationalist parties have been the largest bloc in the polls, and the centrists have been losing the seats to both. A system of a single national constituency is one where the coalition is built after the count.

The Gaza file is the one that the next government inherits whichever camp wins. The fighting has continued through the autumn, the aid convoys have been the subject of the international rulings, and the reconstruction has been put to the donors as the condition of the recognition. A parliament elected in October is one whose first budget will be the war budget.

The West Bank is the second file. The settler violence has been the subject of the sanctions from the European capitals, the annexation legislation has been moving through the committees, and the Palestinian Authority's finances have been the lever the finance ministry has used. An election that returns the settlement parties is one where the sanctions debate becomes the coalition arithmetic.

What the vote does to the region is the part the neighbours will watch. The normalisation with the Gulf has been suspended since the war, the American administration has been pushing the post-war framework, and the Lebanese and the Syrian fronts have been quiet since the autumn. A new parliament is one where the framework will have to be ratified by the same coalition that the war produced.""",
},
{
"date": "2026-10-28T22:00:00+08:00",
"slug": "two-high-speed-trains-collide-in-toledo-province",
"name": "Two high-speed trains collide in Toledo province",
"title": "Two high-speed trains collide in Toledo province",
"cat": "World",
"description": "Two high-speed trains collided in Toledo province on 28 October and the death toll reached 69 by the next day, the worst rail accident in Spain since 2013 and one that has put the single-track works under review.",
"body": """Two high-speed trains collided in the province of Toledo on 28 October, and the regional government said the next day that the death toll had reached 69. The trains met on the section where the works have been narrowing the line, the wreckage closed the corridor between Madrid and the south, and the rescue services worked through the night.

The line is the one that the country's high-speed programme has been rebuilding. The corridor carries the trains to Andalusia and to the Levante, the works have been replacing the signalling and the track since 2023, and the section where the accident happened has been running on the temporary arrangements. A line that is being renewed under traffic is one where the protection is the timetable.

The toll is the part that the accident will be remembered for. The Spanish network has had the Santiago disaster of 2013 with 80 deaths, the Valencia metro accident of 2006 with 43, and the safety record since has been the argument for the investment. An accident of 69 deaths is one that reopens the argument the country thought it had settled.

The signalling is the focus of the inquiry. The European rail traffic management system has been installed on the corridors at different speeds, the older sections keep the warning systems that the drivers read, and the temporary works have been run under the local instructions. A collision between two trains under the same authority is one where the instructions are the file.

The operator is the state company that runs the two brands. Renfe's long-distance and the low-cost services share the infrastructure with the freight, the maintenance windows fall in the night, and the crews' rosters have been the subject of the union dispute. A company that runs the trains on a renewing line is one where the safety case is written across three departments.

What the accident does to the programme is the part the ministry will decide. The works on the corridor will be halted for the inquiry, the compensation will run into the millions, and the regional governments have been asking for the parallel line that the budget has not carried. A country that has bet on the train is one where the accident is the test of the bet.""",
},
]

if __name__ == "__main__":
    run(POSTS)
