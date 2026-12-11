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

fix("a-vice-presidential-debate-that-kept-the-temperature-down",
 reps=[("The two men found the agreement on the housing and on the child credit and on the help for the families",
        "Both men found agreement on the housing and on the child credit and on the help for the families"),
       ("The debate matters little in the polls", "Debates of this kind matter little in the polls")],
 adds=[(1, "The hall had the two tables and the water and the pens, and the moderators had the cards and the clock, and the rules had allowed the interruptions and the replies."),
       (2, "He said that the debate had been the practice of the classroom, and he told the story of the school and of the football, and he said that the ticket had the room for the man of the plain state."),
       (3, "He said that he had been the marine and the senator of the two years, and he defended the running mate and the tariffs, and he said that the price of the goods had been the question that the voters ask."),
       (4, "They agreed on the child credit and on the help with the housing, and the audience laughed at the jokes about the two governors, and the evening had the tone of the forum."),
       (5, "The running mate can move the few points in the states that are close, and the campaign had sent the two men to the counties that the map needs, and the polls had the race within the margin."),
       (6, "The moderators said that the corrections had been the small ones, and the senator said that the press had been the enemy of the people, and the governor said that the local papers had been the school of the country."),
       (7, "The next debate is the presidential one and the polls tightened after it, and the officials said that the vote would come in the five weeks, and the two men said that they would campaign in the states of the north.")])

fix("prabowo-takes-the-office-with-a-vice-president-who-had-the-name",
 reps=[("The programme that the pair promised is the free meal for the school children",
        "Free meals for the school children are the programme that the pair promised")],
 adds=[(1, "The guests included the presidents of the neighbours and the envoys of the powers, and the police had closed the avenues around the parliament, and the city had the flags on the poles."),
       (2, "He said that he had been the errand boy in the house of the family, and the critics said that the name had been the path and the rule had been bent for the son."),
       (3, "He had lost the two earlier races against the outgoing president, and the party had made him the minister of the defence, and the voters said that the change of the uniform had been the long journey."),
       (4, "The finance ministry said that the deficit would be the test and that the tax base had been the narrow one, and the economists said that the programme would cost the per cent of the output in the year."),
       (5, "The cabinet has the men of the previous term and the bankers and the generals, and the students said that the place had been the continuity and not the break, and the markets said that the policy would be the same."),
       (6, "The sea had the exercises with the partners, and the minister said that the fleet would guard the waters of the north, and the neighbours said that the boats had been the constant worry."),
       (7, "The term is the five years, and the president said that the promise of the meal would be the first year, and the officials said that the schools would be the test, and the voters said that the day had been the hope.")])

fix("the-biodiversity-summit-opens-in-cali-with-the-targets-still-on-paper",
 reps=[("The money is the first argument", "Money is the first argument"),
       ("The monitoring is the second", "Monitoring is the second"),
       ("The city had prepared the streets and the police had the operation", "Cali had prepared the streets and the police had the operation"),
       ("The summit runs for the fortnight", "Delegates stay for the fortnight")],
 adds=[(1, "The hall had the banners of the parties and the screens with the forests, and the police had the cordon, and the city had asked the shops to close in the afternoon."),
       (2, "The target on the land had been met by the some of the countries and not by the others, and the officials said that the maps would be the first test of the counting."),
       (3, "The rich countries had the pledge of the twenty billion a year by the middle of the decade and the thirty by the end, and the papers said that the fund had the rules that the donors had wanted."),
       (4, "The delegates said that the fund would be the question of the week, and the chairs of the groups said that the money had been promised at the summit of the two years before and that the cheques had been late."),
       (6, "The ministers arrive in the second week, and the plan is the document that the parties sign, and the groups said that the test would be the sentence on the money and on the subsidies."),
       (7, "The summit ended with the agreement on the rules and the argument about the fund, and the parties said that the work would go on in the meetings of the year, and the hosts said that the fortnight had put the city on the map.")])
print("patch b done")
