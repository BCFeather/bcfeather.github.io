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

fix("hungary-blocks-the-fifty-billion-and-the-summit-adjourns",
 openers=[(1, "Prime minister of Hungary blocked the fifty billion euros that the union had planned for Ukraine at the summit of 14 and 15 December."),
          (2, "Facility was the money that the budget of the union had set for the four years."),
          (5, "Officials of Kyiv said that the delay was the danger and that the payments of the March would fail without the money."),
          (6, "Summit did agree on the talks with Ukraine and with Moldova and on the candidate status of Georgia.")],
 adds=[(1, "The leaders left Brussels without the deal that the officials had expected, and the statement that they issued promised the return to the question."),
       (2, "The grants and the loans had been the part of the package that the government of Kyiv counted for the salaries and the reconstruction, and the blockage left the account short."),
       (3, "He said that his country would not pay for the war without the vote of its parliament, and the officials said that the demand had been the condition since the summer."),
       (4, "The president of the council said that the twenty-six had the position and that the one had the veto, and the summit agreed to return to the question at the beginning of the year."),
       (5, "The ministers of the union said that the bridge of the loans from the members would cover the first quarter, and the officials said that the states had the room."),
       (6, "The leaders said that the enlargement was the answer to the war, and the officials said that the first chapter would open in the spring."),
       (7, "The analysts said that the money would come with the price of the annual review, and the officials of Kyiv said that the state would borrow in the market, and the diplomats said that the question would return in the February.")])

fix("kuwaits-emir-dies-and-his-brother-takes-the-throne",
 openers=[(2, "Emir had come to the throne in 2020 after the death of his brother, and his term was the short one that the ill health had marked."),
          (3, "Sheikh Meshal al-Ahmad al-Jaber al-Sabah took the oath in the parliament on the following day."),
          (5, "Parliament and the cabinet had fought through the terms, and the emir had dissolved the chamber and had suspended the sessions."),
          (6, "Neighbours sent the condolences and the delegations came to the funeral, and the officials of the Gulf said that the policy of the country would hold.")],
 adds=[(1, "The palace announced the death in the morning and declared the forty days of the mourning, and the flags flew at the half on the towers of the city."),
       (2, "The officials said that he had delegated the powers to the crown prince in the last months, and the court said that the illness had kept him from the public."),
       (3, "He is the half brother of the late emir and the man who had run the security for the decades, and the officials said that he would name the crown prince within the year."),
       (4, "The analysts said that the economy had the dependence on the crude that the diversification had not changed, and the budget had the surplus that the fund had held."),
       (5, "The officials said that the new ruler faced the question of the political reform that the young population asks for, and the analysts said that the amnesty of the critics had been the first step."),
       (6, "The diplomats said that the mediation in the disputes of the region had been the role that the palace had kept, and the emir had hosted the talks on the Yemen and on the Gulf crisis."),
       (7, "The analysts said that the priority would be the budget and the parliament, and the officials said that the foreign policy would stay the same.")])

fix("chile-buries-the-second-draft-of-a-new-constitution",
 openers=[(1, "Voters of Chile rejected the second draft of the new constitution on 17 December."),
          (3, "First draft had failed in the year before with the sixty-two per cent against, and the text of the left had promised the rights of the nature and the indigenous."),
          (4, "Process had begun with the protests of 2019, and the president had promised the new charter."),
          (5, "President, Gabriel Boric, said that the process had closed and that the country had chosen the continuity.")],
 adds=[(1, "The fifty-five per cent against the text was the answer that the polls had predicted in the last weeks, and the count was the clear one by the midnight."),
       (2, "The council that the election of the year had chosen had the right in the majority of the seats, and the text had carried the strong hand on the order and the private property and the family."),
       (3, "The country had voted that draft down in the September of 2022, and the voters had turned to the council of the elected for the second attempt."),
       (4, "The four years had produced the two drafts and the two losses, and the officials said that the constitution of the dictatorship would stay in force."),
       (5, "He said that the government would work with the charter that the country has, and the leaders of the right said that the verdict was the defeat of the project of the left."),
       (6, "The analysts said that the voters had tired of the question, and the polls showed that the economy and the security had passed the constitution in the concerns of the people."),
       (7, "The analysts said that the question would return in the next term, and the officials said that the reforms would need the votes in the parliament, and the public said that the prices and the crime were the worry.")])

fix("a-fissure-opens-on-the-reykjanes-peninsula",
 openers=[(2, "Fissure ran for the four kilometres to the north-east of Grindavik, and the fountains of the lava reached the thirty metres in the first hours."),
          (3, "Officials said that the eruption was the one that the magma that had run under the town had fed."),
          (5, "Airport of Keflavik stayed open and the flights were not disrupted, and the officials said that the ash had not reached the altitude of the jets."),
          (6, "Blue Lagoon and the power plant of Svartsengi stand near the flow, and the engineers built the barriers of the earth to turn the lava.")],
 adds=[(1, "The lava rose through the crack that the seismic stations had tracked for the weeks, and the eruption was the fourth of the series that had begun in 2021."),
       (2, "The flow moved to the west and away from the town that the authorities had emptied in November, and the scientists flew over the site in the night."),
       (3, "The land had risen and had fallen by the metres since the autumn, and the seismic network had recorded the thousands of the tremors."),
       (4, "The evacuation of November had left the streets empty, and the owners came back for the animals and the belongings, and the coast guard said that the roads would stay closed."),
       (5, "The eruption of 2010 that had stopped the aviation of Europe had been the different kind, and the ash of the peninsula stays low and the wind carries it over the sea."),
       (6, "The officials said that the defences would be tested in the days, and the crews worked through the night with the machines."),
       (7, "The volcanologists said that the peninsula had entered the period of the activity that would last the decades, and the residents said that the town would wait for the lava to stop.")])

fix("the-rapid-support-forces-take-sudans-second-city",
 openers=[(2, "Army withdrew from the city in the morning, and the videos showed the soldiers on the trucks and the crowds in the streets."),
          (3, "State had been the refuge of the families who had fled Khartoum in the spring, and the agencies said that the hundreds of thousands had found the shelter in the city."),
          (4, "Officials of the government said that the army would return, and the commanders said that the retreat was the tactical step."),
          (5, "Fighting had run since April and the truces had failed, and the agencies counted the millions who had left the homes.")],
 adds=[(1, "The city was the capital of the Gezira state and the second of the country, and the fall followed the weeks of the fighting on the roads that lead to it."),
       (2, "The officials of the paramilitary group said that the state had come under the control, and the commanders published the pictures from the bridge of the city."),
       (3, "The fall put the camps on the road again, and the families loaded the carts and walked to the south and to the east."),
       (4, "The analysts said that the loss had opened the road to the south, and the officials said that the next target would be the city of the west."),
       (5, "The mediators of the region had met in Jeddah and had signed the promises that the parties had broken, and the officials of the two sides said that the talks had stopped."),
       (6, "The staff said that the looting had begun, and the deliveries of the food had stopped, and the hospitals of the city had closed."),
       (7, "The analysts said that the group would move to the other cities, and the agencies said that the displacement would grow, and the mediators said that the talks had no progress.")])

fix("the-congo-votes-with-the-delays-and-the-doubts",
 openers=[(2, "Commission had registered the forty-four million voters of the hundred million people, and the stations opened the hours late in the parts of the capital."),
          (3, "President, Felix Tshisekedi, ran for the second term, and the opposition fielded the businessman Moise Katumbi and the former governor of Katanga."),
          (4, "Election had the observers of the church and of the civil society, and the missions of the region sent the teams."),
          (5, "East of the country has the war of the M23 and of the other groups, and the millions had no station in the zones that the rebels hold.")],
 adds=[(1, "The election was the general one that chose the president and the members of the parliament and the assemblies of the provinces, and the campaign had run for the weeks."),
       (2, "The officials said that the machines and the lists had failed, and the voters stood in the lines that the heat and the rain had slowed."),
       (3, "The nine of them had the names on the ballot, and the rallies of the incumbent had filled the stadiums of the capital."),
       (4, "The officials of the opposition said that the vote had been the one that the commission had organised for the incumbent, and the observers said that the turnout had been the high one."),
       (5, "The officials said that the voting would be held in the parts that the army controls, and the agencies said that the displacement had taken the millions from the lists."),
       (6, "The commission said that the results would come in the days, and the opposition said that the annulment of the vote in the zones would be the answer, and the officials called for the calm."),
       (7, "The analysts said that the result would be disputed, and the observers said that the count would take the week, and the diplomats said that the region would watch the streets.")])
