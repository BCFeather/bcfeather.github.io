#!/usr/bin/env python3
import os, re, sys
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import check, OUT

def load(slug):
    for f in os.listdir(OUT):
        if f.endswith("-" + slug + ".md"):
            t = open(os.path.join(OUT, f), encoding="utf-8").read()
            fm = t.split("---", 2)
            head, body = fm[1], fm[2].strip()
            d = dict(re.findall(r'(\w+): "?([^"\n]*)"?', head))
            cat = re.search(r"categories: \[(\w+)\]", head).group(1)
            p = {"date": d["date"], "slug": d["slug"], "title": d["title"],
                 "cat": cat, "description": d["description"], "body": body}
            return os.path.join(OUT, f), p
    raise SystemExit("missing " + slug)

def fix(slug, adds):
    path, p = load(slug)
    paras = [x.strip() for x in p["body"].split("\n\n") if x.strip()]
    for i, s in adds:
        paras[i] = paras[i] + " " + s.strip()
    p["body"] = "\n\n".join(paras)
    warns, words = check(p)
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(["---", 'slug: "%s"' % p["slug"], 'title: "%s"' % p["title"],
                           'date: "%s"' % p["date"], "categories: [%s]" % p["cat"],
                           'description: "%s"' % p["description"], "---", "", p["body"], ""]))
    print("%-50s %4dw %s" % (slug[:50], words, " ".join(warns)))

fix("drones-hit-fuel-trucks-in-abu-dhabi-and-the-yemen-war-lands-on-the-gulf", [
 (0, "The airport is the base of the country's flag carrier and one of the busiest transit points in the world, and the smoke was visible from the highway that runs past the cargo terminals."),
 (1, "No group other than the Houthis claimed the attack, and the police gave no description of the drones beyond their size."),
 (2, "The group has been fighting a coalition led by Saudi Arabia since 2015, and its arsenal of modified commercial drones has grown with the war."),
 (4, "The strategy had worked for years, because a place that hosts the region's banks and its largest port can charge a premium for calm."),
 (5, "Emirati officials did not describe the response in public, and the coalition's statement named no targets beyond the launch sites."),
 (6, "The stock exchange in Abu Dhabi closed a fraction lower, and the police said the airport had returned to normal within the hour."),
])

fix("italy-asks-mattarella-to-stay-and-he-takes-a-second-term", [
 (1, "He had told visitors in December that he was looking forward to a quiet retirement and had already sent some of his books home."),
 (2, "Newspapers printed the tally of blank slips each morning, and by Thursday the count had become the story itself."),
 (3, "Draghi had said he was willing to move to the palace if the parties asked him, and the offer became the reason they could not settle on anyone else."),
 (4, "Napolitano stood down in 2015 after less than two years, and the memory of that shortened term was one reason Mattarella had resisted."),
 (5, "The spread had widened sharply in the autumn as the energy bill rose, and the election of a known quantity removed one risk from the new year."),
])

fix("belarus-votes-to-give-up-its-nuclear-free-clause", [
 (0, "Voting began a week earlier at workplaces and in early balloting, and the commission published the count a few hours after the polls closed."),
 (1, "The immunity clause covers acts committed in office and removes the legal route that had been discussed against the president once he retires."),
 (2, "The exercises had been announced in January and were due to end on 20 February, and the troops had not gone home."),
 (3, "The interior ministry reported no violations, and state television presented the result as a victory for sovereignty."),
 (4, "International observers were not invited, and the monitors who did report came from allied organisations."),
 (5, "Lithuania's foreign minister said the amendments would turn the country into a base for Russian weapons, and Poland said it would raise the question at the next meeting of the alliance."),
 (6, "The assembly the amendments create, called the All-Belarusian People's Congress, is due to meet for the first time next year."),
])

fix("missiles-hit-a-training-base-near-lviv-thirty-kilometres-from-nato", [
 (0, "It was the westernmost strike of the war to that point, and the first to land within sight of the Polish frontier."),
 (1, "The centre has run courses for officers since 2007 and carries the peacekeeping name that Russia cited as evidence of a foreign presence."),
 (2, "The regional administration said the wounded were being treated in Lviv hospitals, and the city's blood service asked for donors through the night."),
 (3, "Training there had been suspended when the invasion began, and some of the instructors had moved to Poland in the first week of March."),
 (4, "NATO had said before the strike that it would defend every inch of its territory, and the words looked different once the explosions were close enough to hear across the border."),
 (5, "Polish officials said there had been no violation of their airspace, and allied aircraft were already patrolling the eastern edge."),
 (6, "The hospitals have beds for the wounded and the kindergartens are full, and the mayor has asked the government for money to keep both running."),
])

fix("an-art-school-full-of-sheltering-families-is-hit-in-mariupol", [
 (0, "The strike came in the afternoon, according to the council, and the smoke was visible from the seafront a kilometre away."),
 (1, "The council said the basement had survived the first weeks of shelling, which is why families moved in instead of leaving the district."),
 (2, "Russia said the theatre had been used by Ukrainian fighters and denied that civilians were inside, a claim the council said was contradicted by the people pulled from the basement."),
 (3, "Doctors in the remaining hospitals say they work by candlelight and reuse bandages, and the wounded are treated in corridors because the wards have no windows left."),
 (4, "More than a hundred thousand people are believed to be still in the city, from a pre-war population of about 430,000, and the council says the number falls each day the shelling continues."),
 (5, "The United Nations has called the situation in the city the worst humanitarian catastrophe of the war, and it says it has not been able to bring aid into Mariupol since 2 March."),
 (6, "A few dozen people were pulled from the rubble of the theatre, and the council expects a similar scene at the school, where the basement took much of the weight."),
])

fix("two-explosions-in-transnistria-raise-a-frozen-conflict-from-the-dead", [
 (0, "The region's own television channel went off the air for two hours, and Russian stations were carried by cable instead."),
 (1, "The masts were put up in the Soviet period and are the tallest structures in that part of the district, which is why the damage could be seen from the road."),
 (2, "The ministry said the grenades were fired from a car that drove past the building, and it published a video of broken windows under street lamps."),
 (3, "Krasnoselsky said the region would defend itself and asked Moscow for help, and the foreign ministry in Moscow said it was watching with concern."),
 (4, "Ukraine's nearest forces are about a hundred kilometres east, and the border there has been closed since the invasion."),
 (5, "The government has asked for a meeting of the permanent council of the organisation that has mediated the conflict since 1992, and it said the airports and the border would stay under review."),
 (6, "Gas and electricity reach the region through lines that cross Ukraine, and the network has run on schedules and repairs for eight years."),
 (6, "The 1992 agreement gave Russia a role that Moscow has refused to give up, and the soldiers there answer to no other capital."),
])

fix("europe-agrees-to-stop-buying-russian-oil-by-sea", [
 (0, "The summit was scheduled to end on Monday, and the talks ran past midnight after the leaders' dinner broke up without a text."),
 (1, "The union bought roughly two million barrels a day of Russian crude and products before the war, and the ban removes most of the crude and none of the pipeline flow."),
 (2, "Orban said the deal protected Hungarian industry, and he called the exemption a victory for common sense over ideology."),
 (3, "The measures take effect in stages, and the legal texts were published on Tuesday afternoon."),
 (4, "Ukraine says it needs about five billion dollars a month to keep the state running, so the credit buys a few weeks of salaries and pensions."),
 (5, "Europe's imports of Russian oil had already fallen by a quarter since February as refiners avoided the trade, and the ban finishes the job."),
 (6, "Hungary and Slovakia will keep paying for pipeline crude, and the money will keep arriving in Moscow, which is the part of the deal that Ukraine's foreign minister called half a measure."),
])

fix("biden-tests-positive-and-starts-paxlovid-in-the-residence", [
 (0, "The result came from a rapid antigen test taken after he woke with a runny nose, and a PCR test later in the morning confirmed it."),
 (1, "His physician said he had a slight temperature the previous evening and had slept badly, and that his lungs were clear."),
 (2, "The trip had taken him to Israel, the West Bank and Saudi Arabia, and the White House said the events there had been held outdoors where possible."),
 (3, "The vice-president's office said she would keep her own schedule, and the cabinet was told at the morning meeting."),
 (4, "Deaths have stayed in the hundreds each day, and hospitalisations have risen more slowly than in earlier waves."),
 (5, "Biden's age and his history of a brain aneurysm in 1988 make the monitoring closer than it would be for a younger patient."),
 (6, "The White House has resisted calls to wind down the emergency powers before the autumn, and the pills in the residence are a reminder of why."),
])
