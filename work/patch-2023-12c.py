#!/usr/bin/env python3
import sys, glob, re
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
import batch

def fix(slug, openers=(), adds=(), reps=()):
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
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    fm, _, b = open(p).read().partition("\n---\n")
    print(slug[:30], batch.check({"title": re.search(r'^title:(.*)$', fm, re.M).group(1).strip('" '),
        "description": re.search(r'^description:(.*)$', fm, re.M).group(1).strip('" '),
        "body": b, "date": "x", "slug": "x"}))

fix("a-gunman-kills-fourteen-at-a-university-in-prague",
 openers=[(2, "Police said that the fourteen people had been killed and that the twenty-five had been wounded, and the officers found the body of the shooter on the fourth floor."),
          (3, "Gunman was the student of the university and the man of the twenty-four years, and the police said that he had killed his father in the house outside the city before he came to the square."),
          (5, "Officers sealed the square and the streets of the old town, and the students hid in the rooms and sent the messages to the families."),
          (6, "Government declared the day of the mourning, and the president and the prime minister came to the square with the candles.")],
 adds=[(1, "The shots came in the afternoon when the corridors and the square outside were full of the students and the staff, and the classes had ended for the holiday in the week."),
       (2, "The officials said that the man had taken his own life before the units closed in, and the police said that the ammunition had been the large store."),
       (3, "The investigators linked him to the deaths of the two people in the forest of the week before, and the officers said that the search of the house had found the weapons and the writings."),
       (4, "The place had been the symbol of the protest, and the faculty had moved into the building in the years after the revolution."),
       (5, "The videos showed the people running with the hands above the heads, and the police said that the man had the weapons that the licence had allowed."),
       (6, "The officials said that the country had the debate on the guns that the law allows to the holders of the licence, and the church held the mass for the dead in the evening."),
       (7, "The police said that the warning about the man had come from the social media, and the analysts said that the profile had not reached the officers, and the officials said that the inquiry would report in the year.")])

fix("giuliani-files-for-bankruptcy-after-the-defamation-verdict",
 openers=[(2, "Largest item was the judgment of the hundred and forty-eight million that the court had entered for the two election workers of Georgia."),
          (3, "Filing said that the assets were the between the one and the ten million, and the list included the apartment of the Manhattan and the condominium of the Florida."),
          (5, "Lawyers of the women said that the filing would not stop the collection and that the chapter would test the assets."),
          (6, "Bankruptcy had followed the months of the defamation and of the sanctions, and the judge had ordered the former mayor to pay the legal fees.")],
 adds=[(1, "The former mayor of the city listed the debts that the filing put above the hundred and fifty million dollars, and the documents ran to the hundreds of pages."),
       (2, "The women had sued him for the claims that he had made about the ballots in 2020, and the jury had found for them in the December of 2022."),
       (3, "The creditors included the lawyers and the tax authorities and the former employee, and the filing said that the pension and the contracts were the income."),
       (4, "The courts had struck the cases and had punished the lawyers, and the judgment had ended the career that the fame of the September had built."),
       (5, "The officials of the court said that the trustee would examine the transfers that the filings had shown, and the lawyers said that the apartment of the Florida had the questions."),
       (6, "The filings said that the income had fallen to the pensions and the contracts, and the neighbours said that the man had sold the apartment of the city."),
       (7, "The analysts said that the fame had not protected the man from the arithmetic, and the lawyers of the women said that they would pursue the assets in the other states.")])

fix("a-ukrainian-missile-hits-a-landing-ship-in-crimea",
 openers=[(2, "Commander of the Ukrainian air force said that the ship had been destroyed and that the strike had come with the cruise missiles."),
          (3, "Russian defence ministry said that the one person had died and that the four had been wounded, and the officials said that the ship had been damaged."),
          (5, "Strike came in the weeks when the Ukrainian forces had hit the headquarters of the fleet and the dry dock of the Sevastopol."),
          (6, "Port of Feodosia sits on the east of the peninsula and had served the fleet and the fuel.")],
 adds=[(1, "The target was the large landing ship Novocherkassk that the Russian fleet keeps in the harbour, and the officials of Kyiv said that the vessel had carried the cargo of the drones."),
       (2, "The officials said that the explosion had lit the harbour, and the videos of the night showed the fire on the water and the smoke over the cranes."),
       (3, "The governor of the Crimea said that the port would work, and the agencies said that the windows of the houses near the harbour had broken."),
       (4, "The fleet had lost the other vessels of the kind in the strikes of the year, and the analysts said that the landing ships were the part of the fleet that the missiles could reach."),
       (5, "The officials said that the campaign against the Crimea had been the answer to the drones and to the blockade of the grain, and the strikes had hit the ferries of the Kerch."),
       (6, "The officials of Kyiv said that the depot and the terminal had been the part of the target, and the local authorities said that the fuel had burned in the tanks."),
       (7, "The analysts said that the ships had moved to the ports of the mainland, and the officials of the two sides gave the different accounts, and the residents said that the harbour had closed.")])

fix("russia-fires-its-largest-barrage-of-the-war",
 openers=[(2, "Barrage included the hundred and twenty-two missiles of the cruise and the ballistic and the hypersonic kinds, and the thirty-six drones."),
          (3, "Officials said that the thirty-nine people had been killed and that the hundred and sixty had been wounded."),
          (5, "Strike came at the end of the year when the front had stalled and the money of the West had slowed."),
          (6, "Council of the Security Council met on the request of the government of Kyiv, and the diplomats said that the members had condemned the attack.")],
 adds=[(1, "The air force said that the attack was the largest that the country had faced since the war began, and the officials said that the waves had come from the four directions."),
       (2, "The targets were the cities from the west to the east, and the alarms sounded for the hours across the country, and the metro of the capital took the families in the night."),
       (3, "The strikes hit the warehouse of the capital and the maternity hospital of the Dnipro and the blocks of the Lviv and the Odesa, and the rescue worked through the day."),
       (4, "The air force said that the defence had downed the most of the missiles and of the drones, and the analysts said that the store of the missiles of the Western systems was the limit."),
       (5, "The officials said that the attack was the answer to the Ukrainian hits on the fleet and on the bridges, and the analysts said that the winter had become the test of the cities."),
       (6, "The statement had not passed, and the officials of the union said that the sanctions would follow, and the ministers said that the air defence would get the priority."),
       (7, "The officials said that the defence would hold with the new systems, and the analysts said that the rate of the interception would fall as the interceptors run out, and the cities said that the winter would be the long one.")])

fix("shelling-kills-two-dozen-in-belgorod",
 openers=[(1, "Ukrainian shelling hit the city of Belgorod on 30 December, and the officials of the region said that the twenty-four people had been killed and that the hundred and eight had been wounded."),
          (2, "Shells fell on the centre of the city in the afternoon, and the videos showed the cars on the fire and the broken windows of the shops."),
          (3, "Russian defence ministry said that the attack had come with the rockets of the Czech make and with the cluster munitions."),
          (4, "Government of Kyiv said that the target had been the military objects and that the damage to the civilian had come from the defence of the Russian side.")],
 adds=[(1, "The strike was the deadliest on the Russian soil since the war began, and the officials said that the new year celebrations had been cancelled in the region."),
       (2, "The residents ran to the shelters, and the authorities said that the second strike had followed the first, and the ambulances came from the neighbouring districts."),
       (3, "The ministry said that the air defence had downed the most of them and that the debris had caused the damage, and the officials called the strike the act of the terror."),
       (4, "The officials said that the strike was the answer to the barrage of the day before, and the analysts said that the border had become the exchange of the fire."),
       (5, "The Russian delegation said that the members had to condemn the attack, and the diplomats said that the Czech delegation had called the meeting the misuse of the chamber."),
       (6, "The officials of the region had built the shelters and the barriers, and the analysts said that the border had become the front of the drones and of the shells."),
       (7, "The analysts said that the border towns would be the test of the defence, and the officials of the two sides gave the different counts, and the residents said that the new year had come with the sirens.")])

fix("the-congo-confirms-its-president-and-the-opposition-protests",
 openers=[(2, "Runner-up, Moise Katumbi, had the eighteen per cent, and the other candidates shared the rest."),
          (3, "Opposition rejected the result on the same day, and the leaders said that the vote had been the farce."),
          (4, "Observers of the church and of the civil society said that the vote had the problems of the machines and of the lists."),
          (5, "President had campaigned on the record of the free education and of the roads, and the officials said that the minerals and the Chinese contracts had funded the programme.")],
 adds=[(1, "The president, Felix Tshisekedi, had the seventy-three per cent of the votes that the count had recorded, and the commission said that the tally had covered the most of the stations."),
       (2, "The turnout was the forty-three per cent of the registered voters, and the officials said that the count had covered the whole country with the exceptions of the east."),
       (3, "The leaders said that the commission had counted the ballots of the zones where the stations had not opened, and they called the protests for the week, and the lawyers said that the challenge would go to the court."),
       (4, "The missions of the region said that the process had not met the standard, and the officials said that the irregularities had not changed the outcome."),
       (5, "The opposition said that the east had been left to the rebels, and the officials said that the army had kept the towns that the minerals feed."),
       (6, "The police deployed the units in the capital, and the officials of the region called for the calm, and the analysts said that the dispute would test the institutions."),
       (7, "The analysts said that the protests would follow the weeks, and the diplomats said that the observers had asked for the review, and the opposition said that the streets would decide.")])
