#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-09-25T22:00:00+08:00",
"slug": "a-small-transport-crashes-at-kenge-with-two-generals-aboard",
"name": "A small transport crashes at Kenge with two generals aboard",
"title": "A small transport crashes at Kenge with two generals aboard",
"cat": "World",
"description": "A Let L-410 of Tracep Congo Aviation crashed at Kenge in the Democratic Republic of the Congo on 25 September, killing 17 people including the army's chief military prosecutor and the former president of its high military court.",
"body": """A Let L-410 Turbolet of Tracep Congo Aviation crashed at Kenge in the Democratic Republic of the Congo on 25 September, and all seventeen people on board were killed. The aircraft was on a domestic flight from Kinshasa, it came down short of the strip in the afternoon, and the four crew and thirteen passengers died at the site or from the burns.

The passengers are the part that made the crash a national event. Lieutenant-General Mutombo Katalayi Tiende Joseph had been the first president of the high military court, and Lieutenant-General Likulia Bakumi Lucien René was the auditor general and the army's chief prosecutor. Two officers of that rank on a single provincial flight is the kind of loss that the military justice system will take a year to replace.

The airline is one of the small operators that serve the interior. Tracep Congo Aviation flies the charters and the scheduled runs to the provincial capitals, it uses the turboprops that the European operators have retired, and its fleet has the records that the civil aviation authority has been trying to audit. An operator that serves the routes the big carriers avoid is one where the maintenance is the margin.

The strip at Kenge is the kind of airfield the country's interior depends on. It is unpaved, it has no instrument approach, and it is cut out of the forest that the rains turn to mud between October and April. A landing that depends on the pilot's sight of the threshold is one that the reports from the region have described for twenty years.

The regulator is the authority the accident will test. The civil aviation agency has been under the supervision of the presidency since 2021, the European union has banned the Congolese carriers from its airspace, and the audits have been published with the findings that the operators dispute. A ban that has lasted fifteen years is one that the domestic traffic has grown up around.

What the crash adds to the pattern is the part the travellers know. The country has 2.3 million square kilometres and a road network that the rains close, the aircraft is the only way to reach the provincial capitals, and the fares are set by the competition between the operators that the regulator has not been able to standardise. A transport system that runs on the second-hand turboprops is one where the safety is the price of the access.""",
},
{
"date": "2026-09-27T22:00:00+08:00",
"slug": "vucic-resigns-the-presidency-to-fight-an-election",
"name": "Vučić resigns the presidency to fight an election",
"title": "Vučić resigns the presidency to fight an election",
"cat": "World",
"description": "Aleksandar Vučić resigned the Serbian presidency on 27 September in order to stand in the snap parliamentary election of 25 October, and the speaker of the assembly took over the office the next day.",
"body": """Aleksandar Vučić resigned the presidency of Serbia on 27 September in order to stand as his party's candidate in the snap parliamentary election set for 25 October, and Ana Brnabić, the speaker of the assembly, became acting president the following day. The resignation was announced at a party rally in Belgrade, the constitution requires the office to be vacated before a candidate runs for the assembly, and the campaign had been underway since the summer.

The manoeuvre is the one the region's strongmen have used before. The presidency carries the appointment of the prime minister and the command of the army, the parliament carries the government, and a leader who moves from one to the other keeps the machine. A resignation timed to the campaign is one that the legal form was written to allow.

The election is the one the protests produced. The country has had the demonstrations in Novi Sad and Belgrade since November 2024, the student blockades have closed the faculties for a year, and the shooting at the railway station that killed sixteen people became the symbol the movement organised around. A snap vote is the answer the government chose after the pressure it could not disperse.

The opposition is the part the election will test. The student movement has refused to become a party, the coalition that formed around it has been held together by the local committees, and the electoral geography of the country gives the governing party the advantage in the rural districts. A boycott or a split list is the choice the opposition has been arguing about for months.

The external position is the one the campaign will be fought over. The European Union's accession chapters have been frozen, the Russian gas contract has been renewed on the old terms, and the lithium mine at Jadar has been restarted against the local objections. A leader who campaigns on the sovereignty is one whose voters are weighing the prices at the pump.

What the acting presidency does to the calendar is the practical question. The constitution gives the assembly a year to elect a new president once the office is vacant, the acting speaker can sign the laws in the meantime, and the election result will decide whether the office returns to the man who left it. A system in which the same person can hold both offices in turn is one where the resignation is a tactic and not an exit.""",
},
{
"date": "2026-09-29T22:00:00+08:00",
"slug": "morocco-appoints-its-first-woman-head-of-government",
"name": "Morocco appoints its first woman head of government",
"title": "Morocco appoints its first woman head of government",
"cat": "World",
"description": "Fatima Ezzahra El Mansouri was named head of government of Morocco on 29 September, the first woman to hold the office, and she takes over a cabinet that has to carry the water and the fiscal files of the drought.",
"body": """Fatima Ezzahra El Mansouri was named head of government of Morocco on 29 September, and she is the first woman to hold the office since the constitution of 2011 created it. The appointment follows the parliamentary election of the summer, the king received her at the palace in Rabat, and the cabinet she has to form will face the parliament in October.

Her record is the one the appointment turns on. El Mansouri has been the minister of national planning and the mayor of Marrakech, she has run the housing programmes and the urban plans, and she came through the party that has been the coalition's largest partner for a decade. A technocrat with two executives behind her is one the coalition can present as a manager rather than a symbol.

The water is the file she inherits. The country has been in drought for seven years, the reservoirs have been below a fifth of their capacity, and the programme of the desalination plants has been running behind its schedule. A government formed in the autumn is one whose first budget will be the water budget.

The fiscal file is the second. The subsidies on the butane and the sugar have been costing more than the education budget, the deficit has been above five per cent of output, and the fund's programme was agreed in 2025 on the condition of the targeted transfers. A prime minister who has to explain the targeting to the towns is one whose coalition will be tested at the first price change.

The social file is the one the appointment speaks to. The family code has been under review since 2023, the parliament has been divided on the inheritance clauses, and the women's organisations have been promised a vote before the next election. A first woman in the office is one whose caucus will expect the file to move, and whose coalition partners will not.

What the appointment does to the region's image is the part the diplomats will note. Morocco has been the West's partner in the Sahel and the migration files, its women's rights record has been discussed in the European parliament's reviews, and the appointment is the kind of signal that costs nothing at the palace and carries weight in Brussels. A monarchy that appoints a woman to govern is one that has decided the reform is cheap at the top and expensive below.""",
},
{
"date": "2026-09-30T22:00:00+08:00",
"slug": "the-last-american-soldier-leaves-iraq",
"name": "The last American soldier leaves Iraq",
"title": "The last American soldier leaves Iraq",
"cat": "World",
"description": "The American withdrawal from Iraq was completed on 30 September, ending a military presence of twenty-three years, with a residual mission left to the NATO training command and to the contractors at the bases.",
"body": """The American withdrawal from Iraq was completed on 30 September, twenty-three years after the invasion of 2003, and the last of the combat units crossed into Kuwait during the week. The announcement came from the joint operations command in Baghdad and from the Pentagon, the bases at Ain al-Asad and Erbil were handed over, and a residual mission remains with the NATO training command.

The agreement that produced the timetable was signed in 2024. It set the departure in phases, tied the last phase to the readiness of the Iraqi units, and left the advisers and the air support outside the count. A withdrawal that is phased against the readiness of the partner is one that both governments can describe as a success.

The militia file is the one the withdrawal changes. The groups that the Americans have been striking since 2023 have been attacking the bases, the rockets and the drones have landed in the Green Zone and near the airport, and the attacks have been calibrated to the presence. A base that is empty is one that the militias lose as a target and gain as an argument.

The Kurdish question is the part the handover left open. Erbil has hosted the American presence since 2003, the Kurdish forces have been trained and equipped by the coalition, and the federal government has been pressing the budget and the salaries of the region. An American departure from the north is one that the negotiations between Erbil and Baghdad will move into.

The economic file is the one the exit takes with it. The contractors who ran the bases and the logistics have been the largest private employers in the provinces, the reconstruction money has been spent through them, and the dinar's peg has depended on the oil revenue that the war's disruption reduced. A departure that closes the contracts is one that the local economies will feel within a quarter.

What the exit means for the region is the part the neighbours will read. Iran has the parties that it has backed in the parliament, the Gulf has been financing the reconstruction, and the American air power has been the ceiling over the militias. A ceiling that is withdrawn is one that the next round of the regional competition will be fought under.""",
},
]

if __name__ == "__main__":
    run(POSTS)
