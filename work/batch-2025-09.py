#!/usr/bin/env python3
import sys
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import run

POSTS = [
{
"slug": "beijing-parades-eighty-minutes-of-new-hardware",
"title": "Beijing parades eighty minutes of new hardware",
"date": "2025-09-03T23:30:00+08:00",
"cat": "news",
"description": "The eightieth anniversary parade brought two dozen foreign leaders to Tiananmen, including Putin and Kim Jong Un, and displayed drone and missile systems that had not been shown before.",
"body": """China held its eightieth anniversary parade in Beijing on 3 September, an 80-minute display along Chang'an Avenue with more than 40 formations and about 10,000 personnel. Two dozen foreign leaders attended, among them the Russian and North Korean presidents, who stood beside the Chinese president on the reviewing stand.

The equipment was the part that military attachés came for. The parade showed a family of unmanned aircraft that included a jet-powered loyal wingman and a carrier-borne drone, and it showed hypersonic missiles mounted on mobile launchers that had not been displayed in public before.

The political message was layered. The occasion commemorates the end of the war in 1945, and the Chinese president's speech framed the present as a moment when the post-war order is being challenged, a formulation that his guests from Moscow and Pyongyang read as an alignment.

Attendance was the diplomatic scorecard. Western European leaders were largely absent, and the Southeast Asian and Central Asian governments that sent their heads of state were the ones whose trade with China has grown fastest since 2019.

The cost of the event is not disclosed, and the logistics were on the scale of a campaign. Two subway lines were closed for the morning, 6,000 residents along the route were relocated for the day, and the airspace over the city was shut for four hours.

Markets did not move on the parade itself. The defence contractors that supply the systems shown have been the best performing sector of the Shanghai exchange this year, and the index rose 0.4 per cent on the day, which is the reaction of a market that had expected the display."""
},
{
"slug": "a-social-media-ban-turns-into-a-revolution-in-kathmandu",
"title": "A social media ban turns into a revolution in Kathmandu",
"date": "2025-09-09T23:40:00+08:00",
"cat": "news",
"description": "Protests that began after the government blocked 26 platforms on 4 September burned the parliament and the prime minister's residence, and the prime minister resigned within five days.",
"body": """Nepal's government blocked 26 social media platforms on 4 September for failing to register with the communications ministry, and by the following Monday the streets of Kathmandu had filled with protesters who were mostly under 25. The ban was the trigger, and the anger was about unemployment and about the families that run the state.

Police opened fire on the second day and at least 19 people were killed, according to the hospitals that treated them. The crowd grew after the first deaths, and by the third evening the parliament building, the prime minister's residence and two ministries had been set on fire.

The prime minister resigned on 9 September and the army took over the security of the capital. The interior minister and the police chief were dismissed, and the government that followed was an interim one led by a retired chief justice, appointed by the president on 12 September.

Nepal's politics has produced 13 governments in 15 years, and the protests were the first in that period to remove a government in under a week. The parties that had alternated in office were the targets, and the protesters' demand was a clean-up of the leadership rather than a policy.

The economy behind the anger is measurable. Remittances provide about a quarter of output, youth unemployment is above 20 per cent, and 1,500 young people leave for work abroad every day, which is the drain that the protesters described as a national humiliation.

The interim government's task is to hold an election by March. The commission that ran the last one has been criticised for its turnout figures, and the new administration has said it will publish the voter roll in December."""
},
{
"slug": "israel-strikes-a-negotiating-team-in-doha",
"title": "Israel strikes a negotiating team in Doha",
"date": "2025-09-10T00:10:00+08:00",
"cat": "news",
"description": "A strike on a residential compound in the Qatari capital killed six people, including members of the Hamas delegation that was reviewing an American ceasefire proposal.",
"body": """Israeli aircraft struck a residential compound in Doha on 9 September, in an attack that the government said had targeted the Hamas leadership while it was reviewing an American ceasefire proposal. Six people were killed and 10 were wounded, among them a Qatari security officer.

The delegation had been in the capital for three days and was staying in a compound that Qatar's government had described as a diplomatic facility. The Hamas figures who were the targets were not among the dead, according to the movement's statement, which said the leadership had left the building an hour earlier.

Qatar's response was the sharpest it has made since the war began. Its foreign ministry called the attack a violation of sovereignty and said it would reconsider the mediation role that had produced the ceasefire of January, and it convened a meeting of the Gulf Cooperation Council within 48 hours.

The timing undercut a process that had been close to a result. The American proposal had set a 60-day framework for a phased withdrawal and for the release of the remaining hostages, and the Qatari and Egyptian mediators had said a signature was days away.

Israel's explanation was that the delegation was a legitimate target because it included the planners of the October attack, and its officials said the strike had been approved at the political level. The American government said it had been informed minutes before the aircraft released their weapons.

The consequences are diplomatic and regional. Saudi Arabia and the Emirates issued statements that stopped short of condemnation, and Turkey's government said the attack showed that Israel regarded the mediators as adversaries, which is the reading that worries the Gulf capitals."""
},
{
"slug": "a-campus-event-ends-with-a-speaker-killed",
"title": "A campus event ends with a speaker killed",
"date": "2025-09-11T23:50:00+08:00",
"cat": "news",
"description": "A gunman shot a conservative activist at Utah Valley University on 10 September, and the killing set off a week of argument about political violence and about who could speak.",
"body": """A gunman shot and killed a conservative activist at Utah Valley University on 10 September, at an outdoor event that had drawn about 3,000 people. The speaker was hit in the neck from a roof 140 yards away, and he died in hospital an hour later.

The suspect was a 22-year-old from a town 30 miles away, and he was arrested after his father called the police. The rifle was a bolt-action weapon bought legally in 2023, and the state's investigation found writings that referred to the speaker's political positions.

The response from the political system was immediate and it was about speech. The president ordered flags lowered and described the killing as an attack on the country's argument, and governors from both parties announced reviews of security at public events on campuses.

The institutional aftermath lasted longer than the mourning. A late-night host was suspended by his network after a monologue that was read as blaming the right for the killing, and the suspension became a dispute of its own about what a broadcaster may say.

Security at open events is the practical question that the universities now face. Utah Valley had a police department of 22 officers, and its president said the event had been assessed as low risk because it was political rather than controversial in the way that a protest would be.

The investigation's early record shows a lone attacker. The charging documents describe a plan prepared over a week and a message left for a partner, and the state has said it will seek the death penalty, which is the statute that applies to a killing committed in a public place."""
},
{
"slug": "nineteen-drones-cross-into-poland-and-nato-convenes",
"title": "Nineteen drones cross into Poland and NATO convenes",
"date": "2025-09-11T23:20:00+08:00",
"cat": "news",
"description": "Russian drones entered Polish airspace on 9 September, Dutch and Polish fighters shot some down, and the alliance opened Article 4 consultations for the first time since 2022.",
"body": """About 19 Russian drones crossed into Polish airspace on the night of 9 September, in the first sustained incursion into NATO territory since the war began. Polish F-16s and Dutch F-35s that were on patrol shot down four of them, and one drone reached 70 kilometres inside the country before it fell.

The drones were part of a wave aimed at Ukraine's western districts, and the Polish government said at least three had entered through the corridor that runs along the border with Belarus. It closed that crossing on 11 September and moved 40,000 troops to the eastern border.

NATO opened consultations under Article 4 on 12 September, which is the clause that allows any member to raise a threat for discussion. The last such meeting was in 2022, and the alliance's secretary general said the response would be a stronger air defence rotation rather than a direct engagement.

The question of intent is unresolved. Russia's defence ministry said the drones had been aimed at Ukrainian targets and that the ones that crossed were diverted by electronic warfare, and Poland's foreign minister said the pattern, with 19 aircraft over 200 kilometres, was too consistent for an accident.

The political effect inside Poland is larger than the military one. The country holds a presidential election cycle that has already produced a government and a president at odds, and the incursion gave the defence ministry an argument for the spending it had already committed.

Markets treated it as a regional risk. The zloty fell 0.4 per cent and Polish ten-year yields rose six basis points, and the European Union's foreign policy chief said the bloc would consider a new sanctions package that targets the drone supply chain."""
},
{
"slug": "four-governments-recognise-a-palestinian-state-in-one-week",
"title": "Four governments recognise a Palestinian state in one week",
"date": "2025-09-22T23:10:00+08:00",
"cat": "news",
"description": "Britain, Canada, Australia and Portugal recognised Palestine on 21 September and France followed the next day, a coordinated step that left the United States alone among the large Western powers.",
"body": """Britain, Canada, Australia and Portugal recognised a Palestinian state on 21 September, and France followed on 22 September at the general assembly's opening. The step was coordinated over the summer and it brought the number of states that recognise Palestine to more than 150.

Britain's announcement came with conditions that its government described as the reason for the timing. The foreign secretary said the recognition followed a ceasefire in Gaza and a commitment by the Palestinian authority to reform, and he linked it to the suspension of settlement expansion.

The American position did not change. The administration said recognition was a reward that should come from negotiation, and it repeated that it would veto a Palestinian membership application at the security council, which it did in 2024.

Domestic politics drove the timing in three of the five countries. Britain's governing party had promised recognition in its manifesto, Canada's minority government faced a similar commitment, and France's president had said in June that he would act before the assembly met.

The recognition's legal effect is limited and its diplomatic effect is not. Recognition does not create a state, and it does not change the status of the territories in the security council, and it does give the recognising governments a basis for bilateral agreements and for consular protection.

Israel's response was to recall its ambassadors from the five capitals and to announce that it would consider the recognition a breach of the accords that followed Oslo. Its foreign ministry said the step would be met with measures that it did not specify."""
},
{
"slug": "the-japanese-prime-minister-resigns-after-a-lost-chamber",
"title": "The Japanese prime minister resigns after a lost chamber",
"date": "2025-09-08T23:30:00+08:00",
"cat": "news",
"description": "Ishiba announced his resignation on 7 September, two months after his coalition lost its upper house majority, leaving the party to choose a leader who can hold a divided chamber.",
"body": """Japan's prime minister announced on 7 September that he would resign as leader of his party, two months after the coalition lost its majority in the upper house. He said the loss had made it impossible to carry the programme he had set out, and he stayed in office until the party chose a successor.

The election of 20 July had left the coalition with 47 of the 125 seats that were contested, and the chamber's arithmetic now requires the support of two parties that had been in opposition. The government can still pass budgets through the lower house, and it cannot confirm appointments without the upper chamber.

The resignation opens a leadership race that the party's factions have been preparing for a year. The two candidates who declared within a week represent the party's rural and urban wings, and the membership vote that decides between them is scheduled for early October.

The policy consequence is fiscal. The stimulus package that the government had promised for the autumn requires a supplementary budget that the lower house can pass alone, and the tax cut that the coalition had proposed requires legislation that the upper house can block.

The economy's condition is the backdrop. Growth has run at about 1 per cent for two years, the central bank has begun to raise rates, and the rice price has doubled since 2023, which is the inflation that voters felt most directly in July.

The trade file is the one that the next leader inherits without a choice. The 15 per cent agreement with Washington was signed in July with a 550 billion dollar investment commitment, and its first disbursement is due in the winter."""
},
{
"slug": "thailand-swears-in-a-new-premier-with-a-four-month-clock",
"title": "Thailand swears in a new premier with a four-month clock",
"date": "2025-09-06T23:20:00+08:00",
"cat": "news",
"description": "Anutin Charnvirakul became prime minister on 5 September after the court removed his predecessor, and his coalition has promised to dissolve parliament by January.",
"body": """Thailand's parliament elected Anutin Charnvirakul as prime minister on 5 September, a week after the constitutional court removed his predecessor. He took 311 votes in a chamber of 492, and he was sworn in the same evening.

The bargain that produced the vote is time-limited. His party's partners agreed to support him for four months on condition that parliament is dissolved in January and that a new election follows within 60 days, and the agreement has been published as a memorandum.

The new government inherits a caretaker's budget. The fiscal year began in October with a spending plan that had been drafted by the previous administration, and the finance ministry has said the stimulus that was promised in the spring cannot be paid for without new borrowing.

The court's ruling has also narrowed the field. The party that had led the coalition is now led by a figure who is barred from office, and its members have been negotiating with the new prime minister's party over the seats that they will contest in the election.

The border dispute with Cambodia has not disappeared. The ceasefire of 28 July holds, and the two armies have kept their garrisons at the temple, and the new government has said it will pursue the demarcation through a joint commission rather than through the courts.

The economy's numbers are the ones that the election will be fought on. Growth for the year is forecast at 1.8 per cent, household debt stands at 89 per cent of output, and the tourism receipts that the country depends on are 15 per cent below their 2019 level."""
},
{
"slug": "a-tiktok-framework-trades-control-for-a-fee",
"title": "A TikTok framework trades control for a fee",
"date": "2025-09-16T23:40:00+08:00",
"cat": "business",
"description": "Talks in Madrid produced an outline on 15 September in which an American-led group would hold four fifths of the app's American business, and the two presidents endorsed it four days later.",
"body": """American and Chinese negotiators met in Madrid on 14 and 15 September and produced an outline for TikTok that would place four fifths of its American business in the hands of a group led by American investors. The two presidents spoke on 19 September and endorsed the outline.

The group that has been discussed includes Oracle, Silver Lake and a Gulf fund, and the structure would keep the recommendation algorithm in American hands while licensing it from the Chinese parent. The value of the transaction has been put at about 14 billion dollars.

The Chinese side's concession is the algorithm. ByteDance had argued for two years that the code could not be separated from the company, and the outline allows a copy to be operated under licence with an audit by an American firm.

The American side's concession is the fee. The government has proposed a payment to the treasury for the approval of the transaction, and the outline leaves the amount to be negotiated, which is the provision that lawyers on both sides have described as new.

Congress's role is the remaining obstacle. The divestiture law that passed in 2024 gives the president the power to approve a qualified transaction, and it also gives the courts a role if the parties challenge the terms, which three of them have said they will.

The user base is the stake. TikTok has 170 million American users and its advertising revenue in the country is estimated at 10 billion dollars a year, and the app's Chinese owner has said it would rather shut the service down than sell it without the algorithm."""
},
{
"slug": "saudi-arabia-and-pakistan-sign-a-mutual-defence-pact",
"title": "Saudi Arabia and Pakistan sign a mutual defence pact",
"date": "2025-09-18T23:00:00+08:00",
"cat": "news",
"description": "The agreement signed in Riyadh on 17 September treats an attack on either state as an attack on both, a commitment that analysts read against Pakistan's nuclear arsenal.",
"body": """Saudi Arabia and Pakistan signed a mutual defence agreement in Riyadh on 17 September, in a ceremony that the two governments described as a strategic partnership. The text says that any aggression against one of the two is aggression against both.

The wording is the strongest that Pakistan has signed with a Gulf state. Its agreement with Qatar in 2022 committed the parties to consultation, and this one commits them to a response, which is the distinction that lawyers drew within a day.

The pact arrives after a year of regional realignment. Israel's strike on Doha on 9 September raised the question of American protection, and the Gulf states have been diversifying their security relationships since the Emirati and Saudi purchases of Chinese systems in 2024.

Pakistan's nuclear arsenal is the subject that the agreement does not mention. Its government has said the pact does not extend to a nuclear guarantee, and analysts in Islamabad have noted that an obligation to defend a nuclear state is a different commitment from one to consult it.

India's reaction was measured. Its foreign ministry said it would study the text and that it expected the agreement to be consistent with the two countries' existing commitments, which is the language of a government that does not want a crisis.

The economic content is the part that pays for the pact. Saudi Arabia has deposited 5 billion dollars with the State Bank of Pakistan since 2023, and the agreement's annex includes an oil facility and a commitment to invest in Reko Diq, the copper and gold project that has been disputed for a decade."""
},
{
"slug": "a-shutdown-begins-after-the-stopgap-fails",
"title": "A shutdown begins after the stopgap fails",
"date": "2025-10-01T00:20:00+08:00",
"cat": "economy",
"description": "The fiscal year opened without appropriations on 1 October after the Senate could not pass a seven-week stopgap, and the administration began preparing reductions in force rather than furloughs.",
"body": """The federal fiscal year began on 1 October with no appropriations, after the Senate failed to pass a seven-week stopgap on the evening of 30 September. The vote was 45 to 55, with three Republicans and all Democrats opposed.

The immediate effects fall on the agencies that are funded annually. National parks closed, the statistical releases that the markets watch were suspended, and 750,000 federal employees were sent home without pay, with another 1.4 million working without a salary.

The dispute is about the health provisions. The majority wanted to extend the expiring subsidies for insurance premiums for two years, and the administration refused unless the bill also changed the Medicaid formula, which the Senate parliamentarian had ruled out of order in the spring.

The administration's preparation changed the character of the standoff. The budget office had told agencies to prepare reduction-in-force notices rather than furloughs, which converts a temporary absence into a permanent loss, and the unions have sued over the instruction.

The economic cost is computable and small at first. The congressional scorekeeper estimates that a week of shutdown removes 0.1 percentage points from quarterly growth, and the loss becomes permanent if the contracts that agencies cancel are not restored.

The political cost is the one that both sides are pricing. The last shutdown, in 2018 and 2019, lasted 35 days and ended when the air traffic system began to fail, and the administration has said it will not repeat the concessions that ended that one."""
},
]
run(POSTS)
