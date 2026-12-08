#!/usr/bin/env python3
import os
R = "content/posts"
ADD = {
"country-rates-arrive-on-a-schedule-and-a-price-list": [
 (1, " The order that produced the schedule was signed on 31 July and it named 68 trading partners, with a floor of 10 per cent for those that signed an agreement."),
 (2, " The revenue has covered about half of the cost of the tax cut that Congress passed in July, which is the arithmetic the administration has used to defend the duties."),
 (3, " The European purchases are to run for three years and they include 75 billion dollars of gas and 40 aircraft, and the contracts have not been signed."),
 (4, " The port data show container volumes at Los Angeles and Long Beach up 22 per cent year on year in July, and the shipping lines expect a fall in September."),
 (5, " The court that hears the appeal has set a briefing schedule that runs through October, and the government has asked it to decide before the winter."),
 (6, " The wage data published on the same morning showed average hourly earnings up 3.7 per cent, which is slower than the rate of the duties' estimated effect on prices."),
 (6, " The Federal Reserve's July meeting had already noted the tariff effect and its chair said the committee would look through a one-time change in prices."),
],
"three-hours-in-anchorage-end-without-a-ceasefire": [
 (1, " The base was chosen because it is 90 minutes by air from Russian territory across the Bering Strait, and the Russian delegation flew in through the corridor that the two militaries use."),
 (2, " The American president said he would telephone the Ukrainian and European leaders after the meeting, and he did so within an hour of leaving the base."),
 (3, " The four regions are Donetsk, Luhansk, Zaporizhzhia and Kherson, and Russia's constitution names them as federal subjects, which is the constraint on any concession."),
 (4, " The guarantee that was discussed would place European troops along a line that the two armies accept, and the American contribution would be air and intelligence support."),
 (5, " The Russian president's own account of the meeting was longer and it described the atmosphere as businesslike, which is his word for a meeting without a result."),
 (6, " The European gas price rose 3 per cent on the Monday after the summit, and the storage level across the continent stood at 78 per cent, below the five-year average."),
 (6, " The sanctions that the European Union adopted in July remain in force, and their review is scheduled for January."),
],
"a-famine-is-confirmed-in-gaza-city": [
 (1, " The classification body is a partnership of 15 agencies and it has declared famines in Somalia in 2011, South Sudan in 2017 and 2020, and Ethiopia in 1984 under its predecessor."),
 (2, " The deaths criterion is the hardest to measure, and the body relies on hospital records and on surveys of recent deaths in households, which the war has made difficult to collect."),
 (3, " The projection assumes that the crossings handle 250 trucks a day, which is half of what the agencies say is the minimum for the population."),
 (4, " The military's own count was 420 trucks in August, and the agencies' count of trucks that reached their warehouses was 180, with the difference accounted for by looting and by inspection delays."),
 (5, " The obligations that a famine triggers are the ones that lawyers have argued about since 2023, and the International Court of Justice has the case already."),
 (6, " The health ministry's figures put the number of children treated for malnutrition at 12,000 in the north since June, and the hospitals that treat them have run out of therapeutic food twice."),
 (6, " The bakeries that remain open depend on flour that the agencies bring, and the fuel to run them is the item that the crossings have restricted most."),
],
"the-white-house-moves-to-remove-a-fed-governor": [
 (1, " The announcement came in a social media post at 08:00, and the board's staff learned of it from the news rather than from the White House."),
 (2, " The suit names the board and the treasury as defendants and asks for a declaratory judgment, and it was filed in the district court in Washington."),
 (3, " The phrase has been read for a century as covering neglect of duty and misconduct in office, and the administration's reading would extend it to a loan application."),
 (4, " The referral concerns two properties in Ann Arbor and Pittsburgh, and the forms described the first as a primary residence while the second was under contract."),
 (5, " The board's next meeting is scheduled for 16 September, and the governors who remain would vote on the rate without her if the removal stands."),
 (6, " The chairman's term as chair ends in May 2026 and his term as governor runs to 2028, and the administration has said it will consider both positions then."),
 (6, " Foreign holders of treasuries sold 12 billion dollars in the week after the announcement, according to the custody data, which is a small move for a large institutional question."),
],
"a-thai-court-removes-the-prime-minister-and-the-coalition-regroups": [
 (1, " The petition had been filed by 36 senators in June, and the court accepted it a week after the recording was published."),
 (2, " The judgment runs to 42 pages and its reasoning turns on the duty of a prime minister to protect the armed forces from a foreign leader's influence."),
 (3, " The candidate is 72 and has served as interior minister and as deputy prime minister, and his party holds 71 of the coalition's 322 seats."),
 (4, " The court's composition is appointed by a senate that is itself appointed, which is the arrangement that the 2017 constitution created after the last coup."),
 (5, " The central bank's policy rate is at 1.25 per cent after three cuts, and its governor has said the fiscal side needs to act on household debt."),
 (6, " The two contested points that remain are a temple on a cliff and a market town that both armies use as a supply post, and neither has been demilitarised."),
 (6, " The foreign ministry has asked Malaysia to keep its observers for another three months, and the request has not been answered."),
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
