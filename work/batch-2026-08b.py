#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-08-11T22:00:00+08:00",
"slug": "hungary-elects-the-opposition-candidate",
"title": "Hungary elects the opposition candidate",
"cat": "World",
"description": "András Baka was elected president of Hungary on 11 August by a parliament whose majority had just cut the office's powers, a result that the government's two thirds could not prevent.",
"body": """András Baka was elected president of Hungary on 11 August, which puts a former judge and an opposition nominee into the office that the governing majority had just weakened. He received the votes of the parties that opposed the amendment and of the members who crossed, and the count was the closest presidential ballot since the system was introduced.

The result is the one that the arithmetic did not predict. The governing party holds the two thirds that a constitutional amendment requires, and it does not hold the two thirds that a presidential election in a secret ballot requires, because the members who vote for the government in a public division can vote against it behind a curtain. A chamber that can change the constitution and cannot elect its own candidate is a chamber where the two procedures are not the same.

The office that Baka inherits is the one the amendment cut. The presidency has lost the veto over the appointments, the term is shorter, and the judges are now appointed by a body that the government nominates, which leaves the head of state with the ceremonial duties and the power to send a law to the court. A president elected against the majority's preference and armed with a smaller office is a president whose influence will be his public voice.

The candidate is the part of the story that explains the vote. Baka was the president of the supreme court, he was removed from that post in 2012 by the government of the day, and he has been the figure that the opposition has cited in every argument about the judiciary since. A nominee with that record is a nominee that the government's own moderate members could vote for without endorsing the opposition.

The government's response was to accept the result and to describe it as the parliament's choice. The prime minister said the new president would be judged on the constitution, the party's group leader said the vote showed the chamber's independence, and the newspapers that support the government wrote about a protest vote rather than about a mandate.

What the election does to the constitutional argument is change the venue. The court will hear the case against the amendment, the president who was elected by the opposition will be the one who signs the laws that the government sends, and the European institutions that have been watching Hungary will have a head of state they can cite. A ballot in August is a small event that decides which of those three forums the next argument is held in.""",
},
{
"date": "2026-08-27T22:00:00+08:00",
"slug": "zambia-re-elects-its-president-and-charges-his-rival",
"title": "Zambia re-elects its president and charges his rival",
"cat": "World",
"description": "Hakainde Hichilema was declared the winner of the Zambian election on 18 August with 60 per cent of the vote, and his main rival was charged with treason after a raid on his home in which a former minister was killed.",
"body": """Hakainde Hichilema was declared the winner of the Zambian election on 18 August with 60 per cent of the vote against 38 for his main rival, and he is due to be inaugurated on 1 September. The count was suspended for several hours on the night of the vote, the commission cited attacks on the polling officials and the theft of the ballot boxes, and the riot police were deployed around the tallying centre in Lusaka.

The raid is the part of the sequence that the observers have condemned. The police entered the home of the opposition candidate on 14 August, the day after the vote, a former minister was shot dead during the operation, and eleven opposition officials were arrested on the charge of possessing the military weapons. The government described a plot against the state, and the opposition described an attempt on the candidate's life.

The treason charge is the instrument that the case has turned on. The candidate took refuge in the United Nations building in Lusaka, he appeared for questioning on 27 August in response to a summons, and the police held him on suspicion of treason before his lawyer announced the charge on 29 August. A charge that carries the death penalty is a charge that ends a political career even when it does not proceed.

The election itself was the one the economy decided. Zambia defaulted on its foreign debt in 2020, the restructuring was completed in 2025, and the copper price has been the variable that the budget depends on. The government that restructured the debt is the government that the creditors and the mining companies wanted to see returned, and the voters in the copper belt gave it the margin.

The institutional sequence is the one that the regional bodies will have to judge. The Southern African community's observers said the vote was orderly and the tallying was disrupted, the African Union's mission noted the raid, and the Commonwealth's observers have asked for the files on the arrests. A result that is accepted by the creditors and contested by the courts is a result whose legitimacy will be decided in the next year.

What the inauguration will not settle is the case. The treason trial will run through the parliament's term, the opposition's supporters will be in the courts and in the streets, and the copper price will be the number that the government is judged on. A president with 60 per cent and a rival in custody is a president whose second term begins with a legal argument about the first.""",
},
{
"date": "2026-08-15T22:00:00+08:00",
"slug": "flores-shakes-and-the-coast-is-warned",
"title": "Flores shakes and the coast is warned",
"cat": "World",
"description": "A magnitude 7.7 earthquake struck off the coast of Flores in Indonesia on 15 August, killing at least 51 people and damaging the towns of the island, and the tsunami warnings were issued and lifted within two hours.",
"body": """A magnitude 7.7 earthquake struck off the coast of Flores in Indonesia on 15 August, killing at least 51 people and damaging the towns along the northern shore, and the tsunami warnings were issued for four provinces and lifted within two hours. The epicentre was offshore at a moderate depth, the shaking was felt in Bali and in Lombok, and the hospitals in the provincial capital took the injured through the night.

The island is the one that sits on the arc. Flores lies on the Sunda arc where the Australian plate goes under the Eurasian one, the volcanoes along the spine of the island are the reason it exists, and the earthquakes that the arc produces are the ones that the region's early warning system was built for. A shock of 7.7 is the largest on that segment since 1996, and the segment had been identified as a gap.

The tsunami warning is the part that worked and the part that the public judges. The agency issued the warning within four minutes, the sirens in the coastal towns sounded, the residents moved to the higher ground, and the waves that arrived were small. A warning that costs a night of evacuation and produces no wave is the kind of warning that the public stops heeding, and the agency has been arguing for the drills ever since.

The damage is the one that the building stock decides. The houses on the north coast are the timber and the masonry of the villages, the schools that collapsed were the ones built before the code, and the roads that the landslides closed are the only link between the towns. A district where the road is the single link is a district where the relief arrives by the sea.

The response is the one the national agency has rehearsed since 2018. The army's engineers cleared the road in two days, the health ministry sent the field hospitals, and the social ministry released the cash transfers to the displaced households within a week. A country with 130 active volcanoes and a budget for the disasters is a country whose response is faster than its reconstruction.

What the reconstruction will take is the years. The houses that were rebuilt after the 2018 earthquakes in Lombok took three years to finish, the funds came from the state and from the agencies, and the district that lost its road in August will need the same. A quake of 7.7 in a poor province is a quake whose cost appears in the next decade's statistics rather than in this year's.""",
},
{
"date": "2026-08-19T22:00:00+08:00",
"slug": "rojava-dissolves-itself-into-the-syrian-state",
"title": "Rojava dissolves itself into the Syrian state",
"cat": "World",
"description": "The autonomous administration of north and east Syria announced on 19 August that it had completed its integration into the transitional government and would end its autonomy, a settlement that ends a decade of a separate administration.",
"body": """The autonomous administration of north and east Syria announced on 19 August that it had completed its integration into the Syrian transitional government, that it would end its autonomy and that it would dissolve its institutions into the state's ministries. The announcement came after months of talks that the American mediators convened, and the Kurdish-led forces that hold the territory were not disbanded in the text.

The administration was the experiment that the war produced. It was declared in 2013 in the cantons of the north, it held the territory that the Kurdish forces took from the Islamist groups, and it ran the schools, the courts and the oil fields with its own budget. A decade of a separate administration in a country whose constitution never recognised it is the parenthesis that the announcement closes.

The bargain is the one that the Kurdish leadership has been weighing since the government in Damascus changed. The new government has been demanding the integration of all the armed groups into a single army and the return of the border crossings and the oil to the state, and the Kurdish leadership has been demanding the recognition of the language and the local administration. A settlement that keeps the language and hands over the oil is the compromise that both sides can describe as a win.

The American role is the part that the agreement depends on. The forces in the north-east have been the partner of the coalition against the Islamic State since 2015, they hold the camps where the fighters' families are detained, and the American troops that have been stationed there are the guarantee that the arrangement holds. A withdrawal that the American administration has been considering since 2025 is the thing that the announcement was timed against.

The prisoners are the file that the integration will transfer. The camps and the prisons in the north-east hold tens of thousands of the people that the coalition captured, the administration has been asking for the countries to take their nationals back, and the state's ministries have no capacity to run them. A settlement that moves the camps to a government that has just been formed is a settlement that the next phase of the war will test.

What the dissolution changes in the east is the map of the federalism. The Syrian government has said it will draft a constitution that recognises the local administrations, the Kurdish parties have said they will contest the elections on that basis, and the Arab tribes that the administration incorporated have been promised the shares of the oil revenue. A region that gives up its autonomy for a place in the constitution is a region whose politics will now be decided in Damascus.""",
},
{
"date": "2026-08-06T22:00:00+08:00",
"slug": "one-hundred-and-thirteen-projectiles-in-a-day",
"title": "One hundred and thirteen projectiles in a day",
"cat": "World",
"description": "The UN mission in Lebanon recorded 113 projectiles fired by the Israeli army on 5 August, the highest daily figure since the June framework, along with 49 airspace violations and airstrikes near its own positions.",
"body": """The United Nations mission in Lebanon recorded 113 projectiles fired by the Israeli army on 5 August, the highest daily figure since 21 June, and it recorded 120 more between midnight and four in the afternoon of the following day. The mission also counted 49 airspace violations with a cumulative overflight time of 131 hours, and it observed three airstrikes in the sector where its own positions stand.

The framework that the two governments signed in Washington on 26 June is the agreement that the escalation is measured against. It provided for the demarcation of the border, the disarmament of the militias south of the Litani and the reconstruction of the districts that the spring war damaged, and it set a timetable of 12 months. A month of relative calm and then the heaviest firing since June is the pattern that the framework has produced.

The target of the operations is the village of Al Mansuri and the ground around it. The mission observed that 77 of the 113 trajectories impacted the village and its surroundings, the Israeli army ordered the residents to leave, and 30 families were displaced to Tyre. A village that is emptied before the demolition of a facility is the pattern that the ground operations have followed since the spring.

The casualty reports are the ones that the two sides describe differently. The Israeli army said two of its soldiers were killed and several wounded in an explosion after its personnel entered a building before its demolition, and the Lebanese health ministry reported one killed and 12 wounded in a strike at Tibnine and eight wounded at Burj al-Shemali. A day of 120 projectiles and a handful of casualties is a day of the artillery that the villages absorb.

The mission's own position is the part that the reports have emphasised. The strikes came within the vicinity of a UN position, the peacekeepers recorded the cluster munition submunition near Marjayoun, and the mission has been reporting the engineering works and the tunnel activity that the framework forbids. A peacekeeping force that records the violations and cannot stop them is the force that the mandates are written for.

What the escalation does to the framework is the question that the mediators will have to answer. The disarmament has not begun, the reconstruction money is held by the donors pending that step, and the party that rejected the text in June has not changed its position. A framework that is 40 days old and already breached by the heaviest firing of the summer is a framework that the next round of the talks will have to rebuild.""",
},
]

if __name__ == "__main__":
    run(POSTS)
