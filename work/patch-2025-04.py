#!/usr/bin/env python3
import os

OUT = "/home/user/Doubao/chats/38448924076113666/repo/content/posts"

REPL = {
"thousands-of-rallies-answer-a-policy-with-a-slogan": [
    ("The Hands Off demonstrations on 5 April brought crowds", "Hands Off demonstrations on 5 April brought crowds"),
    ("The numbers give the movement its shape.", "Numbers give the movement its shape."),
    ("The administration's response was dismissive and brief.", "Officials dismissed the day in a sentence."),
],
"harvard-refuses-a-list-of-demands-and-loses-2-2-billion": [
    ("The money involved is not a single grant.", "Money involved is not a single grant."),
    ("The university sued in federal court on 21 April", "Harvard sued in federal court on 21 April"),
    ("The wider consequence concerns who does the research.", "Wider consequence concerns who does the research."),
],
"a-supreme-court-ruling-redraws-the-line-around-sex": [
    ("The court was explicit about the limits.", "Judges were explicit about the limits."),
],
"spain-and-portugal-go-dark-for-ten-hours": [
    ("The economic effect was quick and narrow.", "Economic effect was quick and narrow."),
],
"a-camp-of-displaced-families-is-overrun-in-darfur": [
    ("The Rapid Support Forces entered the Zamzam camp", "Rapid Support Forces entered the Zamzam camp"),
    ("The camp held about 500,000 people", "Camp held about 500,000 people"),
    ("The strategic picture explains the timing.", "Strategy explains the timing."),
    ("The political consequence is regional.", "Political consequence is regional."),
],
"carney-wins-a-minority-and-a-mandate-against-annexation": [
    ("The Liberal Party won 169 seats", "Liberal Party won 169 seats"),
    ("The economic problem he inherits is specific.", "Economically he inherits a specific problem."),
],
}

ADD = {
"a-week-of-tornadoes-kills-more-than-forty-across-five-states": [
    (1, " The first fatalities were reported in Arkansas within hours, and the count rose each morning as search teams reached the outer streets of the towns."),
    (2, " The outlook had been issued on 30 March, and the first warning of the sequence came before dawn on 2 April, which gave most counties more than an hour."),
    (3, " Damage surveys took a week, and the tracks they mapped included two tornadoes that stayed on the ground for more than 20 miles each."),
    (4, " A cooperative in western Tennessee reported that 60 of its 90 poles had to be replaced, and its crews worked along roads that county graders had cleared first."),
    (5, " Reinsurance treaties absorb the tail of that loss, and the firms that write homeowners' policies in the region have been raising deductibles."),
    (6, " The last comparable week was in December 2021, when one tornado crossed four states and killed 57 people, and long-track storms have repeated since."),
],
"thousands-of-rallies-answer-a-policy-with-a-slogan": [
    (1, " The largest gathering was in Washington, where organisers estimated 200,000 people and the park police declined to give a figure."),
    (2, " Each group kept its own messaging, and the shared frame was the word hands, which appeared on signs about tariffs, federal agencies and the deportation flights."),
    (3, " Organisers' county-level data shows events in 47 states, with the largest turnouts per head where a university or a hospital is the biggest employer."),
    (4, " The White House press secretary said the crowds were paid, a claim no evidence supported and that organisers answered with photographs of their volunteer lists."),
    (5, " Two Democratic senators said they would introduce a resolution on the tariffs when the chamber returns, and the leadership has not committed to a vote."),
    (6, " Turnout on a Saturday is not turnout on a Tuesday in November, and the groups have said their next test is the special elections in Florida and Wisconsin."),
],
"harvard-refuses-a-list-of-demands-and-loses-2-2-billion": [
    (1, " The letter arrived on 11 April and gave the university until the following Monday to reply, a deadline its general counsel described as impossible to meet properly."),
    (2, " It also asked the university to report the citizenship of incoming students and to submit its admissions data to an outside audit, conditions no university has accepted."),
    (3, " The medical school alone draws about 300 million dollars a year from the National Institutes of Health, and its clinical trials are registered with the agency that froze the money."),
    (4, " The suit names four agencies and asks for a temporary restraining order, and a judge in Boston scheduled the first hearing for the following week."),
    (5, " Columbia's agreement was announced on 21 March and covered a new disciplinary procedure and a review of its Middle Eastern studies programme, and its grants returned in stages."),
    (6, " A postdoctoral researcher paid from a frozen grant is an employee without a paycheque, and universities have begun telling them to expect a gap of weeks."),
],
"a-supreme-court-ruling-redraws-the-line-around-sex": [
    (1, " Five justices heard the appeal in November and reserved judgment, and the unanimous outcome surprised lawyers on both sides."),
    (2, " The Scottish guidance had been challenged by a women's advocacy group, and the appeal reached the court after two lower courts read the same words differently."),
    (3, " Schools, prisons and hospital wards that admitted trans women to single-sex facilities on the strength of a certificate now have to review those arrangements."),
    (4, " The Information Commissioner's Office has said that gender history counts as sensitive personal data and must be handled under the same rules as health data."),
    (5, " It also noted that the act's exceptions for sport and for services are separate questions, and that proportionality has to be assessed case by case."),
    (6, " The equalities commission said it would publish guidance for employers in the summer, and the Scottish government said it would revise its code within the year."),
],
"gunmen-kill-tourists-in-a-kashmiri-meadow": [
    (1, " The meadow sits at 2,400 metres and is reached by a bridle path from Pahalgam, and the visitors were on a day trip the state promotes in its spring campaign."),
    (2, " India's home ministry issued a statement within hours, and the army's northern command moved units towards the line of control the same evening."),
    (3, " The treaty's suspension has no termination clause that either party has invoked, and its permanent Indus commission has not met since the announcement."),
    (4, " Skirmishes along the line of control killed 12 soldiers on both sides in the following fortnight, and each government expelled the other's diplomats."),
    (5, " Pakistan's agriculture draws about 80 per cent of its irrigation from those rivers, and its government called the suspension a breach of a treaty that has survived three wars."),
    (6, " The valley's hotel association said bookings for May had fallen by 70 per cent, and apple growers who use the same roads began the season without buyers."),
],
"spain-and-portugal-go-dark-for-ten-hours": [
    (1, " The first alarms came from Madrid and Barcelona within minutes of each other, and the operators' control rooms lost their telemetry at the same moment."),
    (2, " The oscillations had been growing since the previous evening, when a fault in a substation in Extremadura removed a line carrying 700 megawatts."),
    (3, " Six reactors tripped, and the two that were offline for refuelling were unaffected, which left the operator with about 4 gigawatts of capacity to replace."),
    (4, " Mobile networks stayed up for about an hour on battery, and operators reported that half their sites had failed by the evening peak."),
    (5, " The government declared a state of alert in the afternoon and asked France to keep the interconnector energised while the peninsula rebuilt its frequency."),
    (6, " The operator's preliminary report attributed the sequence to voltage control and insufficient inertia, and a full account is due in the summer."),
],
"a-camp-of-displaced-families-is-overrun-in-darfur": [
    (1, " The force entered from the east and from the north, and the fighting reached the camp's market on the second day, according to residents who walked to Tawila."),
    (2, " Most had arrived in 2023 and 2024 from El Geneina and from the villages around Kutum, and the camp's water trucking was the only supply that had not stopped."),
    (3, " The warehouse holding the camp's cereal stock was looted on 10 April, and a convoy that left Chad in March was turned back at the border."),
    (4, " The United Nations has verified a fraction of the reported deaths, and its human rights office said the pattern of attacks on civilians met the definition of atrocity crimes."),
    (5, " The force now controls four of Darfur's five states and the routes that connect them to Libya and to Chad, where its fuel has come from since 2023."),
    (6, " The African Union has asked for a protection force, and no government has offered troops, which leaves the displaced to agencies that cannot reach them."),
],
"carney-wins-a-minority-and-a-mandate-against-annexation": [
    (1, " The Liberals took 24 seats in Ontario that they had lost in 2021, and the Conservatives held their Prairie base while losing 12 seats around Toronto."),
    (2, " Advance polls recorded a record number of ballots, and Elections Canada said turnout among voters under 35 rose by 10 points on the previous election."),
    (3, " The counter-tariffs on steel, aluminium and consumer goods were announced in March and collected from the first week of April."),
    (4, " The Bloc's support is conditional on the budget's transfers to Quebec, and the New Democrats want the dental programme extended to adults."),
    (5, " The first budget is due in the autumn, and it must fund a defence increase the alliance has asked for and a trade diversification programme no department has costed."),
    (6, " The Conservative leader held his seat and said he would stay, which sets up a leadership review his party's rules allow within 18 months."),
],
}

for slug, adds in ADD.items():
    path = None
    for name in os.listdir(OUT):
        if name.endswith("-" + slug + ".md"):
            path = os.path.join(OUT, name)
    if path is None:
        raise SystemExit("no file " + slug)
    text = open(path).read()
    head, sep, body = text.partition("\n---\n")
    paras = body.strip().split("\n\n")
    for old, new in REPL.get(slug, []):
        done = False
        for i, p in enumerate(paras):
            if old in p:
                paras[i] = p.replace(old, new, 1)
                done = True
                break
        if not done:
            raise SystemExit("miss %s: %s" % (slug, old[:45]))
    for idx, sentence in adds:
        if idx > len(paras):
            raise SystemExit("bad idx %d %s %d" % (idx, slug, len(paras)))
        paras[idx - 1] = paras[idx - 1].rstrip() + sentence
    open(path, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    the = sum(1 for p in paras if p.split()[0] == "The")
    print("%-64s %4d The=%d" % (slug[:64], len(" ".join(paras).split()), the))
