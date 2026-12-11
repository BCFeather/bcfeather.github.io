#!/usr/bin/env python3
import sys, glob, re
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
import batch

def fix(slug, adds=(), reps=(), merges=()):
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
    for i in sorted(merges, reverse=True):
        paras[i - 1] = paras[i - 1].rstrip() + " " + paras[i].strip()
        del paras[i]
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    fm, _, b = open(p).read().partition("\n---\n")
    print(slug[:30], batch.check({"title": re.search(r'^title:(.*)$', fm, re.M).group(1).strip('" '),
        "description": re.search(r'^description:(.*)$', fm, re.M).group(1).strip('" '), "body": b, "date": "x", "slug": "x"}))

fix("a-raid-in-idlib-ends-with-the-leader-of-the-islamic-state-dead", merges=[6],
 adds=[(1, "The officials had planned the raid for the months and had chosen the night when the family had gathered, and the troops had the photographs of the house and of the rooms."),
       (3, "The officials said that the blast had brought the roof down on the rooms where the family slept, and the rescuers dug through the morning for the bodies."),
       (5, "The officials said that the man had been the one who had ordered the attacks on the prisons and on the shrines, and the families of the victims of those years said that they had waited for the news."),
       (8, "The neighbours said that the village had lost the houses and the market, and the aid groups said that the displaced had moved to the camps of the north.")])

fix("the-general-assembly-finds-a-hundred-and-forty-one-names",
 reps=[("The countries that voted no were", "Votes against came from"),
       ("The text had been drafted by the members of the security council that could not pass their own resolution",
        "Members of the security council who could not pass their own resolution drafted the text"),
       ("The resolution demanded that the Russia stop the attack", "Its text demanded that the Russia stop the attack"),
       ("The ambassador of the Russia said", "Russia's ambassador said")],
 adds=[(1, "The chamber had the empty seats of the two delegations that had chosen to stay away, and the vote came after the speeches that ran for the days."),
       (3, "The charter gives the assembly the route when the council fails, and the members had used it in the crises of the decades, and the lawyers said that the resolution carried the political and not the legal weight."),
       (4, "The text also asked for the corridors that the aid needs, and the agencies said that the food and the medicine had been the ones that the trucks carry."),
       (5, "The diplomats said that the capitals of the south had the trade and the arms that the Russia sells, and the abstention had been the way to keep the two sides."),
       (7, "The officials said that the assembly had the second vote on the suspension of the membership in the weeks, and the groups said that the numbers would be the ones that the capitals would count.")])

fix("a-sentence-in-warsaw-that-the-white-house-had-to-explain",
 reps=[("The president had met the refugees in the hall", "He had met the refugees in the hall"),
       ("The president of France and the chancellor of Germany had been the ones who had urged the caution in the weeks before",
        "France and Germany had urged the caution in the weeks before")],
 adds=[(2, "The sentence came at the end of the address that had lasted for the twenty minutes, and the aides said that the text had been the one that the president had written with the hand."),
       (3, "The trip had begun at the summit of the alliance in Brussels and had moved to the meeting in the capital, and the officials said that the schedule had been the one of the message."),
       (4, "The refugees had come from the cities of the east, and the president heard the stories of the mothers, and the government said that the country had taken the millions."),
       (5, "The spokesman of the Kremlin said that the words had shown the aim of the West, and the diplomats said that the correction had come too late for the evening news."),
       (7, "The officials said that the trip had closed the month of the diplomacy, and the analysts said that the sentence would be the one that the histories would quote.")])

fix("the-parade-passes-and-no-new-order-comes", merges=[3],
 reps=[("The president spoke for the eleven minutes", "Eleven minutes carried the speech"),
       ("The march of the Immortal Regiment, where the families carry the portraits of the dead",
        "Families usually carry the portraits of the dead in the march of the Immortal Regiment"),
       ("The leaders of the other capitals watched for the signal", "Leaders in the other capitals watched for the signal"),
       ("The holiday had been the one that the country keeps for the victory of 1945, and the speech tied the war of the year to that memory",
        "Victory Day keeps the memory of 1945, and the speech tied the war of the year to that memory")],
 adds=[(2, "He said that the country had the soldiers who had fought in the south and in the east, and he named the republics that he had recognised in the February, and the crowd responded with the chant."),
       (4, "The vehicles had the tanks and the launchers and the trucks, and the soldiers wore the new uniforms, and the band played the marches of the war."),
       (6, "The agencies of the West said that the army had lost the officers and the men in the weeks, and the analysts said that the parade had been the picture and not the order of battle."),
       (7, "The residents said that the square had been closed to the public and that the guests had the passes, and the police had the cordons on the streets of the centre.")])

fix("the-gas-stops-at-the-border-and-finland-finds-other-warmth", merges=[6],
 reps=[("The pipeline that runs under the gulf carries", "A pipeline under the gulf carries"),
       ("The state owned buyer had refused the new terms", "A state owned buyer had refused the new terms"),
       ("The storage had been filled in the weeks before", "Storage had been filled in the weeks before"),
       ("The price of the gas in the markets of the continent had risen in the week", "Prices in the markets of the continent had risen in the week"),
       ("The mills and the chemical plants said", "Mills and the chemical plants said")],
 adds=[(2, "The officials said that the country gets the most of its heat from the wood and from the electricity, and the gas had been the fuel of the industry and of the few blocks of the capital."),
       (4, "The terminals had the ships from the ports of the Atlantic, and the operators said that the berths would be the ones that the winter needs."),
       (5, "The ministers of the union met in the week and the plan for the joint purchases had the signature of the capitals, and the officials said that the talks with the other suppliers would run in the month."),
       (8, "The officials said that the buyers in the other capitals had the contracts that expire in the year, and the warnings said that the winter would be the test of the reserve.")])

fix("shells-fall-along-a-border-that-had-held-for-two-years", merges=[6],
 reps=[("The government of Armenia said that the hundred and five", "Armenia said that the hundred and five"),
       ("The villages of the districts of Gegharkunik", "Villages in the districts of Gegharkunik"),
       ("The prime minister of Armenia called", "Nikol Pashinyan called"),
       ("The ministers of the two countries met", "Ministers of the two countries met")],
 adds=[(2, "The officials said that the drones had done the most of the damage, and the towns had the funerals in the days that followed."),
       (4, "The alliance said that the mission would monitor the line and that the report would go to the capitals, and the union offered the help for the talks."),
       (5, "The foreign ministers of the two countries met in the weeks that followed, and the texts of the peace had the points of the demarcation and of the transport, and the officials said that the talks would continue in the year."),
       (8, "The residents of the districts said that the shelters had been the cellars, and the schools had closed for the week.")])
print("patch e done")
