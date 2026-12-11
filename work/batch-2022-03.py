import sys

sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import run

POSTS = [
    dict(
        slug="a-month-of-rain-floods-brisbane-and-lismore",
        title="A month of rain floods Brisbane and Lismore in a week",
        date="2022-03-04T09:20:00+08:00",
        cat="news",
        description="A slow low pressure system parked off the Queensland coast and dropped what a season usually brings, and the rivers that run through the cities rose faster than the warnings could follow.",
        body="""A low pressure system stalled off south-east Queensland in the last week of February and stayed for days, feeding moist air into a coast that had already spent a wet summer under a La Niña pattern. Brisbane's river peaked at 3.85 metres on 28 February, the third highest level recorded there, and Lismore in northern New South Wales saw its worst flood on record, with the Wilson River above 14 metres.

The rain was not extreme in the way a cyclone is extreme. It was persistent. Some gauges recorded 700 millimetres in four days, and the catchments that feed the Brisbane and the Wilsons were already full from a wet January, so the water that fell went straight into the rivers rather than into the soil. Forecasters had issued warnings, and the speed of the rise still outran them.

The deaths were mostly in the floodwater. More than twenty people died across the two states, several of them in cars that were driven into flooded roads, and the emergency services answered tens of thousands of calls in a week. In Lismore the water reached the second storey of the main street, and residents who had rebuilt after the 2017 flood lost the work again.

The insurance bill is expected to pass two billion Australian dollars, which would make it one of the costliest floods in the country's history. The federal government declared a national emergency, a mechanism created after the 2019 bushfires, and it deployed defence personnel to clear streets and restore power. About 15,000 homes were uninhabitable at the peak, and the reconstruction will take years.

The climate context is uncomfortable for the region. South-east Queensland has always flooded, and the 1974 and 2011 events are part of the local memory, but the same rainfall now falls on a coast with more houses, more concrete and a higher sea level, so the same flood reaches further. Scientists who study the region say the intensity of short bursts of rain has risen, while the persistence of a system like this one depends on the jet stream and on the ocean.

What the week showed is that warning systems and evacuation plans are sized for events that arrive quickly. A flood that builds over five days gives people time to leave and gives authorities time to argue about where the water will go, and the argument is where the failures were. Residents in Lismore said the advice changed hourly, and the levee that was supposed to protect the town was overtopped on the first night.""",
    ),
    dict(
        slug="covid-leaves-a-thinner-cortex-in-the-olfactory-and-memory-regions",
        title="COVID leaves a thinner cortex in the smell and memory regions",
        date="2022-03-07T22:40:00+08:00",
        cat="science",
        description="Paired brain scans from a British cohort showed small losses of grey matter after infection, mostly in areas that serve smell, and the study could not say whether the change lasts.",
        body="""A study of almost 800 British adults, published in *Nature* on 7 March, compared brain scans taken before the pandemic with scans taken afterwards and found that the 401 participants who had been infected showed a slightly greater loss of grey matter than the 384 who had not. The differences were largest in the orbitofrontal cortex and the parahippocampal gyrus, and in the region that receives signals from the nose.

The participants came from UK Biobank, which had imaged them years earlier for other reasons. That design is the study's strength, because each person's post-infection scan could be compared with their own earlier scan rather than with a stranger's, and the authors matched the two groups on age, sex and risk factors.

The effect sizes were small. The infected group lost between 0.2 and 2 per cent more tissue in the affected regions, and the change in the whole brain was a fraction of that. The authors were careful to say that the difference is comparable to a year of normal ageing in the affected areas, and that a scan cannot show what a person's thinking is like.

The correlation with symptoms was partial. Participants who had lost their sense of smell showed more change in the olfactory regions, and those who had been ill enough to need hospital care showed more change overall, but the changes appeared in people who had mild illness too. The study could not separate the effect of the virus from the effect of the pandemic, since both groups lived through the same restrictions and only one caught the virus.

Whether the loss persists is unknown. The second scan was taken on average five months after infection, and the design had no third time point. Other studies of smell loss have found that the olfactory bulb can recover as regenerating neurons reconnect, which suggests the tissue loss may be partly reversible, though the cortical areas involved are not known for regrowing.

The finding matters for the argument about how lightly to treat a mild infection. A measurable change in brain structure after a mild illness is not the same as cognitive decline, and the authors resist the leap, but it does mean that the phrase "mild" describes the acute illness rather than everything that follows. The cohort will be scanned again, and the answer to whether the difference persists will come from that comparison.""",
    ),
    dict(
        slug="chernobyl-loses-power-and-the-pools-need-circulation",
        title="Chernobyl loses power and its pools need circulation",
        date="2022-03-09T21:10:00+08:00",
        cat="news",
        description="The site's grid connection was cut during the fighting, and diesel generators were keeping 20,000 spent fuel assemblies cool while the regulator warned that the supply would not last.",
        body="""The Chernobyl nuclear site lost its external power supply on 9 March, when fighting in the area damaged the lines that connect it to the Ukrainian grid, and the site switched to diesel generators to keep water circulating through the pools where spent fuel is stored. The International Atomic Energy Agency said the loss did not threaten safety immediately and that the generators carried fuel for about 48 hours.

The pools hold roughly 20,000 spent fuel assemblies from the reactors that operated before 2000, and the water in them removes heat that the fuel continues to produce for years after it leaves the core. If circulation stopped, the water would heat and eventually evaporate, and the fuel could overheat, though the agency's assessment was that the pools hold enough water and enough time for the situation to be restored.

The site has been occupied by Russian forces since 24 February, and about 200 technical staff have been working shifts under armed guard since then, with the agency saying it had lost the ability to verify their condition. The Ukrainian regulator reported that the staff were exhausted and that the rotation had stopped, and it asked for the workers to be relieved.

The reactors themselves are shut down and mostly defuelled, and the remaining hazard is the spent fuel and the radioactive waste stored in the new safe confinement structure over the ruined fourth block. That structure has its own power and ventilation systems, and the agency said they were functioning on backup supply.

The episode repeated a pattern from the first week of the war, when the site was shelled and the agency lost its data links. Monitoring stations across the exclusion zone stopped transmitting, which removed the ability to detect a release in the way that the 1986 accident was detected, by instruments in Sweden.

Power was restored on 10 March, and the agency said the generators had been running long enough. The larger point is that a nuclear site is a system that depends on people, diesel and a grid, and all three were under strain in a country at war. The agency has asked for a safety framework around the plants since the first week, and neither side has agreed to one.""",
    ),
    dict(
        slug="britain-sanctions-abramovich-and-freezes-chelsea",
        title="Britain sanctions Abramovich and freezes Chelsea",
        date="2022-03-10T20:45:00+08:00",
        cat="news",
        description="The government added seven oligarchs to its list, and the football club that the richest of them owned became an asset it could sell only with permission.",
        body="""Britain sanctioned Roman Abramovich on 10 March, along with six other men described as members of a circle close to the Kremlin, and the measures froze their assets, banned them from entering the country and prohibited anyone in Britain from dealing with them. For Chelsea Football Club, which Abramovich had owned since 2003, the effect was immediate: the club could not sell tickets, sign players or renew contracts without a licence.

The government's case rested on proximity rather than on a specific act. It said Abramovich had obtained tax breaks and other favours from the Russian state over decades and that his steel and oil businesses had benefited from the relationship, and it cited his shareholding in a company that had supplied steel to a state-owned defence manufacturer. His lawyers said the claims were false and that he had no influence over the government.

He had announced on 2 March that he would sell the club and donate the proceeds to a foundation for victims of the war. The sanctions turned the sale into an administrative exercise: any buyer needed approval, Abramovich could not receive the money himself, and the government said it would have to be satisfied that he did not profit.

Chelsea continued to play under a licence that allowed matches, staff wages and essential spending but not transfers or merchandise sales. The club's sponsors suspended their deals, its shirt maker put its logo elsewhere, and the stadium's capacity was limited to season ticket holders. Rival clubs asked whether the team was competing on equal terms.

The measure was part of a wider seizure. Britain had sanctioned about a dozen Russians since the invasion, the European Union had frozen the assets of several more, and the United States had created a task force to hunt for yachts, jets and properties. The sums involved are large enough that the question of what to do with frozen assets, and whether they can be used for reconstruction, has become a legal argument in three capitals.

The Abramovich case set the template. A private asset that depends on a public licence, a football club, a newspaper or a bank, is the easiest kind of property to freeze, and it is also the kind that carries the most political weight. The club was eventually sold in May to a consortium led by an American investor, with the proceeds held in a frozen account while the government decided where they should go.""",
    ),
    dict(
        slug="webbs-mirrors-now-arrive-in-phase-across-the-whole-field",
        title="Webb's mirrors now arrive in phase across the whole field",
        date="2022-03-16T23:20:00+08:00",
        cat="science",
        description="The alignment team reported a telescope that is diffraction limited at two micrometres, with all four instruments focused, five months before the first science images.",
        body="""The James Webb Space Telescope reached the end of its optical alignment on 16 March, when the team reported that the eighteen mirror segments were working as a single surface and that the telescope met its specification across the full field of view. The agency said the observatory was diffraction limited at two micrometres, meaning that its images were as sharp as the size of the mirror allows at that wavelength.

The milestone came five weeks after the first photons produced a mosaic of eighteen separate images. Since then the team has moved the segments in steps, first stacking the dots into one, then tilting groups of segments to bring their light into phase, and finally correcting the residual error with the mirror's deformable surface and with a fine steering mirror that takes out the jitter of the spacecraft.

Each of the four instruments was checked against its own detector. The near-infrared camera and the near-infrared spectrograph reached focus first, the mid-infrared instrument followed once its cryocooler had settled, and the guidance sensor, which is also a camera, was aligned so that it can hold a target steady to a few thousandths of an arcsecond. The team published an image of a star in the Large Magellanic Cloud with its diffraction spikes, the six-pointed pattern that a hexagonal mirror produces.

The optical performance exceeds the requirement for the shortest wavelengths and meets it at the longest, which matters because the telescope's science goals include both the chemistry of exoplanet atmospheres and the faint light of the earliest galaxies. The error budget for the wavefront was set at 150 nanometres, and the measured value is inside it, which means the mirror is performing as well in orbit as it did in the test chamber on the ground.

There is still work before science. The instruments must be calibrated, their detectors characterised and their modes tested, and the observatory must be shown to hold its pointing while it slews. The first science observations are scheduled for the summer, and the programme has already been chosen through a competition that drew more proposals than any telescope in the agency's history.

For the engineers, the alignment closed a loop that began with a design drawn in the 1990s and a mirror that had to be folded to fit inside a rocket. A segmented mirror that aligns itself in space had never been done at this scale, and the fact that it now works is the reason the telescope can be launched at all.""",
    ),
    dict(
        slug="p-and-o-ferries-dismisses-eight-hundred-crew-by-video",
        title="P&O Ferries dismisses 800 crew by video and hires cheaper staff",
        date="2022-03-17T19:30:00+08:00",
        cat="news",
        description="The ferry operator replaced its seafarers with agency workers paid below the minimum wage, and the government discovered the plan on the day it happened.",
        body="""P&O Ferries told about 800 seafarers on 17 March that they were being made redundant with immediate effect, in a video call that many of them watched on board the ships they had been working on. The company had chartered three vessels to bring agency crews from abroad, and it intended to restart its Dover to Calais service within days with staff paid below the British minimum wage.

The dismissals were carried out without the 45 days of consultation that British law requires for collective redundancies of this size. The company said it had taken legal advice and had decided that consulting would have meant the loss of the business, and it offered severance packages that it described as generous. The government said it had not been told in advance and that it was looking at whether the law had been broken.

The business case was cost. P&O, owned by Dubai-based DP World, had lost about 100 million pounds a year for two years, and it said the crewing arrangement would save enough to keep the routes open. The agency crews are employed through a third party and paid at rates common on international ferries, which are not subject to British minimum wage rules when the ship is outside territorial waters.

The political reaction was unusually united. Ministers from both parties condemned the method, the transport secretary said the company would be held to account, and the opposition called for the licences to be reviewed. The company's chief executive defended the decision in an interview and said there was no way to do it that would have satisfied everyone.

The legal position is narrower than the outrage. British employment law applies to seafarers who work on ships in British waters, and the question of whether the new crews are covered turns on where they live and where the vessel is registered. The company also faces a criminal investigation into whether it failed to notify the government of collective redundancies.

What the week exposed is a gap between the rules that protect workers on land and the rules that apply at sea. A ferry that sails between two countries can choose which labour law binds its crew, and the choice is worth millions a year, which is why the same argument has been running in the Channel for two decades and why the government's promise to close the gap has been made before.""",
    ),
    dict(
        slug="a-china-eastern-737-dives-into-a-hillside-in-guangxi",
        title="A China Eastern 737 dives into a hillside in Guangxi",
        date="2022-03-21T23:55:00+08:00",
        cat="news",
        description="The aircraft went down in a near-vertical descent from cruising altitude with 132 people aboard, and the recovery of the flight recorders became the investigation's first test.",
        body="""A China Eastern Airlines Boeing 737-800 flying from Kunming to Guangzhou crashed into a hillside in Guangxi on 21 March, killing all 132 people on board. The aircraft had been at its cruising altitude of about 29,000 feet when it entered a steep descent, and tracking data showed it falling almost vertically for roughly two minutes before the signal was lost.

The flight, MU5735, had been in the air for about an hour when the descent began. Air traffic control tried to reach the crew, and the aircraft did not respond. The weather along the route was fine, and there was no distress call, which left investigators with the flight recorders and the wreckage as their only direct evidence.

The search took place on a wooded slope in Teng county, where the impact had spread debris over a wide area and started a fire. Rescue teams recovered human remains and parts of the airframe, and on 23 March they found the cockpit voice recorder, damaged but apparently readable, and the flight data recorder two days later. Both were sent to Beijing for analysis.

China Eastern grounded its fleet of 737-800s for inspection and later returned them to service, and the civil aviation administration ordered a review of the airline's operations. Boeing offered technical assistance, and American investigators travelled to join the inquiry under the rules that govern accidents involving aircraft built in the United States.

The descent itself is the puzzle. A crew that loses control at cruise altitude usually leaves a trace in the radar data of a struggle or a gradual turn, and this aircraft's path was a straight fall. Investigators have declined to speculate publicly, and the preliminary report required within 30 days is not expected to name a cause.

For the families, the wait has been the story. Chinese accident investigations are not published in the way that American ones are, and the final report on the 2010 Yichun crash took years. The airline set up a support line and compensation talks began, and the question of what happened in the cockpit is now a matter for a commission whose conclusions may never be made fully public.""",
    ),
    dict(
        slug="microplastics-turn-up-in-human-blood",
        title="Microplastics turn up in human blood",
        date="2022-03-24T18:05:00+08:00",
        cat="science",
        description="A Dutch team found plastic particles in seventeen of twenty-two donors, and the method could measure how much of it was in each millilitre.",
        body="""Researchers in Amsterdam reported on 24 March that they had found plastic particles in the blood of seventeen of twenty-two healthy volunteers, the first time that microplastics had been measured in human blood with a method able to identify the polymer. The study appeared in *Environment International* and used samples from donors in the Netherlands.

The particles were mostly polyethylene terephthalate, the plastic in drink bottles and clothing, and polystyrene, which is used in packaging and in disposable cutlery. The concentrations were low, with a total mass of a few micrograms per millilitre of blood, and some donors had more than one polymer circulating.

The method is the advance. Earlier work had found plastic in stool, in lung tissue and in placentas, but those studies could not always distinguish plastic from other particles. The team used pyrolysis gas chromatography with mass spectrometry, which burns a sample and reads the fragments, and it could match each fragment to a polymer and estimate its mass.

What it means for health is not known. A few micrograms per millilitre is a small burden, and the body clears many foreign particles through the liver and the immune system. The concern is that the particles are persistent and that they can carry chemicals on their surface, and that a chronic low dose over decades is not the same as an acute one.

The finding fits with what has been measured elsewhere. Autopsies have found particles in lung tissue, studies of marine animals have found them in muscle, and a group in Italy reported them in placentas in 2020. The Dutch team's donors were ordinary adults with no known exposure beyond what everyone has, which is why the result was described as the first evidence of a general background.

The next questions are about dose and route. Inhalation is probably the larger source, since indoor air carries fibres from textiles and from foam, and drinking water and food add to it. Measuring how much stays in the body, and whether the immune system responds to it, requires studies that follow people over years rather than a single blood draw, and several groups have begun them.""",
    ),
    dict(
        slug="capital-controls-pull-the-rouble-back-to-its-pre-war-level",
        title="Capital controls pull the rouble back to its pre-war level",
        date="2022-03-25T17:15:00+08:00",
        cat="news",
        description="The currency recovered most of its collapse after the central bank banned selling and exporters were forced to convert, and the recovery said more about the plumbing than about the economy.",
        body="""The rouble traded at about 85 to the dollar on 25 March, roughly where it had been before the invasion, after falling to about 150 in the first week of March. The recovery was produced by controls rather than by demand: the central bank banned residents from buying foreign currency, required exporters to convert most of their earnings, and raised interest rates to 20 per cent.

The measures closed the channels through which the currency had been falling. With capital moved offshore blocked and 80 per cent of export revenue required to be sold on the domestic market, the supply of dollars inside Russia exceeded the demand from importers, who had less to buy because of sanctions and because of the collapse in trade with Europe.

The Moscow exchange reopened for equities on 24 March after a month's closure, with limits on short selling and a ban on foreign residents selling, and the index rose on the first day. Trading was thin, and the prices it produced were not accepted by many foreign funds as a valuation, since they could not transact at them.

The economy underneath the currency was contracting. The central bank's own survey of enterprises recorded the sharpest fall in output expectations since 2020, inflation ran above 15 per cent, and the government announced support for airlines and for the car industry. Foreign companies had stopped supplying parts, and the closure of airspace had cut the country off from most of Europe.

The rouble's level is therefore a measure of the controls, not of confidence. A currency that cannot be sold by residents and that exporters are forced to buy is a currency whose price is set by the state, and the state had reasons to want a strong number: imports had to remain affordable and the population had to be reassured.

Economists watching the episode drew a comparison with the Soviet system of multiple exchange rates, in which an official rate coexisted with a black market one. Russia's version is more sophisticated, with a floating rate inside a closed capital account, and its durability will be tested when the export revenues that support it fall and when the government needs to borrow.""",
    ),
    dict(
        slug="florida-bans-classroom-talk-of-sexual-orientation-in-young-grades",
        title="Florida bans classroom talk of sexual orientation in young grades",
        date="2022-03-28T21:35:00+08:00",
        cat="news",
        description="The law signed by the governor restricts instruction on gender identity and sexual orientation before the fourth grade, and its wording left teachers guessing what counted as instruction.",
        body="""Florida's governor, Ron DeSantis, signed the Parental Rights in Education Act on 28 March, a law that prohibits classroom instruction on sexual orientation and gender identity in kindergarten through the third grade and requires that such instruction in higher grades be age appropriate. The law takes effect in July, and it allows parents to sue a school district they believe has violated it.

The text is short and the key phrase undefined. Instruction is not defined, and the law does not say whether a teacher answering a pupil's question, a library book or a rainbow flag in a classroom counts. Districts began issuing guidance that erred towards caution, and some teachers said they would avoid any discussion that could be read as covered.

Opponents called the law the Don't Say Gay bill, and their objection was that it would make lesbian, gay, bisexual and transgender pupils and their families invisible in the years when children first form views about themselves. Supporters said the aim was to keep sexual topics out of lessons for young children and to protect the role of parents in deciding when they are introduced.

The political context mattered as much as the text. The law was one of several measures in Republican-led states restricting what schools may teach about race, gender and history, and it was written to be defended in a primary and then in a national campaign. The governor's office sold merchandise with the phrase that opponents had coined, which turned a criticism into a slogan.

The business reaction was the surprise. Disney, the state's largest private employer, initially declined to condemn the law after internal pressure from its staff, then reversed course and said it would work to repeal it. The governor responded by signing a law that removed the company's special tax district, and the fight between a state and its biggest corporate resident became a national story.

The legal challenges began before the law took effect. Civil rights groups argued that it violates the first amendment by restricting speech and the fourteenth by denying equal protection, and they asked courts to block it. Whatever the outcome, the law changed what teachers in one state will say in the first week of the school year, and it did so with a sentence that no one can define.""",
    ),
]

if __name__ == "__main__":
    raise SystemExit(1 if run(POSTS) else 0)
