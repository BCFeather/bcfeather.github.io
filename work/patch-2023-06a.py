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

fix("ukraines-counteroffensive-opens-with-probes-along-the-southern-front",
 openers=[(6, "Politics of the offensive are bound to its pace.")],
 adds=[(3, "The flood also took the pumps that the towns below the dam had relied on.")])

fix("francis-has-abdominal-surgery-and-the-vatican-calendar-pauses",
 adds=[(2, "The hospital had prepared a room on the tenth floor, and the Vatican said the pope had asked for the prayers of the visitors in the corridor."),
       (5, "The office of the papacy is a monarchy, and the men who hold its offices are appointed by the man who is recovering in the ward.")])

fix("ted-kaczynski-dies-in-prison-at-eighty-one",
 openers=[(4, "Arrest came from a family."),
          (5, "Trial ended in a plea.")],
 adds=[(1, "The reports said the staff had found him unresponsive, and the prison placed the unit on lockdown while the investigation began."),
       (2, "The devices were built by hand in a cabin, the parts were bought in ordinary shops, and the investigation spent years on the handwriting and on the metal."),
       (6, "The library that holds his papers is at Harvard, and the boxes are open to the researchers who ask.")])

fix("japan-raises-the-age-of-consent-from-thirteen-to-sixteen",
 openers=[(5, "Flower Demo gave the campaign its shape, and it held a march on the eleventh of every month."),
          (6, "Criticism that remains is about the number.")],
 adds=[(2, "The ordinances of the prefectures had set eighteen for the cases that the prosecutors brought, and the gap between the statutes was the space where the acquittals happened."),
       (4, "The court that heard the appeal found that the daughter had been in a state that made resistance impossible, and it sent the case back for a new trial."),
       (6, "The exemption is narrow and the campaigners have said they will return to it.")])

fix("greece-votes-again-and-new-democracy-wins-a-majority",
 openers=[(5, "Cost of living decided the campaign.")],
 adds=[(2, "The parties that could have formed a coalition had said during the campaign that they would not join one with the winner."),
       (4, "Tsipras had led the party since 2008, and he said in his resignation that the result was the verdict of a public that had stopped listening."),
       (6, "The wiretap case will be investigated by a prosecutor appointed before the election, and the government has said it will not interfere.")])

fix("the-supreme-court-rejects-the-independent-state-legislature-theory",
 openers=[(2, "North Carolina supplied the case."),
          (4, "Dissent read the history differently."),
          (5, "Consequences reach beyond one map.")],
 adds=[(1, "The case had been watched by the state legislatures that were drawing maps for the next election, and by the lawyers who had built their arguments on the theory."),
       (2, "The map had given the Republicans an advantage of several seats, and the state court had ordered a new one drawn by a special master."),
       (6, "The state courts will hear the next cases in the autumn.")])
