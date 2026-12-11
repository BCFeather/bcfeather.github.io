#!/usr/bin/env python3
import sys
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
import batch

POSTS = [
{
 "date": "2023-09-01T20:00:00+08:00",
 "slug": "singapore-elects-a-president-with-a-seventy-per-cent-mandate",
 "name": "新加坡总统选举",
 "title": "Singapore elects a president with a seventy per cent mandate",
 "cat": "world",
 "description": "Tharman Shanmugaratnam wins the presidential election with 70.4 per cent, the first contested race for the office since 2011, and the result settles a question about the independence of the post.",
 "body": """Singapore chose Tharman Shanmugaratnam as its ninth president on 1 September, and the count gave him 70.4 per cent of the vote. Two rivals stood against him, Ng Kok Song with 15.7 per cent and Tan Kin Lian with 13.9 per cent, and the result was clear long before the sample counts were confirmed.

Turnout reached 93 per cent, which is high for an election that many voters had described as a formality. Queues formed at the polling stations in the morning, and the elections department extended the hours by two hours after the last voters had waited past the closing time.

Campaigning turned on the independence of the office, and each candidate promised to be a check on the government of the day. Tharman had spent twenty-two years in the People's Action Party and had been senior minister, and the question that his rivals raised was whether a man from that background could refuse a request from the cabinet.

The presidency in Singapore is not ceremonial. It holds the second key to the reserves, which means that the president can refuse a budget that draws on the assets accumulated by past generations, and it approves the appointments to the senior posts in the civil service, the police and the anti-corruption bureau.

Tharman answered the charge with the record of the office and with the rules that surround it. The constitution gives the president a veto over the spending of the reserves and over the detention of a person without trial, and no holder of the office has used the veto in the years since it was created in 1991.

The government had hoped for a contest that would legitimise the office after the walkover of 2017, and it got one. Campaign rallies were held in the housing estates rather than in the halls of the centre, and the candidates spoke about the cost of living and about the trust that the office needs.

What the vote settles is the argument about the office itself. A president elected with two thirds of the vote can claim a mandate that the last two holders did not have, and the government has said that it will consult the president on the fiscal rules before the next budget."""
},
{
 "date": "2023-09-04T20:00:00+08:00",
 "slug": "gabons-coup-leader-is-sworn-in-as-the-transitional-president",
 "name": "加蓬过渡总统",
 "title": "Gabon's coup leader is sworn in as the transitional president",
 "cat": "world",
 "description": "General Brice Oligui Nguema takes the oath five days after the coup that removed Ali Bongo, and the region suspends the country while the junta promises a return to the barracks without a date.",
 "body": """General Brice Oligui Nguema was sworn in as the transitional president of Gabon on 4 September, five days after the soldiers of the Republican Guard detained Ali Bongo and announced that the election of the previous week had been cancelled.

The ceremony was held in the presidential palace in Libreville and was attended by the officers who had carried out the coup, by the heads of the parties that had opposed Bongo, and by the diplomats who had stayed in the capital. Crowds gathered outside and waved the flag of the country.

Bongo had been declared the winner of the election of 26 August with 64 per cent of the vote, and the result had been rejected by the opposition before the polling stations had closed. The officers said that the vote had been organised to keep the family in power for a third term.

Oligui is a cousin of the former president and had commanded the Republican Guard, the unit that protects the palace. He said in his acceptance speech that the army had acted to save the country from an election that had no credibility, and he promised a transition that would be short and would end with a return to the civilian rule.

The region responded within days. The Economic Community of Central African States suspended Gabon from its meetings, and the African Union followed with a suspension of its own, and both asked for a timetable that the junta has not published.

Sanctions have not followed, and the reason is the calculation that the neighbours make about the alternative. The junta has kept the oil flowing and has paid the salaries, and the treasury has continued to service the debt, and the creditors have said that the payments have not been interrupted.

What the transition will look like is the question that the officers have left open. Oligui has said that the constitution will be revised and that the elections will be held after the revision, and the opposition has asked for a date, and the mediators from the region have said that the date is the condition for the lifting of the suspension."""
},
{
 "date": "2023-09-05T20:00:00+08:00",
 "slug": "an-attack-in-the-north-of-burkina-faso-kills-fifty-three-soldiers",
 "name": "布基纳法索遇袭",
 "title": "An attack in the north of Burkina Faso kills fifty-three soldiers",
 "cat": "world",
 "description": "A jihadist assault on an army detachment in Yatenga province leaves fifty-three dead, the heaviest loss since the junta took power, and it comes as the army prepares a new offensive in the Sahel.",
 "body": """An attack on an army detachment in the northern province of Yatenga killed fifty-three soldiers on 5 September, according to the statement that the general staff published two days later.

The assailants arrived in the afternoon and attacked the base from three directions, and the fighting lasted several hours, and the soldiers who survived withdrew to the town nearby. The statement said that the unit had inflicted losses on the attackers without giving a figure.

The attack is the heaviest that the army has suffered since Captain Ibrahim Traoré took power in September 2022, and it comes at a moment when the junta had claimed that the security situation was improving.

Jihadist groups have besieged the northern provinces for years, and the roads that connect the towns are the ones that the convoys use with escorts. The groups have cut the supply routes to several districts and have burned the bridges and the markets, and the army has answered with the recruitment of the volunteers who fight alongside the regular units.

Burkina Faso has recruited tens of thousands of those volunteers since 2020, and the force now numbers more than the army itself. The government pays them and arms them, and the militias have been accused of abuses in the villages that they defend, and the human rights groups have documented the executions that followed some of the attacks.

The junta has looked to Moscow and to the neighbours for support since it broke with France, and it signed the charter of the Sahel alliance with Mali and Niger in September, and the alliance has promised a joint response to the attacks.

What the loss changes is the argument about the strategy. The government has said that the answer is the recruitment and the drones that it has bought, and the officers who have served in the north have said that the answer is the roads and the presence of the state in the villages that the groups control after dark."""
},
{
 "date": "2023-09-06T20:00:00+08:00",
 "slug": "a-market-in-kostiantynivka-is-hit-and-seventeen-people-die",
 "name": "科斯强季尼夫卡",
 "title": "A market in Kostiantynivka is hit and seventeen people die",
 "cat": "world",
 "description": "A missile strikes a market in the Donetsk town as shoppers gather, killing seventeen, and the question of which side fired it becomes a dispute that the investigators have not settled.",
 "body": """A missile struck the central market of Kostiantynivka on 6 September at the hour when the shops open, and seventeen people were killed and more than thirty wounded, and the town, which is about twenty kilometres from the front, has been shelled every week since the spring.

The blast hit the row of the food stalls and the bus stop beside it, and the bodies lay in the street for hours while the rescue teams worked, and the local administration published the names of the dead as they were identified.

Ukraine's security service said within hours that the missile had come from the Russian side, and the president's office described the strike as an attack on a civilian place, and the prosecutors opened a case under the laws of war.

Reporters who reached the site in the following days wrote that the crater and the fragments pointed to a missile fired from the territory that the Ukrainian army holds, and the security service said that it was examining that possibility, and the conclusion of the investigation has not been published.

The town had been a market for the villages that remain on the Ukrainian side of the line, and the people who died had gone there to buy the bread and the medicine, and the shops had reopened in the summer after the retreat of the Russian army from the area.

Kostiantynivka lies on the road that supplies the Ukrainian positions around Bakhmut, and the Russian artillery has shelled the road for months, and the town has lost the water and the gas, and the repairs are done by the crews that work under fire.

What the dispute leaves is the difficulty of the attribution in a war where both sides fire the same types of the Soviet missiles. The monitors of the Organization for Security and Co-operation in Europe left the country in 2022, and the investigations of the incidents depend on the sides that are parties to the war."""
},
{
 "date": "2023-09-07T20:00:00+08:00",
 "slug": "japan-launches-an-x-ray-telescope-and-a-small-moon-lander",
 "name": "日本发射XRISM",
 "title": "Japan launches an X-ray telescope and a small moon lander",
 "cat": "science",
 "description": "An H-IIA rocket carries the XRISM observatory and the SLIM lander into orbit, and the pair begin two missions with very different risks, one in the spectrum of the hot gas and one on the slope of a crater.",
 "body": """Japan launched an H-IIA rocket from Tanegashima on 7 September carrying two payloads, the XRISM X-ray observatory and the SLIM lunar lander, and both separated on the planned trajectories.

XRISM carries a spectrometer that resolves the X-rays of the hot gas in the clusters of the galaxies and around the black holes, and the instrument works at the temperature of the liquid helium that the spacecraft carries, and the mission is a collaboration with the American and European agencies.

The telescope is the replacement for Hitomi, the observatory that lost its attitude control in 2016 and broke apart in orbit, and the engineers have spent the years since then on the system that keeps the spacecraft pointed.

SLIM is the smaller of the two, a lander of about two metres that carries two rovers and a camera, and the target is a slope near the Shioli crater at the equator of the moon. The Japanese agency calls it the Moon Sniper because the guidance is meant to put it within a hundred metres of the chosen point.

The lander will take four months to reach the moon, and it will spend a month in the lunar orbit before the descent, and the solar panels and the batteries are sized for a single lunar day of the operations.

Both missions carry the risk that the agencies accept in the small budgets. XRISM cost about two hundred million dollars and SLIM about a hundred million, and the Japanese programme has built them at the price of the instruments that the partners can afford.

What the launches mark is the return of Japan to the lunar surface for the first time since 1970, when the Soviet and the American programmes were the only ones that landed there. The agency has said that the landing will be attempted in January, and that the data will be open to the institutes that joined the mission."""
},
{
 "date": "2023-09-07T22:00:00+08:00",
 "slug": "britain-rejoins-horizon-europe-after-three-years-outside",
 "name": "英国重返Horizon",
 "title": "Britain rejoins Horizon Europe after three years outside",
 "cat": "science",
 "description": "The government agrees to associate with the European research programme from January 2024, ending a standoff that had cost British laboratories the grants and the partners of the continental networks.",
 "body": """Britain will rejoin Horizon Europe from January 2024 under a deal that the government announced on 7 September, three years after the country left the programme in the aftermath of the withdrawal agreement.

The association covers Horizon Europe and the Copernicus earth observation programme, and it does not cover Euratom, and the fusion research will be funded through a domestic programme instead, and the government has said that the replacement will be announced with the budget.

Researchers in Britain will be able to bid for the calls of 2024 on the same terms as the scientists of the member states, and they will be able to lead the consortia and to sit on the committees that set the priorities.

The contribution is about two billion euros a year on average, and the deal includes a rebate if the British participation falls below the expected share, and the mechanism is the one that the treasury had demanded during the negotiations.

The standoff had lasted since 2020, when the government decided not to pay for the association while the dispute over the Northern Ireland protocol continued, and the laboratories lost the places in the collaborations that they had joined for decades.

The universities had warned that the loss was not only the money. The British groups had been the partners in the networks of the synchrotrons and the clinical trials, and the young researchers had moved to the continent to keep their projects, and the academies had put the figure of the damage at several thousand posts.

What the return restores is the place of the country in the programmes that it helped to design. The officials have said that the first calls will open in the winter, and the institutes have begun to prepare the bids, and the negotiators have said that the deal is the model for the association of other countries that are outside the union."""
},
{
 "date": "2023-09-12T22:00:00+08:00",
 "slug": "a-fire-in-a-hanoi-apartment-block-kills-fifty-six",
 "name": "河内公寓火灾",
 "title": "A fire in a Hanoi apartment block kills fifty-six",
 "cat": "news",
 "description": "Flames in a nine-storey building on a narrow street in the Vietnamese capital trap the residents behind the bars of the balconies, and fifty-six die in the worst fire the city has recorded.",
 "body": """A fire broke out in a nine-storey apartment building on Khuong Ha street in the Thanh Xuan district of Hanoi late on 12 September, and fifty-six people died and thirty-seven were injured, and most of the dead were found in the stairwell and in the rooms of the upper floors.

The building held about a hundred and fifty residents, and the flames started in the area where the motorbikes are parked at the ground floor, and the smoke filled the single staircase within minutes.

Residents who escaped said that the bars on the windows and the balconies had kept them inside, and that the only way out was the front door, and the videos taken from the street show people jumping from the third and the fourth floors.

Firefighters arrived within ten minutes and could not reach the upper floors with the ladders, and the crews broke the walls of the neighbouring buildings to get into the rooms, and the operation lasted through the night.

The owner of the building was arrested on the charge of violating the fire safety rules, and the police said that the structure had been built as a family house and had been divided into the small flats without the permit, and that the exits had been blocked.

The city has ordered the inspection of the buildings of the same kind, and the number of those is in the thousands in the districts around the industrial parks, and the workers who rent the rooms are the migrants from the provinces.

What the fire has opened is the argument about the housing that the industrial growth has produced. The government has said that the new rules for the rented blocks will be issued before the end of the year, and the families of the victims have asked for the compensation, and the funeral rites were held in the week that followed."""
},
]
batch.run(POSTS)
