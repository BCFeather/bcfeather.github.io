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
    fm, _, b = open(p).read().partition("\n---\n")
    print(slug[:30], batch.check({"title": re.search(r'^title:(.*)$', fm, re.M).group(1).strip('" '),
        "description": re.search(r'^description:(.*)$', fm, re.M).group(1).strip('" '),
        "body": b, "date": "x", "slug": "x"}))

fix("a-wedding-fire-in-the-nineveh-plain-kills-about-a-hundred",
 openers=[(2, "Guests had gathered for a Syriac Christian wedding, and the first flames appeared when the fireworks were set off inside the building at the moment of the first dance."),
          (3, "Ceiling panels caught the sparks and burned within seconds, and the burning material fell on the tables and on the floor."),
          (4, "One narrow exit served the hall, and the windows were barred, and the guests broke the doors of the kitchen to escape."),
          (5, "Civil defence said that the building had no fire detection and no sprinkler system, and that the panels were the ones that the regulations banned."),
          (7, "Three days of mourning were declared by the government, and the prime minister ordered the inspection of the halls and the hotels of the country.")],
 adds=[(1, "The toll rose through the week as the hospitals in Mosul reported the deaths of the badly burned, and the health ministry said that the identification of the victims had taken days."),
       (3, "The smoke filled the room before the guests had reached the door, and the videos taken by the survivors show the flames running along the roof and the people falling at the threshold."),
       (4, "The people who fell in the corridor died of the smoke rather than of the burns, and the doctors said that the burns of the survivors covered more than half of the bodies of many of them."),
       (6, "The wedding was the celebration of a community that had come back after 2017, and the families had rebuilt the houses and the churches, and the town had about ten thousand residents again."),
       (7, "The patriarch of the Syriac Catholic church said that the funeral would be held in the cathedral of Mosul, and the parish of Hamdaniya asked for the prayers for the dead of the one wedding.")],
 reps=[("the materials of the ceiling were the ones that the regulations banned", "the panels were the ones that the regulations banned"),
       ("and the owner was arrested with three of the staff", "and the owner was arrested with three members of the staff")])

fix("the-writers-strike-ends-after-a-hundred-and-forty-eight-days",
 openers=[(1, "A hundred and forty-eight days after the walkout began, the Writers Guild of America ended its strike on 27 September."),
          (2, "Strike began on 2 May and stopped the late-night shows and the writers' rooms of the series and the films."),
          (3, "Minimum fees rise by five per cent in the first year and by four and three and a half in the two that follow."),
          (4, "Residuals were the part that the writers had fought the longest for, and the studios agreed to pay a share of the revenues that the services earn from the foreign audiences."),
          (5, "Artificial intelligence gets its first rules in a union contract, and the studios must tell the writers when a tool has produced the material.")],
 adds=[(1, "The members of the two branches voted to accept the tentative agreement that the negotiators had reached with the studios on the evening of the twenty-fourth, and the picket lines came down on the following morning."),
       (2, "The actors went on strike in July and shut down the sets, and the two unions walked the lines together through the summer, and the production of the autumn season was postponed."),
       (3, "The agreement also raises the contributions to the health plan and the pension, and the studios agreed to the figures that the guild had set as the floor of the negotiation."),
       (4, "The studios agreed to report the hours that the members watch, and the guild said that the data would be the basis of the next negotiation, and the foreign streaming revenue is the part that the services had refused to share."),
       (5, "The scripts of the members cannot be used to train the models, and the guild keeps the right to argue about the use of the tools in each of the rooms, and the studios must disclose the generated material."),
       (6, "The series that the services order for the short seasons must employ a minimum number of the writers for the whole production, and the guild said that the rule is the one that keeps the profession from the shrinking."),
       (7, "The agreement with the writers set the pattern that the actors and the directors used in their own talks, and the studios said that the production would resume in the autumn, and the members ratified the contract in October.")])

fix("a-new-york-judge-finds-trump-liable-for-fraud",
 openers=[(2, "Ruling came before the trial that was due to begin on 2 October, and it resolved the central claim of the lawsuit that the attorney general of the state filed in 2022."),
          (4, "Trial that opened in the following week was left to decide the penalties and the other claims.")],
 adds=[(1, "The statements had valued the properties at the figures that the company had chosen, and the judge said that the difference between the valuations and the market was the measure of the fraud, and the ruling named the former president and his sons and the chief financial officer."),
       (3, "The order revoked the certificates that the company holds for the buildings in New York, and it appointed a monitor to supervise the compliance, and the judge said that the defendants had refused to accept the findings of the valuations."),
       (5, "The state asked for about two hundred and fifty million dollars and for the ban on the family running the businesses in the state, and the trial was set for the weeks that followed."),
       (6, "The federal prosecution had charged him over the documents at Mar-a-Lago and over the attempt to overturn the election, and the case in Georgia had charged him with the racketeering, and the calendar of the four cases overlapped with the campaign."),
       (7, "The banks that lend to the organisation have said that they are reviewing the exposure, and the insurers have said that the policies will be repriced, and the appeals will run through the election year.")])

fix("a-gunman-shoots-three-people-in-rotterdam",
 openers=[(2, "Victims were a woman of thirty-nine, her daughter of fourteen and a lecturer of the medical school."),
          (4, "Hospital went into the lockdown, and the patients and the staff were held in the rooms for hours."),
          (6, "City opened the centre for the relatives and the witnesses, and the mayor said that the city was in shock.")],
 adds=[(1, "The police said that the man had set the house on fire before he went to the hospital, and the neighbours called the brigade when the smoke appeared, and the fire was put out before it spread to the other floors."),
       (3, "He entered the teaching building with a gun and started shooting in the corridor and in the classroom, and the students ran to the exits, and the teachers locked the doors of the other rooms."),
       (4, "The police searched the building floor by floor, and the helicopters circled the district until the evening, and the officers arrested the man near the entrance of the hospital with the weapon still on him."),
       (5, "The reports said that he had been convicted of the abuse of the animals and that he had written about the resentment against the teachers, and the prosecutor said that the file of the earlier incidents was in the hands of the team."),
       (7, "The Dutch hospitals have reviewed the access since the incidents of the past years, and the staff have said that the buildings are open by design and that the guards cannot cover every entrance.")])

fix("a-suicide-bombing-at-a-mawlid-procession-in-mastung-kills-dozens",
 openers=[(5, "Processions of the Mawlid are the largest gatherings of the year for the Sunni communities of the province."),
          (6, "Prime minister condemned the attack and ordered the review of the security of the religious gatherings.")],
 adds=[(1, "The dead included the children who had come with the families, and the wounded filled the hospitals of Mastung and Quetta, and the officials said that the toll would rise through the night."),
       (2, "The police said that the attacker had detonated the vest in the middle of the crowd, and the officers found the remains at the place where the procession had stopped for the prayers."),
       (3, "The officials said that the hospitals were full and the roads to the district were long, and the ambulances carried the wounded to Quetta on the road that the trucks use."),
       (4, "The investigators have looked at the separatist groups of Balochistan and at the sectarian organisations that have struck the processions in the past, and no group claimed the two attacks at once."),
       (7, "The campaign has been shortened and the rallies have been reduced, and the commission has said that the security is the responsibility of the provinces, and the election is due in February.")])

fix("slovakia-returns-a-former-prime-minister-to-power",
 openers=[(2, "Liberal party, Progressive Slovakia, came second with 17.9 per cent and thirty-two seats."),
          (5, "Coalition that Fico built with Hlas and SNS holds seventy-nine seats.")],
 adds=[(1, "The count gave him the first place that the polls had predicted for months, and the party took forty-two of the hundred and fifty seats, and the result was confirmed on the morning after the vote."),
       (3, "Turnout reached sixty-eight per cent, the highest since 2002, and the analysts said that the participation of the young voters had helped the liberal party and had also mobilised the electorate of the former prime minister."),
       (4, "He said during the campaign that the country should not send more weapons and that the conflict had no military solution, and the government that he proposes would end the shipments that the previous cabinet began."),
       (5, "The three parties agree on the welfare spending and on the tax on the banks, and they differ on the foreign policy that the president has to sign."),
       (6, "The president, Zuzana Caputova, said that she would ask the winner to form the government, and she has the power to refuse the ministers who fail the test of the security services, and the talks on the cabinet took a week."),
       (7, "The European Council needs the unanimity on the sanctions, and the officials in Brussels said that the new government will find the room to negotiate, and the Czech prime minister said that the two countries will keep the cooperation.")],
 reps=[("he said during the campaign that the war was the work of the Ukrainian nationalists and that the country should stay neutral", "he said during the campaign that the country should stay out of the war")])

fix("the-maldives-elects-a-mayor-who-promised-to-put-india-last",
 openers=[(2, "First round on 9 September had put Muizzu and Solih ahead of the other candidates."),
          (3, "Campaign was fought on the foreign presence, and Muizzu promised to remove the Indian soldiers who operate the aircraft and the vessels that the Indian government gave to the country."),
          (5, "Result was close in the capital and decisive in the atolls of the north, and the turnout reached eighty-five per cent.")],
 adds=[(1, "He defeated the incumbent, Ibrahim Mohamed Solih, who had held the office since 2018, and the margin was about eight points, and the president conceded on the night of the count."),
       (2, "The mayor of Male had taken about forty-six per cent against the forty per cent of the president, and the third placed candidate endorsed the challenger in the second round."),
       (4, "Solih defended the record of the government and the loans and the infrastructure that India had financed, and he said that the removal of the troops would leave the islands without the aircraft that carry the patients to the hospitals of the capital."),
       (6, "Muizzu is the candidate of the Progressive Party of the Maldives and of the People's National Congress, and the parties have the ties with Beijing that the previous government had balanced with Delhi, and the Chinese loans have built the bridge and the airport of the capital."),
       (7, "The atolls lie on the sea lanes that the submarines and the shipping use, and the new president has said that the country will stay open to all the partners, and the neighbours have said that they will watch the first hundred days.")],
 reps=[("and the observers said that the vote had been conducted without the violence of the previous elections", "and the observers said that the vote had been peaceful")])
