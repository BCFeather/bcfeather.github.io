#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-10-05T22:00:00+08:00",
"slug": "an-air-force-transport-crashes-at-igbokoda",
"name": "An air force transport crashes at Igbokoda",
"title": "An air force transport crashes at Igbokoda",
"cat": "World",
"description": "A Nigerian Air Force ATR 42 crashed at Igbokoda in Ondo State on 5 October and killed 25 people, most of them on the ground, in one of the deadliest accidents involving a military aircraft in the country.",
"body": """A Nigerian Air Force ATR 42 crashed at Igbokoda in Ondo State on 5 October and killed 25 people, most of them on the ground where the aircraft came down. The twin turboprop was on a routine flight when it went down in the town, the fire spread to the buildings along the street, and the state government sent the ambulances from Akure within the hour.

The aircraft is the type the air force has used for the liaison and the patrol work since the 1990s. The ATR 42 carries between forty and fifty passengers, it is flown by the transport squadrons, and the fleet has been maintained under the contracts that the audits have criticised. A military transport that falls in a town is one where the question of the airworthiness becomes a public one.

The air force's record is the part the inquiry will be measured against. The service has lost the aircraft in the north-east to the ground fire, the units have been flying the casualty evacuation and the resupply since 2014, and the hours have accumulated on the airframes that the budget has not replaced. An air force that is fighting an insurgency with a transport fleet is one where the maintenance competes with the operations.

The town is the one that the accident has made a national story. Igbokoda sits in the oil-producing belt of Ondo, the population is among the poorest in the state, and the buildings that the aircraft hit were the shops and the houses of the market street. A crash in a market is one where the death toll on the ground exceeds the toll on board.

The investigation is the one the air force has promised. The chief of the air staff visited the site, the recorder has been recovered, and the accident investigation bureau has been invited to join the file. A bureau that has investigated the civil accidents for a decade is one whose findings the military will have to accept in public.

What the crash adds to the record is the part the country has been counting. Nigeria has had the air disasters at Lagos and at Port Harcourt, the charter operators have been banned and reinstated twice, and the flying public has been choosing the airlines by their safety reputation. An accident that involves the state's own aircraft is one that the reputation of the whole system will be read from.""",
},
{
"date": "2026-10-05T22:00:00+08:00",
"slug": "the-parti-quebecois-wins-a-minority-with-fifty-nine-seats",
"name": "The Parti québécois wins a minority with fifty-nine seats",
"title": "The Parti québécois wins a minority with fifty-nine seats",
"cat": "World",
"description": "The Parti québécois won 59 of the 127 seats in the Quebec election on 5 October with 28 per cent of the vote, enough to form a minority government and to put the sovereignty question back on the province's agenda.",
"body": """The Parti québécois won 59 of the 127 seats in the Quebec election on 5 October with 28 per cent of the vote, enough to form a minority government. The result came after a campaign that the party fought on the cost of living and on the language, and the leader is expected to be sworn in within the week.

The minority is the arithmetic that the province has not had for a generation. The National Assembly has 125 seats in ordinary times and 127 after the redistribution, the party holds 59, and the government will need one of the other groups for each budget. A minority in a parliament of four parties is one where the committees carry the weight that the cabinet used to.

The sovereignty question is the one the result has revived. The party has promised a referendum in its second mandate rather than its first, the platform ties the vote to the outcome of the negotiations with Ottawa, and the federal government has said it will not negotiate the secession on the terms the party has set. A minority that promises a referendum is one where the timetable depends on the other parties' tolerance.

The language file is the one that the campaign turned on. The province has tightened the rules on the English in the schools and the colleges since 2019, the courts have struck parts of the law twice, and the federal government has invoked the language of the minority rights in its challenges. A party that campaigns on the language is one whose first bill will be the one the courts already know.

The economy is the constraint the government inherits. The province's debt is the highest per head in the federation, the hydro contracts with the American utilities have been falling in price, and the immigration targets have been cut against the employers' demand. A minority that has to pass a budget is one that will be judged by the bond market before the assembly.

What the result says about the federation is the part the other provinces will read. Quebec has voted for a government that wants a third referendum, the federal parties have lost the seats they held in the suburbs, and the rest of the country has been moving towards the resource politics that the province rejects. A province that chooses the sovereignty question in a cost-of-living election is one that has decided the constitution is the economy.""",
},
{
"date": "2026-10-09T22:00:00+08:00",
"slug": "a-migrant-boat-sinks-off-obock-with-a-hundred-and-thirty-nine-dead",
"name": "A migrant boat sinks off Obock with a hundred and thirty-nine dead",
"title": "A migrant boat sinks off Obock with a hundred and thirty-nine dead",
"cat": "World",
"description": "At least 139 migrants died and 84 were missing after their boat capsized off Obock in Djibouti on 9 October, on the crossing to Yemen that the Ethiopian and Somali migrants have been making for a decade.",
"body": """At least 139 migrants died and 84 were missing after their boat capsized off Obock in northern Djibouti on 9 October, and the coast guard recovered the bodies over two days. The vessel was carrying the migrants towards Yemen, it went down within sight of the shore, and the survivors were taken to the reception centre at Obock.

The route is the one the smugglers have been running since the war in Yemen began. The migrants come from Ethiopia and Somalia, they cross the desert to Djibouti, and they are loaded onto the open boats at the beaches north of Obock for the crossing to the Yemeni coast. A crossing of thirty kilometres in an open boat is the part of the journey that the smugglers price lowest.

The numbers are the ones the agencies have been publishing. The route has carried tens of thousands a year, the drownings have been recorded in the dozens at a time, and the survivors have described the boats being loaded beyond their freeboard. A boat that is loaded by the head count is one where the stability is decided by the last passenger.

The war in Yemen is the reason the traffic exists in this direction. The migrants go to Yemen to work in the ports and the farms, they then cross to Saudi Arabia for the building sites, and the returns have been running in the other direction since the fighting resumed in September. A corridor that works in both directions is one where the smuggling is the only transport.

The Djibouti government is the party that has been left with the rescue. The coast guard has a handful of boats for a coastline of three hundred kilometres, the hospitals at Obock are the size of a clinic, and the international agencies have been funding the reception centre since 2019. A state of a million people that sits on the route is one whose capacity is the sea.

What the drowning does to the policy is the question the donors will argue about. The European funds have been paying for the border guards and the coast guards, the Ethiopian government has been cooperating on the returns, and the agencies have been asking for the legal routes instead. A policy that funds the rescue and not the passage is one that counts the bodies at the beach.""",
},
{
"date": "2026-10-12T22:00:00+08:00",
"slug": "the-european-union-lists-fifteen-hundred-and-sixty-nine",
"name": "The European Union lists fifteen hundred and sixty-nine",
"title": "The European Union lists fifteen hundred and sixty-nine",
"cat": "World",
"description": "The Council of the European Union added 1,569 individuals and entities to its Russia sanctions on 12 October, including 826 companies and 743 of their chief executives, the largest single listing of the war.",
"body": """The Council of the European Union added 1,569 individuals and entities to its sanctions list on 12 October, including 826 Russian companies and 743 of their chief executives, the largest single listing since the war began. The package took the total number of designated objects to almost 4,600, and the regulation entered into force the same evening.

The target is the supply chain of the defence industry. The listed companies make the bearings, the optics, the electronics and the machine tools that the missile and the drone plants need, and the executives are named because the ownership has been reorganized to hide them. A list that names the chief executives is one that the corporate restructuring has been designed to defeat.

The enforcement is the part the package tries to close. The goods have been reaching Russia through the third countries, the traders in Turkey, the Emirates and the Central Asia have been the intermediaries, and the customs data has shown the flows that the export bans did not stop. A listing of the intermediaries is the instrument the next package will build on.

The American pressure is the context the Council has been working in. The treasury has been sanctioning the banks and the shadow fleet, the extraterritorial measures have reached the European subsidiaries, and the member states have been divided on how far the secondary sanctions should go. A European package of this size is one the Americans will read as the alignment they asked for.

The economic cost is the part the member states have been counting. The European exports to the third countries that re-export to Russia have been scrutinized, the companies have complained about the compliance burden, and the energy prices have been the political file in every election this year. A sanctions regime of 4,600 names is one that the customs officers cannot verify by hand.

What the package does to the diplomacy is the closing question. The Americans and the Russians have been talking through the mediators since the summer, the Ukrainians have been demanding the tighter measures as the condition of the talks, and the Europeans have been insisting the sanctions stay until the withdrawal. A list that grows by 1,569 in one day is one that the negotiators will have to carry into the room.""",
},
{
"date": "2026-10-17T22:00:00+08:00",
"slug": "seventeen-die-in-a-stampede-at-a-festival-in-kolkata",
"name": "Seventeen die in a stampede at a festival in Kolkata",
"title": "Seventeen die in a stampede at a festival in Kolkata",
"cat": "World",
"description": "Seventeen people died and twenty-five were injured in a stampede at the exit of a temporary festival ground in north Kolkata on 17 October, and the state government ordered an inquiry into the permits.",
"body": """Seventeen people died and twenty-five were injured in a stampede at the exit of a temporary festival ground in north Kolkata on 17 October, the police said, and the state government ordered an inquiry into the permits. The crush began at about 7.40 in the evening as the crowd left the venue, the barrier at the narrowest gate gave way, and the ambulances took the injured to the medical college.

The venue is the kind the city has been allowing for the season. The ground was laid out on a stretch of the maidan, the pandal had a single main exit, and the permits were issued by the police and the municipality under the festival rules. A temporary structure with one gate for a crowd of thousands is the arrangement that the inquiries have criticised for a decade.

The crowd is the part the organisers describe as unmanageable. The festival draws the families from the districts, the attendance peaks in the evening, and the exit is the moment when the flow reverses against the arrivals. A crowd that is asked to leave through the entrance it came in by is one where the pressure is a function of the geometry.

The record is the one the state has been compiling. The stampedes at the religious gatherings in the north and at the bridge crossings in the east have killed in the dozens, the committees have recommended the widened exits and the timed entry, and the recommendations have been adopted in the plans and not on the ground. A rule that exists in the permit file is one that the next crowd will test.

The politics is the one the inquiry will be judged by. The municipal elections are due next year, the opposition has demanded the minister's resignation, and the police have been accused of issuing the permits without the inspection. An accident in a festival season is one that the state's administration will be answering for through the winter.

What the deaths say about the cities is the part the planners will note. The Indian cities have been growing faster than their public spaces, the festivals have been the one occasion when the streets are used by everyone, and the safety has been the line item that the budgets cut. A city that gathers a hundred thousand people on a ground with one gate is one that has decided the celebration is the risk it can afford.""",
},
]

if __name__ == "__main__":
    run(POSTS)
