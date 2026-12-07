#!/usr/bin/env python3
import sys
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import run

POSTS = [
{
"slug": "tiktok-refugees-take-a-chinese-app-to-the-top-of-the-charts",
"title": "TikTok refugees take a Chinese app to the top of the charts",
"date": "2025-01-18T20:15:00+08:00",
"cat": "technology",
"description": "With the US deadline four days away, hundreds of thousands of Americans downloaded Xiaohongshu, a lifestyle app built for Chinese users, and the two audiences met in the comments.",
"body": """Xiaohongshu, a lifestyle and shopping app that most of its users in China describe as a cross between Instagram and a review site, reached the top of the United States App Store on 13 January and stayed there for several days. The downloaders were largely TikTok users looking for a replacement four days before a law was due to shut their own app down, and many of them chose the Chinese one deliberately, as a gesture aimed at their own government.

The numbers were modest in the platform's own terms. Xiaohongshu reports some 300 million monthly users, almost all of them in mainland China, and the American arrivals numbered in the hundreds of thousands within the first week. For an app with no English interface, no American sales team and no moderation capacity in English, that was enough to change the texture of the place.

What followed was an involuntary cultural exchange. American teenagers asked Chinese users what a month of rent costs, how much a hospital visit takes out of a paycheque and what a graduate earns. Chinese users asked about guns, tipping, student loans and the price of eggs. Recipes, make-up tutorials and university dorm tours travelled in both directions, and a running joke about spies meeting in the same app carried the tone.

The engineering problem arrived at once. Xiaohongshu separates its domestic and overseas content streams by account registration and by network, and the American accounts landed in a space designed for neither. The company was reported to be recruiting English-speaking moderators and to be weighing whether to keep the two audiences apart or let them mix, a decision with commercial consequences in both markets.

Its valuation has been reported at around 17 billion dollars in recent funding rounds, and it had been preparing a listing in Hong Kong. The American influx gave it a demonstration of demand abroad that no marketing budget could have bought, and at the same time handed regulators in Beijing a new set of questions about what its users abroad are allowed to see.

The law that set the deadline took effect on 19 January, and the incoming administration issued an order on 20 January that paused enforcement for 75 days. During the pause Xiaohongshu's American cohort drifted towards other apps, and the company's own answer to whether it wants them has not been published."""
},
{
"slug": "a-ceasefire-takes-effect-in-gaza-after-fifteen-months",
"title": "A ceasefire takes effect in Gaza after fifteen months and three hostages come out",
"date": "2025-01-19T23:30:00+08:00",
"cat": "news",
"description": "The first phase of a 42-day truce began at 10.30 local time, returning three Israeli hostages and 90 Palestinian prisoners while aid convoys began to move north.",
"body": """A ceasefire in Gaza took effect at 10.30 local time on 19 January, after 15 months of war and three days of delay while the terms were argued over. Within hours three Israeli hostages came out of the strip, and 90 Palestinians were released from Israeli prisons in exchange.

The three were Romi Gonen, Emily Damari and Doron Steinbrecher, all taken from the same kibbutz on 7 October 2023. They were handed to the Red Cross in Gaza City and driven to a military reception point before being flown to hospitals near Tel Aviv. Under the first phase, 33 hostages are to be freed over 42 days, among them women, children, men over 50 and the wounded, in exchange for roughly 1,900 Palestinian prisoners and detainees.

The terms also set a sequence of withdrawals. Israeli forces are to pull back from populated areas, and the Netzarim corridor that divides the strip north from south is to be opened to pedestrians and, later, to vehicles, allowing displaced families to return to the north. Aid agencies said they would raise deliveries to some 600 trucks a day if the crossings stayed open.

Fifteen months of war have left the strip's housing largely uninhabitable, its hospitals running on generators and its population dependent on food distributions. The Gaza health ministry puts the death toll above 46,000, without distinguishing combatants from civilians, and the territory's entire population of 2.1 million has been displaced at least once.

The mediation was run by Qatar, Egypt and the United States, with two envoys shuttling between Doha and Jerusalem through December and January. The agreement was signed in Doha late on 15 January and held through two nights in which strikes continued, a pattern that repeated on the morning of the ceasefire's entry into force.

Phase two, which would cover the remaining hostages including soldiers, and phase three, covering reconstruction, have not been negotiated. Both sides have said publicly that they will return to fighting if the other does, and the mediators have described the truce as a sequence of tests rather than a settlement."""
},
{
"slug": "openai-and-softbank-commit-a-hundred-billion-to-new-computing",
"title": "OpenAI and SoftBank commit a hundred billion dollars to new computing",
"date": "2025-01-21T23:00:00+08:00",
"cat": "business",
"description": "Stargate, announced at the White House, pairs OpenAI with SoftBank, Oracle and MGX on data centres aimed at 500 billion dollars over four years, starting in Texas.",
"body": """OpenAI, SoftBank, Oracle and the Abu Dhabi fund MGX announced a joint venture on 21 January that they said would spend 100 billion dollars on computing infrastructure, with a target of 500 billion dollars over four years. The announcement was made at the White House, and the project was named Stargate.

The first site is in Texas, on land Oracle already owns, and the partners said construction had begun. A first data centre is due to come online during 2025 with about a gigawatt of capacity, and the venture intends to build across several states in a programme that would eventually rival the largest industrial projects in the country.

SoftBank is the financial lead, with Masayoshi Son named chairman of the new entity and Sam Altman of OpenAI described as its chief executive. Oracle is supplying land, power contracts and its cloud engineering, and MGX, backed by Abu Dhabi, brings sovereign capital. Microsoft remains a partner of OpenAI under existing agreements, and the announcement left open how much of OpenAI's future training would run inside the venture.

The money is the part that has not been explained. A hundred billion dollars is more than the annual capital spending of the largest technology companies, and the partners have described the funding as a blend of equity, debt and project finance that has not been arranged. Analysts noted that commitments of this size are made in stages and that the four-year figure functions as a ceiling.

The engineering constraints are duller and harder. A gigawatt of data centre capacity needs a matching power plant, a transmission connection that can take years to approve, and cooling water or a dry-cooling design that costs more to run. Sites in Texas have access to an independent grid and to gas, which makes them easier to build than in states where the interconnection queue stretches past 2030.

For the industry, the announcement set a benchmark that other builders will now be measured against. Whether the venture delivers the capacity depends on transformers, turbines and the small number of firms that can supply them, all of which are already sold out through 2027."""
},
{
"slug": "a-judge-calls-the-citizenship-order-unconstitutional-in-four-days",
"title": "A judge calls the citizenship order unconstitutional in four days",
"date": "2025-01-23T23:20:00+08:00",
"cat": "news",
"description": "Judge John Coughenour in Seattle blocked the order ending birthright citizenship for children of undocumented parents, calling it blatantly unconstitutional and pausing it for 14 days.",
"body": """A federal judge in Seattle blocked an executive order on birthright citizenship on 23 January, three days after it was signed and four days before it was due to take effect. Judge John Coughenour called the order blatantly unconstitutional from the bench and issued a temporary restraining order lasting 14 days.

The order, signed on 20 January, directed agencies to stop issuing documents that recognize citizenship to children born in the United States to parents who are not citizens or lawful permanent residents. It rested on a reading of the 14th Amendment's first sentence that excludes those who owe allegiance to another sovereign, a reading that four states challenged within a day of the signature.

Washington, Arizona, Illinois and Oregon brought the case, arguing that the order would strip citizenship from children who are citizens under a clause adopted in 1868 and interpreted by the Supreme Court in 1898 in favour of a child born to Chinese parents. Coughenour, appointed by Ronald Reagan in 1981, said he had never seen a case as clear in more than four decades on the bench.

The practical consequences run through state budgets. Newborns without recognised citizenship lose eligibility for Medicaid and for the Children's Health Insurance Program, and hospitals that serve immigrant families would absorb the cost of deliveries, neonatal care and vaccinations. Passport and Social Security applications would also stall, since both agencies check citizenship documents.

The administration has said it will appeal, and a second case has been filed in New Hampshire. The constitutional question will most likely reach the Supreme Court through one of the two, and the 14-day order gives the states time to seek a longer injunction while the appeals proceed.

For the families involved, the order's effect was immediate in a narrower sense. Hospitals in Texas and California reported calls from expectant parents asking whether a birth certificate would still carry the same meaning, and immigration lawyers began preparing declarations for children born in the first hours of the new administration."""
},
{
"slug": "one-model-release-erases-589-billion-dollars-of-chip-value",
"title": "One model release erases 589 billion dollars of chip value in a day",
"date": "2025-01-27T23:40:00+08:00",
"cat": "business",
"description": "NVIDIA fell 17 per cent as investors read DeepSeek's cheap reasoning model as evidence that the demand for its accelerators had been overestimated.",
"body": """NVIDIA lost about 589 billion dollars of market value on 27 January, the largest one-day loss any American company has recorded, as its shares fell 17 per cent. The trigger was a Chinese model release from a week earlier that had been discussed in technical circles and reached investors over the weekend.

DeepSeek published R1, a reasoning model that matched larger systems on standard benchmarks while being trained on a fraction of the computing the frontier labs describe. The company also released details of its training runs, including the use of a mixture-of-experts architecture that activates only part of the network per token and a reinforcement-learning stage that needed surprisingly little labelled data.

The market's inference was direct. If capability per unit of compute had improved that much, then the assumption behind the industry's capital spending, that more accelerators bought proportionally more intelligence, needed revisiting. Memory suppliers and power equipment makers fell with NVIDIA, and the Nasdaq composite closed 3.1 per cent lower.

The counter-argument was made the same day by several analysts. Inference, the cost of answering queries, still scales with users, and the number of users is growing faster than efficiency. Training runs at the frontier have grown every year since 2012, and the labs that buy the most hardware have not reduced their orders.

What DeepSeek demonstrated more precisely was that the barrier to entry had fallen. A team of a few hundred researchers, working with export-controlled chips bought through intermediaries and renting time on domestic clusters, produced a model that Fortune 500 companies would happily deploy. That is a statement about software and about the price of the second-best model, categories that NVIDIA's valuation had assumed away.

Earnings season gave the fuller picture three weeks later, when the company reported record revenue and told investors that demand exceeded supply for the coming year. Both things could be true at once, which is what made the day instructive. A share price that anticipates a decade of scarcity does not survive a demonstration that the scarcity is partly a software problem."""
},
{
"slug": "a-regional-jet-and-a-helicopter-collide-over-the-potomac",
"title": "A regional jet and a helicopter collide over the Potomac and 67 die",
"date": "2025-01-29T22:50:00+08:00",
"cat": "news",
"description": "A PSA Airlines jet on approach to Reagan National hit an army Black Hawk at about 300 feet, killing everyone on both aircraft and ending the airport's longest safety streak.",
"body": """A PSA Airlines regional jet and a United States Army helicopter collided in mid-air over the Potomac River at about 20.48 on 29 January, less than a kilometre from the runway it was approaching. All 64 people on the jet and the three service members in the helicopter died, and recovery teams worked through the following week to bring the wreckage out of the river.

The aircraft were a Bombardier CRJ700 operating as American Eagle flight 5342 from Wichita, and a Sikorsky UH-60 Black Hawk on a training flight from Fort Belvoir. Both were in contact with air traffic control at Reagan National, and the helicopter had been cleared to cross behind the arriving jet, an instruction that the crew acknowledged.

Radar and voice recordings showed the jet descending through about 300 feet when the two aircraft converged. The collision happened too close to the ground for either crew to react, and the jet entered the water within seconds.

The investigation turned quickly to staffing. The tower at Reagan National was below its normal complement that evening, and the controller handling the helicopter traffic was also directing arrivals on the main runway, a combination the National Transportation Safety Board said it would examine. The board recovered both flight recorders within days and opened a public docket that will run for a year.

Reagan National sits beside the Pentagon, over water, inside restricted airspace, and its approach paths cross military training routes that share the river. The airport had gone more than 15 years without a fatal accident involving a passenger flight, one of the longest records at a major American airport.

The aftermath included a change of procedure. Flights into the airport were restricted for a week, helicopter operations near the river were suspended while the board reviewed the corridor, and the army paused training flights of the same kind at the base."""
},
]
run(POSTS)
