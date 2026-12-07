#!/usr/bin/env python3
import sys
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import run

POSTS = [
{
"slug": "a-pickup-turns-into-bourbon-street-and-kills-fourteen",
"title": "A pickup turns into Bourbon Street at three in the morning and kills fourteen",
"date": "2025-01-01T07:20:00+08:00",
"cat": "news",
"description": "A Texas-born army veteran drove a rented Ford F-150 through a New Year crowd in the French Quarter, killing 14 and injuring 35, before police shot him dead beside the truck.",
"body": """Shortly after three in the morning on New Year's Day a white Ford pickup turned off Canal Street and accelerated along Bourbon Street, where a crowd in costume was still moving between bars. The driver passed a police unit, then drove through the pedestrians for three blocks before stopping. Fourteen people died at the scene or in hospital and at least 35 were injured, several of them critically. Two officers exchanged fire with the driver and killed him beside the truck.

The man was Shamsud-Din Jabbar, 42, an American citizen from Beaumont, Texas, who had served in the army and later worked in property and information technology. Agents found an Islamic State flag in the vehicle and said he had pledged allegiance to the group in videos recorded before the attack. Two improvised explosive devices in coolers were found nearby and rendered inert. Within two days the bureau concluded that he had acted alone, having detained and released several people who turned out to be uninvolved.

Steel bollards that guard the French Quarter had been removed for replacement ahead of the Super Bowl, and police cars were doing the work of barriers instead. A stolen pickup could therefore reach a crowd that fixed steel would normally have protected. City officials said the bollards were being upgraded and would be back before the game on 9 February.

Football authorities postponed the Sugar Bowl, a fixture that fills the Superdome, from the evening of 1 January to the following afternoon. Bourbon Street reopened before dawn on 2 January behind a police cordon, and flowers, candles and hand-written cards accumulated against the barriers through the day.

New Orleans depends on the quarter for a large share of its income. Roughly 20 million visitors arrive in a normal year, and the first week of January is among the busiest, with hotels near capacity and bars trading until dawn. Hoteliers reported few cancellations in the days afterwards, though bookings for the carnival season in March were watched closely.

The case moved quickly into the federal courts, where prosecutors weighed terrorism charges rather than the state counts that would ordinarily follow a shooting. In the meantime the city's police department, already short of several hundred officers, was preparing for a Super Bowl week that will put another large crowd inside a perimeter of new steel."""
},
{
"slug": "the-first-american-dies-of-h5n1-after-contact-with-a-backyard-flock",
"title": "The first American dies of H5N1 after contact with a backyard flock",
"date": "2025-01-06T09:40:00+08:00",
"cat": "science",
"description": "A Louisiana patient over 65 with underlying conditions died after exposure to dead birds, the first US death from H5N1, while sequencing found receptor-binding changes in the virus.",
"body": """A patient in Louisiana died on 6 January, the first person in the United States known to have died of H5N1 bird flu. The man was over 65 and had underlying medical conditions. He had handled a backyard flock and dead birds in his garden, fell ill in the middle of December and was admitted to hospital soon afterwards.

Sequencing identified the D1.1 genotype, the version of the virus that circulates in wild birds and poultry and that differs from the B3.13 genotype found in dairy herds. The Centers for Disease Control and Prevention reported a small number of changes in the haemagglutinin gene that may improve the virus's ability to bind receptors in the human upper airway. Those changes appeared in a sample taken early in the illness, which suggests they arose in the patient rather than during transmission between people.

Surveillance has now recorded 66 human infections in the country since March 2024. Forty of them are linked to dairy herds, 23 to poultry operations and a handful to no clear source. Nearly all have been mild, with conjunctivitis as the commonest complaint, and this is the only death. The virus has been confirmed in more than 900 herds across 16 states.

The herd outbreaks began in Texas in March 2024 and spread with milk tankers, workers and equipment. Bulk milk testing, introduced late in 2024, has since become the main tool for finding premises that have not reported sick animals. Raw milk sold under state rules remains a documented route of exposure to farm cats and to people who drink it.

Receptor-binding changes are the kind of adaptation that matters for a pandemic, since a virus that prefers upper-airway cells transmits more easily by breath. A single patient's virus is still a single patient's virus. The risk rises when such changes appear in a farm worker who also carries seasonal influenza, because the two viruses can swap gene segments inside one cell.

For households with birds, the practical advice has not changed. Report sudden deaths in a flock, avoid handling carcasses without gloves, keep the coop away from wild-bird roosts and do not drink raw milk. Farm workers exposed to sick animals are being offered antiviral treatment whether or not they have symptoms."""
},
{
"slug": "meta-drops-its-fact-checkers-and-hands-ratings-to-the-crowd",
"title": "Meta drops its fact-checkers and hands the ratings to the crowd",
"date": "2025-01-07T21:10:00+08:00",
"cat": "technology",
"description": "Meta ended the US programme that paid outside newsrooms to rate viral claims eight years after it began and moved to the Community Notes model, citing a political tipping point.",
"body": """On 7 January Meta ended its fact-checking programme in the United States, eight years after it began paying outside newsrooms to rate viral claims. The company said it would adopt Community Notes, the crowd-written annotation system that X uses, starting in the United States and expanding later.

In a memo circulated the same morning, Mark Zuckerberg described the election as a cultural tipping point and said the platforms would prioritise speech. He also listed narrower changes, including the removal of filters that had limited discussion of immigration and gender identity, and a shift of moderation staff away from the United States.

The programme it replaces worked differently in kind. Partners such as PolitiFact, the Associated Press and Check Your Fact were paid to examine specific claims and attach a rating. Community Notes relies on volunteer contributors who write a note and on a ranking system that shows it only when people who usually disagree with one another both find it useful. Fewer notes surface, they arrive slower, and they need a contributor who knows the subject.

Eight years of research complicates both halves of the argument. Flagging a post reduced belief in the claim and also reduced sharing, though the effect decayed with repetition. Coverage of the programme was uneven across political groups, and it never touched advertising, so paid content carried no ratings at all.

Meta's regulatory calendar now carries more weight than its internal arguments. European rules require fact-checking arrangements as part of the platform's commitments, and the company said its programmes outside the United States continue. Brazil and Australia are also watching how a crowd system handles claims in languages with fewer contributors.

What happens next depends on numbers the company has not published. If notes appear on a small share of viral posts, the change will look like a reduction in capacity dressed as a change of method. If contributors turn out in sufficient volume across the political spectrum, it will look like a cheaper system that scales."""
},
{
"slug": "five-presidents-sit-together-for-jimmy-carters-funeral",
"title": "Five presidents sit together for Jimmy Carter's funeral",
"date": "2025-01-09T23:50:00+08:00",
"cat": "news",
"description": "Jimmy Carter, who died at 100 in Plains on 29 December, was honoured at Washington National Cathedral with a eulogy from Biden and a reading left behind by Gerald Ford.",
"body": """Jimmy Carter, who died at his home in Plains, Georgia, on 29 December at the age of 100, was honoured on 9 January at Washington National Cathedral. Five presidents sat in the same row, from Bill Clinton to Donald Trump, with Barack Obama, George W. Bush and Joe Biden between them. Carter had been the oldest former president in the country's history and the first to reach a hundred.

His body had lain in state in the Capitol rotunda since the evening of 7 January, guarded through two nights by service members and visited by a public that queued for hours in freezing weather. The coffin travelled by motorcade from Georgia after a service at the Carter Center in Atlanta, where he had based his post-presidential work.

Biden, who as a young senator was the first outside the Georgia delegation to endorse Carter's 1976 campaign, gave the eulogy. He described a man who arrived in Washington without a plan for the capital and left it with a reputation cleaner than most. Jason Carter, a grandson, spoke about the farmhouse, the woodworking shop and the marriage of 77 years that ended with Rosalynn's death in November 2023.

One eulogy was read rather than delivered. Gerald Ford, who lost the 1976 election to Carter and then became his friend, had left a written tribute that his son read from the pulpit, closing a rivalry that turned into a habit of joint appearances and unrecorded telephone calls.

Federal offices closed for a national day of mourning and stock exchanges halted trading. Carter was buried in the afternoon in Plains, in front of the house where he lived from 1961 until his death, beside his wife.

His record divides by period. Four years in office produced the Camp David accords between Egypt and Israel, the Panama Canal treaties and a painful combination of inflation, oil shocks and the Iran hostage crisis that ended his presidency in 1980. Four decades afterwards produced the Carter Center, election monitoring in dozens of countries and a campaign against Guinea worm that cut reported cases from an estimated 3.5 million a year in 1986 to a handful."""
},
{
"slug": "the-army-retakes-wad-madani-and-the-war-moves-east",
"title": "The army retakes Wad Madani and the war moves east",
"date": "2025-01-11T18:30:00+08:00",
"cat": "news",
"description": "Sudanese troops entered Wad Madani, the Al Jazirah capital the Rapid Support Forces held for 13 months, sending a large displaced population back towards a city without services.",
"body": """Sudanese army units entered Wad Madani on 11 January, taking back the capital of Al Jazirah state from the Rapid Support Forces after 13 months. Soldiers were filmed in the streets and at the state government buildings, and the paramilitary force announced a withdrawal from the city after weeks of fighting on its outskirts.

The city had been a refuge. When the war began in April 2023, families from Khartoum moved south-east into Al Jazirah, doubling its population, and the state became the country's food basket and its largest concentration of displaced people. The paramilitary force took the city in December 2023 and the displacement reversed within days, with hundreds of thousands moving again towards Sennar, Gedaref and the border.

Control of Wad Madani opens the road north towards Khartoum and cuts a supply line the force had used to reach the capital's southern districts. Fighting continued along that axis through January, and the army's gains came with reports of looting and reprisals in villages it passed through.

The humanitarian ledger has not improved with the map. More than 11 million people are displaced inside the country and across its borders, and famine was confirmed in August 2024 in the Zamzam camp outside El Fasher in North Darfur, where the delivery of food depends on convoys that are regularly stopped. Aid agencies warned that the return of displaced families to Al Jazirah would meet a province where hospitals, bakeries and the irrigation canals have been damaged.

Diplomacy stalled again. Talks in Geneva and Jeddah have produced short local arrangements that lapsed, and both sides have refused the conditions the other sets for a national ceasefire. The United States sanctioned commanders on both sides in 2024, a step that changed the travel and banking of a few dozen people.

For the farmers of Al Jazirah, the immediate question is the sorghum and cotton season that begins in June. Irrigation gates need repair, credit has vanished and the fields between the canals are still mined in places. A recaptured capital is a line on a map until the pumps run."""
},
{
"slug": "four-hundred-million-bathers-arrive-at-the-confluence",
"title": "Four hundred million bathers arrive at the confluence over six weeks",
"date": "2025-01-13T12:00:00+08:00",
"cat": "culture",
"description": "The Maha Kumbh opened at Prayagraj with a temporary city on the floodplain, 12,000 police and a projected 400 million visits before it closes on 26 February.",
"body": """The Maha Kumbh opened at Prayagraj on 13 January with the first bathing day of the festival, which runs until 26 February. Authorities expect more than 400 million visits over the 45 days, a figure that would make the gathering larger than any other recurring event on earth.

A city has been laid out for it on the floodplain where the Ganges, the Yamuna and the mythical Saraswati meet. Tent colonies are divided into sectors with numbered gates, roads have been cut across the sand, and pontoon bridges connect the bathing platforms to the camps. Pilgrims arrive by train at stations built for the event, by bus from the surrounding districts and on foot from the last bridge.

Policing is the visible cost. The state has deployed some 12,000 officers and paramilitary units, with camera coverage, drone patrols and control rooms that watch the density at each ghat. The bathing days set the peaks, and the three royal bathing dates fall on 13 and 14 January, 29 January and 3 February, when the monastic orders process to the water with their pennants and their elephants.

The event is also a market. Stallholders sell brass vessels, rudraksha beads, blankets, religious books and mobile phone chargers. State estimates put the turnover in thousands of crores of rupees across the six weeks, and the provincial government has spent comparable sums on roads, water lines and temporary power that will remain after the tents come down.

Crowd mathematics decides the safety of a gathering this size. Density above about four people per square metre stops a crowd from moving as a crowd, and pressure waves travel through it without anyone choosing to push. A stampede at a previous festival in 1954 killed hundreds, and every administration since has built its plans around the same problem.

The arithmetic of the 45 days is unforgiving either way. Four hundred million visits across six weeks averages nearly nine million a day, with peaks far above that on the bathing dates. Any single gate that closes under that load becomes the whole system's failure."""
},
{
"slug": "investigators-arrest-a-suspended-president-at-his-residence",
"title": "Investigators arrest a suspended president at his residence",
"date": "2025-01-15T22:40:00+08:00",
"cat": "news",
"description": "Yoon Suk Yeol became the first sitting South Korean president arrested, taken from his hillside home 43 days after he declared martial law for six hours.",
"body": """Yoon Suk Yeol was arrested at 10.33 on the morning of 15 January at his residence in Hannam-dong, becoming the first sitting president in South Korea's history to be taken into custody. Investigators from the Corruption Investigation Office climbed the hillside compound with ladders after a security detail that had blocked them on 3 January stood aside.

The arrest came 43 days after he declared martial law for six hours on the night of 3 December, sent soldiers to the National Assembly and was overruled when legislators climbed back into the chamber and voted the declaration down. The opposition-controlled assembly impeached him on 14 December, which suspended his powers and left the prime minister as acting president.

He was driven to the investigation office in Gwacheon, questioned for close to 11 hours and then held overnight at a detention centre in Uiwang. He declined to answer most questions. A court approved a warrant for his detention on 19 January, citing the risk that evidence would be destroyed, and he was moved to a cell in Seoul.

The charge under investigation is leading an insurrection, which carries life imprisonment or death in a country that has not carried out an execution since 1997. Prosecutors must also decide whether to indict him on abuse of authority counts, and the Constitutional Court is hearing the impeachment case in parallel, with a deadline in June.

His party's position collapsed through January. Support among its legislators fell in successive polls, and the acting president's government found itself managing a currency near a 15-year low and a central bank that had already cut rates twice.

Seoul's streets carried both camps through the month, with nightly crowds outside the residence in sub-zero temperatures and a smaller counter-movement that rallied around the claim that the investigation was itself unlawful. Whatever the courts decide, the country now has a precedent in which a president's own prosecutors walked into his home and led him out."""
},
{
"slug": "new-glenn-reaches-orbit-on-its-first-flight",
"title": "New Glenn reaches orbit on its first flight and loses the booster",
"date": "2025-01-16T17:05:00+08:00",
"cat": "technology",
"description": "Blue Origin's 98-metre New Glenn flew from Cape Canaveral for the first time, put its second stage and a Blue Ring pathfinder into orbit, and failed to recover the first stage.",
"body": """Blue Origin's New Glenn lifted off from Launch Complex 36 at Cape Canaveral at 02.03 local time on 16 January and reached orbit on its first attempt. The 98-metre rocket carried a pathfinder payload for the company's Blue Ring tug, which stayed attached to the second stage for the flight.

The launch had slipped repeatedly through the previous week as high seas and then a vehicle issue held the countdown. The Federal Aviation Administration granted the licence in December after a decade of work on a rocket that had never flown.

Propulsion came from seven BE-4 engines on the first stage, a liquid-oxygen and liquefied-natural-gas design that also powers United Launch Alliance's Vulcan. The second stage burned hydrogen, and it completed a six-hour coast in orbit before its planned disposal, a demonstration that matters for missions that need to restart an engine after a long wait.

Recovery failed. The booster was supposed to descend onto a barge downrange and instead was lost before landing, and the company said it would examine the data. Blue Origin has flown the much smaller New Shepard on suborbital tourist hops since 2015 and had never landed an orbital-class first stage.

The market it enters is dominated by SpaceX, which flew 134 Falcon rockets in 2024 and lands its boosters routinely. New Glenn offers about 45 tonnes to low Earth orbit, a seven-metre fairing that suits large satellites and a price list that has not been published. NASA has bought the vehicle for science missions and the Pentagon for national security launches.

A first flight that reaches orbit is rare. Europe's Ariane 6 did so in July 2024, and the Space Launch System flew once in 2022. Reaching orbit and then losing a booster leaves the company with the harder half of the problem, the part that turns a rocket into a cheap one."""
},
]
run(POSTS)
