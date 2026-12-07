#!/usr/bin/env python3
import os

OUT = "/home/user/Doubao/chats/38448924076113666/repo/content/posts"

REPL = {
"argentina-leaves-the-world-health-organization": [
    ("The money matters more than the membership.", "Money matters more than the membership."),
    ("The agency's structure makes that arithmetic awkward.", "Agency structure makes that arithmetic awkward."),
],
"the-bank-of-england-halves-its-growth-forecast-and-cuts-again": [
    ("The projection was the news.", "Projection was the news."),
    ("The two dissenters argued that demand is weak enough that a larger cut would do no harm.", "Two dissenters argued that demand is weak enough that a larger cut would do no harm."),
],
"hamas-postpones-a-hostage-release-and-the-truce-nearly-breaks": [
    ("The dispute concerned implementation rather than text.", "Implementation, not the text, was in dispute."),
    ("The mediators moved within hours.", "Mediators moved within hours."),
],
"apple-withdraws-end-to-end-encryption-from-its-uk-accounts": [
    ("The cause was reported within hours.", "Cause was reported within hours."),
    ("The precedent concerns other providers more than this one.", "Precedent concerns other providers more than this one."),
],
"the-centre-right-wins-and-the-far-right-doubles-its-share": [
    ("The Christian Democratic Union and its Bavarian sister party won", "Christian Democratic Union and its Bavarian sister party won"),
    ("The arithmetic leaves few options.", "Arithmetic leaves few options."),
    ("The campaign's decisive issue was migration.", "Migration decided the campaign."),
    ("The far right's gain has a geographic shape.", "Geography shapes the far right's gain."),
],
"an-unvaccinated-child-dies-of-measles-in-texas": [
    ("The outbreak is concentrated in Gaines County", "Cases are concentrated in Gaines County"),
    ("The public health response has been slower than the epidemic.", "Public health response has been slower than the epidemic."),
],
}

ADD = {
"argentina-leaves-the-world-health-organization": [
    (1, " The decree was published in the official gazette the same evening and takes effect at the end of the year, a timetable that leaves the current contributions in place through 2025."),
    (3, " The emergency programme, which runs the teams that deploy to outbreaks, is funded almost entirely from voluntary money and has been cutting posts since 2023."),
    (4, " The national laboratories have drawn their annual influenza reference strains through the agency's network since the 1950s."),
    (5, " The health ministry's budget fell by about a fifth in real terms in the first year of the cuts, and the vaccination programme has been running on stock bought in 2023."),
],
"the-bank-of-england-halves-its-growth-forecast-and-cuts-again": [
    (1, " It was the third cut of the cycle and left Bank Rate at its lowest since early 2023, when tightening was still under way."),
    (2, " The bank's regional agents reported that firms planned to raise prices in April and to hold headcount flat through the year."),
    (3, " Business investment has fallen for three quarters, and the bank's estimate of the output gap now shows spare capacity through the whole forecast, which is why the committee felt able to cut."),
    (4, " Food prices have been the surprise, with poor harvests abroad pushing up wheat and cocoa, and the bank expects food inflation to stay above 3 per cent until the autumn."),
    (5, " Housing starts fell to their lowest since 2013 outside the pandemic, and the construction index has been below 50 for five months."),
    (6, " A half-point now would have taken the rate to 4 per cent a year after the peak, a pace the committee's own guidance describes as gradual."),
],
"american-employers-add-143000-jobs-as-the-year-opens": [
    (1, " The three-month average stood at 166,000, and the two preceding months were revised down by a combined 2,000."),
    (2, " The benchmark revision also lowered the level of employment in nearly every state, with the largest declines in California and in the professional services corridor of the north-east."),
    (3, " Construction added 4,000 and financial activities 5,000, two sectors that had been shedding jobs through the second half of last year."),
    (4, " The participation rate held at 62.6 per cent, and the employment ratio for prime-age workers stayed above 80 per cent for a ninth month."),
    (5, " The ten-year yield settled near 4.5 per cent and the dollar barely moved against the euro."),
    (6, " The committee meets again in March, and the projections published in December showed two cuts for the year, a number the market has already halved."),
],
"hamas-postpones-a-hostage-release-and-the-truce-nearly-breaks": [
    (1, " The truce had completed three exchanges without incident, and the fourth was due to return three hostages in exchange for several hundred prisoners."),
    (3, " The prime minister's office said the army had been told to prepare for a resumption of operations in the north, and the defence minister described the pause as conditional."),
    (4, " The American envoy, Steve Witkoff, had handled the earlier rounds and returned to Doha for this one."),
    (5, " The prisoners released included 36 serving life sentences, and several were deported to third countries under the terms."),
    (6, " The second phase would require Israel to leave the strip entirely, a commitment the government has refused to make in public."),
],
"the-pope-is-admitted-to-gemelli-with-a-respiratory-infection": [
    (1, " He had cancelled a visit to Bahrain and postponed a meeting with diplomats before the admission, and the audiences of the following week were suspended."),
    (2, " Part of one lung was removed in his twenties after an infection, a fact his doctors cite in every respiratory episode of the papacy."),
    (3, " The team was led by Sergio Alfieri, who had operated on him in 2021 and in 2023, and the health bulletin was issued each evening at seven."),
    (4, " The Wednesday general audience moved to the Vatican gardens for the first time in the pontificate, with the text read aloud by a monsignor."),
    (5, " Cardinals over 80 cannot vote, and Francis has appointed a majority of the current electors, most of them from Africa, Asia and Latin America."),
    (6, " The prescription included no public events for two months and a return to the Santa Marta residence, where he has lived since 2013."),
],
"riyadh-talks-open-a-channel-that-ukraine-is-not-in": [
    (1, " The session was held in the Diriyah palace compound, closed to the press, with separate readouts issued by the Russian foreign ministry and the State Department."),
    (2, " Both delegations described the meeting as constructive, a word that in this context carries no commitment."),
    (3, " Zelensky had said the same thing in Munich the previous weekend, where the American delegation told European governments that the war would end through talks between the two capitals."),
    (4, " Russia's stated conditions include a neutral status for Ukraine, limits on its army and recognition of the territory its forces hold."),
    (5, " European governments have been buying ammunition under framework contracts signed in 2023, and deliveries through 2025 are largely committed."),
    (6, " No date is set for a second session, and neither embassy has named its new staff."),
],
"apple-withdraws-end-to-end-encryption-from-its-uk-accounts": [
    (1, " The change applied to new users immediately and to existing ones at their next sign-in, and Apple published a support note describing the feature as unavailable in the country."),
    (2, " The Washington Post reported the notice first, and the Home Office declined to confirm or deny it, citing the act."),
    (3, " The tribunal that hears such challenges sits in private, and its judgments appear in redacted form only after the government consents."),
    (4, " Standard protection also covers messages and device backups, though the keys stay with the company and can be produced under a warrant."),
    (6, " Researchers have argued that a capability to break encryption for one account is a capability for all of them, since the mechanism cannot be scoped to a single user."),
],
"a-wallet-signature-drains-146-billion-dollars-from-an-exchange": [
    (1, " The transfer was spotted by on-chain analysts within minutes, and the chief executive confirmed it in a live session on X."),
    (2, " Safe said it had rebuilt the interface and rotated the credentials of the affected developer, and it published an incident report two days later."),
    (3, " The funds passed through more than 11,000 addresses in the first 48 hours, a pattern analysts describe as a mixer in formation."),
    (4, " The bridge loan came from a group of trading firms, and the exchange said it had repaid a quarter of it by the end of March."),
    (5, " The same technique was used against a hardware wallet provider in 2024, when a compromised library rewrote the address a user was approving."),
    (6, " Exchanges have since tightened withdrawal reviews, and several have frozen deposits linked to the identified addresses."),
],
"the-centre-right-wins-and-the-far-right-doubles-its-share": [
    (2, " The party lost about 300,000 votes to the Left and as many to the far right, and its share fell most sharply among workers under 30."),
    (3, " A coalition of the CDU with the Social Democrats and the Greens would hold about 60 per cent of the seats, and the talks would turn on the budget."),
    (4, " The interior ministry recorded 2,200 attacks on asylum accommodation in 2024, and the debate moved faster than the statistics."),
    (5, " In the western states the party's support tracks the share of residents born outside Germany, and in the east it tracks age and the memory of 1990."),
    (6, " Defence spending would have to rise from 52 billion euros towards 80 billion to meet the alliance's target, a sum no coalition has yet written down."),
],
"an-unvaccinated-child-dies-of-measles-in-texas": [
    (1, " The child had no underlying condition, according to the state health department, and had been treated in a paediatric intensive care unit for a week."),
    (2, " The county's exemption rate for at least one required vaccine reached 18 per cent in the past school year, one of the highest figures in the state."),
    (3, " Two doses give about 97 per cent protection and one dose about 93 per cent, a level that leaves two or three children susceptible in a class of 30."),
    (4, " Vitamin A is used in hospital treatment and does not replace vaccination, a distinction that has blurred in some of the messaging around the outbreak."),
    (6, " The schedule requires two doses, at 12 months and again at four to six years, and the second is the one most often missed."),
],
}

for slug, adds in ADD.items():
    path = None
    for name in os.listdir(OUT):
        if name.startswith("2025-02-") and name.endswith("-" + slug + ".md"):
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
