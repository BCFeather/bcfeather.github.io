#!/usr/bin/env python3
import sys, glob, re
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
import batch

def fix(slug, openers=(), adds=(), reps=()):
    p = glob.glob("/home/user/Doubao/chats/38448924076113666/repo/content/posts/*-" + slug + ".md")[0]
    t = open(p).read()
    for a, b in reps:
        if a not in t:
            print("MISS", slug[:26], a[:40])
        t = t.replace(a, b, 1)
    head, sep, body = t.partition("\n---\n")
    paras = [x for x in body.strip().split("\n\n") if x.strip()]
    for i, s in openers:
        old = paras[i - 1]
        cut = old.find(". ")
        paras[i - 1] = s + " " + old[cut + 2:]
    for i, s in adds:
        paras[i - 1] = paras[i - 1].rstrip() + " " + s
    t = head + sep + "\n" + "\n\n".join(paras) + "\n"
    open(p, "w").write(t)
    fm, _, b = open(p).read().partition("\n---\n")
    print(p.split("/")[-1][:46], batch.check({
        "title": re.search(r'^title:(.*)$', fm, re.M).group(1).strip('" '),
        "description": re.search(r'^description:(.*)$', fm, re.M).group(1).strip('" '),
        "body": b, "date": "x", "slug": "x"}))

fix("a-thirty-six-year-old-economist-wins-the-montenegrin-presidency",
 openers=[(3, "Campaigning was fought on prices and on institutions."),
          (5, "Membership talks run through the result."),
          (6, "Generational change arrived with the vote as much as political change.")],
 adds=[(2, "He had survived three elections and two referendums in that period, and the coalition that removed him in 2020 had governed since."),
       (4, "The monitors from the European institutions put the conduct of the vote among the best in the region, and they noted the absence of the pressure that had marked the earlier elections.")])

fix("taiwans-president-meets-the-speaker-in-california",
 openers=[(4, "Domestic politics on the island were the part the parties argued about."),
          (5, "Economics was the quieter half of the agenda."),
          (7, "Exercises and markets will measure the consequences.")],
 adds=[(1, "The library sits on a hill above the valley, and the two delegations met in a room that the press was allowed to photograph."),
       (3, "The drills were announced as a blockade of the island's ports, and the shipping companies rerouted some of the traffic for the week.")])

fix("germany-switches-off-its-last-three-reactors",
 openers=[(3, "Operators had prepared for the shutdown for years."),
          (4, "Argument has not ended with the switch."),
          (5, "Waste leaves the closure with an open question."),
          (6, "Grid performance is the test of the decision.")])

fix("biden-goes-to-dublin-and-to-the-counties-his-family-left",
 openers=[(3, "Ancestry was the emotional centre."),
          (4, "The anniversary supplied the political purpose."),
          (5, "Investment came with the visit."),
          (7, "Mayo gave the trip its last stop on 14 April, at a shrine on a hill above the town.")],
 adds=[(1, "He was the second American president to address the parliament, and the chamber was fuller than it had been for any speech of the term.")])

fix("a-gangster-politician-is-shot-dead-on-television",
 openers=[(3, "Record behind the case is long."),
          (4, "Killing came weeks after the police shot dead his son in an encounter in Jhansi.")],
 adds=[(1, "The hospital gate stands a few hundred metres from the court where the two had been produced the day before."),
       (2, "He had been a minister in the state government of Mulayam Singh Yadav, and the family had held the seat of Phulpur for decades."),
       (7, "The commission is due to report before the monsoon, and the state has promised to publish it.")])

fix("a-preacher-in-kilifi-leaves-a-forest-of-shallow-graves",
 openers=[(4, "State response came slowly, then all at once."),
          (5, "Regulation is what the political argument is about."),
          (6, "Families have their own discussion in this case.")])
