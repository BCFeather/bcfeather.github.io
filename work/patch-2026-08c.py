import os
R = "content/posts"

def edit(slug, reps, adds):
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    for a, b in reps:
        if a not in t:
            print("MISS", slug[:24], a[:45])
            continue
        t = t.replace(a, b, 1)
    head, sep, body = t.partition("\n---\n")
    paras = body.strip().split("\n\n")
    for idx, s in adds:
        paras[idx - 1] = paras[idx - 1].rstrip() + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    print(slug[:44], len("\n\n".join(paras).split()))

edit("bangladesh-chooses-a-president-from-the-old-opposition", [
 ("The Bangladeshi parliament elected", "Bangladesh's parliament elected"),
 ("The election is the second half of the transition.", "This election is the second half of the transition."),
 ("The symbolism is the part that the ceremony carried.", "Symbolism is the part the ceremony carried."),
 ("The contest that the office will face is the economy.", "Its economy is the contest the office will face."),
 ("send a bill back once rather than to refuse it", "send a bill back once and not to refuse it"),
 ("the role that the constitution assigns rather than the one that the politics suggests", "the role the constitution assigns and not the one the politics suggests"),
], [
 (1, " The members voted in the chamber in the morning."),
 (2, " The appointment of the prime minister is the act that the chamber's majority decides."),
 (3, " The trials of the previous government's ministers are still running."),
 (4, " His party's flag was on the cars that carried the members to the vote."),
 (5, " The reserves are at three months of the imports."),
 (6, " The parties have not agreed on the timetable for the charter."),
])

edit("evergrandes-founder-is-sentenced-to-life", [
 ("The charges are the ones that the investigation had been building since 2021.", "Charges are the ones the investigation had been building since 2021."),
 ("The collapse is the event that the sentence closes.", "Collapse is the event the sentence closes."),
 ("The property market is the context that the case was decided in.", "Property is the context the case was decided in."),
 ("The political message is the part that the timing carries.", "Its message is the part the timing carries."),
], [
 (1, " The hearing had been held behind closed doors in July."),
 (2, " The auditors found revenue that the projects had never earned."),
 (3, " The liquidation has been selling the land parcels to the state funds."),
 (4, " The pre-sales that the buyers paid into have been escrowed since 2023."),
 (5, " The commentary in the official press ran on the evening news."),
])

edit("kyiv-offers-a-deal-that-the-kremlin-calls-unacceptable", [
 ("The concessions are the part that the proposal is built on.", "Concessions are the part the proposal is built on."),
 ("The rejection was the one the Kremlin has given every previous draft.", "Its rejection was the one the Kremlin has given every previous draft."),
 ("The attack on the same night is the pattern of the negotiation.", "Attacks on the same night are the pattern of the negotiation."),
 ("The European reaction is the part that the proposal depends on.", "European reaction is the part the proposal depends on."),
], [
 (1, " The document was 14 pages and the annexes were classified."),
 (2, " The guarantees would be modelled on the ones the alliance gives its members."),
 (3, " The Kremlin's spokesman repeated the formula on the television."),
 (4, " The air defence reported that 110 of the drones were destroyed."),
 (5, " The commission has asked the member states for a position by October."),
])

edit("norway-buries-a-king-and-salutes-the-next", [
 ("The transition is the one the palace has been preparing since the king's hospitalisation.", "Its transition is the one the palace has been preparing since the king's hospitalisation."),
 ("The constitutional role that the new king inherits is the one the Norwegian model gives.", "Constitutionally the new king inherits the role the Norwegian model gives."),
 ("The public mourning is the part that the country does well.", "Public mourning is the part the country does well."),
], [
 (1, " He had been on the throne longer than any Norwegian king since the union."),
 (2, " The sailing medals were from 1964, 1968 and 1972."),
 (2, " The king's new year speech was the one the country quoted."),
 (3, " The crown prince's regency was formalised in April."),
 (4, " The weekly audience is the channel that the prime minister uses."),
 (5, " The funeral was announced for the following week."),
 (6, " The household's budget has fallen in real terms since 2017."),
])

edit("iceland-votes-against-the-door-it-closed", [
 ("The history is the one that the vote revisits.", "Its history is the one the vote revisits."),
 ("The arrangement that Iceland has now is the one that the vote protects.", "Its arrangement is the one the vote protects."),
 ("The politics of the vote split the parties rather than the country.", "The vote split the parties and not the country."),
 ("about the terms rather than about the principle", "about the terms and not the principle"),
], [
 (1, " The broadcasters carried the count through the night."),
 (2, " The banking collapse of 2008 is the event that the application followed."),
 (3, " The quota is held by the boat owners and not by the state."),
 (4, " The contribution to the cohesion funds is small and the receipts are smaller."),
 (6, " The commission has frozen the enlargement's timetable twice since 2024."),
])

edit("a-coup-attempt-in-niamey-that-fails-in-a-night", [
 ("The grievances are the ones that the plotters would have claimed.", "Grievances are the ones the plotters would have claimed."),
 ("The regional politics is the part that the attempt will be read through.", "Regionally the attempt will be read through the same three capitals."),
 ("The statements of the foreign partners were quick and they were careful.", "Its partners' statements were quick and careful."),
], [
 (1, " The city's mobile network was cut for four hours."),
 (1, " The curfew was lifted at midday."),
 (2, " The council has postponed the elections twice."),
 (3, " The gold has replaced the uranium as the export that pays the soldiers."),
 (4, " The confederation's summit in July produced a joint defence pledge."),
 (5, " The regional bloc's commission has asked for a report."),
 (6, " The presidential guard has been doubled since 2024."),
])
