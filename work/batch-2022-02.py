import sys

sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import run

POSTS = [
    dict(
        slug="tongas-only-cable-is-still-broken-and-the-repair-ship-has-not-arrived",
        title="Tonga's only cable stays broken and the repair ship has not arrived",
        date="2022-02-02T17:40:00+08:00",
        cat="news",
        description="Three weeks after the eruption, an archipelago of 100,000 people was still rationing satellite bandwidth while a vessel from Papua New Guinea made its way towards a cable buried under shifted seabed.",
        body="""Tonga's international internet has run on a single submarine cable since 2013, and that cable broke on 15 January when the eruption near the Hunga Tonga-Hunga Ha'apai volcano sent a shock through the seabed. Three weeks later the country was still living on satellite links, with a repair vessel from Papua New Guinea still making its way south and a domestic cable between the islands also damaged.

The loss is not only of browsing. Tongan banks could not process card payments for days, remittances from relatives abroad queued at agents, and the government published its first casualty and damage reports through a satellite phone. Digicel restored a limited service at the main exchange in Nuku'alofa, and the operators rationed it by giving priority to hospitals, the police and the government.

The repair is slow for physical reasons. A cable ship must find the break, which the eruption may have moved by hundreds of metres, then lift the armoured cable from a seabed that has been resurfaced with ash and debris. SubCom, the contractor, sent the Reliance from Port Moresby, and the vessel carried enough spare cable for a splice, though the estimate for a full restoration slipped from weeks to more than a month.

Satellite capacity arrived faster and cost more. Operators lent bandwidth, and a terminal was set up to serve the outer islands, but a geostationary link cannot carry the traffic of a country's mobile network. Engineers described the arrangement as enough for voice and messages and not enough for the applications that a modern economy assumes, including the card terminals in shops.

The fragility is structural. Tonga's cable is one of dozens of single-cable systems serving small island states, and the same storm, trawler or eruption that breaks one leaves the country dependent on the goodwill of satellite operators. The World Bank has funded redundancy for some Pacific states, usually a second cable to a different landing point, and Tonga's second cable was still a proposal when the volcano went off.

What the eruption showed is that a hazard can arrive from below the sea as easily as from above it. The tsunami damaged the coast, the ash buried crops and poisoned water tanks, and the cable broke in the same event, so the country's ability to ask for help was damaged by the thing it needed help with. The Reliance arrived in the second week of February, and the splice took days more.""",
    ),
    dict(
        slug="ba-2-overtakes-ba-1-in-denmark-and-the-wave-bends-again",
        title="BA.2 overtakes BA.1 in Denmark and the wave bends again",
        date="2022-02-08T19:25:00+08:00",
        cat="science",
        description="A sublineage that differs from Omicron by a few dozen mutations became dominant in a country that sequences every positive test, and the wave that followed was higher and flatter than the first.",
        body="""Denmark's sequencing programme, which reads the genome of nearly every positive test in the country, showed by the first week of February that a sublineage called BA.2 had displaced BA.1 as the dominant form of Omicron. The shift took about three weeks, and it happened while the country was lifting restrictions and while its case counts were already near a record.

BA.2 differs from BA.1 at about 40 positions in the genome, including several in the spike protein that antibodies bind. Those changes do not make it a new variant in the sense that Delta was, and the World Health Organization kept it inside the Omicron family, but they are enough to change how the virus behaves in a population that has met BA.1.

Three findings shaped the response. Danish household studies found BA.2 roughly one and a half times as transmissible as BA.1, with a shorter serial interval between cases. British and Danish data found no clear difference in the risk of hospital admission once age and vaccination were accounted for. And a small number of people who had BA.1 were infected again with BA.2 within weeks, which suggested that infection with one sublineage did not close the door on the other.

The shape of the wave mattered more than its height. Countries that had BA.1 in December and BA.2 in February saw a second, lower peak rather than a single sharp one, and the trough between them was short enough that hospitals never fully emptied. Denmark's admissions rose again in the second week of February, and the health ministry described the pattern as a long plateau rather than a second wave.

Genomic surveillance is the instrument that made any of this visible. A country that sequences a sample in a thousand cannot see a sublineage displace another until it is everywhere, and the countries that sequenced most were also the ones whose policies could respond fastest. The same week, the British agency raised its estimate of BA.2's growth advantage and kept its assessment of severity unchanged.

For the rest of the world the lesson was about expectations. Omicron was described in December as a single event that would burn through a population and leave, and by February it was two events, with a third possible. A virus that produces sublineages at this rate turns surveillance into a permanent function of health systems rather than a research project.""",
    ),
    dict(
        slug="a-doping-case-lands-in-the-middle-of-the-figure-skating-competition",
        title="A doping case lands in the middle of the figure skating competition",
        date="2022-02-10T22:10:00+08:00",
        cat="news",
        description="A sample given in December came back positive for a heart drug in the week a 15-year-old won the team event, and the question of whether she could skate again was argued at a tribunal in Beijing.",
        body="""Kamila Valieva, a 15-year-old Russian figure skater, tested positive for trimetazidine in a sample taken at the national championships on 25 December, and the result became public in Beijing on 9 February, two days after she had helped her team win the Olympic team event. The laboratory in Stockholm had been slow to report, and the delay put the case in the middle of a competition rather than before it.

Trimetazidine is a drug used for angina that improves the efficiency of heart muscle, and it has been on the prohibited list for years because it can improve endurance. It is not a substance that athletes take by accident in a supplement, and the athlete's representatives said the positive result came from a contaminated product, a claim that has been made in other cases involving the same drug.

The jurisdiction was contested from the first day. The Russian anti-doping agency provisionally suspended her, she appealed, and the agency lifted the suspension on 9 February, which allowed her to keep training. The International Olympic Committee, the World Anti-Doping Agency and the skating federation then appealed to the Court of Arbitration for Sport, which heard the case on the night of 13 February and ruled that she could compete in the individual event.

The court's reasoning turned on her age. A 15-year-old is a protected person under the anti-doping code, and the panel weighed the harm of excluding her against the harm of letting a possibly doped athlete compete. It said the decision applied only to these Games and that a full investigation would follow, and it noted that the merits of the case had not been decided.

The consequences were visible before any verdict. The medal ceremony for the team event was postponed, and the IOC said no ceremony would be held while the case was open, which left three teams without their medals. Sponsors and broadcasters prepared for an individual competition in which the favourite might be removed between the short programme and the free skate.

The case also exposed how thin the protection around young athletes is. A skater who is old enough to compete at the Games is old enough to be tested, and the adults around her decide what she takes, what she signs and who speaks for her. Whatever the investigation finds, the week in Beijing showed a system that could not separate the athlete from the entourage in time to protect either.""",
    ),
    dict(
        slug="webbs-eighteen-mirrors-see-one-star-as-eighteen-dots",
        title="Webb's eighteen mirrors see one star as eighteen dots",
        date="2022-02-11T23:30:00+08:00",
        cat="science",
        description="The first photons to reach the telescope's detectors produced a mosaic of separate images, which is exactly what the alignment team wanted to see.",
        body="""The James Webb Space Telescope produced its first images of a star on 11 February, and the picture was eighteen separate blobs of light scattered across the detector. That result was the plan. Each of the eighteen mirror segments is still pointing in its own direction, so each one forms its own image, and the alignment process exists to move them until the eighteen coincide.

The star was HD 84406, in the constellation Ursa Major, chosen because it is bright, isolated and in a part of the sky the telescope can see continuously during commissioning. The team pointed the observatory at 156 positions around the expected location to find it, and the mosaic they published was assembled from about 1,560 individual images taken over 25 hours.

The mosaic is a map rather than a photograph. Its shape tells engineers which segment produced which dot, and each dot's position and size give the misalignment of one mirror. The next steps bend the segments into a single curve, then stack the images, then fine-tune the wavefront until the light from all eighteen arrives in phase, which is the condition for a sharp image.

The instruments were still warming up and cooling down. The near-infrared camera operated at about 40 kelvin, and the mid-infrared instrument needed its cryocooler to reach seven kelvin, which takes weeks. The team used the near-infrared camera alone for this stage, and the other three instruments were kept dark to avoid contaminating the calibration.

The schedule calls for a fully aligned telescope by the spring and for the first scientific images in the summer. The alignment must hold to a fraction of a wavelength of infrared light across a mirror 6.5 metres wide, which is the kind of tolerance that a structure the size of a tennis court can only reach by measuring and correcting continuously rather than by being built perfectly.

For the people who spent twenty years on the project, the mosaic was the moment the machine became an instrument. Eighteen dots is a failure in any other context and a success here, and the team published it with the dry note that the segments were all working and that none of the dots was missing.""",
    ),
    dict(
        slug="canada-invokes-emergency-powers-against-the-truck-blockades",
        title="Canada invokes emergency powers against the truck blockades",
        date="2022-02-14T21:05:00+08:00",
        cat="news",
        description="The Emergencies Act was used for the first time to clear occupied streets in Ottawa and a bridge in Windsor, and the government argued that provincial police had lost control of both.",
        body="""Canada's prime minister, Justin Trudeau, invoked the Emergencies Act on 14 February, the first use of the statute since it replaced the War Measures Act in 1988, and he did so to clear protests that had occupied downtown Ottawa for three weeks and blocked the Ambassador Bridge at Windsor for six days. The bridge carries about a quarter of the trade between Canada and the United States.

The protests began as a convoy against a vaccine mandate for cross-border truckers and grew into a general occupation. Trucks parked in front of parliament, and residents described harassment, noise at all hours and businesses that closed. Police in Ottawa said they lacked the numbers to clear the area, and the city's chief called the situation out of control before the federal move.

The emergency powers are narrow on paper. They allow the government to designate protected places, to freeze the accounts of people and vehicles involved, to compel tow trucks and to require banks to report suspicious transactions. The government said it would apply them only where provinces asked for help, and it framed the measure as a temporary tool to restore order rather than a policy about mandates.

Civil liberties groups objected immediately. The Canadian Civil Liberties Association said the threshold had not been met, since the provinces had not demonstrated that they could not handle the situation themselves, and it announced that it would challenge the order in court. Several banks said they had frozen accounts within days, and the police published lists of vehicles to be seized.

The bridge reopened on 13 February after police cleared it, and the Ottawa occupation ended on 20 February when a large force moved in and arrested about 190 people. The government revoked the emergency order on 23 February, nine days after invoking it, and said the powers had done their work.

The episode left a question that outlasted the trucks. A liberal democracy used its most extraordinary statute against a protest that was disruptive and, in the view of most Canadians, wrong, and it did so without a court finding that the threshold was met. The inquiry that followed will decide whether the tool was proportionate, and the answer will shape how the next government reads the same statute.""",
    ),
    dict(
        slug="storm-eunice-brings-a-record-gust-and-a-red-warning-to-britain",
        title="Storm Eunice brings a record gust and a red warning to Britain",
        date="2022-02-18T20:15:00+08:00",
        cat="news",
        description="A gust of 196 kilometres an hour at the Needles was the strongest recorded in England, and the storm shut schools, grounded flights and tore the roof from a concert arena.",
        body="""Storm Eunice crossed Britain on 18 February, and a gust of 122 miles an hour at the Needles on the Isle of Wight was the strongest ever recorded in England. The Met Office issued a red warning for wind across southern England and south Wales, the first for the region since 2018, and told people to stay indoors during the worst of the day.

The damage came in the way that winter storms deliver it: trees down across roads and railway lines, roofs stripped, power lines brought down and a storm surge on the coast. About 200,000 homes lost electricity at the peak, and some in the southwest stayed off supply for days. Rail operators cancelled services across the south, and the Dartford crossing and the Severn bridges closed.

London took a direct hit. The roof of the O2 Arena, a fabric dome, was torn open and the venue was closed for months, and a man died in the street in Merseyside when debris struck him. Flights were cancelled at Heathrow and Gatwick, and a cargo ship broke from its moorings in the Thames.

The storm was one of three in a week. Dudley had crossed Scotland two days earlier, and Franklin followed on the following night, and the sequence left little time to repair what the previous one had damaged. Forecasters attributed the cluster to a strong jet stream over the Atlantic, which steered low-pressure systems across the country in quick succession.

Climate scientists are careful about attributing any single storm to warming, and the connection they describe is about moisture and sea level. A warmer atmosphere holds more water, so the rain that arrives with a storm is heavier, and a higher sea makes the surge that a storm pushes ashore more damaging. Wind speeds themselves are not expected to rise much in Britain, and the damage has grown because there is more to damage.

The clean-up revealed how much of the country's infrastructure is exposed. Power networks that run overhead through trees, a rail system that stops when a branch falls and a dome that cannot survive a gust are all choices that were made when storms of this strength were rarer. Eunice cost insurers about 500 million pounds, and the next storm will be read against that number.""",
    ),
    dict(
        slug="the-queen-catches-covid-and-works-from-windsor",
        title="The Queen catches COVID and works from Windsor",
        date="2022-02-21T16:50:00+08:00",
        cat="news",
        description="Buckingham Palace reported mild symptoms in a 95-year-old who had been vaccinated three times, and the announcement was the first confirmation that the monarch had been infected.",
        body="""Buckingham Palace said on 20 February that Queen Elizabeth II had tested positive for COVID-19 and was experiencing mild cold-like symptoms, and that she would continue with light duties at Windsor Castle while isolating. The 95-year-old had been vaccinated three times, and the palace said she would follow the medical advice that applied to anyone of her age.

The announcement came weeks after the palace confirmed that the Prince of Wales had tested positive for a second time, and days after he and the Duchess of Cornwall had spent time with the Queen. The palace did not say which variant was involved, and it did not describe any treatment beyond rest and monitoring.

The Queen had been working through the period, holding virtual audiences and telephone meetings, and she had appeared in public with a walking stick since the autumn. Her husband, the Duke of Edinburgh, died in April 2021, and the palace had described her as having been in good health apart from episodic mobility problems.

The reaction was shaped by her age. People in their nineties remain at much higher risk of severe disease than younger patients even after vaccination, and the palace's phrasing, mild symptoms and light duties, was read as a signal of reassurance rather than a clinical assessment. Antiviral treatments were available to her if clinicians judged them appropriate.

The case also arrived at a point when Britain had lifted nearly all restrictions. The legal requirement to isolate ended in England on 24 February, four days after the announcement, and the government's plan described the country as living with the virus. The monarch's own infection became an unplanned test of the message that the risk had become manageable.

She returned to virtual engagements within a week and appeared in public in March, and the episode remained a single paragraph in the record of a reign that had already outlasted most of the institutions around it. What it showed was the narrowness of the gap between a 95-year-old and a health system that has learned to treat the infection as routine.""",
    ),
    dict(
        slug="bird-flu-reaches-american-farms-and-the-trade-bans-follow",
        title="Bird flu reaches American farms and the trade bans follow",
        date="2022-02-23T18:40:00+08:00",
        cat="science",
        description="The same H5N1 lineage that swept Europe appeared in a turkey flock in Indiana and then in poultry across four states, and importers closed their markets within days of each detection.",
        body="""The United States confirmed highly pathogenic H5N1 in a commercial turkey flock in Dubois County, Indiana, on 8 February, the first such outbreak in American poultry since 2020, and by the end of the month the virus had been found in farms in Kentucky, Delaware, Virginia and New York. Each detection was followed by the destruction of the flock and by import bans from buyers in Asia, the Middle East and Latin America.

The virus is the same lineage that had been circulating in Europe since the autumn, and it arrived with wild birds rather than with traded poultry. The American detections came along the Mississippi and Atlantic flyways, in the weeks when migratory waterfowl move north, and the sequence of states matched the route of the birds rather than the route of the trucks.

The economics are immediate and severe. A single positive test in a barn of 30,000 turkeys means culling the whole barn, composting the carcasses inside it and disinfecting the site, and the farmer is compensated for the birds rather than for the lost season. Egg prices rose within a fortnight as buyers sought supply, and the largest importers closed their borders to American poultry for 90 days at a time.

The public health risk remained very low and the surveillance was intense. Federal rules require testing before flocks move between states, and the same laboratories that sequence human influenza were reading avian samples within days. The one human case in the world that winter, in England, had been asymptomatic and had recovered.

The ecological story is harder to manage. The virus now maintains itself in wild bird populations rather than burning out in a single wetland, and the birds that carry it are protected species in many countries, so the tools that work in a barn, culling and biosecurity, do nothing in a lake. Poultry producers are being asked to keep their birds indoors for months at a time, which is expensive and which welfare regulators dislike.

For the industry the pattern is familiar from 2015, when an earlier H5N2 outbreak killed 50 million birds in the Midwest and cost the government about a billion dollars. What has changed is the wildlife reservoir: a virus that lives in geese and gulls all year is a permanent risk to every barn in the flyway, and the only defence is a fence, a roof and a test.""",
    ),
    dict(
        slug="biden-nominates-ketanji-brown-jackson-to-the-supreme-court",
        title="Biden nominates Ketanji Brown Jackson to the Supreme Court",
        date="2022-02-25T22:20:00+08:00",
        cat="news",
        description="The first Black woman nominated to the court would replace a retiring liberal justice, and her record as a public defender became the ground on which the confirmation fight was fought.",
        body="""President Joe Biden nominated Ketanji Brown Jackson to the Supreme Court on 25 February, a day after Justice Stephen Breyer confirmed that he would retire at the end of the term. Jackson, 51, has sat on the federal appeals court for the District of Columbia since 2021 and before that on the district court in Washington for eight years.

The nomination keeps the court's ideological balance unchanged. Breyer is one of three liberal justices, and a replacement of the same outlook leaves a 6-3 conservative majority that had already begun to reshape American law. The political significance of the pick was in its symbolism and in its timing rather than in its arithmetic.

Her record is that of a judge who came up through the public defender's office, which is unusual on the federal bench and unprecedented for a Democratic nominee in recent decades. She served on the United States Sentencing Commission during the Obama administration and wrote opinions on executive privilege and on the detention of terrorism suspects, and she represented detainees at Guantánamo Bay as a public defender.

Republicans signalled that the confirmation hearing would focus on sentencing. Several of her opinions reduced sentences below the guidelines, and the party's leadership argued that she had been lenient in child exploitation cases, a charge her supporters called a distortion of the record. Democrats had the votes to confirm her without Republican support, and they intended to use them.

The hearing in March was also a contest over what a justice should be. Jackson described her method as fidelity to text and precedent, and she declined to discuss cases that might come before the court, which is the convention. Several senators pressed her on her time at a school whose curriculum had become a subject of national argument, and the exchange said more about the Senate than about the nominee.

Her confirmation in April made history in the way that nominations always do, by changing who sits in the room rather than what the room decides. The court she joined had already agreed to hear cases on abortion and on race-conscious admissions, and the votes in those cases had been counted before she arrived.""",
    ),
    dict(
        slug="antarctic-sea-ice-falls-below-two-million-square-kilometres",
        title="Antarctic sea ice falls below two million square kilometres",
        date="2022-02-28T20:55:00+08:00",
        cat="science",
        description="Satellite records that began in 1979 had never shown the Southern Ocean so empty of ice, and the minimum arrived early in a season that had already lost a record area.",
        body="""Antarctic sea ice shrank to 1.92 million square kilometres on 25 February, the first time the satellite record had fallen below two million since measurements began in 1979, and the minimum came about a week earlier than the average date. The National Snow and Ice Data Center, which publishes the series, described the figure as a record low by a clear margin.

The Antarctic is not the Arctic. Sea ice around the southern continent had been close to stable, and in some years slightly increasing, through the previous decade, and climate models had predicted a slow decline rather than a collapse. The record of 2022 sits inside a run of years that had begun to drift below the long-term average, which several scientists described as the moment the trend became visible.

The immediate cause was wind. A persistent pattern of low pressure over the Ross and Amundsen seas pushed ice outwards and brought warm air from the north, and the same circulation had produced the record loss in 2017. Sea ice is thin and mobile, so a fortnight of the wrong wind can remove in a week what a winter built.

The consequences run beyond the coast. Sea ice reflects sunlight and insulates the ocean, and its loss in spring allows more heat to enter the water, which affects the base of the food chain and the stability of ice shelves that hold back glaciers. Emperor penguin colonies that breed on the ice have failed in years when it broke up early, and four colonies in the Bellingshausen Sea lost their chicks entirely in 2022.

Attribution is careful here. A single year is weather, and the record low of 2022 followed a winter in which the ice had grown faster than usual in some sectors. What the series shows is a system that has lost the cushion it once had, so that the same winds now produce a lower minimum than they would have produced in 1990.

The measurement itself is a scientific achievement. Five decades of passive microwave data from a sequence of satellites, calibrated against each other, give a continuous record of an area twice the size of Australia, and the record is what makes a single February meaningful. Without it, the loss would have been a story from a ship.""",
    ),
]

if __name__ == "__main__":
    raise SystemExit(1 if run(POSTS) else 0)
