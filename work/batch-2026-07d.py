#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-07-22T22:00:00+08:00",
"slug": "a-new-york-judge-sets-a-date-for-maduro",
"title": "A New York judge sets a date for Maduro",
"cat": "World",
"description": "The federal court in Manhattan set 1 June 2027 for the trial of the Venezuelan president on 22 July, a date that the prosecution and the defence proposed jointly and that keeps him in custody for another year.",
"body": """The federal district court in Manhattan set 1 June 2027 as the date for the trial of the Venezuelan president on 22 July, a date that the prosecution and the defence proposed jointly in a filing the day before. He appeared in the courtroom in the morning, the hearing lasted less than an hour, and the protests outside the building were the largest since the arraignment in January.

The case is the one that began with the operation in Caracas. The American forces took him from the capital in the first week of January, he was flown to New York and arraigned on the charges that the grand jury had returned in 2020, and the government of his successor has been running the country since. A trial that begins eighteen months after the arrest is a trial whose evidence has to be assembled from a state that is no longer his.

The charges are the narcoterrorism counts that the prosecutors have carried since the first indictment. The allegation is that the government he led cooperated with the Colombian and the Mexican networks, that the military and the police protected the shipments, and that the proceeds financed the state's parallel budget. A case built on the testimony of the men who ran those networks is a case that depends on witnesses who are themselves in custody.

The defence has been arguing jurisdiction and immunity. The filing that proposed the date reserved the motions on whether a sitting head of state can be tried in a foreign court, on whether the arrest was lawful, and on whether the evidence that was gathered in the operation is admissible. A court that sets a date is a court that has decided to hear those motions first, and the motions will be argued in the autumn.

The politics in Venezuela is the context that the trial will not escape. The acting presidency has been running the country with the assembly, the government has called the trial a kidnapping, and the sanctions that were eased after January have been reimposed in part. A trial of a former president in a New York courtroom is an event that the Venezuelan public follows through the state television and the exile press.

What the date does to the calendar is fix the year. The election that the opposition has been demanding is due in 2027, the trial begins in June, and the campaign will run beside the testimony of the witnesses who will describe the government that preceded it. A courtroom in Manhattan is now one of the places where the Venezuelan transition will be decided.""",
},
{
"date": "2026-07-25T22:00:00+08:00",
"slug": "jingdezhen-joins-the-list-as-an-industrial-site",
"title": "Jingdezhen joins the list as an industrial site",
"cat": "World",
"description": "The kilns and workshops of Jingdezhen were inscribed on the World Heritage list at the session in Busan on 25 July, the first Chinese entry of the industrial kind and the country's 61st site.",
"body": """The historic kilns and the workshop quarter of Jingdezhen were inscribed on the World Heritage list on 25 July, at the 48th session of the committee in Busan, and the site becomes the country's 61st entry. The dossier was the first that China had submitted as an industrial heritage property, and the committee's decision was taken in the morning session without a request for a revised nomination.

The city is the one that made the porcelain that the world bought for a thousand years. The kilns in the district have been firing since the Song dynasty, the imperial factory that supplied the court was established in the 14th century, and the town's division of labour between the throwers, the painters and the kiln masters was the model that the European factories copied in the 18th century.

The claim in the dossier is the industrial chain. The nomination covers the kilns, the clay pits, the water system that drove the mills, and the streets where the workshops and the merchants' houses stand together, and the argument is that the site records a production system rather than a single monument. A serial property of that shape is harder to protect than a palace because the buffer zones run through a living town.

The town is the problem that the inscription will have to manage. Jingdezhen has 1.6 million people, the ceramics industry still employs tens of thousands in the district, and the redevelopment of the old quarter has been replacing the workshop houses with the studios that sell to the tourists. A site that is inscribed while it is being rebuilt is a site whose management plan has to decide which of the two economies it is protecting.

The comparison with the other industrial inscriptions is the one the committee made. The European coal and textile sites are largely museums, the Japanese silk mills are partly working, and Jingdezhen is a site where the craft continues in the same streets. A living industrial heritage is the category that the committee has been cautious about, because the criteria were written for the monuments that have stopped.

What the inscription changes locally is the money and the rules. The state's heritage fund releases the grants for the restoration once the plan is approved, the building permits in the buffer zone come under the national law, and the kilns that still fire wood will need the exemptions that the plan provides. A town that has been famous for a product is now a town that is accountable for the process, and the process is the reason it was listed.""",
},
{
"date": "2026-07-25T22:00:00+08:00",
"slug": "an-indian-minister-resigns-and-the-protest-ends",
"title": "An Indian minister resigns and the protest ends",
"cat": "World",
"description": "The education minister resigned on 25 July after weeks of protests at Jantar Mantar over examination irregularities, and the students who had camped in the capital began to disperse the same evening.",
"body": """The education minister resigned on 25 July, after weeks in which the protesters had camped at Jantar Mantar in the capital, and the government announced a review of the examination system in the same statement. The resignation was accepted in the afternoon, the students began to leave the site in the evening, and the opposition parties that had supported the campaign claimed the credit.

The protest was about the examinations. The national testing agency runs the entrance tests for the medical and the engineering schools, the papers were leaked in 2024 and the retest was ordered then, and the irregularities that the students documented this year concerned the same agency and the same process. A protest that gathers at Jantar Mantar is a protest that the capital's press can see, which is why the campaign chose it.

The numbers behind the anger are the scale of the competition. About two million candidates sit the medical entrance each year for fewer than 110,000 seats, the coaching industry that prepares them is worth billions, and a leaked paper is worth a year of a family's income to the brokers who sell it. A system with those ratios is a system where the integrity of the paper is the only thing the candidates can trust.

The government's response has been the review and the replacement. The minister's resignation was accompanied by the announcement of a committee that will examine the agency's processes, the arrests of the brokers that the police had traced, and a promise that the next cycle will use the computer-based centres with the biometric checks. A promise of technology is the standard answer to a paper leak, and the centres are the bottleneck.

The politics of the resignation is the coalition arithmetic. The minister was one of the senior figures of the governing party and his seat is in the east of the country, the opposition has been attacking the government over the unemployment of the graduates, and the state elections in the autumn will be fought on the same file. A minister who leaves over an examination is a minister whose party has decided the file is a liability.

What the episode shows about the Indian student politics is the capacity of the campaigns. The protests of 2024 over the same agency brought the streets of Delhi to a halt, the ones of this summer ended with a resignation, and the organisers have learned that the camp at Jantar Mantar is the format that the television covers. A campaign that wins in weeks is a campaign that the next batch of candidates will copy.""",
},
{
"date": "2026-07-25T22:00:00+08:00",
"slug": "an-a400m-drops-water-on-a-real-fire",
"title": "An A400M drops water on a real fire",
"cat": "World",
"description": "A French A400M fitted with a retardant kit flew its first mission against the fires in the Gironde on 25 July, the first use of the aircraft in that role in real conditions and the first such kit certified in Europe.",
"body": """A French A400M flew its first firefighting mission on 25 July, dropping retardant on the fires in the Gironde and the Landes, and the defence ministry described it as the first operational use of the kit in real conditions. The aircraft had been modified with a tank and a dispensing system, the certification had been completed in the spring, and the crews had trained on the water ranges since the winter.

The aircraft is not the obvious choice for the job. The A400M is a tactical transport that was designed to carry the vehicles and the troops to the front, its tank holds about 20,000 litres, and the turboprops that make it economical on the short fields are the reason it can operate from the small airfields near the fires. A transport that can drop four times what a Canadair carries is a transport that can replace a fleet of the smaller aircraft on the same fire.

The kit is the part that took the time. The tank has to be fitted without disturbing the cargo floor, the doors that release the water have to open at the pressure that the drop requires, and the certification has to prove that the aircraft can fly the profile with the tank full and the centre of gravity shifted. A modification of that kind takes three years from the drawing board to the certificate, and the French programme began in 2023.

The fires are the reason the capability is wanted. The Mediterranean departments have burned earlier each year since 2022, the fleets of the civil protection are fully committed by July, and the European reserve that the commission created in 2023 has been drawn on every summer. An aircraft that the air force already owns is an aircraft that can be added to the fleet in a week, and the fleet is the constraint on every fire season.

The cost and the doctrine are the arguments against it. The A400M costs far more per hour than the Canadair, the drop pattern is less precise from a larger aircraft, and the militaries that operate it have been reluctant to convert the transports that they need for the deployments. A defence ministry that spends the money is a ministry that has decided the fire season is now a military task.

What the French test means for the European fleet is the certification precedent. The kit has been approved by the national authority, the other operators of the type have been watching, and the commission has been asking whether the reserve should include the aircraft that the member states already have. An aircraft that drops water in the Gironde is an aircraft that the next Spanish and Italian fires will ask for, and the answer is a contract.""",
},
{
"date": "2026-07-31T22:00:00+08:00",
"slug": "the-phlegraean-fields-move-again",
"title": "The Phlegraean Fields move again",
"cat": "World",
"description": "A magnitude 4.7 earthquake struck the Phlegraean Fields west of Naples on 31 July, injuring at least 26 people and damaging the older buildings of Pozzuoli, in the strongest shock of the current episode of uplift.",
"body": """A magnitude 4.7 earthquake struck the Phlegraean Fields on 31 July, injuring at least 26 people and damaging the older buildings of Pozzuoli and of the villages on the slopes of the caldera. The observatory recorded the shock at a shallow depth, the schools were closed for the inspection, and the civil protection sent the engineers to check the structures.

The fields are a caldera rather than a cone, and the ground there has been rising. The uplift since 2005 has been about a metre in the centre of the caldera, the rate has accelerated since 2022, and the seismicity that follows the deformation has been the strongest since the 1980s. A shock of 4.7 is the largest of the current episode, and it is the kind that the evacuation plans were written for.

The hazard is the one the scientists describe as the harder case. The caldera has erupted 70 times in the past 15,000 years, the last eruption was in 1538 and it built a hill in a week, and the current unrest has been the longest since the 16th century. A caldera that inflates is not a volcano that is about to erupt, and it is a volcano whose unrest has no end date.

The population is the constraint that the plans have to work with. About 500,000 people live inside the caldera, the building code that the government introduced in 2024 restricts the new construction, and the older apartment blocks of Pozzuoli were built before any of the rules. A plan that can move 500,000 people in 72 hours is a plan that has been exercised twice, and the exercise is the only part that is under the control of the authorities.

The economy of the district is the other half. The fields are a tourist destination for the fumaroles and the Roman ruins, the port of Pozzuoli serves the traffic of the bay, and the property values in the red zone have been falling since 2023. A district that lives beside a caldera is a district whose insurance and whose rents are priced for the risk, and the pricing is the reason the residents stay.

What the shock adds to the national debate is the funding of the monitoring. The observatory has been upgraded since 2017, the sensors that record the uplift have been the reason the evacuations could be planned, and the budget has been renewed each year by the civil protection. A country that monitors a supervolcano in a metropolitan area is a country that spends on the instruments rather than on the response, and the instruments have been the ones giving the warning.""",
},
]

if __name__ == "__main__":
    run(POSTS)
