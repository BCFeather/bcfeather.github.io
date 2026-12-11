#!/usr/bin/env python3
import sys, glob, re
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
import batch

def fix(slug, adds=(), reps=()):
    p = glob.glob("/home/user/Doubao/chats/38448924076113666/repo/content/posts/*-" + slug + ".md")[0]
    t = open(p).read()
    for a, b in reps:
        if a not in t:
            print("MISS", slug[:24], a[:30])
        t = t.replace(a, b, 1)
    head, sep, body = t.partition("\n---\n")
    paras = [x for x in body.strip().split("\n\n") if x.strip()]
    for i, s in adds:
        paras[i - 1] = paras[i - 1].rstrip() + " " + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    fm, _, b = open(p).read().partition("\n---\n")
    print(slug[:30], batch.check({"title": re.search(r'^title:(.*)$', fm, re.M).group(1).strip('" '),
        "description": re.search(r'^description:(.*)$', fm, re.M).group(1).strip('" '), "body": b, "date": "x", "slug": "x"}))

fix("a-pardon-that-covers-a-decade-of-a-sons-life",
 reps=[("The pardon covers the period of the laptop", "Its text covers the period of the laptop"),
       ("The Democrats had the few who said", "Few Democrats said")],
 adds=[(1, "The White House released the document in the evening, and the reporters had the text before the statement, and the aides said that the decision had been the weeks in the making."),
       (2, "The sentencings had been set for the twelfth and for the sixteenth of the month, and the gun case carried the years and the tax case the more, and the defence had said that the two would run together."),
       (3, "He said that the son had been the one who had fought the addiction and that the family had watched the years."),
       (5, "The committee said that it would ask for the records of the office, and the members said that the pardon had been the one that the hearings would examine.")])

fix("a-president-visits-angola-and-talks-about-a-railway",
 reps=[("The centre of the visit was the corridor", "At the centre of the visit was the corridor"),
       ("The president met the host and the leaders of the neighbours, and the talks covered", "Talks with the host and with the leaders of the neighbours covered"),
       ("The officials said that the aim had been", "Officials said that the aim had been")],
 adds=[(1, "The plane landed in the morning and the guard had the route to the palace, and the city had the banners of the two flags on the avenue."),
       (2, "The port has the deep water and the cranes, and the ships had the room for the ore and for the containers."),
       (4, "He walked the rooms with the guides and left the flowers at the wall, and the visit had the minute that the cameras kept."),
       (6, "The line has the length of the thousand kilometres and the works would need the years, and the first of the sections would open with the money that the agencies had pledged."),
       (7, "The president said that the country had the partner in the ocean and that the corridor would be the one that the region would use.")])

fix("ghana-returns-the-office-to-the-man-it-had-turned-out",
 reps=[("The lenders said that the programme would continue", "Lenders said that the programme would continue")],
 adds=[(1, "The count had the turnout of the sixty per cent, and the observers said that the day had been the calm one in the most of the regions."),
       (2, "He had the record of the infrastructure and of the power that the country had built in his term, and the critics said that the debts of those years had come due."),
       (4, "The observers from the regional bodies said that the vote had been the orderly one, and the parties said that the result had been the clear one."),
       (5, "The new majority would have the room for the budget, and the opposition said that the price of the fuel would be the first question."),
       (7, "The second term would be the five years and the cabinet would be named in the week.")])

fix("an-earthquake-flattens-part-of-port-vila",
 reps=[("The buildings in the centre of Port Vila fell", "Buildings in the centre of Port Vila fell"),
       ("The water and the power went out across the capital", "Water and power went out across the capital"),
       ("The rescuers worked with the machines and with the hands", "Rescuers worked with the machines and with the hands"),
       ("The villages on the outer islands reported", "Villages on the outer islands reported")],
 adds=[(1, "The epicentre was the offshore of the island and the agency said that the waves had been the small ones, and the sirens had the minutes before the shaking."),
       (2, "The centre of the town has the low buildings and the market, and the blocks that the years had built had the walls that fell, and the cars under them had the crush."),
       (3, "The teams set the shelters in the schools and in the churches, and the water tanks arrived with the planes, and the officials said that the food would last the week."),
       (4, "The soldiers and the police joined the search, and the neighbours dug with the shovels and the hands."),
       (5, "The islands sit on the ring of the fire and the faults, and the schools had the drills, and the officials said that the codes for the new buildings would be the lesson.")])

fix("a-court-in-avignon-sentences-the-fifty-one-men",
 reps=[("The defence argued that the men", "Defence lawyers argued that the men"),
       ("The case changed the law in the country, and the parliament wrote the consent into the definition of the rape",
        "Within the months the law changed, and the parliament wrote the consent into the definition of the rape")],
 adds=[(1, "The hearing had lasted for the weeks and the verdict came in the morning, and the court read the reasons for the hour before the sentences."),
       (2, "She had waived the anonymity that the law gives and had let the cameras into the room, and she said that the trial had been the one she wanted the public to see."),
       (3, "The men had the ages from the twenty-six to the seventy-four, and the court said that the sentences had followed the role and the number of the nights."),
       (6, "The groups said that the verdict had been the one that the victims had waited for, and the lawyers said that the appeals would take the year.")])
print("patch d done")
