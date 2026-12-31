#!/usr/bin/env python3
"""2025-01 and 2025-02 top-up (17 posts)."""
import sys
sys.path.insert(0, "work")
from w2023 import run

POSTS = [
{"date": "2025-01-06T08:45:00+08:00", "slug": "a-battery-swap-station-serves-two-hundred-taxis",
 "title": "A battery swap station serves two hundred taxis",
 "description": "A depot swapped 12,000 packs in 3 months at 90 seconds a car, reported on 3 January.",
 "cat": "technology", "body": """A taxi that charges for 40 minutes loses 3 fares and a pack that a station swaps in 90 seconds loses one, and a depot that serves 200 cars is the scale at which a swap pays for a building. A swap of 12,000 packs in 3 months is a utilization that an operator reports. The cost of a pack is the part that a station's economics rest on.

An operator reported on 3 January that a depot of 8 bays swapped 12,000 packs in 3 months for 200 taxis at 90 seconds a car. The depot holds 60 packs and charges them at 60 kilowatts. The station cost 3 million euros.

The 90 seconds is the time the operator reports, since a bay that lifts a car and drops a pack in 90 seconds serves 30 cars an hour and a taxi that charges in 40 minutes takes a bay for a half of a shift, and the depot's 8 bays serve 600 swaps a day. The packs are 40 kilowatt hours. A pack at 6,000 gives the depot 360,000 of stock.

The pack is the mechanism, since a swap needs a pack that is a standard size and a car that is designed around it, and a maker that sells a car with a swap has to give the pack a connector that a bay can open. The depot's cars are one model. A second model needs a second line of packs.

A depot is also a depot that a grid connection sizes, since 60 packs at 60 kilowatts draw 3.6 megawatts and a site with a supply of 1 megawatt charges a pack overnight, and the operator's site has 4 megawatts with a battery of 2 to buffer a peak. The depot's power bill is 40,000 a month. A tariff at a night rate covers the charge.

What would make the model spread is a pack that two makers share, since a depot of 200 cars of one model is a business and a depot that serves 3 models needs a standard that a consortium sets. The operator has 2 makers in a discussion. A standard pack at 40 kilowatt hours across 3 models would let a city's 4,000 taxis use 20 depots, which the operator's own plan puts as the density at which a station returns its 3 million in 4 years."""},

{"date": "2025-01-06T15:30:00+08:00", "slug": "a-glacier-lake-drains-and-a-valley-is-warned",
 "title": "A glacier lake drains and a valley is warned",
 "description": "A lake of 4 million cubic metres emptied in 9 hours and a siren gave 40 minutes, on 2 January.",
 "cat": "science", "body": """A lake that forms behind a moraine above a valley grows until the ice that holds it gives way and a flood of 4 million cubic metres reaches a village in 40 minutes. A siren that a sensor triggers is the warning that a valley's plan depends on. The moraine's height is the number that a survey watches.

A monitoring service reported on 2 January that a glacier lake of 4 million cubic metres drained in 9 hours and that its siren gave the valley 40 minutes. The lake had grown for 3 summers behind a moraine of 20 metres. The flood reached a bridge and took 200 metres of a road.

The 40 minutes is the warning the service reports, since a sensor that reads a lake's level to a centimetre sends an alarm when it falls 20 in an hour and a flood that travels 8 kilometres at 12 kilometres an hour arrives in 40. The village has 300 residents. A warning of 10 minutes is the level at which a road can be closed.

The moraine is the mechanism, since a ridge of a till that a glacier pushed holds a lake until a channel melts through it and a channel that opens at the top erodes in hours, and a lake that is 20 metres deep releases an energy that a calculation gives as a flood. The service's model put the peak at 300 cubic metres a second. A moraine that is 30 metres holds a lake of 8 million.

A lake is also a lake that a satellite sees grow, since a survey that maps a surface twice a year measures an area and a depth that a model converts to a volume, and a lake that grows 10 per cent a year reaches a threshold in 4. The service's satellites are 2. A lake that is under a cloud for a month is a lake that a sensor covers.

What would protect the valley is a channel that a project cuts at 18 metres, since a lake that spills at 18 keeps a freeboard and a drain that is 200 metres of a trench costs 400,000. The service has proposed a channel for 3 lakes. A channel at 18 metres on the 12 lakes that a survey lists would cost 5 million, which the region's own budget for a road repair after one flood already exceeds and which one valley has built with a grant."""},

{"date": "2025-01-13T10:20:00+08:00", "slug": "an-economy-grows-a-tenth-and-a-cut-follows",
 "title": "An economy grows a tenth and a cut follows",
 "description": "Output rose 0.1 per cent in the quarter and the bank cut by a quarter point, on 9 January.",
 "cat": "economy", "body": """A quarter of 0.1 per cent growth is a quarter in which an economy stood still and a bank that cuts on that number is a bank that reads a slack rather than a price. A cut of a quarter point from 3.5 is the first in 2 years. The vote that a committee took is the part that a market reads.

A central bank cut its rate by a quarter point to 3.25 on 9 January after a quarter in which output rose 0.1 per cent. The vote was 7 to 2 and the statement named a slack in the labour market. The bank's forecast for the year is 0.9 per cent.

The 0.1 is the figure the statistical office reports, since a quarter at 0.1 follows 2 at 0.2 and a year at 1.0 against a capacity of 1.4 leaves a gap that a rate can close, and the office's revision took the third quarter from 0.2 to 0.1. The bank's estimate of a potential is 1.4. A gap of 0.4 is the level at which a wage stops rising.

The slack is the mechanism, since an unemployment that rose from 4.0 to 4.4 in a year and a vacancy that fell from 1.1 million to 800,000 give a bank a reason to cut before a price falls, and a wage that is still at 5 falls with a lag of 2 quarters. The bank's survey puts a wage at 4.9. A wage at 4 by the summer would confirm the cut.

A cut is also a cut that a mortgage market passes on, since a tracker that follows the rate by 1 point falls within a month and a fixed rate that a bank prices on a swap falls before the meeting. The market's 2-year swap fell 15 basis points in a week. A borrower on a tracker saves 25 a month.

What would tell whether the cut is enough is a quarter at 0.4, since a rate at 3.25 with a growth at 0.4 holds a gap and one at 0.1 needs a second cut. The bank meets in March and the market prices a cut at 40 per cent. A second cut in the spring would take the rate to 3.0, which the bank's own model puts as the level at which a growth returns to a capacity and which 2 of the 9 members argued for in January."""},

{"date": "2025-01-13T16:05:00+08:00", "slug": "a-theatre-reopens-with-a-thrust-stage",
 "title": "A theatre reopens with a thrust stage",
 "description": "A house of 900 seats lost 200 stalls to a stage that reaches into the room, on 10 January.",
 "cat": "culture", "body": """A theatre that puts a stage at one end seats 900 and a stage that reaches into the room seats 700 with a seat no further than 12 metres from an actor. A reopening after 3 years is a building that a company has rebuilt around a form. The seats that a house gave up are the number that a decision cost.

A theatre reopened on 10 January after a rebuild of 60 million with a thrust stage that seats 700 against 900 before. The stage reaches 8 metres into the stalls and the furthest seat is 14 metres away. The house sold 90 per cent of its seats in the first month.

The 200 is the number of seats the house lost, since a thrust that takes 8 metres of a stalls removes 200 and a house at 700 with a ticket at 40 earns 28,000 a night against 36,000, and a company that plays 200 nights a year loses 1.6 million of a potential. The house's grant is 4 million. A sell-out at 700 covers 2 more weeks than a house at 900 at 80 per cent.

The thrust is the mechanism, since an actor who is surrounded by a house on 3 sides plays to a room rather than to a wall and a director who uses the depth stages a scene that a proscenium hides, and the form puts 40 per cent of the audience within 8 metres. The house's sightlines are 12. A proscenium puts the front row at 6 metres and the back at 30.

A house is also a house that a company's repertoire decides, since a musical that needs a wing and a fly tower cannot use a thrust and a play that is built for it gains a silence that a recording cannot show. The company's season has 4 plays and 1 musical. A musical moves to a second house.

What would settle the form is a season of a full house, since a house at 700 that sells 95 per cent earns more than one at 900 at 70 and a company that plays 30 more nights a year covers the loss of a seat. The house's advance sale is 60 per cent. A year at 95 per cent would give 26.6 million against 25 of the old house, which the company's own business case puts as the point at which the form pays and which the first month's 90 per cent suggests."""},

{"date": "2025-01-27T11:10:00+08:00", "slug": "a-shingles-vaccine-holds-for-ten-years",
 "title": "A shingles vaccine holds for ten years",
 "description": "A follow-up of 20,000 adults found protection at 85 per cent, reported on 23 January.",
 "cat": "science", "body": """A shingles that follows a nerve leaves a pain for a year in a patient of 70 and a vaccine that holds for a decade is a dose that a clinic gives once. A follow-up of 20,000 adults is the duration that a regulator's label needs. The protection in the oldest group is the number that a payer asks for.

A company reported on 23 January that a shingles vaccine held 85 per cent protection at 10 years in a follow-up of 20,000 adults. The vaccine is given in 2 doses and the trial's oldest group is 80 and over. The follow-up found 90 per cent protection against a post-herpetic pain.

The 85 is the figure the follow-up reports, since a protection at 85 for 10 years against 97 in the first year is a decay that a booster would answer and a patient of 80 who is protected at 80 has a risk that a clinic can weigh. The follow-up's cases are 400. A booster at 10 years would add 3 years of a protection.

The virus is the mechanism, since a varicella that a patient carries from a childhood reactivates when a cell's immunity falls and a vaccine that raises a T cell response holds it, and an adjuvant that a company uses gives an older patient the response of a younger one. The vaccine's adjuvant is a squalene. A vaccine without it protects at 60.

A vaccine is also a vaccine that a pharmacist gives, since a dose that a pharmacy can give without a doctor reaches a patient of 70 who does not visit a clinic and a programme that a pharmacy runs in a city vaccinates 3 times the number. The company has 40,000 pharmacies. A dose at 200 covers a cost.

What would make the vaccine a programme is a booster at 10 years at 100, since a protection at 85 that a patient keeps for a decade at 400 for 2 doses is a cost that a payer weights against a pain that costs 8,000, and a booster at 100 adds 2 decades. The company has a trial of a third dose. A schedule of 2 doses and a booster would cut the cases in a cohort of 80 by 60 per cent, which the company's own model puts as the effect and which the 10-year data now supports."""},

{"date": "2025-01-27T16:40:00+08:00", "slug": "a-city-prices-a-parking-by-a-demand",
 "title": "A city prices its parking by a demand",
 "description": "A meter that rises with an occupancy cut a search time by 4 minutes, reported on 24 January.",
 "cat": "economy", "body": """A driver who circles a block for 8 minutes looking for a space puts a car on a street and a meter that charges more when a bay is full moves a car to a bay that is not. A pricing that a city adjusts every 3 months is a demand that a sensor measures. The minutes of a search are the number that a study reports.

A city reported on 24 January that a parking price that adjusts to an occupancy cut the time a driver spends looking for a bay by 4 minutes. The city's rate rose from 2 to 4 euros an hour in 3 districts and fell to 1 in 2. The study covered 2 years and 400 sensors.

The 4 minutes is the figure the study reports, since a district at 95 per cent occupancy has a driver who circles for 8 and a district at 80 has one who parks in 4, and the study's count of a search is a camera and a phone. The city's revenue rose 8 per cent. A rate that is too high empties a bay.

The occupancy is the mechanism, since a bay that is full at a price signals that a street is worth more than the meter charges and a price that rises until 1 bay in 5 is free leaves a space for a driver who needs one. The city's target is 85 per cent. A district that holds 85 has a flow of 4 cars an hour in a bay.

A meter is also a meter that a shop's takings follow, since a district that charges 4 loses a shopper who stays 10 minutes and a district that charges 1 gains one who stays an hour, and the city's survey found 40 per cent of the traders in favour. The city has a permit for a resident. A permit at 200 a year keeps a car off a street.

What would settle the policy is a delivery that a van makes, since a loading bay that is priced at 4 an hour is a bay that a van avoids and a street that loses a delivery loses a shop, and the city has added 40 bays for a loading at a lower rate. A programme of 400 sensors across a city would cost 2 million and return 4 in a revenue and a time, which the city's own appraisal puts as the case for the next 8 districts."""},

{"date": "2025-02-03T09:00:00+08:00", "slug": "a-solar-cell-record-falls-at-thirty-four-per-cent",
 "title": "A solar cell record falls at thirty-four per cent",
 "description": "A triple junction cell reached 34.6 per cent under a concentrated light, on 30 January.",
 "cat": "technology", "body": """A cell that stacks 3 absorbing layers uses the blue that a silicon passes and the infrared that a perovskite misses, and a record at 34.6 per cent is a laboratory figure under a light that is 100 times the sun's. A module at 28 would be the product that a factory sells. The concentration is the part that a system must supply.

A group reported on 30 January that a triple junction cell reached 34.6 per cent under a concentration of 100 suns. The cell is a perovskite on a perovskite on a silicon and measures 1 square centimetre. The group's module test gives 28 per cent without a concentration.

The 34.6 is the figure the group reports, since a concentration of 100 suns lifts a cell's voltage by 0.1 and a cell at 34.6 under a lens is a cell that a system with a tracker and a lens uses, and a flat module at 28 is the product that a roof takes. The group's lens costs 40 a square metre. A tracker adds 20 per cent to a system.

The junction is the mechanism, since a layer that absorbs a blue passes a red to the layer below and a stack of 3 covers a spectrum that a single junction misses, and a cell that is 1 square centimetre in a laboratory becomes a module of 2 square metres with a loss of 6 points. The group's module lost 6. A module at 30 would need a better contact.

A record is also a record that a stability test decides, since a perovskite that is 3 layers thick degrades at a humidity and a cell that holds 90 per cent for 1,000 hours is the figure that a module needs. The group reports 88 per cent at 800 hours. A module needs 2,000 hours at 85 degrees.

What would make the stack a product is a module at 30 per cent with 2,000 hours, since a roof at 30 against a silicon at 22 gives a system 25 per cent more output for the same area and a factory that runs a line of 1 gigawatt would need a capex of 400 million. The group has a partner with a line. A module at 30 with a stability at 2,000 hours would open the market that a roof of limited area serves, which the group's own note puts as the case it is chasing and which 2 companies have promised for 2027."""},

{"date": "2025-02-03T14:35:00+08:00", "slug": "a-core-print-cools-for-a-fourth-month",
 "title": "A core print cools for a fourth month",
 "description": "A core rate fell to 2.9 per cent and a services price to 4.1, on 31 January.",
 "cat": "economy", "body": """A core that falls for 4 months in a row is a core that a bank can call a trend and a headline that a food and an energy move is a number that a committee sets aside. A rate at 2.9 is the level that a target of 2 approaches. The services component is the part that stays high.

A statistical office reported on 31 January that the core rate fell to 2.9 per cent in the year to December, the fourth month of a fall, and that a services price was 4.1. The headline was 2.6 and the food was 1.8. The office's basket puts 55 per cent in a service.

The 2.9 is the figure the office reports, since a core at 2.9 against 3.4 in August is a fall of 0.5 in 4 months and a services at 4.1 against 5.3 in the spring is the part that has lagged, and a bank that targets 2 sees a gap of 0.9 in a core and 2.1 in a service. The office's shelter is 5.0. A shelter at 5 keeps a core at 3.

The service is the mechanism, since a wage that is 5 enters a service's price with a lag and a shelter that follows a rent that was set 12 months ago stays high for a year, and a goods price that fell 1.4 has done the work that a service has not. The office's goods are 30 per cent. A service at 3 is the level at which a core reaches 2.

A print is also a print that a market prices into a cut, since a core at 2.9 and a headline at 2.6 leave a real rate at 1.1 on a policy rate of 3.75 and a market that prices 2 cuts in a year is a market that reads a squeeze. The 2-year yield fell 12 basis points. A cut in March is priced at 70 per cent.

What would settle the path is a services print at 3.8 in February, since a service that falls 0.3 a month reaches 3.5 by the summer and a bank that waits for a service to fall before it cuts starts in June. The office publishes on 28 February. A service at 3.8 would give a core at 2.7, which the bank's own projection has for the third quarter and which would let a cut in May."""},

{"date": "2025-02-08T15:50:00+08:00", "slug": "a-museum-lends-a-painting-to-a-school",
 "title": "A museum lends a painting to a school",
 "description": "A canvas of 2 metres hung in a school hall for a term, reported on 6 February.",
 "cat": "culture", "body": """A painting that hangs in a museum is seen by a visitor who has travelled to a city and one that hangs in a school hall is seen by 900 children on the way to a lunch. A loan of a term is an arrangement that an insurer and a conservator accept. The condition that a school must meet is the part that a museum sets.

A museum lent a painting of 2 metres to a school for a term on 6 February. The painting hangs in a hall with a light of 150 lux and a humidity of 50 per cent. The museum installed a case and trained 2 teachers.

The 150 is the light the museum's condition sets, since a canvas that receives 150 lux for 12 weeks accumulates a fraction of the exposure that a gallery's 200 gives in a year and a varnish that yellows follows a total. The school's hall has a window that the museum fitted with a film. A light at 300 doubles the exposure.

The case is the mechanism, since a painting that travels in a crate and hangs in a sealed case meets a humidity that a hall cannot hold and a case that a museum installs for 20,000 is cheaper than a gallery's loan to a museum. The school's case has a sensor. A sensor that reads 60 per cent triggers a call.

A loan is also a loan that a school's timetable uses, since a class that studies a painting for 6 weeks writes about it and a museum that sends a teacher with it reaches 900 children for a cost of 30,000. The museum's education budget is 400,000. A programme of 6 loans a year reaches 5,000 children.

What would make the loan a programme is a school that keeps a case, since a case at 20,000 that a school buys serves 20 loans and a museum that lends 6 a year needs 6 cases. The museum has 2. A programme of 20 schools with a case each would cost 400,000 and reach 18,000 children a year, which the museum's own survey puts as the number that a single visit cannot reach and which 2 other museums have built on the same model. A school that meets a condition of 150 lux and 50 per cent humidity is a school that a museum can visit twice a term, and the 900 children who pass a hall on the way to a lunch see a painting that a gallery in a city would show to 900 visitors in a week."""},

{"date": "2025-02-14T11:30:00+08:00", "slug": "a-club-sacks-a-manager-after-eight-games",
 "title": "A club sacks a manager after eight games",
 "description": "A side with 4 points from 8 matches changed its coach, reported on 11 February.",
 "cat": "sport", "body": """A club that takes 4 points from 8 matches sits in a relegation place and a board that changes a manager pays a contract and gains a bounce that lasts 6 games. A sacking after 8 is the shortest tenure that a league has seen. The replacement's record is the part that a study measures.

A club sacked its manager on 11 February after 8 matches and 4 points and appointed a former player. The club is 19th of 20 and the manager's contract ran 2 more years. The club will pay 1.2 million in a settlement.

The 4 points is the record the club reports, since 4 from 8 is a rate of 0.5 a match and a club that needs 40 to stay in a division has 30 matches to find 36, and a change of a manager in a study of 200 cases lifts a rate by 0.2 for 6 matches. The club's squad cost 30 million. A settlement at 1.2 is 4 per cent of a wage bill.

The bounce is the mechanism, since a squad that has heard one voice for 2 years responds to a new one for a month and a study of a sacking finds a gain of 4 points in 6 matches and a return to the old rate after. The club's new manager has 10 days before a match. A bounce that lasts a season is 1 case in 20.

A sacking is also a sacking that a board's cost measures, since a settlement at 1.2 and a replacement at 800,000 is 2 million against a relegation that costs 40, and a club that is 19th weighs the two. The club's revenue is 90 million. A relegation takes 60 out of a revenue.

What would tell whether the change was right is the 10 matches to May, since a club that takes 12 points from 30 stays and one that takes 6 goes down with a settlement on the books. The new manager's first match is on 15 February. A rate at 1.2 a match would give 12 and a place, which the club's own analysis puts as the target and which the 200-case study says a change delivers for 6 games and not 10. A club at 19th with a settlement of 1.2 million on the books is a club that has spent a transfer fee on a change of a voice, and the 200-case study that the board read before the vote found the gain in 6 matches and the return to the old rate afterwards."""},

{"date": "2025-02-14T16:20:00+08:00", "slug": "a-datacentre-warms-a-greenhouse",
 "title": "A datacentre warms a greenhouse",
 "description": "A hall of 20 megawatts piped its waste heat to 2 hectares of tomatoes, on 12 February.",
 "cat": "technology", "body": """A datacentre turns a power into a heat that a cooling tower discards and a greenhouse that needs 18 degrees in a winter is a demand that a pipe can serve. A hall of 20 megawatts that warms 2 hectares is a match that a siting makes. The distance between a hall and a glass is the number that a project weighs.

An operator reported on 12 February that a datacentre of 20 megawatts pipes its waste heat to a greenhouse of 2 hectares. The water leaves the hall at 45 degrees and reaches the glass at 38. The greenhouse's gas use fell by 70 per cent.

The 70 per cent is the figure the operator reports, since a greenhouse of 2 hectares burns 2 million cubic metres of a gas a year and a heat that a hall rejects at 14 megawatts supplies 80 per cent of a demand in a winter, and a pipe of 800 metres loses 2 degrees. The greenhouse's bill is 600,000. A pipe at 800 metres costs 1.2 million.

The water is the mechanism, since a server that runs at 60 degrees is cooled by a water at 45 and a return at 38 carries a heat that a greenhouse's pipe can use, and a hall that uses an air cooling rejects a heat at 30 which a glass cannot use without a pump. The hall's cooling is a liquid. A hall with an air cooling rejects 30.

A hall is also a hall that a greenhouse's season sets, since a glass that needs a heat from October to April uses a hall's output for 7 months and a summer that a hall runs through needs a cooling tower. The operator's hall runs all year. A summer's heat goes to a tower.

What would make the pairing common is a planning rule that a hall's heat is used, since a hall at 20 megawatts with a pipe at 1.2 million saves a greenhouse 400,000 a year and a rule that requires a reuse in a plan adds 6 per cent to a hall's cost. The operator has 2 more halls. A rule across 40 halls would warm 80 hectares of a glass, which the region's own energy plan counts as 200,000 tonnes of a carbon and which a planning condition would deliver without a subsidy."""},

{"date": "2025-02-21T09:45:00+08:00", "slug": "a-coastal-town-moves-twelve-houses-inland",
 "title": "A coastal town moves twelve houses inland",
 "description": "A project lifted 12 houses onto a road and set them 300 metres back, on 18 February.",
 "cat": "economy", "body": """A house that stands 20 metres from a cliff that erodes a metre a year has 20 years and a house that is moved 300 metres inland has a century. A project that moves 12 houses is a cost of 60,000 each against a compensation of 300,000. The residents who stay are the part that a council counts.

A council reported on 18 February that 12 houses were lifted onto a road and moved 300 metres inland. The project cost 4 million and the erosion at the site is 1.2 metres a year. The houses keep their plots and their numbers.

The 300 is the distance the project set, since a cliff that retreats 1.2 metres a year reaches a house at 300 in 250 years and a sea that rises adds 0.5 to a rate, and a move that a council funds at 60,000 a house is a fifth of a compensation. The council's 12 houses were the front row. A compensation at 300,000 would buy a house inland.

The lift is the mechanism, since a brick house of 2 storeys weighs 200 tonnes and a frame that a contractor slides under it carries the load on a road of 40 axles, and a house that is moved keeps a fabric that a new build does not. The contractor moved 3 in a week. A road of 300 metres needs a gradient of 1 in 20.

A move is also a move that a resident's consent decides, since a house that is moved loses a garden and gains a view of a sea from further back and a resident who refuses leaves a council with a demolition. The council had 12 consents of 12. A house that is abandoned is a liability that a council insures.

What would make the model common is a cost at 40,000 a house, since a council with 40 houses in a front row spends 1.6 million against 12 of a compensation and a grant that covers half makes a programme. The council has applied for 2 million. A programme of 40 moves at 40,000 would cost 1.6 million and keep 40 households in a town, which the council's own business case puts as cheaper than 12 compensations and which 3 councils on the same coast are watching."""},

{"date": "2025-02-21T15:05:00+08:00", "slug": "a-drug-combination-clears-a-resistant-tuberculosis",
 "title": "A drug combination clears a resistant tuberculosis",
 "description": "A 6-month regimen cured 89 per cent of 200 patients with a resistant strain, on 19 February.",
 "cat": "science", "body": """A tuberculosis that resists a first-line drug takes 18 months of an injection and a cure in 6 months is a regimen that a clinic can supervise. A trial of 200 patients is the size that a guideline needs. The cure at 89 per cent is the number that a programme weighs against a cost.

A trial reported on 19 February that a 6-month regimen of 3 oral drugs cured 89 per cent of 200 patients with a resistant tuberculosis against 78 for the standard of 18 months. The regimen is a bedaquiline with 2 others and the trial's relapse at 12 months was 3 per cent. The cost is 400 dollars a course.

The 89 is the figure the trial reports, since a cure at 89 against 78 is a difference of 11 points and a regimen of 6 months against 18 halves a supervision and a loss to follow-up, and the trial's 200 patients are enough to show a difference at 0.01. The standard's cost is 2,000. A regimen at 400 saves 1,600 a patient.

The oral is the mechanism, since a drug that a patient swallows at home needs no injection and a course that a health worker observes by a video call reaches a village that a clinic cannot, and a regimen of 18 months loses 20 per cent of a patient. The trial's adherence was 94 per cent. An adherence at 80 cuts a cure by 10 points.

A regimen is also a regimen that a resistance tests, since a strain that is resistant to a bedaquiline fails a regimen and a programme that tests a sample before a course avoids a failure, and the trial's sites tested 4 mutations. The trial found 6 failures with a mutation. A test at 20 dollars a sample covers a course.

What would put the regimen in a guideline is a second trial in a child, since a dose that a child needs is a fraction and a tablet that is dispersible is a formulation that a maker must produce, and 3 countries have asked for a paediatric study. The trial's sponsor has a study of 100 children. A regimen at 89 per cent in an adult and a formulation for a child would treat 400,000 cases a year, which the programme's own estimate puts as the share of a resistant tuberculosis and which the 400-dollar price makes affordable."""},

{"date": "2025-02-28T10:30:00+08:00", "slug": "a-ferry-route-adds-a-fast-craft",
 "title": "A ferry route adds a fast craft",
 "description": "A catamaran cut a crossing from 3 hours to 90 minutes for 2 islands, on 25 February.",
 "cat": "economy", "body": """A ferry that takes 3 hours to a group of islands carries a lorry and a passenger and a craft that crosses in 90 minutes carries 300 people at a price that a business pays. A route that adds a fast craft is a timetable that a resident uses for a day. The fuel that a catamaran burns is the number that an operator weighs.

An operator added a catamaran to a route of 2 islands on 25 February that cuts a crossing from 3 hours to 90 minutes. The craft carries 300 passengers at 40 euros and burns 4 tonnes of a fuel a crossing. The conventional ferry carries 600 at 20.

The 90 minutes is the time the operator reports, since a crossing at 90 lets a resident leave at 7 and return at 6 and a crossing at 3 hours turns a visit into a night, and a craft at 300 at 40 gives 12,000 against a ferry at 600 at 20 which is 12,000. The craft's fuel is 3,000 a crossing. A ferry's fuel is 4,000 for 600.

The hull is the mechanism, since a catamaran that rides on 2 hulls at 35 knots displaces less water and a ferry that pushes a bow wave at 18 knots uses a fuel for a weight, and a route of 60 nautical miles is the length at which a speed pays. The route's distance is 50 miles. A crossing of 20 miles does not justify a craft.

A craft is also a craft that a weather cancels, since a catamaran at 35 knots in a sea of 2 metres slows to 20 and in 3 metres turns back, and a route that a winter cancels 20 times a year leaves a resident without a boat. The operator's cancellations were 12. A ferry cancels 3 times.

What would make the craft pay is a business fare at 60, since a passenger who travels for a day pays 60 and one who lives on an island pays 40, and a craft at 300 with 100 at 60 and 200 at 40 gives 14,000 against a fuel of 3,000. The operator's load is 60 per cent. A load at 80 would return 4 million a year, which the operator's own account puts as the point at which a second craft is bought and which a summer's bookings already reach."""},
]

if __name__ == "__main__":
    run(POSTS)
