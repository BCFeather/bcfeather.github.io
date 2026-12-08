#!/usr/bin/env python3
import sys
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import run

POSTS = [
{
"slug": "a-week-of-tornadoes-kills-more-than-forty-across-five-states",
"title": "A week of tornadoes kills more than forty across five states",
"date": "2025-04-05T23:00:00+08:00",
"cat": "news",
"description": "Repeated outbreaks from Arkansas to Ohio produced more than 100 confirmed tornadoes, some on the ground for 30 miles, and killed at least 45 people in a single week.",
"body": """A week of severe weather across the Mississippi and Ohio valleys produced more than 100 confirmed tornadoes between 2 and 6 April and killed at least 45 people from Arkansas to Ohio. The deadliest day was 2 April, when a long-track tornado crossed the Mississippi River into Tennessee and stayed on the ground for more than 30 miles.

The storms came from a stalled front that drew warm, moist air north from the Gulf and held it against a cold air mass over the Great Lakes. Forecasters at the Storm Prediction Center had issued moderate and high risk outlooks three days in advance, which gave emergency managers time to open shelters.

Damage surveys found that many of the deaths occurred in mobile homes and in buildings without basements, a pattern repeated in every outbreak in the region. Wind speeds in the strongest tornadoes were estimated at EF3 to EF4, and several communities lost their water towers and their power substations as well as their roofs.

Electricity was the slow part. More than 400,000 customers lost power at the peak, and some rural cooperatives reported restoration times measured in weeks because the poles had to be replaced along roads that were blocked by debris.

Insurance will absorb most of the loss. Firms that model catastrophe risk put the insured cost above 10 billion dollars, one of the larger figures for a non-hurricane event in the region, and the claims will arrive at a moment when several carriers have already withdrawn from writing homeowners' policies in storm-prone counties.

The seasonal arithmetic is the one that matters for the year. Tornado activity in April depends on the position of the jet stream and on Gulf moisture, and the pattern that produced this outbreak is one that forecasters expect to recur while La Niña conditions persist into the summer."""
},
{
"slug": "thousands-of-rallies-answer-a-policy-with-a-slogan",
"title": "Thousands of rallies answer a policy with a slogan",
"date": "2025-04-05T23:30:00+08:00",
"cat": "news",
"description": "The Hands Off demonstrations filled streets in more than 1,000 cities and towns, drawing a crowd that organisers counted in the millions and that police did not dispute.",
"body": """The Hands Off demonstrations on 5 April brought crowds into more than 1,000 cities and towns, the largest single day of protest since the administration took office in January. Organisers put the total in the millions and several city police departments reported turnouts in the tens of thousands.

The coalition behind the day was broad and loosely organised. Indivisible groups, labour unions, civil rights organisations and disability advocates each brought their own lists and their own issues, from tariffs to Medicaid to the detention of legal residents.

The numbers give the movement its shape. Rallies in Washington, New York, Chicago and Los Angeles drew the largest crowds, and smaller towns in Republican districts held events that organisers described as the ones worth watching, since they were aimed at the legislators who would have to vote on the budget.

The administration's response was dismissive and brief. Officials said the protesters were the same people who had lost the election, and the president posted about the day while it was still under way, calling it a distraction from the country's gains.

Legislative consequences are the open question. Protests change turnout and donations, and they do not change votes in a chamber where the majority has already passed its budget resolution. The groups that organised the day have said they will return to town halls during the recess, a tactic that has produced results in earlier cycles.

What the day demonstrated was capacity. A coalition assembled in ten weeks moved people in every state on a single Saturday, and its email lists grew by a figure its organisers have not published. Capacity of that kind is a threat in the next election and a comfort in the next month."""
},
{
"slug": "harvard-refuses-a-list-of-demands-and-loses-2-2-billion",
"title": "Harvard refuses a list of demands and loses 2.2 billion dollars",
"date": "2025-04-16T22:20:00+08:00",
"cat": "news",
"description": "The administration froze federal grants and contracts after the university rejected conditions covering hiring, admissions and governance, and Harvard sued within a week.",
"body": """Harvard rejected a set of conditions attached to its federal funding on 14 April and lost access to about 2.2 billion dollars in grants and contracts the same day. The conditions had been sent in a letter the previous week and covered hiring practices, admissions criteria, governance of several departments and the auditing of programmes by an outside firm.

The letter described the changes as necessary to restore confidence in the university's compliance with civil rights law, and it set a deadline measured in days. The university's president, Alan Garber, answered that no institution could accept the terms without surrendering the independence that makes its research worth funding.

The money involved is not a single grant. Harvard receives federal support across medical research, science facilities and student aid, and roughly 80 per cent of its sponsored research budget comes from the government. A freeze of that size reaches laboratories that employ postdoctoral researchers on annual contracts and clinical trials that enrol patients.

The university sued in federal court on 21 April, arguing that the government cannot condition funding on unrelated changes to internal governance and that the demand violated the First Amendment. The complaint asked for the freeze to be lifted while the case proceeds.

Similar letters went to other universities through the spring, and several negotiated. Columbia accepted a package that included a new disciplinary process and a review of its Middle Eastern studies department in March, and Princeton had its grants frozen days before Harvard's letter arrived.

The wider consequence concerns who does the research. Graduate students on federal traineeships, hospitals running trials with federal oversight and states whose public universities depend on the same agencies all face a funding environment where an administrative letter can stop work in a week, with no hearing and no stated standard."""
},
{
"slug": "a-supreme-court-ruling-redraws-the-line-around-sex",
"title": "A supreme court ruling redraws the line around sex",
"date": "2025-04-16T23:40:00+08:00",
"cat": "society",
"description": "The United Kingdom's Supreme Court ruled unanimously that sex in the Equality Act means biological sex, a decision that reaches single-sex services, sport and how employers record staff.",
"body": """The United Kingdom's Supreme Court ruled unanimously on 16 April that the word sex in the Equality Act 2010 refers to biological sex and not to a certificate of acquired gender. The judgment ended a five-year argument about how a 15-year-old statute should be read in Scotland and settled the question for the whole country.

The case reached the court through a challenge to guidance issued by the Scottish government, which had told public bodies to treat a gender recognition certificate as changing a person's sex for the purposes of the act. The court held that the guidance was wrong and that the act's definitions had to be read as Parliament wrote them.

Its practical effect runs through services that are provided separately for men and women. Refuges, hospital wards, changing rooms, prisons and school sports can be organised on the basis of biological sex, and providers that do so are not discriminating unlawfully against transgender people, a conclusion that advocacy groups on both sides read as a change of legal footing.

Employers now face a record-keeping question. Occupational health records, pension tables and equal-pay reporting have used sex and gender interchangeably for years, and the ruling means the two categories must be separated where the law uses them differently.

The court was explicit about the limits. It said the judgment did not remove protection for transgender people, who remain covered by the characteristic of gender reassignment, and that a provider excluding a trans woman from a service still has to justify the exclusion as proportionate.

Both sides claimed the ruling as a victory within hours, which is usually a sign that the judgment answered the legal question and left the political one open. Scotland's government said it would revise its guidance, and the equality commission said it would publish interim advice for employers within weeks."""
},
{
"slug": "gunmen-kill-tourists-in-a-kashmiri-meadow",
"title": "Gunmen kill tourists in a Kashmiri meadow and the two armies mobilise",
"date": "2025-04-22T22:00:00+08:00",
"cat": "news",
"description": "Twenty-six people died in an attack on visitors at Baisaran, India blamed a Pakistan-based group, and within a day the two countries had suspended a water treaty and closed their border.",
"body": """Gunmen opened fire on tourists in the meadow of Baisaran, above the Kashmir town of Pahalgam, on 22 April, killing 25 visitors and a local guide. The attackers separated the men from the women and shot those who could not show a religious text, according to survivors quoted by Indian officials.

The Resistance Front, an outfit that Indian intelligence links to Lashkar-e-Taiba, claimed the attack. India's government called it an act of war by a state that harbours the group, and the foreign ministry announced measures within a day.

Those measures were economic and legal before they were military. India suspended the Indus Waters Treaty, which has governed the sharing of six rivers since 1960 and which India had never before paused, and closed the main border crossing. Visas for Pakistani nationals were cancelled and Pakistan's diplomatic staff were reduced.

Pakistan denied involvement and offered a joint investigation, a proposal India rejected. Both governments recalled ambassadors and both air forces moved aircraft forward, and skirmishes along the line of control killed soldiers on both sides through the following fortnight.

The water treaty is the part with the longest reach. Its terms allocate the western rivers to Pakistan and the eastern to India, and India is permitted to build run-of-river projects on the western rivers without storing their flow. Suspending the arrangement allows those projects to be expanded, a change measured in years and in the wheat fields of Punjab.

Tourism in Kashmir had recovered in 2024 to its highest visitor numbers since 2019, and the attack was aimed at exactly that recovery. The valley's hotels emptied within a week, and the state government closed the colleges that the season fills."""
},
{
"slug": "spain-and-portugal-go-dark-for-ten-hours",
"title": "Spain and Portugal go dark for ten hours",
"date": "2025-04-28T23:50:00+08:00",
"cat": "technology",
"description": "A voltage collapse cut power to 55 million people across the Iberian peninsula at midday, stopped trains and card payments, and took the grid nine hours to rebuild from the north.",
"body": """Electricity across Spain and Portugal failed at about 12.33 on 28 April, cutting power to some 55 million people and stopping trains, traffic lights, card terminals and mobile networks. Supply was restored progressively through the afternoon and the last regions came back after nine hours.

The sequence began in the south. Voltage oscillations appeared in the network in the morning, and the system lost generation faster than it could import replacement power from France. Two large solar plants and several combined-cycle units tripped, and the loss cascaded until the interconnection with France separated and the peninsula became an island of demand with almost no supply.

Nuclear plants in Spain went into automatic shutdown, which is the designed response to a sudden loss of grid frequency. Restarting them requires an external supply and takes hours, and the grid operator had to black-start the system from hydroelectric stations and from gas plants that can start without grid power.

The human effects were the visible ones. Madrid's metro evacuated trains, hospitals switched to generators, airports kept landing aircraft on backup systems and the high-speed rail network stopped with trains stranded between stations. Card payments failed in shops that had no cash drawers and no internet.

The economic effect was quick and narrow. Industrial output paused for a shift, and the market reaction was small, since the exchanges had closed the question before the power returned. The reputational effect was larger, since Spain had until then operated without a system-wide blackout.

What the incident will change is the modelling. Grid operators have written for years that inverter-based generation reduces the inertia that holds frequency steady, and the peninsula has the highest share of wind and solar in Europe. A system that runs on inverters has to buy its inertia somewhere, and the cost of that is now a line in a budget rather than a footnote in a paper."""
},
{
"slug": "a-camp-of-displaced-families-is-overrun-in-darfur",
"title": "A camp of displaced families is overrun in Darfur",
"date": "2025-04-11T23:10:00+08:00",
"cat": "news",
"description": "The Rapid Support Forces entered Zamzam camp outside El Fasher, where famine had been confirmed, and killed hundreds in days according to the agencies that could still count.",
"body": """The Rapid Support Forces entered the Zamzam camp outside El Fasher in the first two weeks of April and overran the city that the camp adjoins, killing hundreds of displaced people in days. Aid agencies that had staff in the camp reported shootings, the burning of shelters and the looting of food stores, and most suspended operations.

The camp held about 500,000 people who had fled earlier phases of the war in Darfur. Famine was confirmed there in August 2024, the first such declaration in the world in seven years, and the deliveries that kept it short of starvation depended on convoys through El Fasher's airfield and on the roads from Chad.

Those routes closed with the fighting. The World Food Programme lost warehouses, and its partners reported that the camp's residents had begun to move on foot towards Tawila and towards the border, distances measured in days and in water.

Verification has been slow. The World Health Organization said it had confirmed attacks on health facilities, including the city's main hospital, and satellite imagery showed entire residential blocks burnt. The count of the dead ranges from several hundred to more than a thousand depending on the source, and none of the figures can be checked.

The strategic picture explains the timing. The army held El Fasher and its airport, the last major urban centre in Darfur outside the paramilitary force's control, and the force had besieged it for a year. Taking it closes that front and opens the whole of Darfur to a single authority.

The political consequence is regional. Chad has taken in more than a million Sudanese and closed its border in February, and the camps on the other side of the frontier are already full. A further movement of this size has nowhere to go, which is the reason the agencies keep using the word catastrophe."""
},
{
"slug": "carney-wins-a-minority-and-a-mandate-against-annexation",
"title": "Carney wins a minority and a mandate against annexation",
"date": "2025-04-29T23:30:00+08:00",
"cat": "news",
"description": "The Liberals took 169 seats under Mark Carney, four short of a majority, after a campaign dominated by tariffs and by a president who kept suggesting Canada should join the United States.",
"body": """The Liberal Party won 169 seats in Canada's federal election on 28 April, four short of a majority, and Mark Carney became prime minister after a campaign that turned on a single outside threat. The Conservatives took 144 seats, the New Democratic Party seven and the Bloc Québécois 22.

Turnout reached 68.6 per cent, the highest in a generation, and the shift was concentrated in Ontario and Quebec, where the Liberals recovered seats they had lost in 2021. The party had trailed by 20 points in the polls in January, before the resignation of Justin Trudeau and the leadership race that Carney won in March.

The campaign's subject arrived from the south. The American president had spoken of annexing Canada, imposed tariffs on steel, aluminium and then on cars, and repeatedly referred to the prime minister as a governor. Carney answered with a phrase that became the campaign's slogan, and with a list of counter-tariffs on American goods worth 30 billion dollars.

His mandate is a minority one, which means legislation requires one of the smaller parties. The Bloc has said it will support measures that protect Quebec's aluminium and dairy sectors, and the New Democrats have set conditions on pharmacare and housing that the previous parliament had already written into law.

The economic problem he inherits is specific. About 75 per cent of Canadian exports go to the United States, and the tariff schedule that took effect in March covers cars, energy and agricultural products. Diversifying that trade is a decade-long project, and the budget that funds it has to be passed by a parliament in which his party holds 169 of 343 seats.

What the result changed was the political weather. A country that had spent a decade arguing about its own government spent five weeks arguing about its existence, and the party that made the argument best won the seats that decided it."""
},
]
run(POSTS)
