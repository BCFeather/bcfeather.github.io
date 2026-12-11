#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-08-02T22:00:00+08:00",
"slug": "a-bomber-walks-into-a-peace-committee-rally",
"title": "A bomber walks into a peace committee rally",
"cat": "World",
"description": "A suicide attack at a gathering of an anti-militant committee in Kabal in Swat killed 14 people and wounded 24 on 2 August, the deadliest strike in the valley since the campaign against the committees resumed.",
"body": """A suicide bomber struck a gathering of an anti-militant committee in Kabal, in the Swat valley, on 2 August, killing 14 people and wounding 24, according to the police in Khyber Pakhtunkhwa. The meeting was a rally of the village defence committees that have been organised against the insurgents, the bomber reached the crowd on foot, and the district administration confirmed the toll in the afternoon.

The committees are the institution that the attack was aimed at. The villages of Swat formed the committees in 2007 and 2008, they were the force that pushed the militants out before the army's operation of 2009, and they have been revived since 2022 as the insurgents returned to the valley. A committee is a group of neighbours who agree to report the strangers and to guard the roads, and it is the kind of organisation that the militants have to break rather than fight.

The valley's recent history is the reason the attack carries weight. Swat was a tourist destination before 2007, the insurgency took the district administration apart, and the operation of 2009 displaced two million people in the province. A district that has rebuilt its hotels and its schools and is again losing its policemen is a district whose recovery has been interrupted twice.

The target selection is the pattern of the campaign since the spring. The insurgents have attacked the police checkpoints, the vaccination teams and the barbers who were accused of violating their rules, and they have been targeting the individuals who cooperate with the state rather than the state's buildings. A bomber in a market square is cheaper than a raid on a police station and it produces the same message.

The politics of the province is the constraint on the response. The provincial government has been negotiating with the factions through the tribal elders, the army has been conducting the operations that the committees request, and the two approaches have been running in parallel since 2023. A government that talks and fights at the same time is a government whose local allies are the ones the militants can reach.

What the attack changes is the arithmetic of the committees. The villages that joined them have lost their men, the villages that did not are being courted, and the provincial government has been paying the stipends that keep the committees standing. A rally of 200 men and 14 dead is the event that the next village will weigh before it signs.""",
},
{
"date": "2026-08-02T22:00:00+08:00",
"slug": "fifty-two-people-taken-from-a-village-at-night",
"title": "Fifty-two people taken from a village at night",
"cat": "World",
"description": "Armed men raided the village of Kasuwar Daji in the Nigerian north on 2 August, killed two members of the security forces and abducted at least 52 people, in the pattern of rural kidnapping that has become the country's largest security problem.",
"body": """Armed men raided the village of Kasuwar Daji in northern Nigeria on the night of 2 August, killing two members of the security forces and abducting at least 52 people, according to the local officials. The attackers came on motorcycles, they went through the houses, and they took the women and the children in the first hours and the men later.

The method is the one the gangs have refined since 2014. The groups that the Nigerian press calls bandits operate from the forests of the north-west, they raid the villages for the cattle and for the people, and they negotiate the ransoms through the intermediaries who are known to the families. A raid of that shape is a business model, and the model depends on the state's absence rather than on its presence.

The numbers of the industry are the reason it persists. The ransoms that the families pay run from a few thousand dollars to the sums that the communities collect together, the government's ban on the payments has not stopped them, and the kidnapping of the schoolchildren in 2021 and 2024 produced the ransoms that financed the next raids. A crime that pays for the next crime is a crime that the enforcement has to interrupt rather than deter.

The security forces are the other part of the equation. The army has been deployed to the north-west since 2015, the police stations in the rural districts are staffed by a handful of officers, and the two who died at Kasuwar Daji were the ones on the night shift. A village of a few hundred households with two armed men is a village that the motorcycles can enter.

The regional dimension is the one that the neighbours watch. The gangs move across the borders with Niger and with Chad, the weapons come from the Libyan markets, and the pastoral conflicts over the water have been feeding the recruitment. A security problem that is regional in its logistics is a problem that a single state's army cannot close.

What the community will do is the choice that the villages have been making. Some have formed the vigilante groups that the states license, some have paid the levies that the gangs impose, and the families of Kasuwar Daji will be collecting the ransom in the coming weeks. A state that cannot protect a village is a state whose villages buy their protection from the men who raid them.""",
},
{
"date": "2026-08-05T22:00:00+08:00",
"slug": "a-drone-with-a-charge-hits-a-freighter-at-leipzig",
"title": "A drone with a charge hits a freighter at Leipzig",
"cat": "World",
"description": "An explosive drone struck a cargo aircraft at Leipzig/Halle airport on 4 August, damaging it and closing the field for two hours, at a base that carries the German army's and NATO's logistics.",
"body": """An explosive drone struck a cargo aircraft at Leipzig/Halle airport on 4 August, damaging the airframe and closing the field for about two hours, and a second device was intercepted and defused on the ground. The airport is the base that the German army uses for its air freight, the hub that the NATO logistics rely on, and the point from which the supplies for the eastern flank have been moving since 2022.

The target is what makes the incident more than a criminal case. Leipzig/Halle is the second busiest cargo airport in the country, the Bundeswehr's logistics command has a terminal there, and the coalition's voluntary brigade that the German government has been assembling uses the same apron. A drone that reaches an aircraft on that apron reaches the supply chain of an army that is not at war.

The device is the cheap end of the drone spectrum. The security services have described a commercially available airframe with a small charge, the kind that the smugglers build in the workshops of the border regions, and the airport's counter-drone system detected the second aircraft within minutes. A charge that damages rather than destroys is the signature of the attacks that the saboteurs have been running against the European infrastructure since 2022.

The airport's security is the part that the inquiry will examine. The perimeter is 20 kilometres, the cargo apron is shared with the civilian freighters, and the counter-drone equipment that the operator installed in 2023 covers the terminal rather than the perimeter. A site of that size with a system that covers a fraction of it is a site where the drones will arrive from the field next door.

The political reaction has been careful so far. The interior ministry said the investigation was with the federal police and the state's office, the operator closed the cargo terminal for the day, and the transport ministry said the rules on the drones had been under review since the spring. A government that does not attribute an attack in the first week is a government that is waiting for the technical evidence.

What the incident adds to the European debate is the list of the sites. The airports of the Baltic states, the gas terminals of the North Sea and the rail yards of the Ruhr have all recorded the incursions since 2024, and the commission's proposal for a common counter-drone system has been with the council since March. A freighter with a hole in its fuselage is a small event that the next budget for the defences will be justified by.""",
},
{
"date": "2026-08-07T22:00:00+08:00",
"slug": "eight-die-in-a-school-in-nonthaburi",
"title": "Eight die in a school in Nonthaburi",
"cat": "World",
"description": "A gunman killed seven people at a school in Nonthaburi province on 7 August before being shot dead, and 23 were wounded, in the third mass shooting at a Thai school in four years.",
"body": """A gunman killed seven people at a school in Nonthaburi province, north of Bangkok, on 7 August and was shot dead by the police, and 23 people were wounded, several of them children. The attack began in the morning, the students were evacuated through the back of the compound, and the police reached the classroom within 20 minutes.

The school is the place that the pattern repeats in. Thailand has recorded the attack of 2022 in Nong Bua Lamphu, where a former policeman killed 36 people at a nursery, and the shooting at the Siam Paragon mall in 2023, where a teenager with a modified pistol killed three. A country with three mass shootings in four years is a country whose gun laws have been debated after each one and changed after none.

The weapon is the part that the legislation is about. The pistols that are legally held number in the millions, the imports of the blank-firing guns that are converted in the workshops are unregulated, and the police have seized thousands of the converted weapons since 2023. A conversion that costs a few hundred dollars and takes an hour is the route that the young attackers have been using.

The response of the authorities was the evacuation and the review. The education ministry closed the schools in the province for the day, the prime minister asked the interior ministry for a report, and the police said the shooter was a former student of the school with a history of the disciplinary cases. A motive that runs through a school's own records is the kind that the prevention programmes say they can see.

The prevention is the file that the ministries have been avoiding. The mental health services for the adolescents have been expanded since 2022, the schools have been required to run the drills, and the metal detectors at the entrances have been installed in the provincial capitals rather than in the districts. A drill and a detector are the measures that the budgets can buy, and the referral of an angry student is the measure that the budgets do not.

What the country will argue about is the same two things. The gun control advocates will point to the conversions and the registry, the owners' associations will point to the legal weapons and the enforcement, and the parliament will consider the bill that has been pending since 2023. A classroom in Nonthaburi is the place where that argument is made again, and the argument has not moved in four years.""",
},
{
"date": "2026-08-07T22:00:00+08:00",
"slug": "three-armies-sign-a-pact-in-the-gulf",
"title": "Three armies sign a pact in the Gulf",
"cat": "World",
"description": "Saudi Arabia, Pakistan and Turkey signed a mutual defence pact on 7 August that commits them to consult and to assist each other, an arrangement that ties the Gulf's money to two of the region's largest armies.",
"body": """Saudi Arabia, Pakistan and Turkey signed a defence pact on 7 August that commits the three to consult in a crisis and to assist each other against an external attack, and the signing was held in Riyadh with the three defence ministers present. The text was published in outline, the annexes that define the obligations were not, and the three governments described it as a framework rather than an alliance.

The parties bring different things to it. Pakistan has the largest army of the three and the nuclear weapons, Saudi Arabia has the money and the air defence, and Turkey has the industrial base that builds the drones and the warships that the other two have been buying. An arrangement that trades the money for the troops and the troops for the technology is the kind that the region's politics has been moving towards since the Gulf war began.

The timing is the part that the analysts read. The war with Iran has been running for six months, the strait is closed, the Gulf states have been absorbing the missile and the drone attacks on their infrastructure, and the American forces in the region have been reinforced rather than withdrawn. A pact among the three is a hedge that the Gulf states have been considering since the American commitment began to look conditional.

Pakistan's position is the one that the pact explains. It has been the host of the talks with Iran, its army chief has been the channel between Washington and Tehran, and it has a defence agreement with Saudi Arabia since 2025. An army that brokers a peace and signs a pact in the same month is an army that is buying insurance on both outcomes.

Turkey's interest is the industrial one. The drone and the missile programmes that the Turkish industry sells have been the fastest growing part of its exports, the Gulf has been the largest customer, and the pact gives the sales a political frame. A defence industry that sells to a bloc is an industry whose order book is decided by the politics of that bloc rather than by the price.

What the pact does not settle is the war. None of the three has committed troops to the Gulf theatre, the Saudi air defences are operated with the American and the British support, and the Iranian government has described the pact as a provocation. A framework that is signed in Riyadh is a framework whose first test will be the next attack on a Saudi refinery.""",
},
]

if __name__ == "__main__":
    run(POSTS)
