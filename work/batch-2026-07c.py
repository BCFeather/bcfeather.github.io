#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-07-22T22:00:00+08:00",
"slug": "ebola-crosses-a-thousand-deaths-and-is-still-climbing",
"title": "Ebola crosses a thousand deaths and is still climbing",
"cat": "World",
"description": "The outbreak of Ebola in the eastern Congo and in Uganda passed a thousand deaths in July, the third largest on record, and the agencies said the past month had spread faster than any previous outbreak.",
"body": """The Ebola outbreak that began in the eastern Congo and spread into Uganda passed a thousand deaths in July, and the World Health Organization's director general told a briefing in Geneva that it had become the third largest outbreak on record. The same briefing said the previous month had been the fastest month of transmission in the history of the disease, which is a statement about the response rather than about the virus.

The geography is the part that explains the speed. The outbreak started in the provinces that border Uganda and Rwanda, it has moved through the trading towns on the roads rather than along the rivers, and the cases have appeared in the camps where the displaced from the eastern conflict have been living. A virus that arrives in a camp of 30,000 people arrives in a place where the isolation wards are a tent.

The response has been the vaccination and the tracing. The stockpile of the vaccine that the agencies keep for emergencies was released in the first weeks, the rings of contacts have been vaccinated around each case, and the teams have been tracing the people who travelled on the buses. A strategy that works on a known list of contacts is a strategy that struggles in a population that moves, and the east of the Congo has been moving for a decade.

The conflict is the reason the tracing is incomplete. The armed groups control the roads between the towns, the health workers have been attacked in the past, and the burial practices that transmit the virus have continued in the villages where the teams cannot reach. An outbreak in a war zone is an outbreak whose curve is decided by the security rather than by the medicine.

The treatment is the other part that has changed since 2014. The monoclonal antibodies that were tested in the outbreak of 2018 are now the standard, the treatment centres that the agencies build are the ones that the patients are referred to, and the survival rate in the treated patients has been far above the rate of the untreated. A thousand deaths in an outbreak with the drugs is a number that the responders read as access.

What the next phase depends on is the money and the politics. The agencies have asked for several hundred million dollars, the donors have been slow, and the neighbouring governments have kept the borders open with the screening that the protocol requires. An outbreak that crosses three borders is one that the region decides, and the region has been more cooperative than it was in 2019.""",
},
{
"date": "2026-07-25T22:00:00+08:00",
"slug": "a-car-drives-into-the-crowd-at-berlin-pride",
"title": "A car drives into the crowd at Berlin Pride",
"cat": "World",
"description": "A car drove into the crowd at the Berlin Pride march on 25 July, killing one person and injuring 29, and the police detained a suspect while the city's mayor spoke of an attack on the city's openness.",
"body": """A car drove into the crowd at the Berlin Pride march on 25 July, killing one person and injuring 29, several of them seriously, and the police detained a suspect near the scene within the hour. The vehicle entered the route from a side street in the district around Nollendorfplatz, the marshals had closed the barriers, and the crowd was dense at the time.

The event is the largest of its kind in the country. Berlin Pride draws hundreds of thousands of people to the streets between the Tiergarten and the Kreuzberg, the route is guarded by the private marshals and by the police, and the organisers have been coordinating with the senate for two decades. A vehicle that reaches the crowd is a vehicle that gets past a plan designed for a political march rather than for a hostile driver.

The response was the one that the city has rehearsed. The police closed the route, the fire service treated the injured in the street, and the organisers cancelled the rest of the march and asked the participants to leave in groups. A city that has held this march for four decades and lived through the attack of 2016 has the procedure ready, and the procedure worked.

The investigation is at the stage where the motive is the question. The police have said the suspect is a resident of the city with no known connections to the organised groups, the prosecutors have taken the case, and the vehicle was rented. A rented car and a lone driver is the pattern that the security services have been warning about since the attacks of the 2010s, and the pattern is the one that the measures find hardest.

The political reaction was immediate in the senate and it was split in the country. The mayor described it as an attack on the openness of the city, the interior senator promised more barriers and more police at the large events, and the federal interior minister said the vehicle attacks were the threat the services had been tracking. A march that is cancelled is a march that the debate about the bollards will refer to for years.

What the event means for the season is the security of the calendar. Berlin has the marathon in September and the Christmas markets in December, the two formats where the crowds are dense and the vehicles can reach, and the police have been installing the barriers at both since 2017. A single car on a Saturday in July is a small event that arrives in the middle of the argument about how much of the city has to be fortified.""",
},
{
"date": "2026-07-19T22:00:00+08:00",
"slug": "a-quake-in-the-andes-kills-five",
"title": "A quake in the Andes kills five",
"cat": "World",
"description": "A magnitude 6.1 earthquake struck the Junín region of Peru on the night of 18 July, killing at least five people, injuring more than 20 and leaving about 300 without homes, in a department that sits on the fault line of the central Andes.",
"body": """An earthquake struck the Junín region of central Peru on the night of 18 July, killing at least five people, injuring more than 20 and leaving about 300 people displaced, according to the civil defence institute. The epicentre was in the highlands east of Lima, the shaking was felt in the capital, and the first reports came from the villages where the adobe houses stand on the slopes.

The region is the one that Peruvian seismology expects to move. The country sits on the boundary where the Nazca plate slides under the South American one, the coastal cities have the reinforced buildings, and the highland villages have the adobe that collapses in the first seconds. A magnitude of 6.1 at a shallow depth in the Andes is an event whose toll is decided by the material of the walls.

The response is the one that the institute runs from the coast. The helicopters reached the villages in the morning, the army's engineers cleared the roads, and the ministry of housing sent the temporary shelters that the stockpile holds. A country that has been through the earthquakes of 2007 and 2018 has the stockpile ready, and the stockpile is the reason the numbers stay small.

The reconstruction is the file that the last two events left open. The programme that rebuilt the coastal towns after 2007 has been slow in the highlands, the adobe houses that were damaged in 2018 have been repaired with the same material, and the building code that the ministry published has never been enforced outside the cities. A quake that kills five people in the villages is a quake that kills in the houses that the code does not reach.

The economy of the department is the other cost. Junín grows the potatoes and the maize that feed the markets of Lima, the roads that the trucks use are the ones that the landslide closed, and the mines in the passes have stopped for the inspection. A highland economy that loses a week of transport loses the season's margin, and the margin is what the households live on.

What the event adds to the national argument is the money for the retrofits. Peru has been debating a levy on the mining companies for the prevention, the regional governments have been asking for the transfers, and the congress has not passed the law. A quake that arrives before the law is a quake that the next session of the congress will be asked about.""",
},
{
"date": "2026-07-31T22:00:00+08:00",
"slug": "an-el-nino-that-has-just-started",
"title": "An El Niño that has just started",
"cat": "World",
"description": "The World Meteorological Organization's outlook at the end of July put Pacific sea-surface temperatures nearly three degrees above normal and forecast heat across almost every land area through October, with the food agencies warning of 45 million people at risk.",
"body": """The World Meteorological Organization published its outlook on 31 July with a forecast that almost every land area on earth would be hotter than normal between August and October, and it put the sea-surface temperatures in the key Pacific monitoring regions at nearly three degrees above the average. The event is an El Niño that has only just begun, and the ocean that drives it has never been this warm this early in a cycle.

The mechanism is the one the textbooks describe. The trade winds weaken, the warm water that normally sits in the west of the Pacific spreads east, and the rain that follows it moves with the warm pool, which is why the floods and the droughts appear in the places that are thousands of kilometres apart. A three degree anomaly is the largest that the records hold for July, and the forecasts have been revised upward twice since June.

The food consequence is the one the agencies quantify. The world food programme has said that as many as 45 million people could face acute food insecurity as a result of the heat and the harvest failures, the fertiliser prices have risen with the energy costs of the Gulf war, and the importers in the Sahel and in the Horn have been buying at the top of the market. A failed harvest in a country that imports its grain is a payment crisis before it is a hunger crisis.

The monsoon is the regional half of the picture. India's rainfall has been well below average, the reservoirs that the kharif crop depends on have been drawn down, and the forecast for August is drier than the long-term mean. A subcontinent of a billion people whose agriculture waits for four months of rain is the largest single exposure in the forecast, and the government's response will be the one the markets price.

The heat itself is the part that kills. The organisation has said the deaths from the extreme heat are undercounted everywhere, the cities that have adopted the action plans are the ones with the early warnings, and the outdoor workers in the informal settlements are the ones outside both. A summer that breaks the records is a summer whose mortality appears in the following winter's statistics, and the attribution takes a year.

What the forecast changes is the planning horizon. The agencies are asking the governments to pre-position the food and the water before the harvest fails, the insurers have been repricing the crop cover, and the utilities have been buying the peak power. An El Niño that is announced in July is an event that the institutions have three months to prepare for, and the preparation is cheaper than the response.""",
},
{
"date": "2026-07-22T22:00:00+08:00",
"slug": "the-louvre-reopens-a-gallery-without-its-jewels",
"title": "The Louvre reopens a gallery without its jewels",
"cat": "World",
"description": "The Louvre reopened the Apollo gallery on 22 July, nine months after the jewel heist that closed it, with a new display that puts the decorative arts of the room itself at the centre and leaves the cases of the crown jewels empty.",
"body": """The Louvre reopened the Apollo gallery on 22 July, nine months after the robbery that took the crown jewels and closed the room, and the new display is built around the decoration of the gallery rather than around the objects that were kept in it. The museum's announcement described the change as a refocusing on the architecture and on the history of the room, and the cases that held the jewels are now part of the explanation of the theft.

The gallery is the one that the kings built. It was decorated for Louis XIV in the 1660s, it has been the setting for the crown jewels since the nineteenth century, and its ceiling and its tapestries are the reason it is a listed room in a listed palace. A room that is reopened without its contents is a room that the curators can present as a work in itself, which is what they have chosen to do.

The robbery is the event that the display now refers to. The thieves entered through a window on the first floor in October 2025, they cut the cases and left in seven minutes, and the eight pieces that they took included the emerald and diamond set of the second empire. A theft of that speed in a room with the alarms is the reason the museum has been reviewing its security rather than only its displays.

The security review is the part that the visitors will notice. The museum has installed the barriers at the windows, it has cut the number of the entrances to the wings, and it has moved the most valuable pieces to the vault that the staff call the strongroom. A palace that is also a fortress is the compromise that the directors of the great museums have been making since the 1990s.

The attendance is the measure that the museum watches. The Louvre has been losing visitors since the pandemic, the ticket price rose in 2024, and the room that the tourists queue for is the Mona Lisa rather than the Apollo gallery. A gallery that reopens as an architectural exhibit is a gallery that the public will see in twenty minutes, and the curators know it.

What the theft has changed in the museum world is the insurance and the loans. The French state guarantees the national collections itself, the foreign loans have become harder to obtain, and the lenders have been asking for the conditions that the Louvre could not meet in October. A gallery that lost its jewels is a gallery that the next exhibition will be built around, and the loans will arrive with more clauses.""",
},
]

if __name__ == "__main__":
    run(POSTS)
