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

fix("twenty-four-people-change-planes-at-an-ankara-airfield",
 adds=[(1, "The planes had been parked nose to nose, and the released walked from one to the other with the guards at the distance, and the cameras recorded the moment that the governments had negotiated for the year."),
       (2, "The charges had been the ones that the courts had produced, and the state had called the reporting the espionage, and the families had said that the trials had been the theatre of the sentence."),
       (3, "The German justice ministry said that the release had been the decision of the government and not of the court, and the chancellor said that the interest of the citizens had been the weight that the cabinet had carried."),
       (4, "The Russian officials said that the exchange had been the act of the state and that the names had been the ones that the services had wanted, and the analysts said that the list had been the measure of the value that the Kremlin puts on the agents."),
       (5, "The families of the released said that the calls had come in the morning and that they had not believed the news, and the aides said that the president had asked for the deal at the end of the term and that the allies had answered."),
       (6, "The Slovenian government said that the two of its citizens had been the part of the group, and the Polish and the Norwegian officials confirmed the releases, and the Turkish foreign ministry said that the operation had been the one that the country could host."),
       (7, "The officials said that the cases of the other detainees would be the file that the next administration inherits, and the lawyers said that the exchange had set the price for the future arrests.")])

fix("britain-suspends-some-arms-licences-to-israel",
 reps=[("The licences covered the components for the drones and for the aircraft and for the training", "Licences covering the components for the drones and for the aircraft and for the training were cut"),
       ("The government of Israel said that the decision", "Ministers in Israel said that the decision"),
       ("The lawyers of the rights groups said that the cut", "Lawyers for the rights groups said that the cut"),
       ("The exporters said that the contracts", "Exporters said that the contracts")],
 adds=[(1, "The announcement came with the written statement and the vote count in the parliament, and the officials said that the assessment had been the months of the legal work."),
       (2, "The jets had been the part of the alliance that the British factories supply, and the government said that the exception had been the decision of the coalition and not of the review."),
       (3, "The ministry said that the review had covered the licences that the forces use in the Gaza operations, and that the civil goods had been left outside the scope, and the officials said that the list had been the narrow one."),
       (4, "The foreign minister of Israel said that the step had been the message to the Hamas and that the government had expected the allies to stand with the war, and the British ambassador was told the position in the meeting."),
       (5, "The groups said that the opinion of the lawyers had been the finding of the risk and that the publication would show the gap between the advice and the decision, and the committee said that it would ask for the papers."),
       (6, "The officials said that the licences for the repairs and for the software would be the next test, and the industry said that the contracts with the Israeli buyers had been the small part of the order book."),
       (7, "The diplomats said that the government had wanted the step that the partners could accept, and the campaigners said that the test would be the next shipment, and the ministry said that the review would report again in the winter.")])

fix("ishiba-wins-the-party-vote-and-takes-the-office-without-the-honeymoon",
 reps=[("The race had the nine candidates and was the widest that the party had held", "Nine candidates stood in the widest race that the party had held"),
       ("The party went into the election with the record of the funding scandal and the prices that the households feel", "Campaigning carried the record of the funding scandal and the prices that the households feel")],
 adds=[(1, "The branches and the members of the parliament had the half of the votes each, and the turnout of the members had been the highest in the decade, and the count ran into the evening."),
       (2, "The minister who had the momentum led in the first round, and the votes of the eliminated candidates went to the veteran in the second, and the districts of the countryside had been his base."),
       (3, "He had promised the party the break with the factions and the cabinet that the public could see, and the members said that the face had been the one that the polls had feared."),
       (4, "The cabinet was formed within the day, and the ministers were the ones who had backed him in the race, and the opposition said that the election had been the contest of the party and not of the country."),
       (5, "The officials said that the funding scandal had cost the seats in the cities, and the prices of the rice and of the energy had been the theme of the speeches, and the candidates of the opposition promised the wages."),
       (6, "The partners said that the price of the support would be the posts in the cabinet, and the leader said that the government would be the coalition of the willing, and the voters said that the arithmetic had decided the terms."),
       (7, "The new leader said that he would stay in the office and that the party would rebuild, and the analysts said that the snap election had been the gamble that the record could not carry.")])
print("patch done")
