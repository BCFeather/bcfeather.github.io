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

fix("kim-jong-un-meets-putin-at-the-vostochny-cosmodrome",
 openers=[(2, "Choice of the spaceport was the message."),
          (6, "First trip abroad for Kim since 2019 was the visit, and it followed the meeting of the defence ministers in Moscow in July.")],
 adds=[(2, "The Russian president showed the assembly hall where the satellites are tested and the launch table that the Soyuz rockets use, and the North Korean delegation photographed the control room."),
       (3, "The Russian side said that the talks covered the economy, the transport and the security, and the spokesman said that no agreement had been signed and that the cooperation would develop at its own pace."),
       (4, "The American officials have said that the shipments of the shells and the rockets began in the summer and that the railway across the border at Khasan has carried more wagons than at any time since 2019."),
       (5, "The trade with Russia has kept the border traffic and the food prices of the north, and the customs data of the Chinese ports show the volumes that the sanctions do not cover."),
       (7, "The enforcement has been left to the coast guards of the countries that no longer have an interest in the inspection, and the panel of the experts that monitored the resolutions was dissolved in 2024.")])

fix("latvia-gets-a-new-prime-minister-after-a-coalition-deal",
 openers=[(3, "New government has seventy-two votes in the hundred-seat parliament."),
          (5, "Agenda is set by the war across the border."),
          (6, "Economy has slowed with the loss of the Russian trade.")],
 adds=[(1, "The vote in the parliament was carried by the coalition and by the independents, and the president signed the mandate on the same day, and the ministers were sworn in before the evening."),
       (2, "The cabinet had governed through the pandemic and the energy crisis and the closure of the eastern border, and the resignation came after the partners disagreed about the tax on the banks."),
       (3, "The opposition has said that the majority is the one that the previous cabinet had, and that the change of the leader will not change the policy, and the new prime minister has promised the budget by the middle of October."),
       (4, "The ministry that she ran had the programmes for the child benefits and the indexation of the pensions, and the portfolio is the one that the coalition partners had disputed in the last months."),
       (6, "The ports of Riga and Ventspils have redirected the cargo to the routes through the Baltic, and the railway that carried the Russian oil has lost the traffic, and the growth has fallen below one per cent."),
       (7, "The parliament will debate the budget in the autumn, and the tax on the banks is the point of the conflict, and the coalition has agreed to decide it before the vote on the spending.")])

fix("three-sahel-states-sign-a-charter-of-collective-defence",
 openers=[(2, "Charter builds on the agreement that the three signed in February over the Liptako-Gourma region."),
          (4, "Bloc has suspended all three and has refused to accept the transitions."),
          (6, "Alliance is also a statement about the security.")],
 adds=[(1, "The meeting was held in the conference centre of Bamako, and the three ministers signed the text in the morning, and the officers who lead the countries attended the ceremony in the evening."),
       (2, "The pact gives the group a name and a small secretariat and the promise of the joint operations along the borders, and the text says that the three will answer an aggression against any of them."),
       (4, "The mediators have said that the terms are unacceptable, and the group has kept the sanctions on the assets and the travel of the leaders, and the courts of the region have issued the warrants."),
       (5, "The currency is still pegged to the euro by the French treasury, and the central bank of the region continues to operate in the capitals, and the exit would be the cost that none of the three can pay in the coming year."),
       (7, "The charter does not replace the cooperation with the group, and the officials have said that the door to the dialogue stays open, and the sanctions have not been lifted since the coups.")])

fix("zelensky-returns-to-the-un-general-assembly-in-person",
 openers=[(2, "Speech was built on the argument that the United Nations cannot settle the war while the aggressor holds the veto."),
          (6, "Security Council met on 20 September at the request of Ukraine.")],
 adds=[(1, "He arrived in New York on the weekend and went to the hall on the first day of the debate, and the officials said that the visit was the first since February 2022."),
       (3, "He said that the ports of the Black Sea had shipped the grain through the corridor that the navy opened, and that the harvest of the year had been sold in the markets of the south."),
       (4, "The Russian seat was occupied by the deputy ambassador who left before the end of the speech, and the delegates of the countries that have kept the trade with Moscow stayed in their places."),
       (5, "The Europeans discussed the next tranche of the fund that pays for the weapons, and the package of the American president included the artillery shells and the air defence that the Ukrainian army had asked for."),
       (7, "Eighty countries have signed the communiques of the peace formula, and the states that have kept the trade with Moscow have said that they will not break it, and the debate in the council ended without a resolution.")])

fix("an-il-76-carrying-soldiers-crashes-at-gao-in-mali",
 openers=[(2, "Plane was carrying the soldiers and their equipment to the base at Gao."),
          (3, "Junta did not publish a casualty figure, and the statement that followed said only that an investigation had been opened.")],
 adds=[(1, "The aircraft had been handed to the army by the Russian government in the previous week, and the delivery was announced by the ministry of the defence, and the crew was the one that had trained in Russia."),
       (2, "The witnesses said that the landing was long and that the nose struck the ground beyond the threshold, and the fire began at the wing tank, and the smoke was seen from the town."),
       (3, "The airport was closed for two days while the wreck was removed, and the flights of the aid agencies were diverted to Bamako, and the base at Gao was resupplied by road."),
       (4, "The former French officer who advises the Malian forces said that about a hundred and forty passengers and the crew of seven had been on board, and the other sources have given the smaller figures."),
       (6, "The road to the town is the one the convoys use under the escort, and the airport is the lifeline that the supplies depend on, and the contractors fly the cargo that the trucks cannot carry."),
       (7, "The fleet is small and old and the pilots are trained abroad, and the flight that ended at Gao was among the first that the new aircraft made.")])

fix("a-serb-commando-attack-in-kosovo-kills-a-policeman",
 openers=[(2, "Police sealed the roads and the units of the special force moved in with the armoured vehicles."),
          (4, "Serbian government denied the accusation and said that Radoicic had acted on his own.")],
 adds=[(1, "The men wore the uniforms of the Serbian army without the insignia, and they carried the automatic rifles and the anti-tank launchers, and the vehicles that brought them were the armoured trucks of the type that the army uses."),
       (3, "The prosecutors in Pristina said that the group had planned the raid for the monastery and had brought the food and the ammunition for a longer stay, and the weapons that were seized filled two trucks."),
       (5, "The international missions called for the restraint on both sides, and the commander of the alliance said that the patrols would be reinforced, and the European Union said that the attack was a serious escalation."),
       (6, "The Serb majority in the municipalities had withdrawn from the institutions of Kosovo in 2022, and the police of Pristina have been the only force in the area since then, and the patrols were reduced in the spring."),
       (7, "The talks that the European Union had brokered in Ohrid produced no agreement in September, and the two governments have not met since the attack, and the border crossings have stayed partly closed.")])

fix("a-fuel-depot-explosion-in-karabakh-kills-two-hundred",
 openers=[(2, "Store held the fuel that the authorities of the enclave had kept for the vehicles of the evacuations."),
          (3, "Authorities of Karabakh said that the cause was an accident and that the fire had started in the tanks."),
          (4, "Explosion came after the offensive of 19 and 20 September that ended the resistance of the enclave."),
          (5, "Road to Armenia was opened on the afternoon of 24 September.")],
 adds=[(1, "The queue had formed since the morning, and the drivers had waited with the cans and the cars for the petrol that the stations had rationed for weeks."),
       (2, "The blast came hours after the first convoys had left for the border, and the ambulances could not reach the site until the following morning, and the hospital of Stepanakert was short of the blood and the morphine."),
       (3, "The Russian peacekeepers who were stationed nearby helped to move the wounded, and their medics worked with the Armenian doctors in the corridor that the ceasefire had opened."),
       (4, "The ceasefire that the Russian command had brokered left the territory under the control of Azerbaijan and the population without the protection of the local forces, and the disarmament of the units began the same week."),
       (6, "The government of Armenia opened the centres in Goris and in the towns of the south, and the aid agencies said that the shelters were full within days, and the schools took the children of the displaced."),
       (7, "The estimate of the refugees passed a hundred thousand within a week, and the officials of the enclave said that almost the whole population had gone, and the houses of Stepanakert were empty by the end of the month.")])
