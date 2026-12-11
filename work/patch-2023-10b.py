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

fix("a-judge-imposes-a-gag-order-on-trump-in-the-election-case",
 openers=[(2, "Request came from the special counsel who brought the indictment."),
          (3, "Judge accepted the argument in part and said that the first amendment does not protect the speech that is meant to interfere with the proceedings."),
          (5, "Former president had called the special counsel deranged and had attacked the judge and the clerk who works on the case."),
          (6, "Case is one of the four that the former president faces in the election year, and the calendar of the trials has become the subject of the arguments between the defence and the government.")],
 adds=[(1, "She limited the order to the attacks on the participants rather than the attacks on the case itself, and she said that the defendant keeps the right to call the prosecution political."),
       (3, "The lawyers appealed within the week and asked the higher court to suspend the order while the appeal ran, and the court granted a temporary pause and then restored it with the narrower wording."),
       (6, "The dates of the federal trial have been pushed into the spring, and the campaign of the former president has said that the calendar is the advantage that the government has."),
       (7, "The legal scholars said that the appeal will decide the limits that the judges can set on the speech of a candidate who is also a defendant, and the campaign said that the order would not stop the speeches of the nominee.")])

fix("putin-visits-beijing-for-the-belt-and-road-forum",
 openers=[(2, "Chinese government had invited the leaders of about a hundred and forty countries, and the Russian president was the guest that the hosts put at the centre of the programme."),
          (4, "Forum was the stage for the argument that the two countries make about the world order."),
          (5, "Leaders of the European states that have signed the memorandum with Beijing attended the sessions on the financing."),
          (6, "Visit came a week after the attack in the south of Israel, and the two presidents discussed the war in Gaza in the meeting that lasted longer than the schedule.")],
 adds=[(1, "The visit was his first trip outside the countries of the former Soviet Union since the International Criminal Court issued the warrant for his arrest in March, and he travelled with the ministers of the economy and of the foreign affairs."),
       (3, "The Chinese customs data showed the exports to Russia at the record of the year, and the Russian exports of the oil and the gas and the coal have been paid in the currencies that the sanctions do not reach."),
       (4, "The Russian president said that the alliance that the West leads is the cause of the wars, and the Chinese president said that the initiative is the answer to the development that the poor countries need."),
       (5, "The Italian government said that it would leave the initiative at the end of the year, and the African delegations asked for the debt relief that the Chinese banks have resisted."),
       (7, "The American officials said that the two countries are the bloc that the sanctions were meant to split, and the Chinese banks have kept the payments to the Russian companies through the channels that the treasury has not closed.")])

fix("ukraine-fires-long-range-missiles-at-the-airfields-of-the-south",
 openers=[(2, "Missiles are the ATACMS that the American government had decided to send in secret, and the version carries the cluster warhead that spreads over the parked aircraft."),
          (3, "Decision had been debated for a year, and the officials in Washington had said that the missiles would be used against the targets inside Russia and would draw the retaliation."),
          (4, "Strikes came in the week when the counteroffensive was in its fifth month, and the Ukrainian army had taken back a few villages of the south."),
          (6, "Supply was announced after the fact, and the administration said that the decision was the one that the president had kept for the moment when the range would matter.")],
 adds=[(1, "The army said that it had destroyed nine helicopters and the air defence and the ammunition, and the range of about a hundred and sixty kilometres reaches the bases that the Russian army had kept beyond the front."),
       (3, "The government in Kyiv said that the missiles would hit the bases of the south and the supply that runs on the railway, and the officials had asked for the type that carries the cluster warhead."),
       (4, "The Russian forces had pressed the attacks around Avdiivka in the east, and the analysts said that the strikes were the answer to the pressure on that axis."),
       (5, "The Ukrainian officials published the satellite images of the helicopters that burned at the two airfields, and the analysts said that the aircraft were among the few that the fleet could still fly."),
       (7, "The German government said that it would not follow with the Taurus missiles that the Ukrainian officials had asked for, and the Russian command has moved some of the aircraft to the bases further east.")])

fix("america-vetoes-a-resolution-that-asked-for-a-pause-in-gaza",
 openers=[(1, "Security Council voted on 18 October on the resolution that Brazil had drafted, and twelve members supported the text that asked for the humanitarian pauses and for the opening of the crossings."),
          (2, "Vote was the first that the council held on the war that began on 7 October, and the draft had been weakened twice to keep the American delegation at the table."),
          (3, "British delegation abstained, and so did the Russian one, and the ambassador of Brazil said after the vote that the silence of the council would be read as the licence for the operations."),
          (4, "Veto came the day after the strike on the hospital in Gaza that the two sides blamed on each other, and the meeting was postponed after the delegates learned of the blast."),
          (6, "American diplomacy was in the middle of the visits that the president made to Israel and to the region, and the secretary of state spent hours in the talks with the Arab ministers.")],
 adds=[(1, "The United States cast the single veto, and the final text dropped the demand for the ceasefire and kept the language of the pauses."),
       (3, "The ambassador of the United States said that the text did not mention the right of the country to defend itself, and the council held a minute of silence for the dead before the vote."),
       (5, "The resolution that the Jordanian delegation put forward asked for the truce and won a hundred and twenty votes against fourteen, and the Israeli government said that the assembly had passed a text that did not condemn the attackers."),
       (6, "The White House said that the pause was the goal that it would pursue through the talks with the parties, and the Arab ministers said that the veto had weakened the position of the mediators."),
       (7, "The officials of the United Nations said that the credibility of the body was at stake, and the members of the assembly have moved the debate to the chamber where the veto does not apply.")])

fix("two-lawyers-in-the-georgia-case-plead-guilty-and-agree-to-testify",
 openers=[(2, "Powell pleaded to six misdemeanours that the prosecutors had added to the indictment, and the judge sentenced her to six years of probation."),
          (4, "Two had asked for the speedy trial that the law of Georgia allows, and the prosecutors had answered with the deals that they offered to the lawyers who were the closest to the plan."),
          (5, "Racketeering charge names nineteen defendants, and the prosecutors have said that the testimony of the two will be used against the others."),
          (6, "Case is one of the four that the former president faces, and the racketeering statute gives the prosecutors the power to tell the story of the enterprise.")],
 adds=[(1, "Kenneth Chesebro followed on the twentieth, and the two lawyers who had designed the plan to keep the former president in office became the first of the defendants to admit the charges."),
       (3, "Chesebro pleaded to a single felony and accepted the three years of probation and the fine, and the deal came on the day when the trial was due to begin for him."),
       (4, "The defence of the former president said that the pleas were the sign of the weakness of the case, and the lawyers of the other defendants have asked the court to separate the trials."),
       (6, "The judge has set the date of the trial for the autumn of the next year, and the calendar of the four cases has become the argument of the campaign."),
       (7, "The legal scholars said that the deals are the pattern that the prosecutors use against the defendants who were the closest to the plan, and the other defendants have watched the terms that the two accepted.")])

fix("hamas-releases-two-american-hostages-through-the-rafah-crossing",
 openers=[(2, "Two were taken from the kibbutz of Nahal Oz on 7 October, and the family had said in the interviews that the mother is a therapist and the daughter had just finished the school."),
          (3, "Release was the work of the negotiations that Qatar and Egypt have led, and the officials of the two countries said that the channel had been open since the first week."),
          (4, "Government of Israel said that the release was the first of the group and that the talks on the rest would continue."),
          (6, "Crossing at Rafah had been closed since the first week, and the trucks of the aid were waiting on the Egyptian side.")],
 adds=[(1, "Judith Raanan and her daughter Natalie, who are from the suburb of Chicago and had come to Israel for the holidays, crossed into Egypt in the evening, and the Red Cross received them at the gate."),
       (2, "The family had campaigned for their release in the interviews, and the officials of the American government said that the two had been the first of the citizens who were taken."),
       (4, "The families of the hostages held the rallies in Tel Aviv, and the campaign asked the cabinet to accept the wider deal that the mediators had proposed."),
       (5, "Hamas said that it would release the foreign nationals as the opportunity came, and the government of Israel said that the military pressure was the way to bring the rest home."),
       (7, "The mediators said that the deal for the wider group would take weeks, and the families of the hostages have said that the time is the enemy of the people who are held.")])

fix("the-first-aid-convoy-enters-gaza-through-rafah",
 openers=[(2, "Trucks carried the water and the food and the medicine, and they had waited on the Egyptian side since the first week."),
          (4, "Conditions in the strip had been the subject of the warnings of the agencies since the siege began."),
          (5, "Secretary general of the United Nations visited the crossing on the same day and said that the trucks were the small part of the response."),
          (6, "Convoys that followed in the next days carried dozens of the trucks and entered on the schedule that the inspectors could clear.")],
 adds=[(1, "The convoy was the first that entered the strip since the siege began two weeks earlier, and the agencies said that the load was the small fraction of the needs of the two million people."),
       (2, "The crossing had been damaged by the strikes that hit its buildings in the first days, and the negotiations ran on the inspection and on the safety of the convoys."),
       (3, "The agreement provided for the inspection of the trucks by the Israeli authorities at the crossing of Nitzana and for the escort of the United Nations, and the fuel was left out of the deal on the argument that Hamas would take it."),
       (4, "The hospitals said that the generators were running out of the fuel and that the water of the network was unsafe, and the bakeries had closed for the shortage of the flour."),
       (6, "The agencies said that the pace would have to rise to hundreds of the trucks a day for the strip to survive, and the Egyptian government said that it would keep the crossing open."),
       (7, "The officials of the agencies said that the trucks of the first week replaced less than a tenth of what the strip had imported in the week before the war, and the fuel that the hospitals needed was still on the Egyptian side.")])
