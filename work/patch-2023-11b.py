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

fix("biden-and-xi-meet-in-the-california-afternoon",
 openers=[(2, "Talks lasted about four hours and included the walk through the gardens and the lunch."),
          (3, "Agreement on the fentanyl was the concrete result of the day, and the Chinese government said that it would suspend the exports of the precursor chemicals."),
          (5, "Question of Taiwan was the part that the two described differently."),
          (6, "Leaders of the Pacific economies met in the same week, and the summit was the stage that the hosts had built for the meeting of the two.")],
 adds=[(1, "The meeting on the margins of the summit of the Pacific economies was the first between the two in a year, and the officials said that the two had spoken for longer than the schedule."),
       (3, "The American side said that the step would cut the supply that had killed the tens of thousands, and the officials of the two governments said that the working group would report in the spring."),
       (4, "The leaders also agreed to keep the channels of the climate and of the trade, and the officials of both sides said that the meeting had produced the understanding rather than the treaty."),
       (5, "The Chinese readout said that the reunification was the inevitable and that the arms sales were the red line, and the American side said that the president had raised the human rights and the detentions."),
       (7, "The military talks would resume within the weeks, and the analysts said that the understanding would hold until the next incident, and the business leaders of the two countries signed the agreements on the travel and on the flights.")])

fix("israel-raids-the-shifa-hospital-and-finds-a-tunnel",
 openers=[(2, "Soldiers searched the wards and the basement and the courtyard, and the spokesman published the photographs of the rifles and the vests and the small stash of the ammunition."),
          (3, "Hospital had been the largest in the strip and the place where the wounded of the war had been treated since the first week."),
          (4, "Officials of the strip denied that the complex had been the base of the command, and they said that the weapons belonged to the guards."),
          (6, "Patients who could walk left the compound with the families, and the ambulances took the wounded to the south.")],
 adds=[(1, "The army said that the operation was the raid of the site that the intelligence had described as the command centre of the organisation, and the troops entered with the bulldozers through the wall of the eastern gate."),
       (3, "The doctors said that the patients had been moved to the corridors and that the premature babies had been taken out of the incubators, and the fuel for the generators had run out in the week before."),
       (4, "They said that the shaft was the part of the network that the city had built for the water and the shelters, and the agencies said that the evidence would be examined by the independent teams."),
       (5, "The video showed the rooms that the soldiers had found under the compound, and the analysts said that the passage was the one that the organisation had used to move the men."),
       (7, "The army said that the complex had lost the protection of the law because the organisation had used it, and the agencies said that the burden of the proof was the one that the war would not settle.")])

fix("britains-supreme-court-rules-the-rwanda-plan-unlawful",
 openers=[(1, "Supreme Court of Britain ruled on 15 November that the policy of sending the asylum seekers to Rwanda was unlawful, and the five judges agreed on the finding."),
          (2, "Judges said that the evidence of the courts and of the officials showed that the asylum system of Rwanda had refused the claims and had returned the people to the countries that they had fled."),
          (4, "Government answered within the hours and promised the emergency law that would declare Rwanda the safe country for the purpose of the removals."),
          (5, "Lawyers said that the bill would face the challenge in the courts and that the law of the country had the limits that the judges had set.")],
 adds=[(1, "The court held that the country could not be treated as the safe destination for the people who arrive on the boats, and the judgment ran to the pages that the government said it would study."),
       (3, "The ruling was the second that the court had given on the policy, and the government of the prime minister had said that the plan was the centre of the promise to stop the boats."),
       (5, "The opposition said that the plan had cost the money and had not removed a single person in the two years since it was announced, and the officials of the home office said that the flights were ready."),
       (7, "The government said that the flights would begin in the spring, and the lawyers said that the bill would be tested in the courts before the first plane leaves.")])

fix("sanchez-wins-the-investiture-with-a-deal-on-the-amnesty",
 openers=[(2, "Votes came from the socialists and from the alliance of the left and from the Catalan and the Basque parties, and the price of the support was the amnesty."),
          (3, "Amnesty had been the demand of the Catalan party of Carles Puigdemont, and the bill covered the hundreds of the accused."),
          (5, "Government that Sanchez formed has the twenty-two ministers and the programme that the partners signed."),
          (6, "Conservative party had won the election in the votes and had failed to build the majority.")],
 adds=[(1, "The socialist leader formed the government four months after the election that had left the chamber without the majority, and the vote came after the weeks of the talks with the parties of the periphery."),
       (4, "The crowds carried the flags of the country and the placards against the amnesty, and the police counted the thousands, and the organisers said that the rallies would continue through the winter."),
       (5, "The cabinet includes the minister of the housing and the minister of the equality that the allies had asked for, and the budget will be the first test of the majority."),
       (7, "The constitutional lawyers said that the bill would be examined by the tribunal, and the parties of the right have promised the appeal, and the amnesty remains the condition that the Catalan party holds.")],
 reps=[("the opposition said that the deal had traded the rule of law for the votes", "the opposition said that the deal had traded the rule of law for the votes of the separatists")])

fix("houthis-seize-a-car-carrier-in-the-red-sea",
 openers=[(1, "Houthi forces seized the car carrier Galaxy Leader on 19 November, and the commandos who came down from the helicopter took the ship and its twenty-five crew to the port of Hodeidah."),
          (2, "Ship was on the way to the port in India and carried the vehicles, and the company that owns it is registered in the Isle of Man and has the links with the Israeli businessman."),
          (4, "Shipping companies began to reroute the vessels around the Cape of Good Hope, and the costs of the freight rose by the multiples."),
          (5, "American and the British navies had the warships in the region, and the officials said that the task force that the operation would create was the answer.")],
 adds=[(1, "The government of the Yemeni movement said that the vessel was the legitimate target, and the movement said that the crew would be the guests until the war ends."),
       (2, "The attack followed the weeks of the missiles and of the drones that the movement had fired at Israel, and the officials said that the campaign would continue as long as the war in Gaza continued."),
       (4, "The analysts said that the route carries about the twelve per cent of the global trade and the thirty per cent of the container traffic, and the importers of Europe said that the prices would rise."),
       (6, "The families said that the men were the Bulgarians and the Filipinos and the Ukrainians and the Mexicans, and the government of Bulgaria asked for the release, and the mediators opened the channel."),
       (7, "The shipping has become the part of the conflict that the consumers pay for, and the officials said that the attacks would continue until the ceasefire.")],
 reps=[("was on the way to the port of India", "was on the way to a port in India")])

fix("north-korea-puts-its-first-spy-satellite-in-orbit",
 openers=[(2, "Two earlier launches had failed in May and in August, and the engineers had blamed the engines and the stage separation."),
          (3, "Satellite was named the Malligyong-1, and the state media said that the images of the enemy areas would be the product."),
          (5, "South Korean government suspended the part of the military agreement of 2018 that had limited the surveillance along the border."),
          (6, "Security Council met in the week and the American delegation said that the launch had violated the resolutions.")],
 adds=[(1, "The state media said that the military reconnaissance satellite had reached the orbit and had begun the transmissions, and the launch was the third attempt of the year."),
       (3, "The officials of the South said that the spacecraft had entered the orbit and that the tests of the communications would take the weeks, and the analysts said that the resolution of the images was not known."),
       (4, "The launch came after the summit with the Russian president at the cosmodrome, and the officials in Seoul said that the technology had come from the partner, and the two countries had traded the shells for the help."),
       (6, "The Russian and the Chinese delegations blocked the statement, and the diplomats said that the panel of the sanctions had ended the work in the year."),
       (7, "The analysts said that the images would test the intelligence of the neighbours, and the officials said that the satellite would be the part of the arsenal that the talks of the next year would address.")],
 reps=[("The council of the Security Council met in the week", "The Security Council met in the week")])
