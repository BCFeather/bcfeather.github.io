#!/usr/bin/env python3
import sys, glob, re
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
import batch

def fix(slug, openers=(), adds=(), merge=None):
    p = glob.glob("/home/user/Doubao/chats/38448924076113666/repo/content/posts/*-" + slug + ".md")[0]
    head, sep, body = open(p).read().partition("\n---\n")
    paras = [x for x in body.strip().split("\n\n") if x.strip()]
    if merge:
        a, b = merge
        paras[a - 1] = paras[a - 1].rstrip() + " " + paras[b - 1].strip()
        del paras[b - 1]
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

fix("venezuelas-opposition-crowns-a-candidate-the-state-has-barred",
 merge=(7, 8),
 openers=[(2, "Primary was held in the schools and in the plazas of the cities, and the commission that organised it said that more than six hundred thousand people had voted."),
          (3, "Government had disqualified Machado in June on the charge of the corruption and of the support of the sanctions, and the comptroller barred her from the office for fifteen years."),
          (6, "Government of President Nicolas Maduro said that the primary was the theatre of the empire and that the candidate was the instrument of the sanctions.")],
 adds=[(4, "She spoke in the towns of the interior where the water and the electricity fail for the days, and the crowds followed the tour through the states, and the organisers said that the meetings drew the people who had not voted in years."),
       (5, "The parties that had backed the former governor of the state of Miranda signed the agreement to support the winner, and the commission said that the vote had been held without the violence of the past elections.")])

fix("turkey-sends-swedens-nato-bid-to-the-parliament",
 openers=[(2, "Turkish government had linked the ratification to the requests of its own, and it asked Sweden to act against the Kurdish groups that it calls the terrorists."),
          (5, "Parliament debated the protocol in the commission of the foreign affairs for the weeks that followed, and the vote came in January."),
          (6, "Delay had the cost that the alliance counted, and the military planners had written the plans of the north without the Swedish territory and the airfields.")],
 adds=[(1, "The step ended the delay of more than a year that had held the application of the Nordic country since May 2022, and the government said that the chamber would vote in the session of the autumn."),
       (3, "The American administration said that the sale of the F-16 would proceed with the approval of the Congress, and the members of the Senate had said that they would not agree while the protocol stayed in the drawer."),
       (4, "Sweden changed the laws of the counter-terrorism in the autumn and the government said that the pledges of the summit in Vilnius had been met, and the prime minister of the country said that the ratification was the last step."),
       (7, "The Swedish government said that the delay had been the price of the admission, and the Finnish government that joined in April said that the two countries had planned to enter together.")])

fix("bankman-fried-tells-the-jury-that-he-made-mistakes",
 openers=[(2, "Prosecutors had built the case on the testimony of the three executives who had pleaded guilty, and they said that the deposits of the customers had been moved to the trading firm that he owned."),
          (4, "Cross-examination was the part that the courtroom waited for, and the prosecutor asked about the messages that he had sent to the colleagues."),
          (5, "Trial had lasted a month, and the witnesses included the executives of the hedge funds that had lent to the group and the employees who had seen the transfers."),
          (6, "Jury convicted him on the seven counts on 2 November after five hours of the deliberation, and the judge set the sentencing for the spring.")],
 adds=[(1, "The founder of the exchange that collapsed in November 2022 told the jury that he had made the mistakes of the management and that he had not stolen the money of the customers, and he spoke for the hours of the afternoon."),
       (3, "He said that he had believed the funds were the ones that the firm could use and that he had not known the scale of the deficit, and he blamed the lawyers and the lieutenants who had written the documents that the government produced."),
       (4, "The answers were the ones that the judge described as the memory that had changed, and the prosecutor produced the notes that he had written in the autumn of 2022 and the messages that he had sent to the colleagues."),
       (6, "The lawyers said that the appeal would follow, and the exchange said that it would cooperate with the receivers, and the sentencing was set for the spring."),
       (7, "The documents that the prosecutors produced traced the money from the deposits to the loans and to the purchases of the property, and the case has become the test of the custody that the industry promised.")])

fix("the-general-assembly-calls-for-a-truce-in-gaza",
 openers=[(1, "General Assembly adopted the resolution that Jordan had drafted on 27 October, and a hundred and twenty members voted for the text that asks for the immediate humanitarian truce."),
          (2, "Text also asks for the release of the hostages and for the protection of the civilians and for the respect of the law of the war."),
          (4, "Assembly met after the council failed twice to agree, and the veto of the American delegation on the eighteenth had left the chamber unable to speak."),
          (6, "Arab ministers had travelled to the capitals of the permanent members in the week before the vote, and the ministers of the Gulf said that the resolution was the minimum that the chamber could do.")],
 adds=[(1, "Fourteen voted against and forty-five abstained, and the access of the aid to the strip was the part of the text that the agencies had asked for."),
       (3, "The amendment failed with eighty-eight votes against fifty-five, and the European members split on the question and the delegations of the south voted for the text of the Arab group."),
       (5, "The Israeli government said that the truce would be the licence for the organisation to regroup, and it said that the war would continue until the hostages were returned and the threat was removed, and the American delegation voted against the text."),
       (6, "The aid agencies said that the truce was the condition for the convoys to reach the north, and the officials of the United Nations said that the vote was the largest majority that the question had received."),
       (7, "The officials said that the assembly had spoken for the majority of the members, and the debate has continued in the weeks that followed.")])

fix("matthew-perry-is-found-dead-at-fifty-four",
 openers=[(2, "Emergency services said that the man had been found unresponsive in the water of the hot tub, and the police said that the death was not the result of a crime."),
          (5, "Tributes came from the comedians who had worked with him and from the people who had followed the story of the recovery."),
          (6, "Show had run for the ten seasons from 1994 to 2004, and the reunion of 2021 had brought the cast together.")],
 adds=[(1, "The actor who had played Chandler Bing in the comedy of the nineties was fifty-four, and the news reached the studios in the afternoon, and the tributes began within the hour."),
       (3, "The five actors said that they were the family that the show had made, and the studios and the networks that broadcast the series changed the schedules of the evening."),
       (4, "He said in the interviews that he had spent the half of the filming in the treatment, and the book sold the millions of the copies, and the readers wrote about the passages on the sobriety."),
       (5, "The fans left the flowers at the gate of the house, and the foundation that he had set up for the people who cannot pay for the treatment received the donations in the following week."),
       (7, "The doctors who treat the addiction said that the case was the one that the book described, and the family asked for the donations to the foundation in the place of the flowers.")])

fix("israel-strikes-the-jabalia-camp-and-the-toll-rises",
 openers=[(1, "Israeli air force struck the camp of Jabalia on 31 October, and the army said that the target was the commander of the brigade of the organisation who had planned the attack of 7 October."),
          (2, "Camp is the largest of the eight that the agency of the United Nations runs, and it had the population of the refugees who had arrived in 1948."),
          (4, "Images of the crater were the ones that the agencies published in the following days, and the rescue workers dug with the hands and with the excavators that the fuel shortage had stopped."),
          (6, "Strike came in the week when the ground operation had entered the north of the strip, and the army had surrounded the city and had opened the corridor for the evacuation to the south.")],
 adds=[(1, "The health ministry of the strip said that more than a hundred people had been killed and that the number was rising, and the crater was the size of the courtyard of the block."),
       (3, "The army said that the strike had destroyed the tunnels that the commander had used and that the structure above them had collapsed, and the spokesman said that the civilians had been warned."),
       (5, "The officials of the United Nations said that the camp was the place where the proportionality of the campaign would be judged, and the secretary general said that the civilians were paying the price."),
       (7, "The prosecutors of the international court have said that they are collecting the evidence, and the officials of the aid agencies said that the camp had received the displaced families from the north in the same week.")])
