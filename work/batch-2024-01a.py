#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2024-01-28T20:00:00+08:00",
"slug": "a-drone-kills-three-american-soldiers-in-jordan",
"name": "A drone kills three American soldiers in Jordan",
"title": "A drone kills three American soldiers in Jordan",
"cat": "World",
"description": "A drone struck an American base at Tower 22 in north-eastern Jordan on 28 January and killed three soldiers and wounded more than thirty, the first American deaths by enemy fire since the war in Gaza began.",
"body": """A drone struck an American base at Tower 22 in north-eastern Jordan on 28 January and killed three soldiers and wounded more than thirty, the first American service members killed by enemy fire since the war in Gaza began in October. The attack came before dawn, the drone flew low over the desert from the direction of the Syrian border, and the wounded were flown to the hospital in Amman within hours.

The base is the one the Americans have used quietly. Tower 22 sits on the tri-border where the Jordanian, the Syrian and the Iraqi frontiers meet, it hosts about 350 troops, and its mission has been the logistics and the counter-terrorism advice to the Jordanian army. A base of that size is one that the American public had not heard of before the attack.

The attribution is the part the investigation took weeks to settle. The Islamic Resistance in Iraq, the coalition of the militias that the Iranian forces have armed, claimed the attack, the drones have been launched from the western Iraq, and the American assessment named the group in the first days. An attribution to the proxies is one that the response has to define.

The response is the one the administration weighed for a week. The strikes came on 2 February against the targets in Iraq and in Syria, the command centres and the storage of the drones were hit, and the officials said the operation would continue in the phases. A retaliation calibrated to the casualties is one where the escalation ladder sets the target list.

The politics inside the region is the frame the attack landed in. The Jordanian government has been the ally that hosts the American bases without the public argument, the border with Syria has been the drug route, and the war in Gaza has made the kingdom the target of the street. A small state hosting the foreign bases is one where the domestic cost is the part the alliance does not see.

The militia file is the one the attack reopened. The Iraqi government has been negotiating the withdrawal of the American troops, the factions in the parliament have demanded the timetable, and the strikes on the militia sites have strained the agreement. A war fought through the proxies is one where the host government carries the consequences.

What the attack shows is the exposure of the small bases. The drones have been cheap, the defences have been built for the rockets, and the sites in the desert have been the outposts without the cover. A war that has moved to the proxies is one where the outpost is the first target and the last defended.""",
},
{
"date": "2024-01-29T20:00:00+08:00",
"slug": "three-sahel-states-announce-their-exit-from-ecowas",
"name": "Three Sahel states announce their exit from ECOWAS",
"title": "Three Sahel states announce their exit from ECOWAS",
"cat": "World",
"description": "Mali, Burkina Faso and Niger announced on 29 January that they would withdraw from the Economic Community of West African States, and the three juntas said the bloc had become a tool of foreign pressure.",
"body": """Mali, Burkina Faso and Niger announced on 29 January that they would withdraw from the Economic Community of West African States, and the three military governments said in a joint statement that the bloc had become an instrument of the foreign pressure on their sovereignty. The announcement was read on the national television in the three capitals, the bloc's commission met in Abuja the same week, and the formal exit follows the one-year notice in the protocol.

The bloc is the one the region built after independence. The community has 15 members, it has run the peace missions in Liberia and Sierra Leone, and its protocol allows the suspension of a member after a coup, which the three states have suffered since 2020. A bloc built on the democratic clause is one where the suspensions set the conflict.

The sanctions are the measure the three juntas have been answering. The borders were closed after the coups, the electricity and the trade with Niger were cut, and the assets in the regional bank were frozen. A blockade on the landlocked states is one that the smuggling routes and the Russian supplies have been eroding.

The Russian factor is the part the capitals name in the communiqués. The mercenary units have been in Mali since 2021, the deals on the mineral rights have followed, and the foreign ministers have been received in Moscow. A rupture with the bloc is one that the alternative partners have been preparing for.

The economics is what the exit costs the region. The three states make up the 60 million of the 400 million people in the bloc, the corridor through Ghana and Togo carries the fuel, and the currency union in the west has been the anchor for the trade. A landlocked state outside the community is one where the ports become the foreign policy.

The migration is the part the European capitals will count. The routes north have been run through Niger, the camps have been funded by the European Union, and the border management has been the contract with the bloc. A withdrawal is one that the agreements on the migration will need to be rewritten.

What the announcement shows is the bloc that has been losing the periphery. The coups of the last four years have moved the three states into the orbit of the Russian arms, the patience of the community has run out with the sanctions, and the exit is the answer that the elections never came. A regional order built on the elections is one that the soldiers are dismantling from the inside.""",
},
]

if __name__ == "__main__":
    run(POSTS)
