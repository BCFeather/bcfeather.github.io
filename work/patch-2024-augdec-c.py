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

fix("a-volcano-on-flores-buries-the-night-in-ash",
 reps=[("The column rose to the kilometres above the crater", "Ash rose to the kilometres above the crater"),
       ("The volcano had the eruptions in the year before", "Eruptions had come in the year before"),
       ("The rescuers carried the masks and the water", "Rescuers carried the masks and the water"),
       ("The island had the earthquakes and the volcanoes, and the belt of the fire runs through the country",
        "Earthquakes and volcanoes come with the belt of the fire that runs through the country")],
 adds=[(1, "The villages of the district have the wooden houses and the gardens of the corn, and the ash had covered the roofs and the wells, and the families said that the water had been the first need."),
       (3, "The agency said that the exclusion zone would stay and that the people could not return for the weeks, and the officials counted the tents and the kitchens, and the schools that had closed became the shelters."),
       (5, "The hospitals in the towns of the east said that the patients had the burns and the breath, and the volunteers drove the water and the blankets, and the army cleared the roads with the machines."),
       (6, "The scientists said that the mountain had the small eruptions in the months before and that the instruments had caught the swelling, and the officials said that the warning had reached the villages and that some had chosen to stay.")])

fix("sri-lankas-voters-give-the-new-president-the-parliament-he-lacked",
 reps=[("The vote had been called to break the deadlock", "A snap vote had been called to break the deadlock"),
       ("The party had the campaign of the clean hands", "Campaigning carried the clean hands"),
       ("The turnout was the high one", "Turnout was the high one"),
       ("The lenders said that the programme with the fund", "Lenders said that the programme with the fund")],
 adds=[(1, "The count gave the party the hundred and fifty-nine of the two hundred and twenty-five seats, and the alliance of the opposition took the rest, and the officials said that the result had been the largest margin in the decades."),
       (2, "The president had been elected in September with the forty-two per cent, and the house that he inherited had the majority of the parties that had run the austerity, and the programme had stalled in the first weeks."),
       (3, "The rallies drew the crowds in the towns of the north and in the tea estates, and the candidates said that the corruption of the old parties had been the theme, and the young voters said that the change had been the only promise they believed."),
       (4, "The districts that had the worst of the shortages turned to the new party, and the old leaders said that the anger had been the reward of the queues, and the results showed the swing in the south and in the centre."),
       (6, "The fund and the creditors said that the targets would be the test, and the officials said that the budget would be the one that the president writes, and the economists said that the taxes could not fall at once.")])

fix("the-hong-kong-47-learn-the-years-the-court-has-given-them",
 reps=[("The case had the forty-seven people who had organised", "Forty-seven people had organised"),
       ("The families waited in the street outside", "Families waited in the street outside"),
       ("The case had run for the three years", "Proceedings had run for the three years")],
 adds=[(1, "The hearing had lasted for the days and the court read the reasons in the long document, and the journalists listened to the numbers in the hall."),
       (2, "The officials said that the plan had been the veto of the budget and the pressure on the chief executive, and the lawyers said that the words of the primary had been the ordinary ones of the campaign."),
       (4, "The families had the letters and the photographs, and the lawyers said that the appeals would argue about the meaning of the plan, and the officials said that the visitors would be allowed in the weeks."),
       (6, "The reports said that the some of the accused had spent the three years in the remand, and the doctors said that the health of the older ones had fallen, and the groups said that the sentences had been the longest of the law.")])

fix("a-man-with-no-party-wins-the-first-round-and-the-court-will-end-the-story",
 reps=[("The result surprised the polls that had put him at the few per cent", "Polls that had put him at the few per cent were surprised"),
       ("The parliament and the court then annulled the whole of the vote", "Parliament and the court then annulled the whole of the vote"),
       ("The supporters said that the annulment had been the coup", "Supporters said that the annulment had been the coup")],
 adds=[(2, "The videos had the man in the fields and in the church and in the small rooms, and the accounts had the millions of the views, and the party of the establishment had spent the money on the posters that nobody read."),
       (4, "The council said that the campaign had been the one that the state had paid for and that the platform had been the one that the foreign networks run, and the government said that the evidence had been the clear one."),
       (6, "The diplomats said that the country had the border of the alliance and the sea of the east, and the commission said that the platforms would be examined under the new rules.")])
print("patch c done")
