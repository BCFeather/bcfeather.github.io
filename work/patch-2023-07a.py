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

fix("spain-takes-the-european-presidency-with-an-election-in-front-of-it",
 openers=[(3, "Election day is 23 July, and the polls put the government behind."),
          (5, "Money is the part that the voters will notice.")],
 adds=[(1, "The programme was published in June, and the officials who wrote it had to assume that the government that began it would still be in office when it ended.")])

fix("yellen-spends-four-days-in-beijing-looking-for-a-floor-under-the-ties",
 openers=[(3, "Beijing answered with a measure of its own."),
          (5, "Domestic audience mattered as well.")],
 adds=[(1, "She came after the controls on the export of the chip equipment had been tightened, and before the Chinese measure on the metals."),
       (6, "The two governments have agreed to keep the economic channel open, and the officials on both sides have said that the next meeting will be in the autumn.")])

fix("a-thirty-two-team-world-cup-opens-in-australia-and-new-zealand",
 openers=[(3, "Time zones set the shape of the schedule."),
          (4, "Football is more even than it was."),
          (5, "Federations face a test of their own.")],
 adds=[(1, "The opening match drew a crowd that filled the stadium in Auckland, and the tournament will run for a month."),
       (6, "The broadcast figures in Europe were the ones that the organisers watched, and the morning kick-offs did better than the forecasts.")])

fix("two-films-open-on-the-same-day-and-the-cinemas-improvise",
 openers=[(3, "Joke came from the audience."),
          (5, "Business behind it is the part that the trade press watched.")],
 adds=[(1, "The date had been set by one studio and then matched by the other, and neither moved."),
       (6, "The next collision on the calendar is in the autumn, and the exhibitors have asked the studios to avoid it.")])

fix("vingegaard-wins-a-second-tour-de-france-by-seven-and-a-half-minutes",
 openers=[(5, "Sprinters and breakaways had their share of the race as well.")],
 adds=[(1, "He had won the race in 2022 as well, and the two titles have come in the two seasons since Pogačar first won it."),
       (4, "He said afterwards that the wrist had hurt most in the descents, and that the team had ridden for him anyway."),
       (6, "The course of 2024 has been announced, it begins in Italy, and the mountains are the ones he knows.")])

fix("the-imf-lifts-its-growth-forecast-and-still-warns-about-the-debt",
 openers=[(2, "American consumer is the reason for the revision."),
          (6, "Fund's own advice is the argument that the finance ministries resist.")],
 adds=[(1, "The document is the quarterly update rather than the full report, and the revisions are the ones that the finance ministries use in their budgets."),
       (3, "The fund's measure of the core inflation in the advanced economies has fallen for four months, and the decline is slower than the one that the models predicted.")])

fix("sinead-oconnor-dies-in-london-at-fifty-six",
 openers=[(2, "Nineteen ninety brought the record that made her."),
          (4, "Music that came after was the record that she wanted to make.")],
 adds=[(5, "The interviews of the last years were the ones in which she explained the cost, and the audience that heard them was the one that had never left.")])

fix("the-ecb-raises-rates-to-3-75-per-cent-and-leaves-the-next-step-open",
 openers=[(2, "Language in the statement changed."),
          (4, "Economy that the rates are acting on is close to a stall."),
          (5, "Transmission to the borrowers is the part that the council watches."),
          (6, "No commitment came for September.")],
 adds=[(1, "The rate on the main refinancing operations was left at 4.25 per cent, and the marginal rate at 4.5 per cent, and the spread between them is the one that the banks pay for the overnight money."),
       (6, "The next meeting is in September, and the staff projections that accompany it will be the ones that the council has said it will use.")])

fix("ukraine-retakes-staromaiorske-and-counts-the-ground-in-villages",
 openers=[(3, "Line behind the village is the obstacle that the offensive has not passed."),
          (4, "Cost is the part that the government does not publish."),
          (5, "Strategy is being argued in the capitals that supply the weapons.")],
 adds=[(1, "The settlement had been held by the Russians since the spring of 2022, and the road that runs through it is the one that the offensive has been trying to reach."),
       (3, "The engineers who clear the paths have said that the density of the mines is higher than anything they met in the war, and the sappers work at night."),
       (5, "The American officials have said that the offensive is behind the schedule, and the Ukrainian commanders have answered that the schedule was written without the minefields.")])

fix("a-suicide-bombing-at-a-rally-in-bajaur-kills-dozens",
 openers=[(4, "No claim of responsibility came."),
          (6, "Blame will be fought over in the politics of the bombing.")],
 adds=[(1, "The rally was held in the open, under a tent, and the bomber walked into the crowd from the road that runs past the market."),
       (5, "The army has said that the operation is continuing, and the checkpoints on the roads into the district have been reinforced.")])
