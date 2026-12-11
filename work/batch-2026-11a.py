#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-11-19T22:00:00+08:00",
"slug": "the-world-court-finds-myanmar-guilty-of-genocide",
"name": "The world court finds Myanmar guilty of genocide",
"title": "The world court finds Myanmar guilty of genocide",
"cat": "World",
"description": "The International Court of Justice ruled on 19 November that Myanmar committed genocide against the Rohingya, the first time the court has found an entire state responsible for the crime.",
"body": """The International Court of Justice ruled on 19 November that Myanmar committed genocide against the Rohingya, and the judgment is the first in which the court has found an entire state responsible for the crime. The case was brought by the Gambia in 2019 under the convention of 1948, the hearings ran over four years, and the sixteen judges divided on the findings of intent.

The evidence the court relied on is the military's own record. The clearance operations of 2017 drove more than 700,000 people across the border in three months, the satellite imagery and the testimony of the survivors described the villages burned and the killings, and the army's reports were admitted as proof of the plan. A judgment that rests on the perpetrator's documents is one the defence could not disown.

The intent is the element that the judgment has been awaited for. Genocide requires the intent to destroy a group as such, the court found it in the orders and the training of the units, and the standard it applied is the one the tribunals set in the 1990s. A finding of intent at the state level is the part the other cases have failed on.

The remedy is the part the court cannot enforce. The judgment orders the state to cease the discriminatory measures, to allow the return of the refugees, and to preserve the evidence for the criminal proceedings that the mechanism in Yangon has been unable to run. A court without the police is one whose orders depend on the government it has just convicted.

The political effect is the one the region will feel. The junta has rejected the judgment, the neighbouring states have been trading with the border, and the ASEAN process has been stalled since the coup of 2021. A ruling that names the state is one that the governments in the region will have to answer in their own courts.

What the case does to the law is the part the lawyers will teach. The convention has been applied to the individuals at the tribunals, the state responsibility has been argued twice, and the Gambia's standing as a party was upheld in 2022. A judgment of 19 November is one that the next case will cite in its first paragraph.""",
},
{
"date": "2026-11-13T22:00:00+08:00",
"slug": "the-faa-stops-every-flight-in-the-country-for-four-hours",
"name": "The FAA stops every flight in the country for four hours",
"title": "The FAA stops every flight in the country for four hours",
"cat": "World",
"description": "The Federal Aviation Administration ordered a nationwide ground stop on 13 November that lasted four hours, the second since the attacks of 2001, and blamed ageing equipment and an overloaded system for the disruption.",
"body": """The Federal Aviation Administration ordered a nationwide ground stop on 13 November, beginning at 3.54 in the afternoon and lasting about four hours, and the transport secretary blamed the ageing equipment and an overloaded system for the disruption. The order halted the departures across the country, the aircraft already in the air continued to their destinations, and the airports resumed the flow after the system was restored.

The system is the one the controllers depend on. The notice to airmen, the flight plans and the traffic flow are processed through the network that the agency has been replacing in stages since 2018, the redundancy has been the subject of the inspector general's reports, and the outage took down several functions at once. A single failure that stops the departures is one where the architecture has a shared dependency.

The precedent is what makes the order a political event. The only other nationwide ground stop came on 11 September 2001, the agency has issued the regional stops for the weather and the accidents, and a national halt without a security cause is one that the travelling public has not seen in a quarter of a century. A decision taken in the afternoon is one that the airlines will be paying for weeks.

The cascade is the part the airlines described the next morning. The planes and the crews ended the day away from their bases, the duty limits expired, and the cancellations ran into the weekend on the thin routes. A network that is run at the schedule's limit is one where a four-hour halt becomes a two-day recovery.

The staffing is the second file. The controllers have been working the mandatory overtime since the shutdown of 2019, the academy has been graduating fewer than the retirements, and the towers in the busiest centres have been under the established numbers. A system that depends on the overtime is one where the failure is a matter of the roster.

What the outage does to the programme is the closing question. The agency's modernisation has been funded in the annual budgets and cut in the continuing resolutions, the contractors have delivered the pieces in sequence, and the airlines have been paying the fees that the trust fund collects. A halt of four hours is one that the next appropriation will be argued around.""",
},
{
"date": "2026-11-06T22:00:00+08:00",
"slug": "the-shakahola-preacher-is-sentenced-to-two-hundred-years",
"name": "The Shakahola preacher is sentenced to two hundred years",
"title": "The Shakahola preacher is sentenced to two hundred years",
"cat": "World",
"description": "Paul Mackenzie, the leader of the cult whose followers starved to death in the Shakahola forest, was sentenced to 200 years in prison on 6 November, and the court called the deaths the product of a doctrine he preached.",
"body": """Paul Mackenzie, the leader of the cult whose followers starved themselves in the Shakahola forest, was sentenced to two hundred years in prison on 6 November by a court in Mombasa. The judges convicted him on the counts of the manslaughter and the child cruelty, the sentence runs consecutively on each count, and the co-accused received terms between twenty years and the life.

The deaths are the ones the exhumations counted. The forest in Kilifi county held the shallow graves of more than four hundred people, the survivors were found emaciated in the clearings, and the autopsies recorded the starvation as the cause in most of the cases. A mass grave in a forest is one that the investigation took two years to map.

The doctrine is the part the judgment treated as the instrument. Mackenzie preached that the children should be denied the food and the schooling to meet the end, he told the followers to sell their land and to gather in the forest, and the sermons were recorded on the phones that the police recovered. A court that convicts on the doctrine is one that has treated the preaching as the act.

The failures are the ones the inquiry has documented. The local administration registered the group as a church, the police received the reports from the relatives and closed them, and the forest was sold to the followers in plots without the planning consent. A movement that bought the land it died on is one where the state's registers were the gate.

The legal question is the one the appeal will test. The prosecution brought the manslaughter rather than the murder because the intent could not be proved for each death, the defence argued the fasting was the choice of the adults, and the child counts carried the heavier weight. A sentence of two hundred years is one that the court has built from the counts rather than the single crime.

What the case leaves is the regulation of the churches. The country has thousands of the registered congregations, the registrar has been unable to audit them, and the task force has recommended the standards for the finances and the schools. A forest of four hundred graves is one that the next licensing law will be written after.""",
},
{
"date": "2026-11-26T22:00:00+08:00",
"slug": "a-drone-kills-two-italians-in-kuwait",
"name": "A drone kills two Italians in Kuwait",
"title": "A drone kills two Italians in Kuwait",
"cat": "World",
"description": "A drone attack on Kuwait on 26 November killed two Italian nationals and wounded a Kuwaiti and a Pakistani, the first such strike on the emirate in the war and one the secretary general called a dangerous escalation.",
"body": """A drone attack on Kuwait on 26 November killed two Italian nationals and wounded a Kuwaiti citizen and a Pakistani national, and the government said the aircraft had struck a site in the country's interior. The Italians were working on a contract at the facility, the emirate closed the airspace over the area for the night, and the foreign ministry summoned the representatives it holds responsible.

The significance is the target's distance from the front. Kuwait has stayed out of the war, it hosts the American forces under the defence agreement, and the drone that reached it flew across the Gulf from the direction the attacks have been coming. A strike on a state that is not a belligerent is one that the capitals read as the widening of the map.

The attribution is the part the governments have been careful about. The emirate has not named the party, the American and the Italian governments have said the evidence pointed to the militias that the Iranian side arms, and the announcement was coordinated with the allies. An attack that is attributed through the allies is one where the response will be drafted jointly.

The Italian file is the one that makes the incident European. The contractor's staff were at the site under a civilian contract, the government in Rome has demanded the protection for its nationals, and the deployment of the European frigates in the Gulf has been under discussion since the summer. A death of two citizens is one that turns a Gulf crisis into a European one.

The economy is the part the markets moved on. The insurance for the Gulf shipping rose within the day, the airlines rerouted the flights around the corridor, and the emirate's sovereign fund has been the anchor of the regional borrowing. A drone that reaches Kuwait is one that the risk premiums have to price.

What the strike does to the mediation is the closing question. The talks through the Qataris have been running since the September meeting in New York, the Iranians have set the reopening of the strait as the condition, and the Americans have been weighing the response with the allies. An attack during the talks is one that the mediators will have to explain to both sides.""",
},
{
"date": "2026-11-23T22:00:00+08:00",
"slug": "tajikistan-withdraws-from-the-international-criminal-court",
"name": "Tajikistan withdraws from the International Criminal Court",
"title": "Tajikistan withdraws from the International Criminal Court",
"cat": "World",
"description": "Tajikistan notified the United Nations on 23 November that it is leaving the International Criminal Court, in a step announced during a state visit from Russia and one that takes effect within a year.",
"body": """Tajikistan notified the United Nations on 23 November that it is withdrawing from the International Criminal Court, and the notice was filed on the day a Russian state visit began in Dushanbe. The withdrawal takes effect a year after the notification, the country remains a party to the Rome statute until then, and the government has not published its reasons beyond the general reference to sovereignty.

The timing is the part the diplomats have read. The two states signed the treaty of the allied relations in 2025, the Russian leader has been urging the partners to leave the institutions the court represents, and the visit included the agreements on the military cooperation. A notice filed during a visit is one that the host has placed in the guest's hand.

The court is the institution the withdrawals have been thinning. The African states left in a wave between 2016 and 2019, the Philippines withdrew in 2019, and the arrest warrants for the heads of state have made the membership the cost of the alliances. A court of 120 parties is one that the great powers have never joined.

The region is the part the consequences will land on. Tajikistan shares a border with Afghanistan, it hosts the Russian base, and the cases that the court has opened in the region concern the neighbours. A state that leaves is one that the court cannot investigate on its territory without the cooperation.

The alternative is the one the government has not described. The constitution allows the ad hoc tribunals, the regional organisations have no court with the criminal jurisdiction, and the citizens' complaints have been going to the United Nations' treaty bodies. An exit without an alternative is one where the accountability ends at the border.

What the withdrawal does to the court is the closing question. The prosecutor has been building the cases on the deportations and the war crimes, the budget has been under pressure since the American freeze, and the assembly of the states parties meets in December. A party of 120 that loses another member is one where the universality is the argument the budget is defended with.""",
},
{
"date": "2026-11-05T22:00:00+08:00",
"slug": "fifty-five-die-at-a-school-where-aid-was-being-handed-out",
"name": "Fifty-five die at a school where aid was being handed out",
"title": "Fifty-five die at a school where aid was being handed out",
"cat": "World",
"description": "Guided bombs struck a school in Komyshuvase in the Zaporizhzhia region on 5 November while aid was being distributed, killing 55 people, and 59 more were still missing when the rescue ended.",
"body": """Guided bombs struck a school in Komyshuvase in the Zaporizhzhia region on 5 November while the aid was being distributed at the site, killing 55 people, and the rescuers said 59 more were missing. The bombs hit the building in the afternoon when the queue had formed in the yard, the second strike came as the emergency crews arrived, and the five wounded were taken to the hospitals in Zaporizhzhia.

The target is the pattern the campaign has set. The strikes have hit the aid points, the markets and the recruitment offices through the autumn, and the guided bombs have been the weapon the aircraft can launch from beyond the air defence. A school used as a distribution point is one that the protection of the civilian objects has to cover.

The double tap is the part the rescuers describe. The second bomb landed minutes after the first, the crews' vehicles were hit in the yard, and the practice has been documented since 2022. A strike timed to the rescue is one that the rules of the war prohibit directly.

The region is the one the front has been approaching. The Zaporizhzhia line has moved neither side much since 2023, the towns behind it hold the displaced from the villages, and the aid has been the only supply for the pensioners who stayed. An aid point in a frontline district is one where the queue is the target.

The investigation is the one the prosecutors have opened. The security service has the fragments and the flight paths, the local office has recorded the testimonies, and the case will be filed with the court that has the jurisdiction over the territory. A file of that kind is one that the warrants will be issued from later.

What the strike does to the aid is the closing part. The organisations have suspended the distributions within the shelling range, the convoys will run at night on the routes that the drones watch, and the people in the villages will get the parcels from the volunteers who live there. A distribution point that is struck is one where the access is reduced to the people who are already inside.""",
},
]

if __name__ == "__main__":
    run(POSTS)
