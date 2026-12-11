#!/usr/bin/env python3
import sys
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import run

POSTS = [
{
 "date": "2023-06-29T23:40:00+08:00",
 "slug": "the-supreme-court-ends-race-conscious-admissions-at-harvard-and-unc",
 "title": "The Supreme Court ends race-conscious admissions at Harvard and UNC",
 "cat": "news",
 "description": "A six to three ruling written by the chief justice struck down the use of race in admissions, left legacy preferences intact and exempted the military academies.",
 "body": """Six justices of the Supreme Court ruled on 29 June that the admissions programs at Harvard and at the University of North Carolina violate the equal protection clause of the Fourteenth Amendment, and the decision ended the use of race as a factor in deciding who is admitted. The opinion was written by the chief justice, John Roberts, and the three liberal justices dissented. The court had last visited the question in 2016, when it upheld a program at the University of Texas by a margin of one vote.

Roberts wrote that the universities had justified their programs by the need for diversity and that the means they chose were not permitted. 'Eliminating racial discrimination means eliminating all of it,' he wrote, and he said the two schools had operated the programs for decades without a workable end point. The opinion does not forbid an applicant from writing about race in an essay. It forbids the institution from treating the applicant's race as a factor in the decision.

Justice Sonia Sotomayor wrote a dissent that accused the majority of ignoring reality. She said the country had never been colour blind and that the decision would slow the work of integrating the professions, and she ended with a sentence about the people whose lives the court had just made harder. Justice Ketanji Brown Jackson, the first Black woman on the court, recused herself from the Harvard case because she had served on its board of overseers, and dissented in the North Carolina one, where she called the majority's reading of history ostrich like.

Practical questions began the same afternoon. Selective colleges said they would have to rebuild the way they recruit, because the pipeline starts long before an application and because the decision covers scholarships as well as offers. The court carved out the service academies, West Point among them, on the ground that the military has an interest in a diverse officer corps, a distinction that the dissent called indefensible and the majority did not explain.

Students for Fair Admissions brought the case, an organisation founded by Edward Blum, a man who has spent thirty years looking for plaintiffs to challenge race conscious policies. The group had asked for a ruling that would also bar the indirect use of race through proxies such as zip codes, and it said after the decision that it would watch how the universities behaved. Blum said the ruling was the beginning of the end of the use of race in American life.

The universities said they would comply and would look for other ways to build a class. Some said they would end legacy preferences, which the court left alone and which favour white applicants at rates that nobody has seriously defended in public. The states that had already banned affirmative action offered a preview. In California and in Michigan, enrolment of Black and Hispanic students at the most selective campuses fell by half and never fully recovered.

The decision came a year after the court overturned Roe v Wade, and it landed in the middle of a presidential campaign in which the composition of the court is itself an issue. It also came two years after the largest corporations in the country had promised to diversify their workforces, and it left them without the legal cover that the universities had provided. The constitution, Roberts wrote, does not permit the state to sort people by race. The sorting that already exists, the dissent answered, is not something the constitution can see."""
},
{
 "date": "2023-07-19T21:10:00+08:00",
 "slug": "thailands-parliament-blocks-pita-a-second-time-and-the-court-suspends-him",
 "title": "Thailand's parliament blocks Pita a second time and the court suspends him",
 "cat": "world",
 "description": "The leader of the party that won the May election was suspended by the Constitutional Court in the morning and refused the premiership by the senate in the afternoon.",
 "body": """Thailand's Constitutional Court suspended Pita Limjaroenrat from his seat in the House of Representatives on 19 July, a few hours before parliament was due to vote on whether he could become prime minister. The court agreed to hear a case brought by the election commission over his shares in ITV, a television company once owned by a relative of the king, and it ordered him to stop performing his duties until it ruled.

The vote went ahead without him. The senate, appointed by the junta that wrote the constitution, and a large part of the house refused to back the leader of the party that had won the most seats in the election of 14 May, and the motion fell short of the 375 votes it needed in the 749 seat assembly. He had received 324 votes in the first attempt on 13 July, with 182 against and 199 abstentions, and the second attempt produced fewer.

Move Forward had campaigned on three promises that the senate would not accept. It wanted to amend article 112, the law that makes it a crime to insult the monarchy, and it wanted to break up the monopolies that the army's business interests rest on. The party also wanted to rewrite the constitution that the junta had written in 2017. The senators, all of them appointed by that junta, had said before the vote that amending 112 was a red line.

Legal trouble came from a company Pita had inherited. He held 42,000 shares in ITV, which is a media company, and the constitution bars a member of parliament from owning shares in a media company. He said the shares had been held in trust for him and that ITV had stopped broadcasting in 2007. The election commission referred the question to the court and asked for his disqualification. A second case, over whether his party's pledge on 112 amounted to an attempt to overthrow the monarchy, was already before the same court.

Pheu Thai, the party that came second, now had the mandate to form a government, and it began to talk to parties it had spent a decade opposing. The deal that emerged over the following weeks brought in two parties tied to the army and left Move Forward outside the coalition, and it made Srettha Thavisin, a property developer, the prime minister in August. Thaksin Shinawatra, who had been in exile since 2008, said on the day of the vote that he would come home.

The streets had expected something like this. The election had produced a clear result and a generation of first time voters who had campaigned for Move Forward on motorcycles and in shopping centres, and the senate had refused to accept it. Small protests began in Bangkok on the evening of 19 July, and the students who had led the movement three years earlier said the cycle was repeating itself.

The court's decision to suspend rather than disqualify kept Pita in parliament as a legislator without the right to speak in the chamber, and it kept the question of who governs Thailand inside a building that the army built. The election was the most competitive in the country's history. Whether a result like that could survive the institutions designed to contain it was the question that the summer of 2023 answered."""
},
{
 "date": "2023-08-09T23:30:00+08:00",
 "slug": "a-candidate-is-shot-after-a-rally-in-quito-and-ecuador-goes-to-the-polls-in-turmoil",
 "title": "A presidential candidate is shot after a rally in Quito",
 "cat": "world",
 "description": "Fernando Villavicencio, a journalist who had spent fifteen years publishing corruption cases, was killed eleven days before the election.",
 "body": """Fernando Villavicencio was shot in the head as he got into a car after a rally in the north of Quito on the evening of 9 August, and he died in a clinic twenty minutes later. He was 59. Three men on a motorcycle fired at him as he left the school where the rally had been held, his bodyguards returned fire and wounded one of them, and the police arrested six people that night, all of them foreigners, according to the government.

A journalist before he was a politician, Villavicencio treated the two careers as a single project. He worked at newspapers in Guayaquil and in Quito, ran an investigative website, and published documents about oil contracts and about the prison system that cost him his job and, for a time, his liberty. He was a member of the national assembly from 2017 to 2021, and he spent much of that time accusing officials around the government of Rafael Correa of corruption.

His campaign was the smallest of the eight that qualified for the ballot on 20 August. He ran for a movement called Construir, he polled around one in ten, and his manifesto was a list of the same cases he had been publishing for fifteen years. In an interview the week before the killing he said he had received threats from a group linked to the prison gangs, and that he had been given a bodyguard and a bulletproof vest.

The killing turned a campaign about unemployment and migration into a campaign about whether the state can protect anyone at all. Lasso declared a state of emergency for sixty days, mobilised the army and asked the FBI for help. The other candidates suspended their campaigns for a day and then went back to the streets, and the leading candidates, Luisa Gonzalez and Otto Sonnenholzner, changed their schedules and their security.

Ecuador's prisons are the part of the state that stopped working first. The country's gang federations, led by a group called Los Choneros and its rivals, fought for control of the prisons in 2021 and 2022, and more than 400 inmates died in massacres that the government could not stop. The gangs ran extortion and drug trafficking from inside, and the cocaine that leaves the Pacific ports had made the country, in five years, a route rather than a corridor.

The government blamed organised crime and said the killing was an attempt to frighten the country. The opposition blamed the government for letting the gangs grow. Correa, in exile in Belgium, said his own supporters were in danger too. The Organisation of American States called for a mission, and the United States said it would send agents. Nobody in the country's politics said the killing had come as a surprise.

Ecuador went to the polls eleven days after the funeral, with mandatory voting, a divided field and a front runner who is a protégée of a man convicted of corruption. The country had spent a decade arguing about Correa. The killing made a different argument, about whether a candidate can walk into a school and come out alive."""
},
{
 "date": "2023-09-19T22:00:00+08:00",
 "slug": "canada-and-india-expel-diplomats-over-the-killing-of-a-sikh-separatist",
 "title": "Canada and India expel diplomats over the killing of a Sikh separatist",
 "cat": "world",
 "description": "Trudeau accused Indian agents of involvement in the shooting of Hardeep Singh Nijjar in Surrey, and both countries sent a senior diplomat home.",
 "body": """Justin Trudeau stood in the House of Commons on 18 September and said Canada had credible allegations that agents of the Indian government were involved in the killing of Hardeep Singh Nijjar, a Sikh separatist shot in his pickup truck outside a gurdwara in Surrey, British Columbia, on 18 June. The next day Canada expelled an Indian diplomat it described as the head of the intelligence station in the country, and India expelled a Canadian diplomat in Delhi and called the allegations absurd and motivated.

Nijjar was 45 and had lived in Canada for two decades. He ran a gurdwara in Surrey, he supported Khalistan, the project of a separate Sikh state in the Punjab, and India had designated him a terrorist in 2020. He had been shot at in 2020 and had told the police that he was being followed. On 18 June two masked men fired at him in the parking lot and drove away, and the Royal Canadian Mounted Police opened a homicide case that has produced no charges.

The accusation was the first time a Canadian government had publicly accused India of a killing on its soil. Trudeau said the intelligence had been shared with the United States and with Britain, and he said Canada had asked India to cooperate. The Indian foreign ministry called the claim politically driven and said the prime minister was pandering to a separatist vote. The Indian high commission in Ottawa cancelled a scheduled event, and the Canadian high commission in Delhi restricted its movements.

The Sikh diaspora in Canada is the largest outside India, at around 770,000 people, and its politics have been entangled with the Punjab since the insurgency of the 1980s. The bombing of Air India flight 182 in 1985, which killed 329 people, was planned in Vancouver, and the community has lived with the consequences since. Indian governments have long accused Canada of sheltering extremists, and Canadian governments have long accused India of interfering in their elections.

Trade was the first casualty. Canada had paused talks on a trade agreement in September, and the Indian government had cooled on the deal after Trudeau's visit to the G20 in Delhi, where the two leaders exchanged a few words and no handshake. Canadian pension funds, which hold billions in Indian infrastructure, said nothing in public and lobbied in private. The two countries had also been negotiating a partnership on critical minerals.

The killing landed in the middle of a domestic argument about foreign interference. Canada's foreign interference inquiry had been looking at India, and the national security adviser had said the government was aware of threats to Sikh activists. The New Democratic Party, whose leader is a Sikh, demanded that Trudeau release what he knew. The Conservatives said the government had been slow to act on warnings that had been passed to it earlier in the year.

The charge is that a democratic state ordered the killing of a citizen of another democracy on its soil. India denies it. Canada has not produced the evidence in public, and it says doing so would burn its sources. What is left is a rupture between two countries that share a legal system, a language and a Commonwealth, and a community in Canada that now wonders whether the police can protect it."""
},
]
run(POSTS)
