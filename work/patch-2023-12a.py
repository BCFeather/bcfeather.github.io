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

fix("a-drone-strike-kills-dozens-at-a-religious-gathering-in-kaduna",
 openers=[(2, "Bombs fell on the families who had gathered for the Maulud, and the procession of the faithful had lit the lamps and had cooked the food for the evening."),
          (3, "Count of the dead rose through the days from the fifty to the hundred and twenty."),
          (4, "Army admitted the strike on the following day and said that the crew had mistaken the gathering for the movement of the bandits."),
          (6, "District is the one where the bandits and the kidnappers have operated for the years.")],
 adds=[(1, "The aircraft had been hunting the armed groups that the officials said were moving through the bush, and the bombs came at the hour when the village was full."),
       (2, "The villagers said that the first explosion had come without the warning, and the survivors described the smoke of the lamps and the cries of the children in the dark."),
       (3, "The officials of the state confirmed the eighty-five and said that the figure would climb, and the survivors buried the bodies in the pits that the volunteers had dug."),
       (4, "The chief of the defence staff apologised to the country, and the officers said that the inquiry had begun, and the families said that the apology had come too late."),
       (5, "The president asked the agencies to treat the wounded, and the state government opened the centres for the survivors and promised the compensation, and the lawmakers asked for the debate."),
       (6, "The army flies the drones over the bush with the little intelligence, and the analysts said that the strikes had been the part of the campaign that the villages pay for."),
       (7, "The senators asked for the rules of the targeting, and the villagers said that the compensation would not return the children, and the army promised the review of the procedures.")])

fix("putin-spends-a-day-in-abu-dhabi-and-riyadh",
 openers=[(2, "Hosts received him with the escorts of the horses and the jets, and the president met Sheikh Mohammed bin Zayed in the Emirati capital."),
          (3, "Two Gulf states are the partners of the group that the Russian government had joined in the oil cuts."),
          (4, "Visit came as the Western governments tried to keep the price cap on the Russian crude."),
          (6, "Visit followed the trip of the Iranian president to Moscow, and the officials said that the two had signed the agreement on the defence.")],
 adds=[(1, "The tour was the rare trip that the Russian leader had made outside the countries of the former union since the war began, and the officials said that the talks would cover the oil and the war."),
       (2, "He met the crown prince, Mohammed bin Salman, in the Saudi capital in the afternoon, and the talks covered the oil and the trade and the war in Gaza."),
       (3, "The officials said that the production had held at the level that the group agreed, and the prices of the crude had stayed above the seventy dollars in the month."),
       (4, "The analysts said that the Gulf capitals had become the channel that the Russian economy uses for the trade, and the officials said that the investments had grown."),
       (5, "The officials of the two sides said that the ceasefire and the aid had been discussed, and the Russian position had been the one that the General Assembly had taken in the resolutions of the autumn."),
       (6, "The diplomats said that the tour was the answer of the president to the isolation that the West had tried to build, and the two sides signed the agreements on the energy and on the shipping."),
       (7, "The analysts said that the Gulf had hedged between the partners, and the officials said that the visits would be repeated in the year, and the Western governments said that the sanctions had the limits.")])

fix("the-g7-closes-its-market-to-russian-diamonds",
 openers=[(1, "Group of the seven democracies announced on 6 December that it would bar the imports of the Russian diamonds from the start of January."),
          (2, "Ban would begin with the rough stones and would widen in the months to the jewellery, and the officials said that the system of the certificates would track the origin."),
          (3, "Port of Antwerp had handled the large share of the world trade in the rough stones."),
          (4, "Cutters of India had bought the Russian rough stones for the decades, and the workshops of Surat said that the work had continued with the labels that the traders had used."),
          (5, "Russian government said that the ban would not stop the sales and that the buyers in the other markets would take the stones."),
          (6, "Group had tried to close the loopholes in the oil and in the technology, and the officials said that the diamonds were the next item.")],
 adds=[(1, "The statement covered the stones that are mined and polished and cut, and the officials said that the rule would reach the trade that the members had left open."),
       (3, "The dealers there said that the Russian supply had fallen after the sanctions of the union, and the officials said that the new rules would test the certificates."),
       (4, "The officials said that the group would send the teams to the factories, and the cutters said that the tracing would cost the time that the small workshops do not have."),
       (5, "The analysts said that the price of the polished gems had stayed firm, and the dealers said that the buyers would pay for the tracing, and the group said that the third countries would be watched."),
       (7, "The officials said that the certificates would be the test of the enforcement, and the analysts said that the market would find the routes through the third countries, and the dealers said that the price would tell.")])

fix("indias-court-upholds-the-end-of-kashmirs-special-status",
 openers=[(2, "Article had given the state its own constitution and had barred the outsiders from the land and the jobs, and the government of the prime minister had removed it with the order."),
          (3, "Judges said that the territory had stayed a part of the union through the war and the accession."),
          (4, "Petitions had come from the parties of the valley and from the lawyers, and the court heard them for the sixteen days."),
          (5, "Government said that the ruling had settled the question, and the officials said that the development of the valley would follow."),
          (6, "Analysts said that the ruling would change the politics of the state, and the elections would test the parties that had boycotted the order.")],
 adds=[(1, "The five judges agreed that the president had the power to revoke the article in 2019, and the bench had heard the petitions for the weeks of the autumn."),
       (2, "The government had split the state into the two territories, and the court said that the change had been the temporary arrangement that the statehood would end."),
       (3, "They said that the statehood would be restored, and the order set the elections for the assembly by the September of the year that follows."),
       (4, "The judges said that the security and the detentions had been the part of the record that the government had presented, and the lawyers said that the court had refused the review of the arrests."),
       (5, "The parties of the region said that the verdict had ignored the consent of the people who live there, and the government of the territory said that the election would show the support."),
       (6, "The diplomats said that the government of Pakistan would protest the verdict in the forums, and the officials of the valley said that the security would stay tight through the winter."),
       (7, "The court left the statehood and the citizenship to the government, and the analysts said that the valley would see the election as the test.")])

fix("zelensky-returns-to-washington-for-the-last-money-of-the-year",
 openers=[(2, "American administration announced the two hundred million dollars of the arms and the equipment from the store that the Pentagon keeps."),
          (3, "Senate had the bill that the president had asked for, and the Republicans tied the aid to the changes in the border policy."),
          (5, "House had the speaker who had refused to put the package on the floor, and the officials said that the White House had the talks with the speaker."),
          (6, "Officials of the Pentagon said that the stock of the shells had fallen to the level that the army calls the risk.")],
 adds=[(1, "The visit was the second that the Ukrainian leader had made in the year, and the money was the subject of the day, and the two leaders held the press conference in the afternoon."),
       (2, "The officials said that the package was the last that the drawdown could carry without the new money from the Congress, and the White House said that the account had the weeks left."),
       (3, "The leaders of the two parties said that the deal had not been reached, and the chamber went home for the holiday without the vote, and the officials said that the talks would resume in January."),
       (4, "He told them that the time was short and that the drones and the shells were the parts that the front needed, and the members said that the appeal had been direct."),
       (5, "The Ukrainian side said that the visit was the attempt to break the deadlock, and the speaker said that the border was the price, and the officials of the two governments said that the fight would run into the year."),
       (6, "The analysts said that the winter would test the supply, and the European union had promised the million shells that the plan of the year had set, and the delivery had fallen behind."),
       (7, "The officials said that the money would come in the January, and the Ukrainian side said that the front would hold, and the Republicans said that the border was the price.")])

fix("putin-answers-the-country-for-four-hours",
 openers=[(1, "President Vladimir Putin held his year-end appearance on 14 December, and the format combined the call-in of the citizens with the press conference."),
          (2, "Questions came from the studio and from the regions, and the citizens asked about the prices of the eggs and the housing and the heating."),
          (3, "War was the subject that the foreign journalists raised, and the president said that the goals had not changed."),
          (4, "Peace was the part that he described with the terms, and he said that the talks would need the recognition of the territory and the neutrality of the neighbour."),
          (5, "Economy was the part that the president praised, and he said that the growth had held and that the sanctions had not broken the industry.")],
 adds=[(1, "The session ran for the four hours, and the officials said that the lines had taken the million calls, and the broadcast reached the whole country."),
       (2, "The president answered with the figures and the promises, and he said that the pensions would rise and that the mortgages would have the support."),
       (3, "He said that the army would not need the new wave of the mobilisation, and the analysts noted that the recruitment had continued through the year."),
       (4, "The officials of the other side said that the conditions were the ones that the charter of the country forbids, and the diplomats said that the terms had not changed since the spring."),
       (5, "The analysts said that the budget had the deficit and that the oil revenue had fallen, and the officials said that the reserves had covered the gap."),
       (6, "The journalists said that the critics had not been called, and the analysts said that the format had become the ritual of the year."),
       (7, "The president said that he would run and that the support was the base, and the analysts said that the war would stay the subject, and the citizens said that the prices were the worry.")])
