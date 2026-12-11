#!/usr/bin/env python3
import sys
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import run

POSTS = [
{
 "date": "2023-02-04T09:20:00+08:00",
 "slug": "a-freight-train-derails-in-east-palestine-and-a-controlled-burn-empties-the-town",
 "title": "A freight train derails in East Palestine and a controlled burn empties the town",
 "cat": "news",
 "description": "Thirty-eight cars of a Norfolk Southern freight train left the track in Ohio on 3 February, and five tank cars of vinyl chloride were burned on purpose four days later.",
 "body": """A freight train came off the rails in East Palestine, Ohio, a little before nine on the evening of 3 February, and thirty-eight of its cars left the track in a heap of tankers, hoppers and grain. The wreckage caught fire within minutes. Crews from the village and from neighbouring departments worked through the night to keep the flames away from the cars that had not been breached, and Norfolk Southern sent its own teams from a yard two hours away. Nobody died that night. The danger arrived over the following three days, when the railroad and the state of Ohio decided to burn the chemicals on purpose.

The manifest read like a catalogue from a chemistry supplier. Five tank cars carried vinyl chloride, the monomer from which polyvinyl chloride is made, and the rest of the train held butyl acrylate, ethylene glycol monobutyl ether, isobutylene, residues of benzene and several hundred tonnes of combustible liquids and plastics. Vinyl chloride boils at minus 13 degrees and is shipped under pressure, which makes a damaged car a moving hazard for anyone within a few hundred metres. Smoke had already crossed the village of about 4,700 people, and the railroad said its priority was to prevent a catastrophic rupture.

By Monday, 6 February, pressure inside one of the vinyl chloride cars had stopped falling as the contents boiled off. The state environmental agency, the federal Environmental Protection Agency and Norfolk Southern agreed on a controlled release. Crews dug a trench, routed the chemical into it and set it alight, and a plume of black smoke stood over the village for most of the afternoon. Residents inside a one mile radius, some 1,500 people, were told to leave, and the governor said the alternative was a blast that would have thrown shrapnel across the town.

They came back two days later to streets that smelled of solvents. The EPA said its monitoring had found no levels of concern in the air, and readings taken by residents with hand held meters found spikes that the agency's fixed monitors had missed. Dead fish were counted in Sulphur Run, the creek that runs through the village, and the Ohio department of natural resources said the spill had killed aquatic life for five miles downstream. People reported headaches, sore throats and rashes, and the county health department told them to drink bottled water.

The National Transportation Safety Board said in a preliminary report on 23 February that a trackside detector had flagged an overheating axle about thirty kilometres before the derailment and that the crew had slowed the train. The board also noted that the train was not classified as a high hazard flammable train, a category that would have required a stricter braking system, and that the rule which would have imposed electronic braking on such trains had been withdrawn in 2018 after a lobbying campaign by the industry.

Norfolk Southern put the cost of the cleanup at more than 100 million dollars within a month, and the EPA ordered the company to pay for the removal of contaminated soil and water. Lawyers filed class actions for several thousand residents, and the state attorney general opened an investigation into whether the railroad had misled regulators about what the train was carrying. A bipartisan rail safety bill was drafted in the Senate that spring, and it was still waiting for a vote when the year ended.

East Palestine is a village of about 4,700 people, and its politics now turn on one question. The railroad says the air and the water are safe. A part of the town does not believe it, and the federal agency that is meant to settle the argument has been trimming its own monitoring budget for a decade. The derailment took ninety seconds. The argument about it has no end in sight."""
},
{
 "date": "2023-02-07T13:30:00+08:00",
 "slug": "lebron-james-passes-kareem-and-takes-the-scoring-record",
 "title": "LeBron James passes Kareem Abdul-Jabbar and takes the scoring record",
 "cat": "sport",
 "description": "A fadeaway jumper in the third quarter against Oklahoma City made James the leading scorer in regular season history, with 38,388 points.",
 "body": """LeBron James needed eleven points to pass Kareem Abdul-Jabbar, and he took them in the third quarter of a game the Los Angeles Lakers lost. With 10.9 seconds left in the period he backed into a defender at the top of the key, turned and hit a fadeaway jumper from about eighteen feet, and the crowd at the arena stood up before the ball came down. The basket gave him 38,388 points in the regular season, one more than a record that had stood since 1984.

Abdul-Jabbar was sitting courtside with the ball in his hands, and when the game stopped he walked to the floor and handed it over. The two men embraced at the centre circle, and the commissioner of the league stood to one side with a microphone he did not need for several minutes. James wept. His mother was in the building, his sons were behind the bench, and the game that resumed afterwards was an afterthought for everyone in it.

James reached the mark in his twentieth season and in his 1,410th regular season game, a number that says as much about durability as about scoring. Abdul-Jabbar played 1,560 games and retired at forty-two. The record had been described for four decades as unbreakable, and the man who broke it had been drafted first overall out of high school at eighteen, had reached the finals in nine of his first thirteen seasons and had averaged more than twenty-five points in nineteen of them.

The scoring itself is ordinary in a way that makes the total strange. James has led the league in scoring once, in 2007-08, and he has never been the best shooter in any season. He scores at the rim, he scores in transition, he scores from the post against smaller defenders, and he added a three point shot late in his career that he did not have at twenty-five. What he has done is play, at a high level, for longer than anyone else has managed.

The Lakers lost 133-130 to the Oklahoma City Thunder, a team of young players who were not born when Abdul-Jabbar set the record. James finished with 38 points, and the deficit his team faced in the fourth quarter was large enough that the coach left him on the floor longer than he might have. The crowd booed when he came off. The record and the result sat awkwardly beside each other, as they often have in his career.

Abdul-Jabbar held the mark for 38 years and scored with a shot, the skyhook, that nobody has reproduced. James holds it now with a game that has no signature move and no single number that defines it. He is fourth in assists and will pass others. The argument about who is the greatest player has been running since he was eighteen, and the record does not settle it. It gives the argument a new number to argue about.

At the press conference he said the record belonged to everyone who had helped him, and then he said something about the playoffs. The Lakers were ninth in the Western Conference at the time, with a roster that had been rebuilt twice in eighteen months. That is the other half of the story, and he knew it when he said it."""
},
]
run(POSTS)
