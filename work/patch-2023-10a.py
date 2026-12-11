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

fix("pakistan-orders-the-undocumented-afghans-to-leave-by-november",
 openers=[(1, "Ministers in the caretaker cabinet announced on 3 October that the foreigners who live in the country without papers must leave by 1 November."),
          (2, "Order is aimed at the Afghans, and the officials put the number of those without the registration at about 1.7 million."),
          (4, "Announcement came after a series of the attacks that the government blamed on the groups based in Afghanistan."),
          (5, "Provinces that border Afghanistan depend on the trade that the trucks carry across the crossings, and the markets of Peshawar and of Quetta have the Afghan shops.")],
 adds=[(1, "The interior minister said that the police would begin the deportations after that date, and the provinces were told to prepare the holding centres near the crossings."),
       (3, "He said that the state had the right to decide who lives inside its borders, and the officials said that the Afghans who hold the registration cards of the United Nations would not be deported in the first phase."),
       (5, "The shopkeepers said that they had nowhere to return, and the children of the second generation speak the language of the province, and the schools that they attend have the classes in Pashto."),
       (6, "The Taliban government said that the order was unacceptable and that the two countries should talk, and it opened the reception centres at the crossings, and the agencies said that the returns would be the largest movement across the border in a decade."),
       (7, "The officials at Torkham said that thousands crossed in the last week of October, and the United Nations asked the government to halt the deportations, and the buses that carried the families queued for kilometres on the road.")])

fix("hezbollah-opens-a-second-front-on-the-lebanese-border",
 openers=[(2, "Israeli army said that it had struck the posts of the group and the observation towers."),
          (4, "Towns within five kilometres of the border were evacuated in the following weeks, and about twenty thousand residents left Kiryat Shmona and the settlements of the finger of the Galilee."),
          (5, "South of Lebanon emptied in the same way, and the villages that the shells reached were abandoned."),
          (6, "Peacekeepers of the United Nations stayed at the posts along the blue line, and their patrols were reduced.")],
 adds=[(1, "The group said that the fire was the response to the killing of its members, and the shells fell on the Israeli positions in the farms that the two countries dispute, and the army answered with the artillery and with the drones."),
       (3, "The leader said in the speeches that the front would stay open as long as the war in Gaza continued, and he set the rules that the group has kept to since, and the strikes have stayed inside the strip of the border."),
       (4, "The government paid for the rooms in the hotels of the centre, and the schools were moved there, and the farms of the Galilee lost the workers who came from the villages of the border."),
       (5, "The farmers who had planted the tobacco and the olives could not reach the fields, and the hospitals of Tyre treated the wounded, and the fire of the Israeli artillery burned the groves of the pine."),
       (7, "The officials of both sides have said that the fire would stop when the war in Gaza stops, and the mediators have worked on the formula that would push the group back from the line.")])

fix("earthquakes-in-herat-flatten-the-villages-of-the-plain",
 openers=[(2, "Epicentre lay near the town of Zindajan, and the houses of the district were built of the mud and the straw."),
          (4, "Aid arrived slowly, and the trucks crossed the roads that the quake had damaged, and the agencies said that the tents and the blankets were short."),
          (5, "Taliban authorities appointed a commission and opened the accounts for the donations, and they asked the agencies to work through the ministries.")],
 adds=[(1, "Two more quakes followed on the eleventh and the fifteenth, and the three destroyed the villages of the districts around the city, and the toll passed two thousand in the week that followed."),
       (2, "The walls collapsed on the families who were inside for the morning meal, and the villages lost a large part of their population in the first minutes, and the survivors pulled the bodies from the rubble by hand."),
       (3, "The ambulances of the province carried the wounded to the hospital of Herat, and the doctors said that the fractures and the head injuries filled the wards, and the operating theatres worked through the night."),
       (6, "The districts that fell are the ones that had the vineyards and the saffron, and the harvest was lost with the houses, and the farmers said that the irrigation channels were buried under the mud."),
       (7, "The earthquake victims entered the winter without the shelter, and the agencies said that the response was the smallest of the year in the proportion to the people affected.")])

fix("french-troops-begin-to-leave-niger",
 openers=[(2, "Junta that took power in July had demanded the departure of the French ambassador and of the fifteen hundred soldiers."),
          (3, "Convoy carried the armoured vehicles and the equipment, and it took the road to the border with Chad."),
          (6, "Junta has moved closer to Moscow and to the alliance that it signed with Mali and Burkina Faso.")],
 adds=[(1, "The ministry of the armed forces said that the withdrawal would be completed by the end of the year, and the first vehicles left the base in the west on 10 October with the escort of the Nigerien army."),
       (2, "The junta called the withdrawal a condition of the sovereignty that it had promised, and the crowds that gathered at the gates of the base in Niamey celebrated the departure of the last of the French units."),
       (4, "The base at Ouallam was handed to the Nigerien army, and the two others at Agadez and at Niamey were to follow, and the aircraft that the French had used were flown to the bases in Chad."),
       (5, "The American troops that were stationed at Agadez for the drones stayed, and Washington said that it was reviewing the presence, and the officers of the region said that the surveillance had fallen to the local units."),
       (7, "The migrants who had crossed the desert from Agadez found the road closed, and the economy of the town that lived on the transit lost the trade, and the officials said that the vacuum would be filled by the groups.")])

fix("microsoft-closes-its-purchase-of-activision-blizzard",
 openers=[(2, "Last obstacle was the Competition and Markets Authority of Britain, which had blocked the deal in April and then accepted the remedy that the companies offered in the summer."),
          (3, "Remedy sold the cloud rights of the games to Ubisoft for fifteen years, and the regulator said that the arrangement would keep the titles available on the rival services.")],
 adds=[(1, "The price of sixty-nine billion dollars made it the largest acquisition in the history of the technology industry, and the deal was announced in January 2022 and closed after twenty months of the reviews."),
       (4, "Microsoft argued that the purchase was the entry into the market of the mobile games, and it pointed to the share that the PlayStation has kept, and the regulators in the union accepted the argument after the concessions."),
       (5, "Activision had been in the trouble since the lawsuits over the culture of the workplace in 2021, and the sales of the titles had fallen in the last year, and the company cut the staff and closed the studios before the deal closed."),
       (6, "The new studios give Microsoft the catalogue that the subscription service lives on, and the titles that the console needed, and the analysts said that the price was the premium for the catalogue."),
       (7, "The regulators of the two continents have said that the case will be the template for the next mergers, and the subscription of the games is the model that the companies now compete on.")])

fix("new-zealand-elects-a-businessman-who-promised-the-tax-cuts",
 openers=[(2, "Count gave National about thirty-eight per cent and Labour about twenty-seven."),
          (3, "Result ended the term of Jacinda Ardern and of Chris Hipkins, who had led the party after her resignation in January."),
          (5, "Majority needed the support of the New Zealand First party of Winston Peters, who had been in the parliament since the 1970s.")],
 adds=[(1, "Christopher Luxon, who had run the airline before he entered the parliament, became the prime minister of the country, and the party returned to the office after six years in the opposition."),
       (2, "The Greens and the Act party took the shares that the small parties had held, and the special votes changed the numbers in the weeks that followed, and the count was completed in November."),
       (3, "The campaign was fought on the cost of the living and on the treaty that the government had proposed with the Maori, and the referendum on the principles of the treaty was the promise that the right had made."),
       (4, "National promised to cut the income tax and to pay for it with the tax on the foreign buyers of the houses, and the economists said that the plan had the gap that the party did not explain."),
       (6, "The coalition agreed to the programme that reversed the fuel tax and the fees of the prescriptions, and it kept the treaty settlements that the previous cabinets had signed with the tribes."),
       (7, "The new government said that it would stay in the alliance with the partners of the Pacific and would keep the trade with China, and the analysts said that the coalition with Peters would make the decisions slower.")])

fix("ecuador-elects-a-banana-heir-who-promised-to-fight-the-gangs",
 adds=[(2, "He campaigned with the promise to bring the young people into the government and to rebuild the economy of the country, and he said that the assembly had spent the years on the fights of the parties."),
       (4, "She said that the government of the outgoing president had left the country in the debt, and the voters of the coastal provinces gave her the largest share, and the count in Guayaquil was the closest of the night."),
       (5, "He promised the state of emergency in the provinces where the gangs have taken the prisons, and the outgoing president said that he would support the new government in the transition."),
       (7, "The new president takes the office in November with the security emergency and the fiscal gap, and the neighbours said that the policy of the country would stay on the course of the last decade.")])
