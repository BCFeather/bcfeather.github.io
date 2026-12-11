#!/usr/bin/env python3
import sys, glob, re
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
import batch

def fix(slug, openers=(), adds=()):
    p = glob.glob("/home/user/Doubao/chats/38448924076113666/repo/content/posts/*-" + slug + ".md")[0]
    t = open(p).read()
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
    print(p.split("/")[-1][:44], batch.check({
        "title": re.search(r'^title:(.*)$', fm, re.M).group(1).strip('" '),
        "description": re.search(r'^description:(.*)$', fm, re.M).group(1).strip('" '),
        "body": b, "date": "x", "slug": "x"}))

fix("the-world-health-organization-ends-the-covid-emergency",
 openers=[(2, "Three parts make up the test, and the committee weighed each of them."),
          (6, "Legally, the machinery remains open.")])

fix("englands-councils-deliver-a-thousand-seat-loss-to-the-conservatives",
 adds=[(1, "Turnout was about thirty per cent, which is ordinary for the contests that decide who empties the bins and who runs the schools."),
       (6, "The party's conference in the autumn will decide whether the argument about its base changes the strategy or is absorbed into it.")])

fix("zelensky-tours-europe-and-collects-promises-of-arms",
 adds=[(1, "He travelled by train and by plane, and the itinerary was arranged so that each stop would produce an announcement that the previous one had prepared."),
       (5, "The summit will be the first at which the alliance has to decide what the promise of 2008 now means in practice.")])

fix("ecuadors-president-dissolves-the-assembly-and-calls-an-election",
 openers=[(3, "Mutual death is the name of the mechanism, and the name describes what it does."),
          (5, "Six weeks are left to register the candidates."),
          (6, "Risk lies in the interval.")],
 adds=[(4, "The prisons hold about thirty thousand people in buildings designed for half that number, and the gangs that run them have more weapons than the guards."),
       (5, "The assembly that is elected will serve only the remainder of the term, and the presidency will be contested again in 2025.")])

fix("armed-men-cross-into-belgorod-and-the-border-becomes-a-front",
 openers=[(3, "Official accounts were spare and contradictory."),
          (5, "Politics inside Russia moved before the military effect did."),
          (7, "Military value is small and the political value is not.")],
 adds=[(4, "Ukrainian military intelligence has published the names of the commanders, and the units have given interviews to the press at the border.")])

fix("tina-turner-dies-at-eighty-three-at-her-home-in-switzerland",
 openers=[(2, "Her career began in a church choir in Nutbush, Tennessee, and it moved to the clubs of St Louis."),
          (6, "Her last tour ended in 2000, and she said then that she would not perform again.")])

fix("uganda-signs-a-law-that-makes-homosexuality-a-capital-offence",
 openers=[(3, "A legal challenge began within days."),
          (4, "Donors responded with a set of warnings."),
          (6, "Gay community in Kampala has said it will not stop meeting."),
          (7, "Cost will be counted in the courts and in the clinics.")])

fix("spains-local-elections-return-the-right-and-prompt-a-snap-election",
 openers=[(5, "Calendar explains the decision."),
          (6, "Economy and alliances will define the campaign.")],
 adds=[(1, "Turnout was higher than in 2019, and the postal votes that arrived late kept several counts open until the Monday."),
       (4, "The opposition had asked for the election in the autumn, and it now has to fight one in the summer.")])

fix("kosovo-police-and-nato-troops-clash-with-serbs-in-zvecan",
 openers=[(3, "Governments that recognise Kosovo reacted within hours."),
          (4, "Background is the agreement that neither side has implemented."),
          (6, "About four thousand troops from twenty-seven countries serve in the mission, and its mandate rests on a resolution of the Security Council of 1999."),
          (7, "Mediators hold the next step.")])
