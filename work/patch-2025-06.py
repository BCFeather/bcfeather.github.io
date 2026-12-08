#!/usr/bin/env python3
import os
R = "content/posts"
ADD = {
"a-historian-wins-the-polish-presidency-by-half-a-point": [
 (1, " The result was certified on the Monday after a count in 2,800 communes, and the losing candidate conceded at noon rather than waiting for the official tally."),
 (2, " He had built a museum in Gdansk devoted to the war and had spent four years documenting the communist security services, and his speeches were short and mostly historical."),
 (3, " The veto is absolute in the sense that it needs no majority to be sustained, and to override it a government needs three fifths of the lower house, which no coalition has held since 2015."),
 (4, " The candidate's own explanation was that his party had lost the countryside, where the previous government's transfers had been credited to the previous government."),
 (5, " The milestones cover the disciplinary chamber, the appointment of judges and the audits that the commission has to publish, and each one requires a presidential signature at some stage."),
 (6, " The finance ministry's auction on the Thursday after the vote sold 4 billion zloty of ten-year paper at a yield 3 basis points higher than its April sale."),
],
"trucks-hidden-inside-russia-launch-drones-at-four-air-bases": [
 (1, " The service published photographs of the containers and of a control room, and it said the operators had left Russia before the launches were timed to begin."),
 (2, " Four bases host the strategic bomber fleet, and the aircraft that carry cruise missiles are parked in open revetments that were designed for a threat from the west."),
 (3, " The damaged aircraft matter more than the destroyed ones, because a Tu-95 that needs a wing repaired is out of service for months and the fleet cannot be replaced."),
 (4, " Defending a country against drones launched from its own roads requires a police and counter-intelligence effort, and Russia has spent its resources on the front."),
 (5, " The exchange of strikes has been the pattern of the war since 2023, and each side has calibrated its targets to what the other has done in the previous week."),
 (6, " The aircraft that were hit carry the nuclear triad's air leg, and the treaty that limits their deployment is the last arms control instrument between the two countries."),
],
"a-dreamliner-falls-into-a-medical-college-in-ahmedabad": [
 (1, " The weather was clear and the wind was light, and the tower's recordings show a normal clearance, which is what makes the initial climb the focus of the inquiry."),
 (2, " The flight had been sold as a direct service to Gatwick and had begun boarding at 11:00, and most of the passengers were connecting to British and Canadian destinations."),
 (3, " Its two groundings came from battery fires in 2013 and from a manufacturing flaw in 2020, and both were resolved with inspections that the fleet has since completed."),
 (4, " Indian investigators have asked for help from the American safety board and from Boeing, and the parties have agreed to publish a preliminary report within 30 days."),
 (5, " The airport handles 25 million passengers a year and its second runway was built in 2015 on land that the city had zoned for institutions."),
 (6, " The airline's fleet of 787s is 27 aircraft strong, and the route network that depends on them includes the London, Frankfurt and Sydney services."),
],
"a-twelve-country-travel-ban-reopens-a-familiar-list": [
 (1, " The order also suspends refugee admissions from the listed countries for 90 days, and it directs the consulates to apply the restrictions to family categories that earlier versions exempted."),
 (2, " Afghanistan and Iran have the largest numbers of pending applications, and the table shows overstay rates above 3 per cent for six of the twelve."),
 (3, " The narrowed version of 2018 covered seven countries and required a case-by-case waiver review, and the current text drops that requirement for the twelve."),
 (4, " American hospitals recruit nurses from the Philippines rather than from the listed countries, and the technology sector's dependence on Iranian and Sudanese graduates is smaller than its public argument suggests."),
 (5, " The first case is likely to come from a university or a church group, both of which have standing to sue over a visa refusal that affects their operations."),
 (6, " The state department's own data show 8.5 million pending visa applications at the end of 2024, and the ban adds a category of refusal that cannot be cleared by waiting."),
],
"a-public-break-between-the-president-and-his-former-adviser": [
 (1, " The quarrel had been building for two weeks, and the trigger was a provision in the bill that raised the debt ceiling by 4 trillion dollars without the cuts the adviser had promised."),
 (2, " The company's deliveries fell 13 per cent in the first quarter and its margins narrowed, and the political quarrel arrived at a moment when the car business was already under pressure."),
 (3, " The adviser's own numbers had been disputed by the budget office, which found that most of the claimed savings came from accounting changes and from contracts that had not been signed."),
 (4, " The capsule is the only American vehicle that can carry crews, and its certification is held by the space agency, which would have to approve any replacement."),
 (5, " The contracts include a 2.9 billion dollar launch services agreement and a 1.4 billion dollar satellite constellation, and both have performance clauses that a termination would trigger."),
 (6, " The board's silence through the week was noted by analysts, and the company's largest institutional holders asked for a statement on the chief executive's political activity."),
],
"the-national-guard-arrives-in-los-angeles-after-ice-raids": [
 (1, " The agency said 44 people had been detained in the three locations, and the mayor of the city said she had not been told in advance."),
 (2, " The federal building that was the focus of the crowd was closed on the Saturday, and the court that sits in it postponed its calendar for two days."),
 (3, " The state's governor activated the guard under a statute that allows him to support local authorities, and the federal deployment was announced the following morning."),
 (4, " The older law requires the president to issue a proclamation ordering the insurgents to disperse, which no administration has done since 1992."),
 (5, " The city's police commission reported 11 injured officers and 300 arrests on the busiest night, and the sheriff's department sent 200 deputies at the city's request."),
 (6, " The factories that were raided supply brands that have published supplier codes of conduct, and two of them suspended orders after the raids."),
],
"the-nuclear-watchdog-declares-iran-in-breach-for-the-first-time": [
 (1, " The resolution was drafted by Britain, France and Germany together with the United States, and the four said the finding was technical and left the door to talks open."),
 (2, " Iran has said the particles came from equipment that had been used for other purposes, and it has not produced the maintenance records that the agency asked for in 2023."),
 (3, " The new site would be the third enrichment facility after Natanz and Fordow, and the announcement was the first official acknowledgment of one since 2021."),
 (4, " The Security Council's previous sanctions were lifted under the 2015 agreement, and reimposing them would require a vote that Russia and China can veto."),
 (5, " The agency's director general had warned in May that the inspectors had not been able to verify the stockpile for two years, and the vote made that warning formal."),
 (6, " The agency's cameras at Natanz have been recording without transmission since 2021, and the tapes have not been read, which is the gap that the resolution describes."),
],
"the-army-turns-two-hundred-and-fifty-with-a-parade-in-the-rain": [
 (1, " The army's chief of staff said the date had been fixed by the service's own calendar and that the coincidence with the birthday had been noted rather than sought."),
 (2, " The eight-wheeled vehicles that were included had been designed for the anniversary and had not been fielded with units, which the army described as a preview."),
 (3, " The city's share was 8 million dollars for police and transit, and the District's council approved it in a supplemental budget two weeks before the event."),
 (4, " The army's own history office ran a programme of 40 events through the year, from a re-enactment at Yorktown to a conference on the integration of 1948."),
 (5, " The anniversary is the service's 250th, counted from the Continental Congress's resolution of 14 June 1775, and no other service has a founding date of comparable clarity."),
 (6, " The weather service recorded 1.2 inches of rain during the parade, and the aircraft that were scheduled to fly were cancelled at noon."),
],
"a-ukrainian-diver-claims-to-have-hit-the-kerch-bridge": [
 (1, " The service's account puts the charge on two piers and describes a route of 400 kilometres by boat, and it says the operation took four months to prepare."),
 (2, " The 2023 attack used two surface drones and damaged a road span, and the repairs that followed included a new deck section and a barrier."),
 (3, " The charges would have to be placed within a few metres of a pier's base to matter, and that requires diving in water that the Russian navy patrols at night."),
 (4, " The bridge's traffic includes fuel and ammunition for the southern front, and its closure forces a detour of 300 kilometres through the occupied south."),
 (5, " The structure is 19 kilometres long and has four piers in the shipping channel, and the imagery that both sides released shows the road surface intact."),
 (6, " Russia's domestic audience has been told that the bridge is protected, and the second explosion in two years tests that claim whatever the damage."),
],
"oil-gives-back-the-war-premium-in-two-sessions": [
 (1, " The move began on 13 June, when Israel's first strikes took Brent from 69 to 78 dollars in a session, and it accelerated through the following week."),
 (2, " The Brent prompt spread widened to 3 dollars in the third week of June, and the six-month spread stayed near zero, which is the shape of a market that expects a temporary disruption."),
 (3, " The strait carries 20 million barrels a day, a fifth of global consumption, and the insurance market's response was the first place where the risk appeared."),
 (4, " Iran's exports go mostly to China through a fleet of tankers that operate outside the major insurance markets, and that arrangement survived the war unchanged."),
 (5, " Diesel's rise was driven by the same fear, and it recovered faster than crude because the refinery outages that the market feared did not happen."),
 (6, " The forward curve ended June in backwardation of 1.5 dollars, which is a market that expects the physical balance to tighten rather than to loosen."),
],
"a-ninety-minute-call-puts-the-tariff-talks-back-on-schedule": [
 (1, " The American readout was shorter and mentioned the call's length without the invitation, and it said the two discussed the agreement that had been reached in Geneva."),
 (2, " The framework's 90 days run from 12 August, which is the deadline that both sides had set in May and that the call restored."),
 (3, " The export controls on design software matter to three American companies, and the rare earth licences matter to the motor industry's magnet supply."),
 (4, " China's licensing had slowed deliveries since 4 April, when the government added seven elements to its control list and required end-user certificates for magnets."),
 (5, " The last state visit by an American president was in November 2017, and the protocol for one takes about six months of preparation."),
 (6, " The trade data for May showed the front-loading had ended, and the container rates from Shanghai to Los Angeles fell for a third week."),
],
"a-washington-accord-puts-rwandan-troops-on-a-timetable": [
 (1, " The signing took place at the state department on the Friday morning, and the Qatari foreign minister signed as a witness after eight months of mediation in Doha."),
 (2, " The verification mission is to be drawn from the African Union and financed by the United States, and it has no troops of its own."),
 (3, " The experts' reports have documented Rwandan units at Goma since January 2024, and the government in Kigali has described them as advisers."),
 (4, " The border had been closed since February, and the reopening is the measure that the business community in Goma asked for first."),
 (5, " The convoys that carry food into the city have been blocked by the fighting, and the price of maize flour in Goma has doubled since January."),
 (6, " The accord's annex is 14 pages and it was not published, which the mediators said was to protect the disarming fighters and their families."),
],
}
MISS = []
for slug, items in ADD.items():
    p = None
    for n in sorted(os.listdir(R)):
        if n.endswith("-" + slug + ".md"):
            p = os.path.join(R, n)
    if not p:
        MISS.append(slug)
        continue
    t = open(p).read()
    head, sep, body = t.partition("\n---\n")
    paras = body.strip().split("\n\n")
    for idx, s in items:
        if idx > len(paras):
            MISS.append((slug, idx))
            continue
        paras[idx-1] = paras[idx-1].rstrip() + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    print("%-56s %4d" % (slug[:56], len(" ".join(paras).split())))
print("miss:", MISS)
