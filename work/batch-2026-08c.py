#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-08-20T22:00:00+08:00",
"slug": "bangladesh-chooses-a-president-from-the-old-opposition",
"title": "Bangladesh chooses a president from the old opposition",
"cat": "World",
"description": "The Bangladeshi parliament elected Mirza Fakhrul Islam Alamgir as president on 20 August, which puts the secretary general of the party that spent fifteen years in opposition into the ceremonial office.",
"body": """The Bangladeshi parliament elected Mirza Fakhrul Islam Alamgir as president on 20 August, and the vote was carried by the members of the parties that have governed since the change of 2024. He is the secretary general of the nationalist party that spent fifteen years in opposition to the government that was ousted, and he has been the figure who organised its campaigns from the street.

The office he takes is the ceremonial one. The president appoints the prime minister on the majority of the chamber, he signs the bills and the ordinances, and he has the power to send a bill back once rather than to refuse it. A president from the largest party of the coalition is a president whose role will be the one that the constitution assigns rather than the one that the politics suggests.

The election is the second half of the transition. The interim government that took office after the uprising of 2024 ran the country for eighteen months, it held the trials of the officials of the previous government, and it supervised the elections that produced the chamber that voted on 20 August. A parliament that elects a president from the winning party is a parliament that is closing the interim period.

The symbolism is the part that the ceremony carried. The new president was jailed under the previous government, he spent years in the courts and in the party's offices, and the members who elected him were the ones who campaigned with him. A president who was a prisoner of the old regime is the kind of appointment that the coalition can present as the end of an era.

The contest that the office will face is the economy. Bangladesh has been through the currency crisis of 2022, the fund's programme, and the loss of the garment orders during the energy shortage, and the government that has been in office since the election has been managing the subsidies and the reserves. A ceremonial president in a country with those files is a president whose statements the markets read.

What the office will be asked to do is the constitutional review. The interim government promised a new charter, the parties have been arguing about the balance between the prime minister and the chamber, and the president signs the amendments that the parliament produces. A president elected in August will be the one who signs that text, and the signing is the part of the job that the politics will be about.""",
},
{
"date": "2026-08-20T22:00:00+08:00",
"slug": "evergrandes-founder-is-sentenced-to-life",
"title": "Evergrande's founder is sentenced to life",
"cat": "World",
"description": "The Shenzhen court sentenced Xu Jiayin to life imprisonment on 20 August and fined the Evergrande group and its property arm 15.8 billion yuan, closing the case of the developer whose default shook the property market.",
"body": """The intermediate court in Shenzhen sentenced Xu Jiayin to life imprisonment on 20 August, deprived him of his political rights for life and ordered the confiscation of all of his personal property. The court fined the Evergrande group 8.82 billion yuan and the property arm 7.0 billion, and it published a summary of the findings in the evening.

The charges are the ones that the investigation had been building since 2021. The court found that the company had inflated the sales figures and the revenue to raise the money, that it had concealed the debts in the off-balance structures, and that the founder had directed the scheme. A developer whose liabilities reached 2.4 trillion yuan is a company whose accounting was the basis of the fraud.

The collapse is the event that the sentence closes. Evergrande defaulted in 2021, the projects stopped in 2022, the liquidation began in 2024, and the buyers who paid for the unbuilt flats have been waiting for the courts to decide what they own. A sentence of the founder is the answer to the question of who is responsible, and it is not the answer to the question of who is paid.

The property market is the context that the case was decided in. The sales of the new homes have fallen for four years, the local governments have been buying the unsold stock, and the developers that are still solvent are the state-owned ones that the banks have kept financing. A market that has shrunk by half is one where the criminal case is the visible part of a much larger write-off.

The political message is the part that the timing carries. The sentence came in the same week as the announcements on the local government debt, and the official press described it as a warning to the entrepreneurs who treat the balance sheet as a suggestion. A life sentence for the founder of the largest developer is the kind of case that the local officials will cite in the meetings about the property projects.

What the sentence does not change is the households. The buyers of the unbuilt flats have been organised in the groups that have been petitioning the local governments, the courts have been ranking their claims behind the banks and the contractors, and the handover of the projects that the state took over has been running at a fraction of the pace. A founder in prison and a family in a rented flat is the way that the case is felt in the cities.""",
},
{
"date": "2026-08-23T22:00:00+08:00",
"slug": "kyiv-offers-a-deal-that-the-kremlin-calls-unacceptable",
"title": "Kyiv offers a deal that the Kremlin calls unacceptable",
"cat": "World",
"description": "The Ukrainian president sent a joint ceasefire proposal to Washington and the European capitals on 23 August that contained unusual concessions, and the Kremlin rejected the core of it while launching 127 drones at Ukrainian cities the same night.",
"body": """The Ukrainian president sent a proposal for a joint ceasefire to the American and the European governments on 23 August, and the text contained concessions that the Ukrainian side had refused for two years. The plan was published in outline by the presidency, it was discussed with the partners in the following days, and the Russian government rejected the core of it within hours.

The concessions are the part that the proposal is built on. The outline accepted a freeze along the current line, a delay in the accession to the alliance, and a negotiation over the territories that the Russian army holds, in exchange for the security guarantees that the partners would sign. A government that offers a freeze is a government that has decided the counter-offensive is not the route.

The rejection was the one the Kremlin has given every previous draft. The Russian government said the proposal ignored the reality on the ground, that the four regions it claims are constitutionally part of Russia, and that the talks could proceed only on the basis that the Ukrainian army withdraws from them. A position that has not changed in four years is the position that the next draft will be measured against.

The attack on the same night is the pattern of the negotiation. The Russian forces launched 127 drones at Ukrainian cities after the proposal was published, the strikes hit the residential districts and a hospital in Kyiv, and the Ukrainian air force reported that most of the drones were intercepted. A proposal and a barrage in the same 24 hours is the way the Russian side has answered every draft.

The European reaction is the part that the proposal depends on. The governments that have been financing the Ukrainian budget have been discussing the guarantees in the councils, the American administration has been pressing for a settlement before its own election cycle, and the reconstruction money that the donors pledged is conditional on a ceasefire. A plan that the partners welcome and the adversary rejects is a plan that will be revised in the consultations.

What the proposal changes is the Ukrainian domestic argument. The parliament has been divided on the mobilisation, the polls show the share of the respondents who would accept a territorial freeze has risen since the spring, and the president's party has been losing the local by-elections. A government that offers the freeze is a government that is reading the same numbers, and the reading is the reason the text exists.""",
},
{
"date": "2026-08-28T22:00:00+08:00",
"slug": "norway-buries-a-king-and-salutes-the-next",
"title": "Norway buries a king and salutes the next",
"cat": "World",
"description": "King Harald V of Norway died on 28 August at the age of 89, and his son acceded as Haakon VIII, ending a reign of 35 years and beginning one that the country has been preparing for since the king's illness of 2025.",
"body": """King Harald V of Norway died on 28 August at the age of 89, and his son acceded to the throne as Haakon VIII, which ends a reign that began in 1991. The palace announced the death in the afternoon, the government declared the period of mourning, and the accession was proclaimed at the council of state the following morning.

The reign is the one that the country's generation grew up with. Harald was the first Norwegian king born in the country since 1905, he competed in the sailing at three Olympic games, and he took the oath in 1991 in a ceremony that the television carried live. A monarch of that tenure is the one whose face the country associates with the office rather than with a particular policy.

The transition is the one the palace has been preparing since the king's hospitalisation. The crown prince has been the regent during the absences, he has taken the audiences and the state visits, and the household has been publishing the division of the duties since 2025. A monarchy that rehearses a succession is one that has used the years to make the change look like a continuity.

The constitutional role that the new king inherits is the one the Norwegian model gives. The king appoints the government, he chairs the council of state, he signs the laws and he receives the ambassadors, and the constitution requires him to sign the bills that the parliament passes. A monarchy that has no veto is a monarchy whose influence is the weekly audience with the prime minister.

The public mourning is the part that the country does well. The flags flew at half mast, the cathedral in Oslo held the service, and the royals from the neighbouring countries came for the funeral. A small monarchy with a large popular standing is one whose grief is the ceremony that the television covers for a day, and the coverage is the country's way of marking the office.

What the new reign will be judged on is the modernisation of the household. The palace has been cutting the apanage since 2017, the princess who married a Californian has given up her title, and the press has been asking about the size of the household. A king who begins his reign in a country that has already decided those questions is a king whose first task is to keep the arrangement.""",
},
{
"date": "2026-08-29T22:00:00+08:00",
"slug": "iceland-votes-against-the-door-it-closed",
"title": "Iceland votes against the door it closed",
"cat": "World",
"description": "A referendum in Iceland on 29 August rejected the reopening of the European accession talks, which leaves the application that was frozen in 2013 on the shelf and confirms the country's preference for the arrangement it has.",
"body": """A referendum in Iceland on 29 August rejected the proposal to reopen the negotiations on joining the European Union, and the government accepted the result the same evening. The turnout was high, the question was whether the talks that were suspended in 2013 should resume, and the majority that voted no was the one that the polls had been showing.

The history is the one that the vote revisits. Iceland applied in 2009 after the banking collapse, the negotiations opened in 2010, and the government that took office in 2013 suspended them before the chapters on the fisheries and on the agriculture were closed. A file that has been frozen for thirteen years is one where the reopening is a decision about the terms rather than about the principle.

The fisheries are the reason the question is difficult. The access to the Icelandic waters is the sector that the constitution treats as the national interest, the coastal states have been arguing about the quotas since the 1970s, and the European common policy is the part of the acquis that the Icelandic fishermen have always refused. A small state whose main export is the fish is one where the accession is a conversation about the stock.

The arrangement that Iceland has now is the one that the vote protects. It is in the European Economic Area, it applies the single market and the four freedoms, it contributes to the cohesion funds, and it is outside the common fisheries policy and the common agricultural policy. A country that has the market access without the policies is one where the accession is a trade of the advantages it has for the ones it does not want.

The politics of the vote split the parties rather than the country. The governing coalition was divided, the centre-right parties campaigned for the no, and the parties that supported the reopening are the ones that have been in opposition since 2021. A referendum that cuts across the party lines is one whose result will be read as the strength of the government that called it.

What the result means for the European Union is the pattern rather than the exception. The enlargement has been the policy that the commission has promoted since 2022, the candidates in the Balkans and in the east have been negotiating, and the northern states that have stayed out have been watching. A small country that declines the door is one that the commission will cite in the argument about the appetite for membership.""",
},
{
"date": "2026-08-29T22:00:00+08:00",
"slug": "a-coup-attempt-in-niamey-that-fails-in-a-night",
"title": "A coup attempt in Niamey that fails in a night",
"cat": "World",
"description": "A group of officers in Niger tried to seize power on 29 August and the government said the attempt had been put down within the night, three years after the coup that brought the current junta to office.",
"body": """A group of officers in Niger tried to seize power on 29 August, and the government announced the following morning that the attempt had been put down and that the ringleaders had been arrested. The shooting was heard in the districts around the presidential palace in Niamey, the airport was closed, and the television broadcast the statement from the interior ministry at dawn.

The precedent is the one that makes the attempt plausible. The junta that has governed since July 2023 took power in a coup against the elected president, it has been running the country with the army's council, and it has refused the regional bloc's demand for a return to the elections. A government that came in by a coup is a government that the next group of colonels can copy.

The grievances are the ones that the plotters would have claimed. The insurgency in the west has been killing the soldiers by the hundred, the sanctions that the regional bloc imposed after 2023 were lifted in 2025, and the economy has been running on the gold and the oil that the new pipeline carries. A junta that has not won the war and has not delivered the growth is one that the barracks can blame.

The regional politics is the part that the attempt will be read through. Niger, Mali and Burkina Faso left the regional bloc in January and formed their own confederation, they have been hosting the Russian advisers, and their armies have been fighting the same insurgency across the borders. A failed coup in one of the three is one that the other two will study for the lesson about the loyalty of their own officers.

The statements of the foreign partners were quick and they were careful. The regional bloc offered the support, the French government said it was watching, and the Russian embassy said the situation was under control. A government that has broken with its neighbours and relies on the contractors is one whose friends are the ones that the statement lists.

What the attempt shows about the junta's stability is the question that the analysts will keep. The council has changed its senior officers twice since 2023, the presidential guard has been enlarged, and the intelligence service has been purged. A government that survives a night of shooting is one that will spend the next year watching the colonels who were not in the plot.""",
},
]

if __name__ == "__main__":
    run(POSTS)
