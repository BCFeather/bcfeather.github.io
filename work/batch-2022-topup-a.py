#!/usr/bin/env python3
import sys
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import run

POSTS = [
{
 "date": "2022-01-17T19:40:00+08:00",
 "slug": "drones-hit-fuel-trucks-in-abu-dhabi-and-the-yemen-war-lands-on-the-gulf",
 "name": "Abu Dhabi drones",
 "title": "Drones hit fuel trucks in Abu Dhabi and the Yemen war reaches the Gulf coast",
 "cat": "world",
 "description": "Three people were killed when drones struck two fuel tankers and an airport construction site in Abu Dhabi, an attack the Houthi movement in Yemen claimed within hours.",
 "body": """Abu Dhabi woke to smoke on Monday. Three people were killed when drones struck two fuel tankers in the Mussafah industrial district and a construction site at the city's airport, and the Houthi movement in Yemen claimed the attack within hours.

Two of the dead were Indian and one was Pakistani, the interior ministry said, and six people were hurt. Police described the weapons as small drones carrying explosives and said they had been launched from outside the country, which turned a local fire into a question about who had opened a new front.

The Houthi military spokesman, Yahya Saree, said on television that the group had hit 'sensitive facilities' with five ballistic missiles and a number of drones, and advised companies and residents to keep away from vital installations. The claim was unusual for its target rather than its method. The group has fired at Saudi Arabia for seven years and had left the emirates alone.

ADNOC, the state oil company, said the trucks were loading fuel when they were hit and that the drivers had died. The airport authority said flights were briefly disrupted, and the fire sent a column of black smoke across a district that sits a few kilometres from the terminals.

Dubai and Abu Dhabi had spent those seven years building a business and tourism hub on the promise that the Gulf coast was safe. Houthi drones had hit Saudi refineries and airports, and the emirates had answered with money and with silence, keeping their own airspace out of the exchange.

The foreign ministry called the attack a cowardly act and said the state reserved the right to respond at a time and place of its choosing. The Saudi-led coalition said it had struck launch sites around Sanaa overnight, and Emirati police said the investigation would look at the route the drones had flown.

Oil markets took the news calmly, with Brent crude up less than one per cent, because the physical supply was untouched. Insurance and shipping firms said they were reviewing routes through the Gulf. The calculation in the towers of Dubai was blunter, since a place that sells safety to the world has to keep its own airport open."""
},
{
 "date": "2022-01-29T23:10:00+08:00",
 "slug": "italy-asks-mattarella-to-stay-and-he-takes-a-second-term",
 "name": "Mattarella second term",
 "title": "Italy asks Sergio Mattarella to stay and he takes a second term with 759 votes",
 "cat": "world",
 "description": "After eight ballots and a week of deadlock, Italy's parliament re-elected the 80-year-old president for a second seven-year term, and Mario Draghi stays prime minister.",
 "body": """Italy asked Sergio Mattarella to stay. On Saturday night, after eight ballots and a week of deadlock, the joint sitting of parliament elected the 80-year-old president to a second seven-year term with 759 votes, and the parties that had failed to agree on anyone else settled on the man most of them had refused to name first.

Mattarella had said repeatedly that he did not want another term and had been making arrangements to leave the Quirinal Palace. Party leaders went to see him on Saturday morning to ask him to reconsider, and he agreed on the condition that the government carry on and that the parties stop treating the presidency as a prize in a coalition game.

The deadlock had begun with Mario Draghi. The centre-right refused to vote for a prime minister promoted to the presidency, and the centre-left refused to accept a right-wing figure, so each ballot produced hundreds of blank papers. The count of spoiled slips became a running joke in the press, and by Friday the leaders were negotiating in public.

Draghi remains prime minister until the election due in 2023, and the palace said the new term runs to 2029. For the parties the result was a defeat dressed as a compromise, because the right had wanted a president of its own and the left had wanted to protect the cabinet.

Only one president had been re-elected before, Giorgio Napolitano in 2013, and he was 87 and took the job because the same parliament could not choose. The constitution sets no limit, only a seven-year term, and Italy has now used that gap twice in a decade.

Markets were relieved rather than delighted. The spread between Italian and German ten-year bonds narrowed, and the euro rose, because the alternative was an early election and a budget fight in the middle of a recovery.

The ceremony was short. Mattarella took the oath, read the customary message to parliament, and went back to work in the palace he had been trying to leave. Italy had spent a week looking for a new head of state and found the old one, and the relief in the chamber was louder than the applause."""
},
{
 "date": "2022-02-27T23:30:00+08:00",
 "slug": "belarus-votes-to-give-up-its-nuclear-free-clause",
 "name": "Belarus referendum",
 "title": "Belarus votes to drop its nuclear-free clause and let Russian troops stay",
 "cat": "world",
 "description": "A referendum approved a new constitution that removes the country's neutral and nuclear-free status, grants the president immunity and gives Russian forces a permanent legal home.",
 "body": """Belarus voted on Sunday to give up its nuclear-free status. The referendum put a new constitution to the country, and the central commission announced on Sunday night that about 65 per cent had voted in favour on a turnout of roughly 79 per cent.

Four changes matter. The old text declared the country nuclear free and neutral, and the new one removes that clause. It also lets Russian troops be stationed permanently, gives the president immunity from prosecution after he leaves office, and hands wide powers to an assembly of delegates that the president chairs.

The vote was held while Russian forces were massed on Ukraine's border. Belarus had already hosted joint exercises, and the new clause turns an arrangement that had no legal basis into a permanent one at the moment when Moscow most wanted the option.

Opposition groups called the ballot a formality. The result was announced before midnight, and independent monitors reported long queues at some stations, which they read as mobilisation rather than enthusiasm, and empty rooms at others in the cities.

Turnout figures in Belarus are politics by other means. No national vote has officially fallen below 70 per cent in two decades, and the authorities publish totals rather than district counts that would let anyone check them.

Poland and Lithuania said they would read the result as a change to the security map of the region. The European Union's foreign service said it would not recognise the amendments, and NATO said it would watch the movement of Russian forces and not the text they had been given.

In Minsk the polling stations closed at eight and the commission counted through the night. By morning the constitution carried a new paragraph on nuclear weapons and the man who has run the country since 1994 had an immunity clause. The vote changed little that the army had not already arranged."""
},
{
 "date": "2022-03-13T22:05:00+08:00",
 "slug": "missiles-hit-a-training-base-near-lviv-thirty-kilometres-from-nato",
 "name": "Yavoriv strike",
 "title": "Missiles hit a training base near Lviv, thirty kilometres from NATO territory",
 "cat": "world",
 "description": "A Russian strike on the Yavoriv military centre killed 35 people and wounded 134, hitting the base where foreign instructors had trained Ukrainian soldiers since 2015.",
 "body": """Missiles hit a military training centre near Lviv before dawn on Sunday. The strike at Yavoriv, about thirty kilometres from the Polish border, killed 35 people and wounded 134, according to Ukrainian officials, and it landed a day after Moscow had promised to attack the convoys carrying weapons from the west.

The base is formally the International Centre for Peacekeeping and Security, a campus of barracks and classrooms where Ukrainian soldiers trained with foreign instructors. Russia's defence ministry said it had destroyed up to 180 foreign fighters and a large consignment of weapons, a claim that could not be checked.

The governor of Lviv, Maksym Kozytskyi, said the strike hit the training buildings and that rescuers worked through the day. Air raid sirens sounded over the city again in the afternoon, and the mayor asked residents to stay near shelters.

Yavoriv had been treated as a rear area. Instructors from the United States, Britain, Canada and Poland had worked there since 2015, and the base trained national guard units alongside regular soldiers. Its position, less than an hour's drive from NATO land, made it the safest place in the country to learn how to fight.

The strike carried a message about supply lines. Russia said the target was the flow of foreign equipment and foreign fighters, and warned that it would keep hitting the routes that carry both. Western governments had ruled out sending troops, and the attack tested that line without crossing it.

NATO said none of its staff had been at the base, because the alliance had withdrawn its trainers before the invasion, and the Pentagon said no American service members were present. An explosion close to Polish territory is still an explosion next to the territory the alliance has promised to defend.

Lviv has absorbed a city's worth of displaced people in three weeks. Trains from the east arrive through the day and the station is always full. The strike fell on the one part of the region that had seemed to be a workshop rather than a target."""
},
{
 "date": "2022-03-20T23:40:00+08:00",
 "slug": "an-art-school-full-of-sheltering-families-is-hit-in-mariupol",
 "name": "Mariupol art school",
 "title": "An art school full of sheltering families is hit in Mariupol",
 "cat": "world",
 "description": "The city council said about four hundred people were inside the art school when it was struck, and by nightfall nobody could say how many had survived.",
 "body": """About four hundred people were sheltering in an art school in Mariupol when the building was hit on Sunday, the city council said, and by nightfall there was no count of the dead. The council published a photograph of a smashed facade and said the strike had come without warning.

The building had been turned into a shelter in the first week of the siege. Those inside were mostly women, children and elderly people from the surrounding streets, and the council said the basement had been used as a nursery during the day.

Mariupol has been encircled for three weeks. The drama theatre, where hundreds had taken shelter, was struck on 16 March, and the word DETI, Russian for children, had been painted in white letters on the pavement in front of it in a attempt to mark the building as civilian.

The council puts the civilian death toll in the thousands, a figure that cannot be verified while the fighting continues. Electricity, gas and water have been cut for most of the city, and families have been melting snow and cooking on fires in courtyards.

Evacuation convoys have repeatedly failed to leave. A ceasefire agreed for 5 March collapsed before the buses could move, and the routes out have been shelled since. Those who do get out reach Zaporizhzhia with what they could carry in a bag.

Russia denies targeting civilians and says it strikes military objectives. Ukrainian authorities and journalists inside the city have documented a maternity hospital hit on 9 March, the theatre on 16 March and now a school, and each of them had been marked as a place where civilians were gathered.

Rescue work at the school had barely begun by Sunday night. The council said the rubble was still too hot and too unstable to search properly, and that the figure of four hundred was the only number anyone had."""
},
{
 "date": "2022-04-26T20:15:00+08:00",
 "slug": "two-explosions-in-transnistria-raise-a-frozen-conflict-from-the-dead",
 "name": "Transnistria blasts",
 "title": "Two explosions in Transnistria raise a frozen conflict from the dead",
 "cat": "world",
 "description": "Grenades at the state security ministry and blasts that silenced a Russian radio relay in Maiac put a strip of Moldova back on the war map within three days.",
 "body": """Two explosions knocked out the antennas that carry Russian radio and television across Transnistria on Tuesday morning, the second attack in three days in a strip of Moldova that has been frozen since 1992.

The transmitter at Maiac, near Grigoriopol, had been the main relay for Russian broadcasts in the region. The interior ministry said two of the masts were destroyed and that nobody was hurt, and it published pictures of twisted metal in a field.

On Monday evening grenades were fired at the state security ministry in Tiraspol. Windows were broken and a door was damaged, and the ministry said the attackers had fled before guards could respond.

The authorities raised the terror threat level and set up checkpoints on the roads into the city. Vadim Krasnoselsky, the region's president, said the attacks were meant to spread panic and blamed Ukraine, without offering evidence or naming a suspect.

Kyiv called it a provocation staged from the east. Ukraine's military intelligence said the aim was to create a pretext for intervention in a region where 1,500 Russian soldiers are already stationed, nominally as peacekeepers under a 1992 agreement.

Moldova's government met in emergency session. President Maia Sandu said the incidents were an attempt to destabilise the country, and the interior ministry tightened security at the border and at the airport in Chisinau.

Transnistria is a narrow strip between the Dniester and the Ukrainian border with about 470,000 people in it. It has hosted Russian troops since the war of 1992 ended in a ceasefire and a peacekeeping mission that nobody has been able to end.

The attacks matter for where they happened rather than for what they broke. A radio mast and a ministry door are small targets in a war of messages, and the message on Tuesday was that a frozen conflict can be unfrozen from the inside."""
},
{
 "date": "2022-05-31T09:20:00+08:00",
 "slug": "europe-agrees-to-stop-buying-russian-oil-by-sea",
 "name": "EU oil embargo",
 "title": "Europe agrees to stop buying Russian oil by sea and leaves the pipeline open",
 "cat": "world",
 "description": "A sixth sanctions package bans seaborne Russian crude within six months and removes Sberbank from SWIFT, with a pipeline exemption bought by Hungary.",
 "body": """European leaders agreed in the early hours of Tuesday to stop buying Russian crude by sea, the sixth package of sanctions since the invasion, after a month of argument over how much of the trade to cut.

The ban covers seaborne crude, about two thirds of the oil Europe buys from Russia. Shipments stop in six months and refined products in eight. Crude that arrives by pipeline is exempt, which is how Hungary, Slovakia and the Czech Republic get most of their supply.

That exemption is the price of unity. Viktor Orban had refused to sign anything that would close the Druzhba pipeline, and his government said a ban on pipeline crude would wreck its economy. The other twenty-six accepted the hole in the ban in exchange for a deal that could be announced.

The package also removes Sberbank from SWIFT, the messaging system banks use to settle trade, along with two smaller Russian banks, and bans three state broadcasters from European airwaves.

Leaders added nine billion euros in credit for Ukraine to cover the budget gap the war has opened, and said the money would be paid in tranches tied to reforms. The sum is small next to the monthly cost of the war and large next to anything the union had offered before.

Oil markets had priced a partial ban. Brent crude rose about two per cent to just over 120 dollars a barrel, and analysts said the next move would depend on whether Russia found buyers in Asia for the barrels Europe will no longer take.

For Ukraine the package is late and real. For Europe it is the hardest measure of the war, taken by countries that import half their energy, and it leaves the pipeline exemption standing as a reminder of how much of the union's unity is bought with opt-outs."""
},
{
 "date": "2022-07-21T23:30:00+08:00",
 "slug": "biden-tests-positive-and-starts-paxlovid-in-the-residence",
 "name": "Biden Covid positive",
 "title": "Biden tests positive for the coronavirus and starts Paxlovid in the residence",
 "cat": "world",
 "description": "The president, who is 79 and has been vaccinated and twice boosted, had mild symptoms and will work from the residence while isolating for five days.",
 "body": """President Biden tested positive for the coronavirus on Thursday morning, the White House said, and he began a five-day course of Paxlovid while isolating in the residence.

The president had mild symptoms, including a runny nose, a dry cough and fatigue, according to his physician, who said his temperature, breathing rate and oxygen level were normal. He is 79, has been vaccinated and twice boosted, and has been taking the antiviral within the window in which it works best.

Biden had spent the week travelling. He returned from a trip to the Middle East on Saturday, met governors at the White House, and spoke in Somerset, Massachusetts, on Wednesday about climate measures, before the positive test on Thursday morning.

The White House said contact tracing had begun and that the president would carry on with meetings by video. Vice-President Kamala Harris tested negative, and the administration said it would publish a letter from the physician each day while he is ill.

The diagnosis arrived in a week when the country is still arguing about whether the pandemic is over. Cases have been rising with the BA.5 subvariant, which accounts for most infections, and the administration has been pressing a second booster on the over-fifties.

Biden is the second sitting president to test positive, after Donald Trump in October 2020, and the first to do so after vaccination. Trump was hospitalised for three nights and treated with an antibody cocktail and steroids, a course that Biden's team has been careful to contrast with pills taken at home.

The political weight is smaller than the medical one. A president who has spent eighteen months asking Americans to get boosted now has the illness he has been trying to keep out of the foreground, and the treatment he is taking is the one his government bought by the million."""
}
]

run(POSTS)
