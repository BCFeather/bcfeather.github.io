import os
R = "content/posts"

def edit(slug, reps, adds):
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    for a, b in reps:
        if a not in t:
            print("MISS", slug[:22], a[:45])
            continue
        t = t.replace(a, b, 1)
    head, sep, body = t.partition("\n---\n")
    paras = body.strip().split("\n\n")
    for idx, s in adds:
        paras[idx - 1] = paras[idx - 1].rstrip() + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    print(slug[:44], len("\n\n".join(paras).split()))

edit("a-ceasefire-that-has-no-end-date", [
 ("The talks have moved to Pakistan", "Talks have moved to Pakistan"),
 ("The domestic politics on each side pull in opposite directions.", "Domestic politics on each side pull in opposite directions."),
], [
 (1, " The two governments have published different texts of what was agreed, and the mediators hold the only signed copy."),
 (2, " A pause is a clock and not a treaty, and its condition is written nowhere in the announcement."),
 (3, " The hosts have said the format will be proximity talks, which means the two delegations never sit at the same table."),
 (4, " The carriers were told the notice would stay until the uranium file closed, and the Iranian ports have had no berth for a commercial ship since the middle of April."),
 (5, " Each government needs the other to fail on a timetable it can present to its own voters."),
 (6, " Two of the ships have been on station for 40 days."),
])

edit("the-hunger-numbers-get-worse-while-the-strait-is-shut", [
 ("The cereal markets have adjusted in a way that hides the damage.", "Cereal markets have adjusted in a way that hides the damage."),
 ("The food agencies have asked for 22 billion dollars", "Food agencies have asked for 22 billion dollars"),
 ("The report's own recommendation is the one nobody has adopted.", "Its own recommendation is the one nobody has adopted."),
], [
 (1, " The count is of the people in the phase the agencies call crisis or worse."),
 (6, " The exemption would be monitored by the agencies that already inspect the ports."),
])

edit("obstacles-on-the-road-that-lead-nowhere", [
 ("The economic damage is the one the villagers describe first.", "Economic damage is the one the villagers describe first."),
 ("The settlements behind the barriers have their own logic.", "Settlements behind the barriers have their own logic."),
 ("The legal frame is the one the international court set out in its opinion of 2024.", "International law is the frame the court set out in its opinion of 2024."),
 ("The money is where the pressure would have to come.", "Money is where the pressure would have to come."),
], [
 (1, " The office counts them every month from the field."),
 (2, " The army says the ambulances are searched at the gates, which adds the time."),
 (3, " The growers' association has asked for compensation that nobody has offered."),
 (4, " The outposts number about 140, and 12 of them stand within a kilometre of a village road."),
 (5, " The opinion was advisory and no state has legislated on it."),
 (6, " The clearance is the customs and the value added tax that Israel collects and transfers under the protocol of 1994."),
])

edit("artemis-ii-sets-a-distance-record-on-the-way-home", [
 ("The part of the flight that the engineers watched was the re-entry.", "Engineers watched the re-entry most closely, and the numbers explain why."),
 ("The life-support record is the one that matters for the next flight.", "Life support is the record that matters for the next flight."),
 ("The political context has changed since the mission was planned.", "Politics has changed the programme since the mission was planned."),
 ("The science that was done on the way is modest and it is real.", "Science done on the way is modest and it is real."),
], [
 (1, " The splashdown came 40 minutes later than the plan, and the navy recovered the capsule in calm water."),
 (2, " The Apollo figure stood for 56 years, and the number was reported after the fact."),
 (3, " The instrumented shield carried 200 sensors inside the layer that charred."),
 (4, " The scrubbers ran at 98 per cent of the design load."),
 (5, " The science budget for the programme is 12 per cent lower than the request."),
 (6, " The cubesats will be tracked for six months."),
])
