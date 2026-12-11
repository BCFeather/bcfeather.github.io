#!/usr/bin/env python3
import sys, glob, re
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
import batch

def fix(slug, openers=(), adds=(), newpara=None, reps=()):
    p = glob.glob("/home/user/Doubao/chats/38448924076113666/repo/content/posts/*-" + slug + ".md")[0]
    t = open(p).read()
    for a, b in reps:
        if a not in t:
            print("MISS", slug[:24], a[:30])
        t = t.replace(a, b, 1)
    head, sep, body = t.partition("\n---\n")
    paras = [x for x in body.strip().split("\n\n") if x.strip()]
    for i, s in openers:
        old = paras[i - 1]
        cut = old.find(". ")
        paras[i - 1] = s + " " + old[cut + 2:]
    for i, s in adds:
        paras[i - 1] = paras[i - 1].rstrip() + " " + s
    if newpara:
        paras.append(newpara)
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    fm, _, b = open(p).read().partition("\n---\n")
    print(p.split("/")[-1][:44], batch.check({
        "title": re.search(r'^title:(.*)$', fm, re.M).group(1).strip('" '),
        "description": re.search(r'^description:(.*)$', fm, re.M).group(1).strip('" '),
        "body": b, "date": "x", "slug": "x"}))

fix("tunisias-president-dismisses-the-prime-minister-he-appointed",
 openers=[(3, "Dismissal comes at a dead end in the finances."),
          (6, "Economy that the new cabinet inherits is close to the edge.")],
 adds=[(4, "The new prime minister is the third that the president has appointed since 2021, and the two before him left without a programme that the fund would sign.")])

fix("a-world-youth-day-opens-in-lisbon-with-a-church-in-trouble",
 openers=[(2, "Lisbon prepared for a crowd that is larger than its population."),
          (3, "Abuse crisis is not a theme of the programme and it is present in every country that sent a delegation."),
          (4, "Decline of the practice is the other subject."),
          (5, "Cost of the event is the argument that the Portuguese public has had.")],
 newpara="Volunteers came from the parishes of the country and from the dioceses of the former colonies, and the organisers said that fifteen thousand of them had registered. The work is the one that the event runs on, which is the food, the beds and the directions, and the volunteers pay for their own travel. The parishes that sent them have said that the young people who return are the ones who keep the local groups alive.")

fix("the-world-spends-its-years-resources-by-the-second-of-august",
 openers=[(4, "Trend is now measurable in other ways."),
          (5, "Policy argument that the date is used for is the one about the consumption of the rich countries.")],
 adds=[(1, "The projection for the remainder of the year is a deficit of about seventy per cent of the capacity that the ecosystems can renew.")],
 reps=[("the trend is the message rather than the decimal", "the trend is the message and the decimal is the detail")])

fix("colombias-government-and-the-eln-begin-a-six-month-ceasefire",
 openers=[(3, "Clause that made the agreement difficult is the one about the kidnappings."),
          (4, "Military has been ordered to suspend the operations against the group."),
          (5, "Politics of the truce is the one that Petro has built his presidency on."),
          (6, "Ceasefire will be tested in the places where the group collects the money.")],
 adds=[(1, "The monitors from the United Nations and from the Catholic church have begun the verification, and the first report is due in September.")])

fix("ethiopia-declares-a-state-of-emergency-in-amhara",
 openers=[(3, "Order was the spark that the grievance had been waiting for."),
          (5, "Government has called the militias a threat to the constitutional order."),
          (6, "War has now produced two fronts and a budget that cannot pay for both.")],
 newpara="Roads and the harvest are the measure that the region will judge the emergency by. The farmers who plant the teff and the sorghum need the roads open before the rains of the last quarter, and the checkpoints that the emergency has multiplied have slowed the trucks. The aid agencies have said that the deliveries to the camps of the displaced have fallen, and the federal government has said that the convoys are escorted. The emergency will be reviewed by the parliament in six months, and the review is the one that the government has said will decide whether it is extended.")

fix("a-passenger-train-derails-in-sindh-and-kills-about-thirty",
 openers=[(3, "Railway that runs the line has been in decline for decades."),
          (4, "Accidents have a history that the country knows by the date.")],
 newpara="The inquiry will report on the track, and the track is the part that the money has not reached. The main line between Karachi and Lahore was rebuilt with the loan from China, and the branch lines were left to the provincial budget, and the province has spent the money on the roads. The engineers who maintain the line have said that the rails of the stretch near Nawabshah were laid in the 1980s, and that the sleepers have been replaced in sections, and that the alignment has not been surveyed since. The railway has said that the speed of the trains on the line is limited to eighty kilometres an hour, and the officers have said that the limit is the one the track can take.")

fix("eight-amazon-countries-meet-in-belem-and-promise-an-alliance",
 openers=[(2, "Target that the host proposed was the one that the meeting did not adopt."),
          (4, "Politics of the meeting was the return of Brazil to the agenda."),
          (5, "Money is the part that the declaration does not settle.")],
 newpara="Scientists have asked for the shared monitoring that the declaration promises, and the systems that the countries use are not the same. Brazil publishes the deforestation of the month through the institute that the satellites feed, and Peru and Bolivia rely on the maps of the universities, and the data are years apart in some of the countries. The alliance is meant to standardise the measurement, and the standard is the condition for the payments that the donors have said they will make for the results.")

fix("russia-launches-its-first-lunar-probe-in-forty-seven-years",
 openers=[(2, "Target is the south pole."),
          (3, "Project was built on a budget that the war has cut."),
          (5, "Mission was also the test of a programme that has been in decline.")],
 newpara="Assembly of the spacecraft was the part that the engineers described as the hardest. The institute that built it had the drawings of the Soviet landers and not the factories that made their parts, and the components that the sanctions blocked were replaced by the domestic equivalents, and the tests that the schedule allowed were fewer than the team had asked for. The chief designer said in the interviews that the lander was a new machine built on the experience of the old ones, and that the experience was forty years old.")

fix("a-petrol-station-explosion-in-makhachkala-kills-thirty-five",
 openers=[(3, "Region is one of the poorest of the federation, and the informal trade in fuel is part of its economy."),
          (4, "Response of the authorities was the one that the republic has used before."),
          (5, "Accident is the second of its kind in the region within a month.")],
 newpara="Dagestan has counted the fires of this kind for years, and the stations that the inspectors closed reopen under another name. The trade runs from the tankers that bring the fuel from the refineries of the north, and the margin is the one that the small operators live on, and the safety equipment is the cost that they cut. The federal inspectors have said that the stations in the republic are registered to the owners who are not the operators, and that the chain of the responsibility is the gap the law leaves. The commission that the head of the republic ordered will report on the storage yard, and the yard belonged to the station and not to the municipality, and the permits that it held are the ones the inquiry will examine.")

fix("an-ambush-in-tillaberi-kills-seventeen-nigerien-soldiers",
 openers=[(3, "Attack came at the moment when the junta had promised the opposite."),
          (4, "Regional bloc has been preparing the intervention."),
          (6, "Civilians in the region have paid the larger price.")],
 adds=[(2, "The patrols of the army have been the target of the groups since the French withdrew from the region in 2022, and the convoys that carry the supplies are the ones that the ambushes have hit.")])

fix("three-leaders-meet-at-camp-david-and-agree-a-standing-programme",
 openers=[(2, "Camp David was chosen for the symbolism."),
          (3, "Security is the core of the agreement."),
          (4, "Economics was added at the request of the hosts."),
          (6, "Framework is a promise and the institutions are what will decide whether it holds.")],
 newpara="China's reaction was the one that the region expected and the wording was the one that the foreign ministry uses for the alliances that it opposes. The spokesman said that the grouping is a small bloc aimed at a third country, and that the cooperation of the three should not be at the expense of the others. The three leaders had said in the document that the partnership is open to the states that share the values, and the Chinese government has said that the openness is the language that the alliances use before they add the members.")

fix("luna-25-crashes-into-the-moon-and-the-south-pole-waits",
 openers=[(1, "Luna 25 crashed into the surface on 19 August, and the space agency said that the contact had been lost during the manoeuvre that was meant to prepare the descent."),
          (2, "Investigation put the fault in the engine."),
          (3, "Loss is the second failure of the programme in a decade."),
          (4, "Scientific question that the mission was built for remains open.")],
 newpara="What happens next is the budget and the schedule. The agency has said that the next mission will be built on the same bus and launched in 2027, and the plan includes the landers that the institute has designed for the south pole and for the samples. The money is the part that the government has not committed, and the war has taken the share of the budget that the space programme used to receive. The engineers who ran the mission have said that the failure of August will be studied for a year before the next design is fixed.")

fix("a-centre-left-outsider-wins-the-guatemalan-presidency",
 openers=[(3, "Campaign was fought on the corruption."),
          (4, "Transition is the next contest."),
          (6, "Vote is the second in the region that the polling did not predict.")],
 adds=[(2, "The observers from the Organisation of American States said that the vote had been conducted without the irregularities that the first round had produced, and that the turnout was the highest of the two rounds.")])

fix("eighteen-bodies-are-found-in-the-evros-wildfire",
 openers=[(2, "Fire had burned for days in the Evros region."),
          (3, "Migrants are the people who cross the river."),
          (4, "Identification is slow and the reason is the condition of the remains."),
          (6, "Political argument after the fire is the one about the border.")],
 newpara="The region that burned is the one that the country had protected for the birds. The forest of Dadia is a reserve that the European network lists, and the vultures and the eagles that nest there are the reason the management plan exists, and the fire has burned the pines that the plan was written for. The ecologists have said that the reserve will take decades to recover, and the ministry has said that the replanting will begin in the autumn. The fire did not stop at the boundary of the reserve, and the villages that the flames reached are the ones the plan was meant to protect.")

fix("the-british-museum-finds-two-thousand-items-missing",
 openers=[(2, "Objects were taken over a period of years."),
          (3, "Director resigned in the last week of August."),
          (4, "Scandal has fed the argument about the restitution.")],
 newpara="Recovery of the pieces is the work that the museum has begun with the dealers. The auction houses have been asked to check the lots that resemble the objects of the collection, and the pieces that were sold have been traced to the buyers in several countries, and the police have said that the recovery will depend on the cooperation of the jurisdictions. The museum has published the description of the missing objects on its website, and the dealers have said that the publication is the measure that will make the resale difficult. The trustees have promised the inventory of the stores, and the inventory is the work of years and the staff that the budget has cut.")

fix("a-thirty-two-team-basketball-world-cup-opens-in-three-countries",
 openers=[(2, "Expansion changed the field."),
          (3, "Olympic places are attached to the results."),
          (4, "Hosts built the tournament around the audiences."),
          (5, "Competition is more even than the ranking suggests.")],
 newpara="Money is the part that the federation distributes after the final. The revenues of the event are the ones that pay for the development programmes, and the federation has said that the thirty-two teams have increased the pool and the costs, and the hosts have paid for the arenas. The players' union has asked for a share of the revenue, and the federation has said that the share is the subject of the next agreement. The tournament ends on 10 September, and the accounts will be published in the winter.")

fix("the-us-open-opens-with-a-field-that-has-caught-up",
 openers=[(2, "Men's draw is the one that the tour has waited for."),
          (3, "Women's draw has no favourite."),
          (4, "Conditions are the part that the players discuss."),
          (6, "Results will decide the ranking of the year.")],
 newpara="The American players are the ones that the crowd has come for, and the draw has put three of them in the same quarter. The home hope is the one that the tournament has sold the tickets on since the retirement of the generation of 2020, and the younger players who arrived have the ranking and not the titles. The night sessions are the ones that the broadcaster pays for, and the matches of the home players are the ones that the schedule has put there.")

fix("a-fire-in-a-johannesburg-building-kills-seventy-three",
 openers=[(2, "Fire began in the early hours."),
          (3, "Building was one of the hundreds that the city calls hijacked."),
          (4, "Housing that the residents needed is the one the city has not built."),
          (5, "Politics of the fire is the one that the election year has produced.")],
 newpara="The city's response is the one that the law allows and the money does not cover. The inspections that the mayor ordered will cover about two hundred buildings, and the teams that do them are the ones the city employs, and the budget for the maintenance of the social housing has fallen for five years. The residents who were moved to the hall have been offered the places in the hostels outside the centre, and the hostels are the ones the province runs. The commission of inquiry will report in the autumn, and the report will be the third on the housing of the inner city in a decade.")

fix("the-athletics-championships-open-in-budapest-with-a-new-calendar",
 openers=[(2, "Schedule was written for the broadcasters."),
          (3, "Prize money is the largest that the sport has paid."),
          (4, "Competition is the one that the season has prepared."),
          (5, "Politics of the event is the one that the sport carries.")],
 newpara="Budapest built the stadium for the event and the city will keep it. The ground was an industrial site on the south bank of the Danube, and the works took three years, and the plan for the legacy is the one that the municipality published with the bid. The university that shares the site will use the track, and the athletics club of the city will train there, and the stadium's capacity for the concerts is the one that the operators say will pay for the upkeep.")
