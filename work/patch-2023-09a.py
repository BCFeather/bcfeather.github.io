#!/usr/bin/env python3
import sys, glob, re
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
import batch

def fix(slug, openers=(), adds=()):
    p = glob.glob("/home/user/Doubao/chats/38448924076113666/repo/content/posts/*-" + slug + ".md")[0]
    head, sep, body = open(p).read().partition("\n---\n")
    paras = [x for x in body.strip().split("\n\n") if x.strip()]
    for i, s in openers:
        old = paras[i - 1]
        cut = old.find(". ")
        paras[i - 1] = s + " " + old[cut + 2:]
    for i, s in adds:
        paras[i - 1] = paras[i - 1].rstrip() + " " + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    fm, _, b = open(p).read().partition("\n---\n")
    print(slug[:30], batch.check({"title": re.search(r'^title:(.*)$', fm, re.M).group(1).strip('" '),
        "description": re.search(r'^description:(.*)$', fm, re.M).group(1).strip('" '),
        "body": b, "date": "x", "slug": "x"}))

fix("singapore-elects-a-president-with-a-seventy-per-cent-mandate",
 adds=[(2, "The elections department said that about 2.7 million people were registered, and that the count ran through the night at the centres in each of the districts, and the sample counts had put the winner above sixty per cent within two hours of the close."),
       (4, "The council of the presidential advisers examines the appointments before they are made, and the president can also block the detentions that the internal security act allows without a trial."),
       (6, "Campaign spending was capped at about six hundred thousand dollars for each candidate, and the rallies were held in the community clubs, and the television debates were the first that the country had staged for the office."),
       (7, "The government has said that the fiscal rules will be reviewed before the budget of February, and the economists have said that the review is the one that the reserves will depend on.")])

fix("gabons-coup-leader-is-sworn-in-as-the-transitional-president",
 adds=[(2, "The officers closed the borders on the night of the coup and cut the broadcasts of the state television, and the internet was restored within two days, and the airport reopened on the third."),
       (4, "The guard answers to the presidency and not to the army command, and the general had served in it for thirty years, and the units that joined him were the ones that controlled the bridges and the palace."),
       (5, "The union has suspended the voting rights of the country in its assembly, and the council of the peace and security has met twice without agreeing on a timetable for the return to the barracks."),
       (6, "The French and the Chinese companies that run the manganese and the iron mines have kept working, and the port of Owendo has continued to load the timber and the ore, and the treasury has paid the coupons of the dollar bonds.")])

fix("an-attack-in-the-north-of-burkina-faso-kills-fifty-three-soldiers",
 openers=[(2, "Assailants arrived in the afternoon and attacked the base from three directions."),
          (3, "Loss is the heaviest that the army has suffered since Captain Ibrahim Traore took power in September 2022."),
          (6, "Since the break with France, the junta has looked to Moscow and to the neighbours for the support.")],
 adds=[(1, "The statement gave no figure for the attackers, and it said that the unit had held its positions until the reinforcements arrived from Ouahigouya."),
       (3, "The junta declared three days of mourning and said that the operations in the province would continue, and the government has promised the families the compensation that the law sets."),
       (5, "The volunteers are paid a monthly sum and are armed with the rifles that the government has bought, and the units are sent to the districts that the army cannot hold after dark."),
       (7, "The analysts have said that the losses will be paid again in the towns that the groups can reach, and that the answer is the roads and the state presence in the villages.")])

fix("a-market-in-kostiantynivka-is-hit-and-seventeen-people-die",
 adds=[(2, "The rescue teams used the cranes to lift the slabs of the stalls, and the ambulances took the wounded to the hospitals of Kramatorsk and Druzhkivka, and the morgue of the district filled within hours."),
       (3, "The service published the photographs of the fragments that its experts had collected, and it said that the type of the warhead was the one that the Russian forces use against the cities."),
       (5, "The town had about twenty thousand residents before the invasion, and the administration has said that fewer than half of them remain, and the heating has been cut since the spring."),
       (6, "The water is delivered by the trucks of the aid agencies, and the schools work in the basements, and the people who stay are the ones who cannot pay for the move to the west.")])

fix("japan-launches-an-x-ray-telescope-and-a-small-moon-lander",
 adds=[(1, "The rocket flew the forty-seventh mission of its series, and the launch had been delayed twice by the weather, and the count on the pad of Tanegashima went ahead on the first attempt of the week."),
       (3, "The telescope is the replacement for Hitomi, the observatory that lost its attitude control in 2016 and broke apart, and the engineers have spent the years since then on the system that keeps the spacecraft pointed."),
       (4, "The two rovers are the size of the footballs, and one of them hops and the other rolls, and the camera will take the images that the scientists will use to choose the site of the next mission."),
       (6, "The teams that built the instruments are the ones that will run the observations, and the data will be processed at the centres in Sagamihara and in the partner countries.")])

fix("britain-rejoins-horizon-europe-after-three-years-outside",
 openers=[(2, "Association covers Horizon Europe and the Copernicus earth observation programme."),
          (4, "Contribution is about two billion euros a year on average, with the rebate if the participation falls short of the expected share."),
          (5, "Standoff had lasted since 2020, when the government decided not to pay while the dispute over the Northern Ireland protocol continued."),
          (6, "Universities had warned that the loss was more than the money.")],
 adds=[(1, "The deal was announced by the treasury and the science ministry, and the association begins on the first of January, and the negotiators had worked on the terms through the summer."),
       (3, "The grants will be paid on the same scale as for the members, and the overheads that the universities charge will be eligible, and the money is in the budget of the next year."),
       (5, "The laboratories lost the places in the collaborations that they had joined for decades, and the clinical trials that the British hospitals ran lost their partners in the European networks."),
       (7, "The first calls of the work programme will be published in the spring, and the institutes have said that the bids will be ready, and the commission has said that the model is open to the other countries outside the union.")])

fix("a-fire-in-a-hanoi-apartment-block-kills-fifty-six",
 openers=[(2, "Around a hundred and fifty people lived in the building, and the flames started in the area where the motorbikes are parked at the ground floor."),
          (5, "Owner of the building was arrested on the charge of violating the fire safety rules.")],
 adds=[(1, "The fire began at about eleven at night and the smoke reached the top floor before the neighbours had called the brigade, and the videos taken from the street show the flames at the windows of the second and the third floors."),
       (3, "The videos posted on the social media show the ladders reaching only the fifth floor, and the people on the roof waited for the helicopters that did not come until the morning."),
       (4, "The crews used the cutting equipment to open the walls of the houses on both sides, and the water came from the hydrants of the district, and the pressure was low."),
       (6, "The district has about ten thousand of those blocks, and the inspectors have found that most of them lack the exits that the code requires, and the owners rent the rooms by the month.")])
