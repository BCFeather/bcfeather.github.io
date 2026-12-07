#!/usr/bin/env python3
import os

OUT = "/home/user/Doubao/chats/38448924076113666/repo/content/posts"

REPL = {
"ukraine-accepts-thirty-days-of-silence-if-russia-does-the-same": [
    ("The American side restored intelligence sharing", "American officials restored intelligence sharing"),
    ("The outline of a wider settlement was discussed at the same session.", "An outline of a wider settlement was discussed at the same session."),
],
"american-warplanes-strike-houthi-sites-across-yemen": [
    ("The Houthi health ministry reported", "Houthi health officials reported"),
    ("Shipping had been the immediate trigger.", "Shipping provided the immediate trigger."),
    ("The military problem is the one the 2024 campaign met.", "Military reality is what the 2024 campaign met."),
],
"israel-ends-the-ceasefire-with-a-night-of-strikes": [
    ("The strikes came after weeks of failed talks", "Strikes came after weeks of failed talks"),
    ("The government said the operation was open-ended", "Government officials said the operation was open-ended"),
    ("The humanitarian consequences were immediate and mathematical.", "Humanitarian consequences were immediate and arithmetical."),
    ("The mediators were taken by surprise.", "Mediators were taken by surprise."),
],
"istanbul-arrests-its-mayor-and-the-lira-falls-through-the-floor": [
    ("The market's reaction was immediate.", "Markets reacted within hours."),
    ("The timing mattered as much as the arrest.", "Timing mattered as much as the arrest."),
    ("The legal case rests on evidence the prosecutor has described as extensive", "Legally the case rests on evidence the prosecutor has called extensive"),
    ("The politics are more visible than the law.", "Politics is more visible than the law."),
],
"a-journalist-in-a-group-chat-hears-the-strike-plan": [
    ("The editor of The Atlantic published an account on 24 March", "Jeffrey Goldberg, editor of The Atlantic, published an account on 24 March"),
    ("The messages contained the operational detail that matters most.", "Messages contained the operational detail that matters most."),
    ("The national security adviser, who appeared to have created the group, said afterwards", "The national security adviser, who appeared to have created the group, said afterwards"),
    ("The episode raised three questions at once.", "Three questions were raised at once."),
    ("The administration's defenders argued that no harm resulted", "Defenders in the administration argued that no harm resulted"),
],
"a-court-bars-le-pen-from-five-years-of-public-office": [
    ("The case concerned about 4 million euros", "Case concerned about 4 million euros"),
    ("The consequences reach the European Parliament", "Consequences reach the European Parliament"),
    ("and did it before the vote rather than after", "and did it before the vote, not after"),
],
}

ADD = {
"ukraine-accepts-thirty-days-of-silence-if-russia-does-the-same": [
    (2, " The suspension had followed the argument in the Oval Office on 28 February, when the minerals agreement was left unsigned and the delegations departed separately."),
    (3, " Russian officials called the proposal a device to buy time for the Ukrainian army, and said any pause would have to be matched by a halt in Western arms deliveries."),
    (4, " Officials described the sequence as a ceasefire first, a settlement second and elections in Ukraine third, with the last item receiving the least discussion."),
    (5, " The intelligence that resumed was the feed that had guided interceptions of drones over Kyiv, and its absence for a week had shown up in the rates the air force publishes."),
    (6, " Britain and France have said they would contribute, Poland and Italy have said they would not send troops, and who would command the force has not been settled."),
],
"american-warplanes-strike-houthi-sites-across-yemen": [
    (1, " The operation was given a name that the Pentagon announced the same evening, and the first wave involved aircraft, drones and naval gunfire."),
    (3, " Insurance for Red Sea transits has been priced higher since 2023, and a resumption of attacks raises those premiums again for every voyage that uses the corridor."),
    (4, " The nuclear talks have not resumed in person, and the letter that accompanied the strikes was described by Iranian officials as a threat dressed as an offer."),
    (5, " Movement units have begun fitting anti-ship missiles that can reach vessels 200 kilometres offshore, which widens the area a convoy must cross under threat."),
    (6, " The port of Hodeidah handles most of the country's imports, and it sits inside the zone that the strikes have now made difficult to insure."),
    (2, " The movement's launchers are mobile and its production is distributed, which is why the 2024 campaign destroyed stockpiles and saw them rebuilt within months."),
],
"israel-ends-the-ceasefire-with-a-night-of-strikes": [
    (1, " The first wave hit a residential block in Gaza City and killed 17 members of one family, according to the civil defence."),
    (2, " The bridging proposal had been carried to the government in early March and rejected within a day, the cabinet calling it a reward for holding hostages."),
    (3, " Evacuation orders told residents of Beit Hanoun and eastern Khan Younis to move to the coastal zone, which already held most of the strip's displaced people."),
    (4, " Water production depends on electricity, and the main desalination plant has run on solar arrays since the truce, which supply a third of its load."),
    (5, " Egypt summoned the Israeli ambassador, and Qatar said it would suspend its role in the talks until the strikes stopped."),
    (6, " The same polling found a majority opposed to a permanent occupation of the strip, a position the governing coalition has not adopted."),
],
"istanbul-arrests-its-mayor-and-the-lira-falls-through-the-floor": [
    (1, " He has been mayor since 2019 and had been expected to be nominated at a party congress in the spring."),
    (2, " The governor of the central bank had been replaced twice in two years, and the programme the market trusted was written by the current one, who took office in February 2024."),
    (3, " Foreign holdings of Turkish government bonds had reached their highest level since 2018 in the weeks before the arrest, a return the programme was designed to attract."),
    (4, " The file includes testimony from a witness whose statements have not been tested in court, and the defence says the timing follows the primary calendar."),
    (5, " The party has scheduled primaries for 23 March and said it would nominate a single candidate even if the mayor remained in custody."),
    (6, " The finance minister said the programme would continue unchanged, a statement the market treated as necessary and not sufficient."),
],
"a-journalist-in-a-group-chat-hears-the-strike-plan": [
    (1, " The group had 18 members, including the secretary of state and the treasury secretary's chief of staff."),
    (2, " A message from the director of national intelligence described the operation as a success before the first aircraft had returned."),
    (3, " He said the group had been created to coordinate policy among principals and that adding a journalist had been his mistake."),
    (4, " Disappearing messages were set to one week, which would have removed the thread from most devices had the editor not kept his own copy."),
    (5, " The Senate's intelligence and armed services committees asked for the logs, and the defence department's inspector general opened a review within a fortnight."),
    (6, " The thread also showed that the vice president had opposed the operation on the grounds that it would raise the price of oil, a position he repeated in public."),
],
"a-court-bars-le-pen-from-five-years-of-public-office": [
    (1, " She had led the party since 2011 and had stood for the presidency three times, twice reaching the second round."),
    (2, " The contracts named members of parliament and the work consisted of party tasks, a pattern the court found in 11 cases and that a parliamentary audit had flagged in 2015."),
    (3, " The ban covers any elected office, which closes a seat in the European Parliament or on a municipal council as well as the presidency."),
    (4, " Bardella has led the party since January 2022 and trails the government's likely candidate in most hypothetical matchups, a position the party will test in the coming months."),
    (5, " The parliament's recovery order covers about 2.9 million euros, a sum the party has said it cannot pay without a loan."),
    (6, " Her appeal will be heard in 2026, which means the ban may be lifted, upheld or shortened after the campaign has already been shaped around her absence."),
],
}

for slug, adds in ADD.items():
    path = None
    for name in os.listdir(OUT):
        if name.startswith("2025-03-") and name.endswith("-" + slug + ".md"):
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
