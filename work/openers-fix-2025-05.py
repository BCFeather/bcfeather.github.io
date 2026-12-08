#!/usr/bin/env python3
import os
R = "content/posts"
FIX = {
"merz-is-elected-chancellor-with-a-narrow-first-ballot": [
 ("The programme is the most expensive in years.", "Spending makes this the most expensive programme in years."),
 ("The first test arrives with the budget.", "A budget arrives as the first test."),
],
"a-british-american-deal-keeps-the-tariff-and-trades-the-quota": [
 ("The car quota is the largest single concession.", "Cars carry the largest single concession."),
 ("The economics of the deal are small and its politics are large.", "Economically the deal is small, and politically it is large."),
],
"a-gulf-tour-brings-arms-a-lifted-sanctions-and-a-jumbo-jet": [
 ("The Saudi package is the largest single arms sale ever announced.", "Saudi Arabia's package is the largest single arms sale ever announced."),
 ("The Qatari aircraft is the detail that travelled.", "A Qatari aircraft became the detail that travelled."),
],
"a-former-president-discloses-prostate-cancer-that-has-spread": [
 ("The disclosure has a public health dimension that the personal one overshadows.", "Public health gives the disclosure a dimension that the personal one overshadows."),
 ("The office said the president would continue to work", "Officials said the president would continue to work"),
],
"a-pandemic-agreement-is-adopted-with-its-annex-still-open": [
 ("The 20 per cent figure is the compromise that made the text possible.", "Twenty per cent is the figure that made the compromise possible."),
 ("The agreement is not binding in the way a treaty would be.", "Binding force here is weaker than a treaty's."),
 ("The United States did not participate in the final negotiations", "American absence is the largest gap, since the United States did not take part in the final negotiations"),
],
"two-embassy-staff-are-shot-outside-an-event-in-washington": [
 ("The two were among about 40 people", "Both were among about 40 people"),
],
"harvard-loses-the-right-to-enrol-foreign-students-and-gets-it-back": [
 ("The letter cited the university's refusal", "A letter cited the university's refusal"),
 ("The practical consequences were felt within hours.", "Practical consequences arrived within hours."),
 ("The judge's order restored the certification temporarily", "A judge's order restored the certification temporarily"),
 ("The economics of international students underpin the sector.", "International students underpin the sector's economics."),
],
"a-record-night-of-drones-and-missiles-falls-on-kyiv": [
 ("The attack's shape was different from earlier waves.", "Its shape differed from earlier waves."),
 ("The timing followed a diplomatic sequence.", "Timing followed a diplomatic sequence."),
],
"aid-sites-open-inside-gaza-under-armed-guard": [
 ("The United Nations and its agencies declined to cooperate", "United Nations agencies declined to cooperate"),
],
"a-trade-court-blocks-the-tariffs-and-an-appeal-keeps-them": [
 ("The decision would have required the government to stop collecting the tariffs within 10 days and to refund what it had already collected, a sum that importers estimated at several billion dollars.", "A refund of several billion dollars would have followed, with the government required to stop collecting the duties within 10 days, a figure that importers put at that level themselves."),
 ("The legal argument is narrow and consequential.", "Legally the argument is narrow and consequential."),
 ("The economic argument sits underneath and does not follow the legal one.", "Economics sits underneath and does not follow the law."),
],
"steel-and-aluminium-tariffs-double-to-fifty-per-cent": [
 ("The extension is the part that matters commercially.", "Extension is the part that matters commercially."),
 ("The downstream effect lands on construction and on energy.", "Downstream the effect lands on construction and on energy."),
],
}
for slug, pairs in FIX.items():
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    for old, new in pairs:
        if old not in t:
            print("MISS", slug, old[:40])
            continue
        t = t.replace(old, new, 1)
    open(p, "w").write(t)
    paras = t.partition("\n---\n")[2].strip().split("\n\n")
    print("%-52s %4d" % (slug[:52], len(" ".join(paras).split())))
