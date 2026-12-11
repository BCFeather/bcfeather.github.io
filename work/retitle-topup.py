#!/usr/bin/env python3
import os, re, sys
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import check, OUT

T = {
 "drones-hit-fuel-trucks-in-abu-dhabi-and-the-yemen-war-lands-on-the-gulf":
   "Houthi drones hit Abu Dhabi fuel trucks and kill three workers in Mussafah",
 "italy-asks-mattarella-to-stay-and-he-takes-a-second-term":
   "Mattarella accepts a second term after Italy's parties fail to agree on anyone else",
 "belarus-votes-to-give-up-its-nuclear-free-clause":
   "Belarus amends its constitution to drop the nuclear-free clause and keep Russian troops",
 "missiles-hit-a-training-base-near-lviv-thirty-kilometres-from-nato":
   "Missiles kill 35 at the Yavoriv base, thirty kilometres from the Polish border",
 "an-art-school-full-of-sheltering-families-is-hit-in-mariupol":
   "Mariupol art school is destroyed with about 400 people sheltering inside it",
 "two-explosions-in-transnistria-raise-a-frozen-conflict-from-the-dead":
   "Two explosions in Transnistria revive a frozen conflict on Ukraine's western border",
 "europe-agrees-to-stop-buying-russian-oil-by-sea":
   "Europe bans seaborne Russian oil and takes Sberbank off the SWIFT system",
 "biden-tests-positive-and-starts-paxlovid-in-the-residence":
   "Biden tests positive for covid and starts Paxlovid in the White House residence",
 "the-fed-raises-by-three-quarters-for-a-second-meeting-and-refuses-to-stop":
   "Fed raises rates by three quarters for a second meeting and declines to say when it stops",
 "pelosis-plane-lands-in-taipei-and-beijing-announces-drills-around-the-island":
   "Pelosi lands in Taipei at 22:43 and Beijing orders six days of live fire drills",
 "angola-gives-its-ruling-party-a-sixth-term-and-the-opposition-will-not-accept-it":
   "Angola's MPLA takes a sixth term with 51 per cent and UNITA refuses the count",
 "a-woman-dies-after-the-morality-police-stop-her-and-the-streets-fill":
   "Mahsa Amini dies three days after the morality police take her in Tehran",
 "a-dismissed-policeman-kills-thirty-six-people-at-a-childcare-centre-in-thailand":
   "Panya Kamrab, a dismissed policeman, kills 36 at a Thai nursery, 24 of them children",
 "forty-one-miners-die-in-an-explosion-under-the-black-sea-coast":
   "Forty-one miners die at Amasra after a gas warning was logged and not acted on",
 "the-g20-in-bali-condemns-the-war-and-admits-that-some-members-do-not":
   "G20 in Bali condemns the war in Ukraine and concedes that some members disagree",
 "griner-walks-across-a-tarmac-in-abu-dhabi-and-bout-walks-the-other-way":
   "Griner and Bout swap places on an Abu Dhabi tarmac after ten months of talks",
 "a-freight-train-derails-in-east-palestine-and-a-controlled-burn-empties-the-town":
   "East Palestine derailment ends with five tank cars of vinyl chloride burned on purpose",
 "lebron-james-passes-kareem-and-takes-the-scoring-record":
   "LeBron James passes Kareem Abdul-Jabbar with 38,388 points in his twentieth season",
 "the-hague-issues-arrest-warrants-for-putin-and-a-childrens-commissioner":
   "ICC issues arrest warrants for Putin and Lvova-Belova over deported Ukrainian children",
 "fighting-breaks-out-in-khartoum-between-the-army-and-the-rapid-support-forces":
   "Khartoum becomes a battlefield as the army and the Rapid Support Forces fight for the airport",
 "the-g7-meets-in-hiroshima-and-zelensky-arrives-on-a-french-plane":
   "G7 in Hiroshima offers F-16 training to Zelensky and bans Russian diamonds from January",
 "a-trawler-with-seven-hundred-people-aboard-sinks-off-pylos":
   "Adriana sinks off Pylos with about 750 aboard and only 104 are rescued",
 "the-supreme-court-ends-race-conscious-admissions-at-harvard-and-unc":
   "Supreme Court bars race in admissions at Harvard and UNC by six votes to three",
 "thailands-parliament-blocks-pita-a-second-time-and-the-court-suspends-him":
   "Pita is suspended by the Constitutional Court and refused the premiership by the senate",
 "a-candidate-is-shot-after-a-rally-in-quito-and-ecuador-goes-to-the-polls-in-turmoil":
   "Villavicencio is shot after a Quito rally eleven days before the presidential vote",
 "canada-and-india-expel-diplomats-over-the-killing-of-a-sikh-separatist":
   "Canada expels an Indian diplomat over Nijjar's killing and India answers in kind",
 "a-nobel-for-the-dots-that-colour-screens-and-label-cells":
   "Bawendi, Brus and Ekimov take the chemistry Nobel for quantum dots",
 "a-nobel-for-a-woman-held-in-evin-prison":
   "Narges Mohammadi takes the peace Nobel from a cell in Evin prison",
 "nine-minutes-in-the-oval-office-and-a-deal-that-went-unsigned":
   "Zelensky leaves the White House without the minerals deal after ten minutes of shouting",
 "the-army-clears-the-last-of-khartoum-and-the-rapid-support-forces-cross-the-nile":
   "Sudan's army retakes Khartoum and the Rapid Support Forces withdraw across the Nile",
 "a-thirty-three-year-old-assemblyman-wins-the-new-york-primary":
   "Mamdani beats Cuomo in the New York primary on frozen rents and free buses",
 "a-bill-signs-on-the-fourth-of-july-and-ten-million-people-lose-coverage":
   "One Big Beautiful Bill becomes law with 911 billion dollars cut from Medicaid",
 "bolivia-sends-two-outsiders-to-a-runoff-and-ends-twenty-years-of-mas-rule":
   "Bolivia's MAS misses the runoff for the first time as Paz and Quiroga advance",
 "a-campaigner-is-shot-on-a-campus-in-utah-and-the-country-argues-about-words":
   "Charlie Kirk is killed at a Utah campus event and the country argues about the word",
 "a-nobel-for-a-woman-who-governs-from-hiding":
   "Machado wins the peace prize from hiding and dedicates it to Trump",
 "a-fire-climbs-the-scaffolding-of-a-housing-estate-in-tai-po":
   "Wang Fuk Court fire kills 65 as netting and foam board carry flames across seven towers",
 "a-father-and-a-son-open-fire-on-a-hanukkah-gathering-at-bondi":
   "Father and son kill 16 at a Hanukkah gathering on Bondi Beach",
}

bad = 0
for slug, title in T.items():
    files = [f for f in os.listdir(OUT) if f.endswith("-" + slug + ".md")]
    if not files:
        print("MISSING", slug); bad += 1; continue
    path = os.path.join(OUT, files[0])
    t = open(path, encoding="utf-8").read()
    fm = t.split("---", 2)
    head = fm[1]
    d = dict(re.findall(r'(\w+): "?([^"\n]*)"?', head))
    cat = re.search(r"categories: \[(\w+)\]", head).group(1)
    body = fm[2].strip()
    p = {"date": d["date"], "slug": d["slug"], "title": title, "cat": cat,
         "description": d["description"], "body": body}
    w, words = check(p)
    if w: bad += 1
    print("%-70s %4dw %s" % (title[:70], words, " ".join(w)))
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(["---", 'slug: "%s"' % p["slug"], 'title: "%s"' % p["title"],
                           'date: "%s"' % p["date"], "categories: [%s]" % p["cat"],
                           'description: "%s"' % p["description"], "---", "", body, ""]))
print("done", len(T), "warn", bad)
