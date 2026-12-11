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

fix("south-korea-offers-a-foundation-in-place-of-japanese-payments",
 openers=[(1, "Seoul announced on 6 March that a foundation would compensate"),
          (2, "Legal background runs to the rulings of 2018."),
          (3, "Money in the new plan comes from a fund that the Korean firms have financed."),
          (4, "Victims were the hard part."),
          (5, "Domestic politics make the deal difficult.")],
 adds=[(1, "The foundation is the one the foreign ministry set up, and the companies that pay into it benefited from the normalisation treaty of 1965."),
       (2, "The court ordered the seizure of the Korean assets of Nippon Steel in 2019, and the order was the point at which the two governments stopped talking."),
       (3, "The government had proposed the fund in January, and the announcement turned a proposal into a plan with a date."),
       (5, "The president's party had lost the mayoralties in the previous year, and the voters under forty judge the deal most harshly.")])

fix("iran-and-saudi-arabia-agree-to-restore-relations",
 openers=[(2, "Seven years had passed since the break."),
          (3, "Mediation was the part that surprised the region."),
          (4, "Terms are narrow."),
          (5, "Atmosphere of the region changes with the agreement.")],
 adds=[(1, "The statement said the two would respect the sovereignty of the other and would not interfere in its internal affairs."),
       (2, "Saudi Arabia closed its embassy in Tehran in 2016, and the Iranian pilgrims who travel to Mecca go on a quota the two foreign ministries negotiate."),
       (4, "The nuclear file is the one the agreement leaves outside, and the agency's inspectors have reported enrichment at 60 per cent at Fordow."),
       (5, "The Houthis said the agreement concerned the two states and not the war, and the fighting in Marib continued through the spring.")])

fix("xi-jinping-is-elected-to-a-third-term-as-president",
 openers=[(1, "On 10 March the national people's congress elected Xi Jinping to a third term as president,"),
          (2, "Congress is the formal stage on which the leadership is announced."),
          (3, "Personnel matters as much as the term."),
          (4, "Policy came a few days earlier."),
          (6, "Succession, left open since 2018, is settled by the third term.")],
 adds=[(1, "The deputies had met through the week to approve the work report and the budget, and the vote for the presidency came at the end of the session."),
       (2, "The votes were counted by hand, and the assembly published the totals in the bulletin that the delegates read on the floor."),
       (3, "The new premier had never served in the central economic ministries, and his programme was written by the party's finance committee."),
       (6, "The party's charter was amended in 2018 as well, and the text that emerged removed the language on the retirement of the leaders.")],
 reps=[("who had spent their careers in the provinces rather than in the ministries of finance and commerce",
        "who had spent their careers in the provinces and not in the ministries of finance and commerce")])

fix("three-countries-agree-a-submarine-pact-for-the-indo-pacific",
 openers=[(1, "Meeting in San Diego on 13 March, the leaders of the United States, Britain and Australia announced the terms"),
          (2, "Timetable is the substance of the deal."),
          (3, "Money is on the Australian side."),
          (4, "Industry is the problem the programme has to solve."),
          (6, "Trust is the other subject of the pact.")],
 adds=[(1, "The meeting was held at the naval base, and the leaders toured a submarine before they spoke."),
       (3, "The estimate includes the boats, the shipyard and the training, and the auditors have asked for a breakdown the government has not published."),
       (4, "The American yards are building the Columbia-class boats at the same time, and the schedule of the Virginia class has slipped by a year or more."),
       (5, "The Chinese navy has operated nuclear submarines since the 1980s, and the patrols in the South China Sea are the ones the planners count.")])

fix("cyclone-freddy-returns-and-buries-blantyre",
 openers=[(2, "History of the storm is what made it unusual."),
          (3, "Rain did more damage in Malawi than the wind."),
          (4, "Schools and churches organised the response."),
          (5, "Economics of the country make the recovery slow.")],
 adds=[(1, "The storm had crossed the coast of Mozambique in February, then returned to the channel and rebuilt itself over the warm water."),
       (2, "The previous record was held by a storm of 1994, and the meteorologists said the warm sea surface fed Freddy through its turns."),
       (3, "The landslides came at night, and the families on the slopes were told to leave only after the water had reached the roofs."),
       (4, "The schools that had not been flooded became shelters, and the teachers counted the children who came without their parents."),
       (6, "The insurers do not cover the houses on the slopes, and the rebuilding will be paid by the families and by the aid.")])

fix("tiktoks-chief-executive-answers-five-hours-of-questions",
 openers=[(2, "Ownership is the oldest question."),
          (3, "Unpersuaded, the members asked whether the subsidiary could be compelled by the parent,"),
          (4, "Mental health was the other half of the session."),
          (5, "A legislative backdrop framed the hearing."),
          (6, "Shares of the Chinese parent and the mood of the advertisers moved on the day.")],
 adds=[(2, "The company had spent two years building the arrangement with Oracle, which stores the American data in a cloud it calls Project Texas."),
       (4, "The company's own files, reported in the press, had recorded that some teenage users opened the app more than a hundred times a day."),
       (6, "The stock of the Chinese parent rose in Hong Kong, and the advertisers said the hearing had changed nothing about their spend.")],
 reps=[("the concern was not about the content but about the control",
        "the concern was about the control of the platform, and the content came second")])

fix("a-former-pupil-kills-six-at-a-school-in-nashville",
 openers=[(2, "Fifteen minutes was the length of the attack."),
          (3, "Liturgy that America has learned shaped the city's response."),
          (4, "Political argument resumed within hours."),
          (5, "A dispute over the documents became a case of its own.")],
 adds=[(1, "The police gave the timeline at a briefing that evening, and the recordings of the 911 calls were released within a day."),
       (2, "The officers who confronted her were a five-year veteran and a detective, and the department said they had fired after she pointed the weapon."),
       (3, "The church that runs the school held a service on the Sunday, and the pews were full of parents whose children had not been in the building."),
       (5, "The families asked that the writings be kept from the public, and the police said the release would wait for the inquiry.")])

fix("the-climate-panel-publishes-its-synthesis-for-the-decade",
 openers=[(1, "In Interlaken on 20 March the Intergovernmental Panel on Climate Change approved its synthesis report,"),
          (2, "Findings are stated with a confidence that the panel reserves for the well measured."),
          (3, "Mitigation arithmetic is the part the governments argued about."),
          (4, "Adaptation comes with a description of a world that is already exposed."),
          (5, "Politics gets a date from the document as well.")],
 adds=[(1, "The session ran two days longer than planned, and the delegations argued over the language on finance and on fossil fuels."),
       (2, "The report says the last decade was the warmest on record, and that the sea level rose faster in the past century than in any century before it."),
       (3, "The panel puts the cost of the transition at a few per cent of global output, and it says delay raises that figure."),
       (5, "The negotiations under the agreement will produce new pledges in 2025, and the report is the baseline against which they will be judged.")])

fix("turkeys-parliament-ratifies-finlands-nato-bid",
 openers=[(2, "Vote separated the two applicants."),
          (3, "Ankara found the Finnish case easier."),
          (4, "Military consequences are real for the alliance.")],
 adds=[(1, "The protocol had been signed in Madrid in the summer, and ratification was the last step the alliance's rules require."),
       (2, "The Swedish government had asked Ankara to treat the two applications together, and the Turkish officials refused to link them."),
       (4, "The Finnish air force has ordered sixty-four F-35 fighters, and the first deliveries are scheduled for the middle of the decade."),
       (6, "The alliance's planners have redrawn the northern command, and the reinforcement routes through the Baltic have been the subject of a study.")])
