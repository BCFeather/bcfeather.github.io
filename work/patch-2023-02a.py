#!/usr/bin/env python3
import sys, glob, re
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
import batch

def fix(slug, reps, adds):
    p = glob.glob("/home/user/Doubao/chats/38448924076113666/repo/content/posts/*-" + slug + ".md")[0]
    t = open(p).read()
    for a, b in reps:
        if a not in t:
            print("MISS", slug[:30], a[:40])
        t = t.replace(a, b, 1)
    head, sep, body = t.partition("\n---\n")
    paras = [x for x in body.strip().split("\n\n") if x.strip()]
    for i, s in adds:
        paras[i - 1] = paras[i - 1].rstrip() + " " + s
    t = head + sep + "\n" + "\n\n".join(paras) + "\n"
    open(p, "w").write(t)
    fm, _, b = open(p).read().partition("\n---\n")
    print(p.split("/")[-1][:46], batch.check({
        "title": re.search(r'^title:(.*)$', fm, re.M).group(1).strip('" '),
        "description": re.search(r'^description:(.*)$', fm, re.M).group(1).strip('" '),
        "body": b, "date": "x", "slug": "x"}))

fix("a-freight-train-derails-with-vinyl-chloride-in-ohio", [
 ("The response turned on the chemistry of that cargo.", "Response turned on the chemistry of that cargo."),
 ("The federal investigation published its preliminary findings on 23 February.", "Federal investigators published their preliminary findings on 23 February."),
], [(1, "The cars were a mix of tanks, hoppers and boxcars, and the manifest listed the contents of every one of them."),
    (2, "The hole that the crew cut into the tanks let the liquid drain into a trench, and the trench was set alight the next morning."),
    (3, "The state's testing found the wells clean, and the private tests that the residents paid for found the same compounds at levels the standards do not cover."),
    (5, "The railroad said it had already spent about 800 million dollars on the site and that it would not seek to cap its liability."),
    (6, "The county has a population of about 4,700, and the tracks run through the middle of it.")])

fix("a-chinese-balloon-is-shot-down-off-the-carolina-coast", [
 ("The argument about the craft was about its purpose.", "Purpose was the argument about the craft."),
 ("The diplomatic cost was immediate.", "Diplomatic cost was immediate."),
 ("The wreckage was recovered from the shallow water off the coast in the following days,", "Wreckage was recovered from the shallow water off the coast in the following days,"),
 ("The episode sits in a longer contest over the sky.", "A longer contest over the sky holds the episode."),
], [(1, "The craft was about 60 metres across, and it flew above the airliners and below the satellites."),
    (2, "The payload photographed from the ground looked like a truss with a dish and a set of antennas, and the analysts said it was consistent with a surveillance package."),
    (4, "The recovery took a week, and the parts that came up included electronics that the laboratories began to examine."),
    (5, "The White House said the three objects had no obvious military purpose and that the shootdowns were a precaution."),
    (6, "The radars that watch for aircraft were built to see metal moving fast, and a plastic envelope moving at the speed of the wind is not what they were tuned for.")])

fix("disney-cuts-seven-thousand-jobs-as-iger-restructures", [
 ("The structure is the other half of the announcement.", "Structure is the other half of the announcement."),
 ("The streaming business is the reason for the arithmetic.", "Streaming is the reason for the arithmetic."),
 ("The parks carried the quarter.", "Parks carried the quarter."),
], [(1, "The reduction follows a year in which the shares fell about 44 per cent, and it came a day after the board reported the results for the quarter to December."),
    (2, "The sports division keeps its own balance sheet, and the parks division will report separately from the studios for the first time."),
    (3, "The company cut its forecast for the peak subscriber number and said the profit would come when the price rises and the marketing falls."),
    (5, "The activist had asked for a seat on the board, and the company gave him one in the following month with a standstill agreement."),
    (6, "The parks produced about 2.2 billion dollars of operating income in the quarter, and the streaming produced a loss.")])

fix("bp-scales-back-its-oil-and-gas-reduction-target", [
 ("a smaller reduction than the 40 per cent it had promised in 2020", "a smaller cut than the 40 per cent it had promised in 2020"),
 ("The numbers behind the change are the profits of 2022.", "Profits of 2022 explain the change."),
 ("The political reaction was quick in Britain.", "British reaction was quick."),
 ("The arithmetic of the transition explains the retreat.", "Arithmetic of the transition explains the retreat."),
], [(1, "The plan had been the most ambitious of the European majors, and it was presented in 2020 as the proof that an oil company could shrink on purpose."),
    (4, "The American majors have kept their production plans and their low-carbon spending separate, and the funds that hold both compare them on the returns alone.")])

fix("nicola-sturgeon-resigns-as-scotlands-first-minister", [
 ("The pressure accumulated from several directions.", "Pressure accumulated from several directions."),
 ("The referendum question is the one the party will have to answer without her.", "Without her the party must answer the referendum question."),
 ("The reaction in London was careful.", "London's reaction was careful."),
], [(1, "She had held the office since November 2014, when she replaced Alex Salmond after the referendum that the country lost."),
    (2, "The gender recognition bill was blocked by Westminster, and the court case that followed went against the Scottish government."),
    (4, "The party's members are split between those who want to wait and those who want the next election to be a vote on the question.")])

fix("a-migrant-boat-breaks-up-off-calabria-and-kills-dozens", [
 ("The sequence of the night is the subject of a dispute.", "Sequence of the night is the subject of a dispute."),
 ("The government's response was political within hours.", "Political response came within hours."),
 ("The European dimension is about the sharing of the rescue.", "European dimension is about the sharing of the rescue."),
 ("The crossing is the deadliest of the year so far.", "This crossing is the deadliest of the year so far."),
], [(1, "The boat was a wooden gulet of the kind that carries tourists in summer, and it had been overloaded for the crossing."),
    (2, "The survivors said the engine had stopped and that the hull had been holed before the rocks did the rest."),
    (3, "The decree that the government had passed in January restricted the charities' boats and required them to leave after a single rescue, and the opposition linked the law to the outcome."),
    (5, "The coffins were laid out in a sports hall, and the school children of the town brought flowers to the seafront."),
    (6, "The survivors were taken to a reception centre in Crotone, and the prosecutor asked for the smugglers to be tried in the following months.")])
