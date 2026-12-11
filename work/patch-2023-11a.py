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

fix("ukraines-top-general-writes-that-the-war-has-stalled",
 openers=[(3, "Essay was read in the capitals that send the weapons, and the officials of the government in Kyiv said that the general had described the situation with the frankness that the public needed."),
          (4, "Political weight of the text was the part that the analysts watched, and the general had been the subject of the reports about the tensions with the president's office since the summer."),
          (6, "Winter was the test that the essay set out, and the strikes on the grid had begun in the autumn of the previous year.")],
 adds=[(1, "He said that the campaign had produced the gains of the villages and had not broken the defensive lines, and he listed the five things that the army needed, and the first was the technology of the drones and of the electronic warfare and of the demining."),
       (3, "The president's office said that the war was not the stalemate and that the army would keep pressing, and the officials of the partners said that the essay was the honest account of the front."),
       (5, "The parliament had debated the bill that would lower the age of the conscription and widen the categories, and the army had asked for the 450 thousand recruits, and the government said that the economy could not absorb the number."),
       (7, "The partners have said that the ammunition and the recruits are the two questions that the meeting of the ministers in December will answer, and the general has said that the drones and the electronic warfare are the third.")])

fix("three-armies-in-myanmar-take-the-towns-on-the-chinese-border",
 openers=[(2, "Alliance includes the armies of the MNDAA and of the TNLA and of the Arakan Army, and the three had fought the junta separately since the coup of 2021."),
          (3, "Towns that fell included Chinshwehaw and Mong Ko and Kunlong, and the roads that carry the trade of the border with Yunnan were cut."),
          (5, "Chinese government said that it had asked the parties to stop the fire and to protect the border, and it hosted the talks in Kunming in December."),
          (6, "Offensive has also been the fight for the control of the scam centres that the criminal gangs run along the border, and the Chinese police had pressed the junta to close them.")],
 adds=[(1, "The operation was the first that the three had planned and carried out together, and the troops moved on the outposts of the junta at the crossings in the same morning, and the towns fell within the week."),
       (4, "The soldiers surrendered in the groups, and the videos of the prisoners that the alliance published showed the hundreds of the men, and the army answered with the air strikes on the towns that it had abandoned."),
       (5, "The officials of the alliance and of the junta met there, and the truce that they agreed lasted for the few weeks, and the fighting resumed in the new year."),
       (7, "The analysts said that the losses of the border were the largest since the coup, and the resistance has taken the towns of the centre in the months that followed, and the junta has lost the control of the routes to the sea.")])

fix("an-earthquake-in-western-nepal-kills-a-hundred-and-fifty",
 openers=[(2, "Quake hit the villages of the hills where the houses are built of the stone and of the mud, and the walls collapsed on the families who were asleep."),
          (4, "District is one of the poorest of the country, and the houses had been rebuilt after the earthquake of 2015 with the grants that the agencies had given."),
          (5, "Government sent the ministers and the relief material, and the prime minister said that the compensation would be paid to the families."),
          (6, "Roads to the villages were the part of the response that took the longest, and the trucks could not pass the landslides, and the porters carried the rice and the tarpaulins on the trails.")],
 adds=[(1, "The officials said that a hundred and fifty-three people had died and that more than two hundred had been injured, and the toll rose as the teams reached the villages of the upper valleys."),
       (3, "The rescue teams from the army and from the police reached the district in the morning, and the helicopters carried the wounded to the hospitals of Nepalgunj and of Surkhet."),
       (4, "The engineers said that the new walls had not been reinforced and that the code had not been followed in the villages, and the agencies had built the houses with the grants that the owners had matched."),
       (6, "The army cleared the road with the excavators, and the helicopters of the army dropped the tents and the food to the villages that the trails could not reach."),
       (7, "The government has promised the inspection of the houses of the districts, and the engineers said that the code of 2015 had been applied in the towns and not in the villages.")])

fix("portugals-prime-minister-resigns-over-a-corruption-probe",
 openers=[(2, "Investigation concerns the lithium mine of the north and the hydrogen plant of Sines, and the prosecutors said that the companies that had won the contracts had the links with the officials."),
          (5, "Case is the second that has hit the government in the year, and the minister of the infrastructure had resigned in the spring over the deal of the airline."),
          (6, "Economy was the part that the government had claimed as its record.")],
 adds=[(1, "The prosecutors searched the residence and the offices of the government and arrested his chief of staff, and the searches covered the ministries and the town halls of the region."),
       (3, "He said that the dignity of the institution was the reason for the resignation, and the president accepted it in the evening, and the ministers of the cabinet stayed in the office for the transition."),
       (4, "The president met the parties on the following day and called the election for 10 March, and he said that the country needed the government that the vote would give."),
       (5, "The opposition had asked for the commission of inquiry in the parliament, and the parties said that the campaign would be fought on the corruption."),
       (7, "The parties have begun the campaign with the corruption at the centre, and the prosecutors have said that the investigation will continue in the months that the vote takes, and the polls have put the socialists and the centre right within the points of each other.")])

fix("russia-completes-its-exit-from-the-conventional-arms-treaty",
 openers=[(1, "Russian foreign ministry announced on 7 November that the country had completed its withdrawal from the Treaty on Conventional Armed Forces in Europe."),
          (2, "Treaty had set the limits on the tanks and the artillery and the troops that the two blocs could deploy between the Atlantic and the Urals."),
          (4, "NATO members answered within hours, and the council said that it would suspend the operation of the treaty for as long as the Russian side stayed out."),
          (6, "Arm control that remains is the New Start treaty, and the two governments had suspended the inspections and the data exchanges in the past year.")],
 adds=[(1, "The law that the parliament had passed in the spring came into force at midnight, and the ministry said that the treaty had become the instrument of the alliance that the country no longer trusted."),
       (3, "Russia had suspended its participation in 2015 and had stopped the inspections, and it had announced the exit in June of this year, and the officials of the alliance had called the decision the end of an era."),
       (5, "The analysts said that the armies of the east would build the forces that the treaty had capped, and the ministers of the Baltic states had already asked for the permanent presence, and the exercises had moved to the borders."),
       (7, "The diplomats said that the trust that the inspections had built would be the first casualty, and the arms race that the treaty had prevented is the one that the budgets now prepare.")])

fix("the-commission-recommends-talks-with-ukraine-and-moldova",
 openers=[(1, "European Commission published its report on the enlargement on 8 November, and recommended that the council open the accession negotiations with Ukraine and with Moldova."),
          (2, "Report said that Ukraine had completed the four of the seven conditions that the commission had set, and it named the reform of the courts and the fight against the corruption."),
          (4, "Timing was the message, and the report came in the second year of the war, and the officials in Brussels said that the offer of the membership was the answer to the Russian pressure."),
          (6, "Candidate countries have the long road of the chapters, and the officials said that the talks would begin with the screening of the legislation.")],
 adds=[(1, "The report recommended the candidate status for Georgia, and it said that the work on the remaining conditions would continue through the next year."),
       (3, "Georgia was told that it would get the status on the understanding that the political polarisation would ease and that the government would break the influence of the oligarch."),
       (5, "The leaders of the union will decide in December, and the decision needs the unanimity, and the government of Hungary had said that it would not accept the talks with Ukraine while the war continues."),
       (6, "The experience of the countries that joined in the past decade showed that the process takes the years, and the officials said that the screening alone would take the twelve months."),
       (7, "The analysts said that the promise would shape the reconstruction of Ukraine, and the leaders will have to decide whether the promise survives the veto of a single member.")])

fix("iceland-evacuates-a-town-that-sits-on-a-magma-tunnel",
 openers=[(2, "Town sits on the peninsula of Reykjanes, and the volcanic system had erupted three times in the past three years on the hills above it."),
          (5, "Government declared the state of emergency and built the barriers of the earth around the power station and the harbour."),
          (6, "Blue Lagoon closed and the hotels emptied, and the fishing fleet stayed in the port that the coast guard watched.")],
 adds=[(1, "The four thousand residents left in the night after the seismic network recorded the thousands of the tremors, and the geologists traced the corridor of the magma that runs under the streets."),
       (2, "The intrusion of this month was the first that had reached the inhabited area, and the scientists said that the crack had opened under the houses and had moved the ground by the metres."),
       (3, "The residents moved to the centres of the capital and to the houses of the relatives, and the pets and the livestock were taken out in the days that followed, and the police let them return for the belongings in the daylight."),
       (4, "The ground had moved by the metres in the streets, and the houses showed the cracks and the sinkholes that the tremors had opened, and the geologists said that the magma was the metres below the surface."),
       (7, "The geologists have said that the eruption could come in the weeks or in the months, and the residents have said that they will return when the lava stops and the earth is still.")])
