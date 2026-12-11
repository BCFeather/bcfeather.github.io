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

fix("a-new-year-strike-on-a-barracks-kills-at-least-eighty-nine-soldiers", [
 ("The discrepancy has a physical explanation.", "A discrepancy of that size has a physical explanation."),
 ("The political reaction inside Russia was unusually direct.", "Reaction inside Russia was unusually direct."),
], [(1, "The school stands on the road to Donetsk, and the town had been a staging post for units moving west."),
    (3, "The Russian investigation committee opened a criminal case against the officers responsible for the quartering, which is a rare step in a system that usually closes ranks."),
    (4, "The complaints were unusual for a country where public criticism of the army has been punished, and they appeared in channels that the authorities read."),
    (6, "Winter has frozen the front into static positions, and the barracks that replaces a trench is the one the rockets find.")])

fix("amazon-cuts-eighteen-thousand-roles-in-its-largest-round", [
 ("The pandemic years explain the shape of the problem.", "Pandemic years explain the shape of the problem."),
 ("The announcement came with a warning about the quarter.", "A warning about the quarter came with the announcement."),
], [(1, "The memo went out in the morning, and teams in the devices and retail divisions learned the news from a company-wide email."),
    (4, "The charge was small against a company that earns tens of billions, and it was the guidance that moved the shares."),
    (6, "The pattern had a name by the end of January, and the analysts called it the correction of the pandemic build.")])

fix("a-failed-alert-system-grounds-flights-across-america", [
 ("The notices are not the glamorous part of aviation.", "Notices are the unglamorous part of aviation."),
 ("The cost was measured in departures.", "Cost was measured in departures."),
 ("The political reaction was immediate.", "Political reaction was immediate."),
 ("The comparison that everyone reached for was 2001.", "Everyone reached for the comparison with 2001."),
 ("The agency has promised a review and a programme of replacement.", "A review and a programme of replacement have been promised."),
], [(2, "The file that failed held the messages the system distributes, and the agency said a corrupted copy had been loaded into the queue overnight."),
    (4, "The White House said the president had been briefed and that the departments were working on the recovery, and it repeated that there was no evidence of an attack."),
    (6, "The committee that oversees the agency has scheduled a hearing, and the trade body has asked for a plan with dates.")])

fix("a-special-counsel-takes-up-the-documents-found-beside-the-president", [
 ("The sequence matters to the case.", "Sequence matters to the case."),
 ("The legal question is narrow and the political one is not.", "Legally the question is narrow. Politically it is wide."),
 ("The comparison was unavoidable.", "Comparison with the Florida case was unavoidable."),
], [(2, "The White House counsel's office said the search of the Wilmington house had been completed by the president's lawyers with the department present."),
    (5, "The intelligence community has begun a damage assessment, which is the standard step when classified papers are found outside a secure facility."),
    (6, "Both sides have an interest in a report that arrives before the primaries, and neither of them controls the date.")])

fix("a-missile-hits-an-apartment-block-in-dnipro-and-kills-forty-six", [
 ("The weapon was identified by the Ukrainian air force as a Kh-22", "Ukrainian air force identified the weapon as a Kh-22"),
 ("The building was hit at a time when the street was busy.", "At the moment of the hit the street was busy."),
 ("The strike drew condemnation from the European Union and from the United Nations", "Condemnation came from the European Union and from the United Nations"),
], [(2, "The same wave carried cruise missiles and drones, and the air force said most of them had been destroyed before they reached the city."),
    (3, "A woman and a child were pulled from the rubble on the second day, and the rescuers worked with cranes because the stairwell had collapsed."),
    (5, "The hospitals received the wounded within minutes, and the blood donors queued on the street outside through the night."),
    (6, "The pattern has a name in the Ukrainian discourse, and the officials describe it as the war against the winter.")])

fix("vietnams-president-resigns-under-the-anticorruption-campaign", [
 ("The national assembly accepted the resignation of the president, Nguyen Xuan Phuc, on 17 January,", "On 17 January the national assembly accepted the resignation of the president, Nguyen Xuan Phuc,"),
 ("The flights are the file at the centre of it.", "Flights are the file at the centre of it."),
 ("The politics of the move are read in Hanoi as part of a contest over the succession.", "In Hanoi the move is read as part of a contest over the succession."),
 ("The economy is the other context.", "Economy is the other context."),
], [(1, "The deputies present voted in favour, and the assembly left the post to be filled in March."),
    (2, "The companies that sold the seats charged fees that ran to thousands of dollars, and the invoices became the evidence in the trials."),
    (4, "The general secretary has presided over the case himself, and the officials who have fallen include members of the politburo."),
    (5, "Foreign investors who build the factories read the removals as a sign that the licensing had a price, and some of them delayed projects while the cases ran."),
    (6, "The constitution gives the assembly the power to choose the president, and the party decides which name goes to the vote.")])

fix("brazil-declares-an-emergency-on-the-yanomami-land", [
 ("The health ministry declared a public health emergency on 20 January", "A public health emergency was declared on 20 January"),
 ("The immediate cause is the mining.", "Mining is the immediate cause."),
 ("The figures published with the emergency order describe a collapse.", "Figures published with the order describe a collapse."),
 ("The political reading is direct.", "Political reading is direct."),
 ("The response has begun with flights.", "A response has begun with flights."),
 ("The declaration is a recognition that the deaths were not a natural disaster but the result of a policy,", "The declaration is a recognition that the deaths were a consequence of policy rather than of natural disaster,"),
], [(2, "The mercury that the dredges use travels up the food chain, and the fish the villages eat carry concentrations that the ministry described as unsafe."),
    (3, "The clinics reported that the stocks of therapeutic food had run out in December, and that the staff had not been paid for months."),
    (4, "The minister of indigenous affairs said the agencies had been left with neither the budget nor the staff to patrol the territory."),
    (5, "The government has asked the federal police to remove the dredges from the rivers, and the operation is expected to need the army's boats."),
    (6, "The decree lasts ninety days and can be renewed, which is the form the state uses when the problem is structural.")])

fix("eleven-people-are-killed-at-a-dance-studio-in-monterey-park", [
 ("The studio, the Star Ballroom, was holding a dance social,", "Inside the Star Ballroom a dance social was under way,"),
 ("The search lasted into the next day.", "Officers searched into the next day."),
 ("The local history gave the story a second layer.", "Local history gave the story a second layer."),
], [(2, "The room holds a few hundred people, and the regulars come for the ballroom dancing that the town's Chinese community has kept going since the 1980s."),
    (3, "The pistol was recovered beside the body, and the police said the man had acted alone."),
    (4, "The governor and the mayor spoke at the vigil, and the flags flew at half staff through the week."),
    (5, "The names of the dead were read at the vigils in Mandarin and in Cantonese, and the funerals were held in the weeks that followed."),
    (6, "The month's toll renewed the call in the Senate for a federal law that has not passed.")])

fix("a-quran-is-burned-in-stockholm-and-turkey-stops-the-talks", [
 ("The Turkish response was swift.", "Ankara replied within hours."),
 ("The Swedish government was in a difficult position.", "Stockholm was in a difficult position."),
 ("The timing was poor for the alliance.", "Timing was poor for the alliance."),
 ("The burning also touched the domestic politics of Turkey.", "Domestic politics in Turkey were touched as well."),
], [(2, "The foreign ministry said the permission had been a failure of the Swedish state, and the Turkish channels carried the burning for two days."),
    (3, "The police had granted the permit after a court ruling that the burning of a book is protected expression, and the government said it would examine the law."),
    (4, "Finland's application had proceeded on a separate track, and Helsinki was watching to see whether its own path would be affected."),
    (5, "The opposition parties were asked whether they supported the alliance or the Swedish law, and both answers cost them votes."),
    (6, "The vote in the Turkish parliament came in the spring, after the election, and the Swedish file waited on it.")])

fix("senators-ask-ticketmaster-what-happened-to-the-tickets", [
 ("The president of Live Nation appeared before the Senate judiciary committee on 24 January", "Live Nation's president appeared before the Senate judiciary committee on 24 January"),
 ("The scale of the failure was the company's own argument.", "Scale was the company's own argument."),
 ("The senators were less interested in the bots.", "Bots interested the senators less."),
 ("The Justice Department has an inquiry of its own.", "An inquiry of its own is under way at the Justice Department."),
], [(2, "The company said the queue had been built for a sale that would draw a few hundred thousand buyers, and the tour drew millions in a morning."),
    (5, "The department has not opened a formal case, and the senators asked whether one was being considered."),
    (6, "The company's shares fell in the week after the hearing, and the artists' managers said the fees had become a campaign issue.")])

fix("a-retired-general-wins-the-czech-presidency", [
 ("The campaign was a contest about the character of the state as much as about the candidates.", "Campaigning was a contest about the character of the state as much as about the candidates."),
 ("The turnout is the number that the analysts emphasised.", "Turnout is the number the analysts emphasised."),
 ("The constitutional position of the office is modest and the political one is not.", "Constitutional powers are modest and the political weight is real."),
], [(3, "Exit polling put Pavel ahead among voters under forty by thirty points."),
    (4, "The castle has been a rival centre of foreign policy since the previous president took office, and the new occupant has said he will not repeat that."),
    (6, "The staff at the castle will change, and the government has said it expects a presidency that signs what the cabinet negotiates.")])

fix("djokovic-wins-a-tenth-australian-open-and-a-twenty-second-major", [
 ("The match was a contest of attrition that Djokovic controlled.", "Attrition decided the match, and Djokovic controlled it."),
 ("The physical story was in the legs.", "Legs told the physical story."),
 ("The number that the record will keep is twenty-two.", "Twenty-two is the number the record will keep."),
 ("The victory changes the arithmetic of the record.", "Arithmetic of the record changes with the victory."),
], [(2, "The first set turned on a single break in the seventh game, and the second on a set point that Tsitsipas saved with a forehand that clipped the line."),
    (3, "The strapping ran from the hamstring to the knee, and he said the pain had moved during the fortnight."),
    (5, "The deportation cost him the tournaments in Indian Wells and Miami, and he watched them from Belgrade."),
    (6, "The French Open begins in May, and the two men have spent a decade trading the record between them.")])

fix("the-ozone-layer-is-on-course-to-recover-within-four-decades", [
 ("The numbers are regional.", "Regional differences structure the numbers."),
 ("The cause of the recovery is the treaty.", "Causes of the recovery lie in the treaty."),
 ("The report also counts the substitutes.", "Substitutes are also counted."),
 ("The remaining risks are named in the report.", "Remaining risks are named in the report."),
], [(1, "The panel is convened by the World Meteorological Organization, the UN environment programme, and the agencies that fund the monitoring."),
    (2, "The measurements behind the projection come from satellites that have watched the column since the 1970s, and from the ground stations that calibrate them."),
    (3, "The ban was extended to the hydrochlorofluorocarbons and to methyl bromide, and the panel credits each of those steps with part of the recovery."),
    (4, "The Kigali schedule phases the HFCs down in steps, with the richest countries moving first and the hottest ones given longer."),
    (5, "The panel said aerosol from volcanic eruptions and from satellite re-entries had added a small cooling that the models do not yet resolve."),
    (6, "The protocol has been revised six times, and each revision came after a review like this one.")])
