#!/usr/bin/env python3
import os
R = "content/posts"
ADD = {
"merz-is-elected-chancellor-with-a-narrow-first-ballot": [
 (2, " The three absent votes came from the Christian Social wing in Bavaria and from two eastern districts, and the leadership said it would interview both before the summer."),
 (4, " The administrative guidance is being drafted by the interior ministry, and the states that border Austria and Poland have said they will not implement refusals without a federal law."),
 (6, " The defence budget line is the one that European capitals read as a promise, and the promise is 3.5 per cent of output by 2029 against 2.1 per cent now."),
 (1, " The chamber has 630 seats and the coalition's 328 give it a working majority of five, which is thin enough that a single defection can defeat a budget article."),
 (3, " The 500-billion-euro fund is outside the regular budget and is to be spent over 12 years on rail, bridges, grids and schools, with 100 billion earmarked for the states."),
 (5, " Tax relief for companies is phased over four years and starts with a two-point cut in the corporate rate, which the finance ministry has costed at 12 billion euros a year."),
],
"a-british-american-deal-keeps-the-tariff-and-trades-the-quota": [
 (1, " The two governments described the agreement as a framework, and the sections that require legislation in Britain will be brought before parliament in the autumn."),
 (2, " The quota covers vehicles built in Britain and it excludes the electric models that the American market has been buying, which is a limit the industry noted within hours."),
 (4, " The American side gets access for its agriculture and a precedent for negotiating with others, and the British side gets a tariff rate that its competitors in Japan and Korea do not have."),
 (5, " The steel duty was the subject of a British request in April and it remains, which is why the producers in Port Talbot and Scunthorpe still face the American price advantage that their competitors enjoy."),
 (6, " The government's critics on the right said the deal conceded standards and its critics on the left said it conceded sovereignty, which is the pattern that every British trade agreement produces."),
 (3, " Whisky was the easiest item: the duty was 10 per cent and its removal returns the industry to the position it held before April, when its American sales were 1.2 billion dollars a year."),
],
"india-strikes-nine-sites-in-pakistan-and-both-armies-answer": [
 (1, " The sites included what India described as a camp at Muridke and a facility near Bahawalpur, and the Pakistani military said the aircraft had been detected and intercepted before they released their weapons."),
 (2, " Independent analysts who examined the imagery on the second day found craters near civilian buildings in two locations, and neither government has invited inspectors."),
 (3, " The line of control runs for 740 kilometres and the villages along it are within artillery range on both sides, which is why the exchanges produced civilian casualties within hours."),
 (4, " The American secretary of state spoke to both foreign ministers on the first evening and the Saudi and Emirati governments offered their good offices, and the offer was accepted on one side and noted on the other."),
 (5, " Pakistan's agriculture depends on the western rivers for about 90 per cent of its irrigation, and its government has said the suspension is an act of war in everything but name."),
 (6, " Insurance rates for shipping through the Arabian Sea rose for a week and then fell, which is the market's way of saying that the risk of a wider war had been priced and then discounted."),
],
"a-gulf-tour-brings-arms-a-lifted-sanctions-and-a-jumbo-jet": [
 (1, " The visit began in Riyadh on 13 May and ended in Abu Dhabi on 16 May, and the stops were chosen by the size of the cheques rather than by the alliance's history."),
 (2, " The package includes 132 aircraft, a Terminal High Altitude Area Defense battery and a programme to co-produce munitions in the kingdom, and the deliveries run to 2035."),
 (4, " The aircraft would have to be stripped of its communications equipment and refitted at a cost estimated at several hundred million dollars, and the air force has said it has no requirement for a third presidential aircraft."),
 (5, " The rules that were withdrawn had required licences for chips above a certain performance threshold, and the replacement relies on assurances that the receiving government will not pass them on."),
 (6, " The relationship's stability now depends on a single person's preferences, which is the risk that every capital in the region has learned to hedge against with purchases and with silence."),
 (3, " The Syrian government's first act after the licences was to sign a contract with a Gulf company for electricity generation, and the treasury's general licence covers that transaction."),
],
"a-former-president-discloses-prostate-cancer-that-has-spread": [
 (1, " The statement was issued by a spokesperson and it did not say when the diagnosis was made, which is the detail that would indicate how long the disease has been under observation."),
 (2, " Grade group 5 tumours are the ones in which the Gleason pattern 5 makes up more than half the sample, and they account for about a fifth of new diagnoses in men over 70."),
 (3, " The combination that trials supported adds either abiraterone or docetaxel to the hormone therapy, and the survival gain in the trials was between 10 and 17 months in the metastatic setting."),
 (4, " Screening's defenders point to a 20 per cent reduction in deaths in the European trial, and its critics point to the 48 men who had to be diagnosed to prevent one death."),
 (4, " Family history doubles the risk, and the guidelines that emerged from the argument now recommend a shared decision at 45 for men with a first-degree relative who had the disease."),
 (6, " The grade also decides whether genetic testing is offered, because a Gleason 9 tumour raises the chance of a BRCA2 or HOXB13 variant that would matter for the patient's children."),
],
"a-pandemic-agreement-is-adopted-with-its-annex-still-open": [
 (1, " The vote was 124 in favour with none against, and the delegations that abstained said the text had been settled in small rooms and presented to them as a finished document."),
 (2, " Manufacturers accepted the reserve because the alternative was a waiver of intellectual property rules, which the industry has fought since 2020 and which a group of countries still demands."),
 (3, " The system's design borrows from the influenza framework, in which manufacturers give a share of production to the organization in exchange for access to the strain libraries."),
 (4, " Reporting is the mechanism, and the organization's secretariat will publish the national plans, which is how the agreement's obligations become visible to other governments."),
 (5, " The financing gap is about 11 billion dollars a year for surveillance and preparedness, and the agreement repeats a commitment to fill it without saying who pays."),
 (6, " The next test is the annex vote in 2026, and the countries that blocked a binding benefit-sharing clause will arrive at it with the same arguments and a weaker hand."),
],
"two-embassy-staff-are-shot-outside-an-event-in-washington": [
 (6, " The two governments have disagreed about the war for 18 months, and on this evening both used the same word for the shooting, which was terrorism."),
 (2, " The embassy had rented the museum's hall for a lecture series on Jewish communities, and the guest list included staff from three other embassies and a reporter from a Washington paper."),
 (3, " The man's social media accounts, reviewed by police, contained references to the war and to a political organisation that the treasury designated in 2024."),
 (4, " The museum's own security had been increased after a firebombing at a synagogue in the city in 2023, and the guards on duty were unarmed."),
 (5, " The city's Jewish federation said it had received 14 threats in the previous month, and its director described the shooting as the event the community had been preparing for."),
 (1, " The reception had been scheduled for 19:00 and the shooting began at about 21:15, when guests were leaving through the courtyard on the museum's east side."),
],
"harvard-loses-the-right-to-enrol-foreign-students-and-gets-it-back": [
 (1, " The letter gave the university 72 hours to transfer its students to another institution, a timetable that no university could meet and that was the reason the judge acted quickly."),
 (2, " The records request had been pending since April, and the university's lawyers argued that handing over disciplinary files would expose students to retaliation for speech."),
 (3, " The cost to the university is about 600 million dollars a year in tuition, and the faculty's research depends on graduate students who are paid from federal grants that require them."),
 (4, " The letters cite the same statutory provision, which allows the government to withdraw federal funds from institutions that fail to protect civil rights, and none of the earlier actions had reached enrolment."),
 (5, " The sector's margin on international students is the surplus that subsidises domestic financial aid, which is why the enrolment question is a budget question for the universities that were not named."),
 (6, " The university's international office moved its advising sessions online and told students not to leave the country, and the advice was repeated on the following two days."),
],
"a-record-night-of-drones-and-missiles-falls-on-kyiv": [
 (1, " The interior ministry said the dead included a 12-year-old boy and a family of four in a district on the left bank, and 60 people were injured."),
 (2, " The air force's figures give a ratio of about seven drones to one missile, and that ratio has moved upward through the year as the supply of interceptors has tightened."),
 (3, " The metro entrance that was hit is 200 metres from a hospital, and the blast wave broke windows in the ward that treats burns."),
 (4, " The talks had produced a formula for exchanging 1,000 prisoners in three groups, and the first group of 390 returned on 23 May, a day before the attack."),
 (5, " The exchanges are the only channel in which the two governments speak to each other directly, and the mediators are the ones who keep the channel open."),
 (6, " European governments have pledged to fund the interceptors and the deliveries have arrived in batches, and the arithmetic of a 367-target night is what the pledges are measured against."),
],
"aid-sites-open-inside-gaza-under-armed-guard": [
 (1, " The foundation is registered in the United States and its funding has not been disclosed, and its security contractor is a company that has recruited staff from three countries."),
 (2, " The agencies' refusal was formal: the humanitarian coordinator told the security council that the sites were a substitute for a system that had worked for decades."),
 (3, " The comparison with the ceasefire period is the one that aid officials make, because the trucks then entered through two crossings and reached the southern districts within a day."),
 (4, " The injuries were concentrated at the first site on the first two mornings, and the foundation said it had changed its entry procedure after the second."),
 (5, " The crossings at Rafah and Kerem Shalom have been closed or restricted since March, and the fuel that pumps water and runs the desalination plants is the first thing that runs out."),
 (6, " The foundation's model is the one that the Israeli government has described as the alternative to the agencies, and the agencies' removal from the strip is its stated purpose."),
],
"a-trade-court-blocks-the-tariffs-and-an-appeal-keeps-them": [
 (1, " The judges gave the government 10 days to stop collecting the duties and to publish the procedure for refunds, and the clock stopped when the stay was issued."),
 (2, " The refund estimate is the importers' own, and it covers the duties paid since February on goods that entered under the emergency programme rather than under the older statutes."),
 (3, " The appeals court's stay is administrative and it lasts until the appeal is heard, which the court scheduled for the autumn, and the duties continue in the meantime."),
 (4, " The statute was written in 1977 to freeze assets during a hostage crisis, and its text refers to transactions involving property in which a foreign country has an interest."),
 (5, " Companies have responded by holding inventory in bonded warehouses and by pricing contracts with a tariff clause, and the practice has spread from importers to their customers."),
 (6, " The European Union's trade commissioner said the talks would continue and that the ruling showed the programme's fragility, and the Chinese truce's 90-day clock was unaffected."),
],
"steel-and-aluminium-tariffs-double-to-fifty-per-cent": [
 (1, " The proclamation was signed on 30 May and the higher rate applied to goods entered on or after 4 June, which gave importers four days to clear their orders."),
 (2, " The derivatives list runs to 400 product categories and it includes the steel frames that hold solar panels, which the solar industry buys in Canada."),
 (3, " The Canadian government's response was a consultation on counter-tariffs worth 12 billion dollars, and the provinces asked for the money to go to the affected mills."),
 (4, " The American mills that buy slab abroad reported a different arithmetic, because their input cost rose faster than their selling price."),
 (5, " Construction's steel intensity has fallen for a decade as engineered timber has taken share, and the buildings that remain steel-framed are the ones that cannot be built otherwise."),
 (6, " The national security statute requires a report to Congress every year and it permits the president to act without a finding of injury, which is why the duty survived the court's ruling."),
],
}
MISS = []
for slug, items in ADD.items():
    p = None
    for n in sorted(os.listdir(R)):
        if n.endswith("-" + slug + ".md"): p = os.path.join(R, n)
    if not p: MISS.append(slug); continue
    t = open(p).read(); head, sep, body = t.partition("\n---\n")
    paras = body.strip().split("\n\n")
    for idx, s in items:
        if idx > len(paras): MISS.append((slug, idx)); continue
        paras[idx-1] = paras[idx-1].rstrip() + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    print("%-58s %4d paras=%d" % (slug[:58], len(" ".join(paras).split()), len(paras)))
print("miss:", MISS)
