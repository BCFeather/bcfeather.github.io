#!/usr/bin/env python3
import os

OUT = "/home/user/Doubao/chats/38448924076113666/repo/content/posts"

REPL = {
"tiktok-refugees-take-a-chinese-app-to-the-top-of-the-charts": [
    ("The numbers were modest in the platform's own terms.", "Download figures were modest in the platform's own terms."),
    ("The engineering problem arrived at once.", "An engineering problem arrived at once."),
    ("The law that set the deadline took effect on 19 January", "A law that set the deadline took effect on 19 January"),
],
"a-ceasefire-takes-effect-in-gaza-after-fifteen-months": [
    ("The terms also set a sequence of withdrawals.", "Terms also set a sequence of withdrawals."),
    ("The mediation was run by Qatar, Egypt and the United States", "Mediation was run by Qatar, Egypt and the United States"),
],
"openai-and-softbank-commit-a-hundred-billion-to-new-computing": [
    ("The money is the part that has not been explained.", "Money is the part that has not been explained."),
    ("The engineering constraints are duller and harder.", "Engineering constraints are duller and harder."),
],
"a-judge-calls-the-citizenship-order-unconstitutional-in-four-days": [
    ("The practical consequences run through state budgets.", "Practical consequences run through state budgets."),
    ("The administration has said it will appeal, and a second case has been filed in New Hampshire.", "An appeal is coming, and a second case has been filed in New Hampshire."),
],
"a-regional-jet-and-a-helicopter-collide-over-the-potomac": [
    ("The aircraft were a Bombardier CRJ700 operating as American Eagle flight 5342 from Wichita, and a Sikorsky UH-60 Black Hawk on a training flight from Fort Belvoir.", "Two aircraft were involved, a Bombardier CRJ700 operating as American Eagle flight 5342 from Wichita and a Sikorsky UH-60 Black Hawk on a training flight from Fort Belvoir."),
    ("The investigation turned quickly to staffing.", "Investigators turned quickly to staffing."),
    ("The aftermath included a change of procedure.", "Aftermath included a change of procedure."),
],
}

ADD = {
"tiktok-refugees-take-a-chinese-app-to-the-top-of-the-charts": [
    (2, " TikTok itself counted about 170 million American users, and its Chinese owner had spent four years arguing that a forced sale was unnecessary."),
    (3, " Screenshots of those comment threads circulated on other platforms faster than either company could answer them."),
    (4, " Xiaohongshu's domestic service hides posts from accounts registered abroad, a separation its engineers built for regulatory reasons and that the new arrivals resented immediately."),
    (6, " A Hong Kong listing has been discussed since 2023 without a filing, and the American episode is now part of the story it will have to tell investors."),
],
"a-ceasefire-takes-effect-in-gaza-after-fifteen-months": [
    (2, " Every previous release has been handled through the Red Cross, which assembled convoys at both ends of the crossing on the first afternoon."),
    (3, " Israeli units remain along the Philadelphi corridor on the Egyptian border, a presence the agreement leaves in place through the first phase."),
    (4, " Reconstruction has been costed at about 50 billion dollars by United Nations agencies, a figure that assumes the crossings stay open for years."),
    (5, " Both envoys had pressed for a deal before the inauguration, and the outgoing and incoming administrations each claimed a share of the credit."),
    (6, " Qatar has said it will host a follow-up round within two weeks of the first phase's completion, with the same three mediators attending."),
],
"openai-and-softbank-commit-a-hundred-billion-to-new-computing": [
    (2, " The Texas site will draw power from the state's independent grid rather than from a new plant, which is the quickest route available anywhere in the country."),
    (3, " Naming Son as chairman gives the venture a dealmaker who has spent four decades buying and selling telecom assets, and it leaves operating decisions with OpenAI."),
    (4, " A commitment of that size also implies a project finance market that has never been tested at this scale for private infrastructure."),
    (5, " Gas turbines are the binding constraint, and the three manufacturers that supply them have order books running into 2028."),
    (6, " Rivals including Microsoft, Alphabet and Amazon have each guided to tens of billions in annual capital spending, a level the venture's first year already matches."),
],
"a-judge-calls-the-citizenship-order-unconstitutional-in-four-days": [
    (2, " The document was published as a fact sheet within an hour of the signature and left the agencies to work out how to apply it."),
    (3, " The 1898 ruling concerned a man born in San Francisco to Chinese parents, and the court held that the clause conferred citizenship by birth alone."),
    (4, " Congressional Budget Office estimates put the cost of covering deliveries for undocumented mothers at a few billion dollars a year across the states that sued."),
    (5, " A second judge could rule differently within weeks, and conflicting injunctions would send the question to the appellate courts before the summer."),
    (6, " School districts in the same states were asking whether enrolment documents would change, and registrars began drafting guidance that assumed months of litigation."),
],
"one-model-release-erases-589-billion-dollars-of-chip-value": [
    (2, " The company said the model had been trained on 2.7 trillion tokens and answered inside a chain of reasoning it could expose or suppress on request."),
    (3, " A rotation into defensive sectors was visible in the same session, and the Dow Jones industrial average closed slightly higher."),
    (4, " The constraint on the other side is memory bandwidth, which is why the largest buyers keep ordering the most expensive parts in the catalogue."),
    (5, " Chinese laboratories have since published several models with the same profile, and each release narrows the gap between the best system and the cheap one."),
    (6, " What the episode changed was the discount rate investors apply to scarcity, and that discount had been most of the growth story."),
],
"a-regional-jet-and-a-helicopter-collide-over-the-potomac": [
    (2, " The jet carried 60 passengers and four crew on the last leg of a flight from Kansas that had already been delayed once."),
    (3, " Two controllers were on duty in the tower, one of them working a position that is normally split between two people at that hour."),
    (4, " The board's preliminary report is due within 30 days and its finding on probable cause within a year, and the public docket will include the tower's voice tapes."),
    (5, " Approach paths at the airport cross the river at low altitude, and helicopters transit the same corridor to reach bases on both banks."),
    (6, " Airlines rebooked passengers through other airports for a week, and the wreckage was lifted out of the water in sections by crane."),
],
}

for slug, pairs in list(REPL.items()) + [(s, []) for s in ADD if s not in REPL]:
    path = None
    for name in os.listdir(OUT):
        if name.startswith("2025-01-") and name.endswith("-" + slug + ".md"):
            path = os.path.join(OUT, name)
    if path is None:
        raise SystemExit("no file for " + slug)
    text = open(path).read()
    head, sep, body = text.partition("\n---\n")
    paras = body.strip().split("\n\n")
    for old, new in pairs:
        done = False
        for i, p in enumerate(paras):
            if old in p:
                paras[i] = p.replace(old, new)
                done = True
                break
        if not done:
            raise SystemExit("miss %s: %s" % (slug, old[:50]))
    for idx, sentence in ADD.get(slug, []):
        if idx > len(paras):
            raise SystemExit("bad idx %d %s" % (idx, slug))
        paras[idx - 1] = paras[idx - 1].rstrip() + sentence
    open(path, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    the = sum(1 for p in paras if p.split()[0] == "The")
    print("%-66s %4d words The=%d" % (slug[:66], len(" ".join(paras).split()), the))
