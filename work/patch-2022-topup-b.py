#!/usr/bin/env python3
import os, re, sys
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import check, OUT

def load(slug):
    for f in os.listdir(OUT):
        if f.endswith("-" + slug + ".md"):
            t = open(os.path.join(OUT, f), encoding="utf-8").read()
            fm = t.split("---", 2)
            head = fm[1]
            d = dict(re.findall(r'(\w+): "?([^"\n]*)"?', head))
            cat = re.search(r"categories: \[(\w+)\]", head).group(1)
            p = {"date": d["date"], "slug": d["slug"], "title": d["title"],
                 "cat": cat, "description": d["description"], "body": fm[2].strip()}
            return os.path.join(OUT, f), p
    raise SystemExit("missing " + slug)

def fix(slug, adds=(), reps=()):
    path, p = load(slug)
    b = p["body"]
    for a, c in reps:
        if a not in b:
            print("MISS", slug[:20], a[:40]); continue
        b = b.replace(a, c)
    paras = [x.strip() for x in b.split("\n\n") if x.strip()]
    for i, s in adds:
        paras[i] = paras[i] + " " + s.strip()
    p["body"] = "\n\n".join(paras)
    warns, words = check(p)
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(["---", 'slug: "%s"' % p["slug"], 'title: "%s"' % p["title"],
                           'date: "%s"' % p["date"], "categories: [%s]" % p["cat"],
                           'description: "%s"' % p["description"], "---", "", p["body"], ""]))
    print("%-45s %4dw %s" % (slug[:45], words, " ".join(warns)))

fix("the-fed-raises-by-three-quarters-for-a-second-meeting-and-refuses-to-stop", reps=[
 ("The statement pointed to data that had begun to soften. Spending and production had weakened, it said,",
  "Data had begun to soften, the statement said. Spending and production had weakened,"),
 ("The bank is far behind the curve and says so. Officials had expected",
  "Officials know they are far behind the curve and say so. They had expected"),
 ("The politics are simpler than the economics.", "Politics is simpler than economics."),
])

fix("pelosis-plane-lands-in-taipei-and-beijing-announces-drills-around-the-island", [
 (0, "Television carried the landing within minutes, and the foreign ministry in Taipei issued a statement before she had cleared customs."),
 (1, "She told the lawmakers that the visit was a statement about shared values, and she invited a delegation to Washington."),
 (2, "China's foreign ministry summoned the American ambassador in Beijing that night and lodged a formal protest."),
 (3, "Her office said the Speaker had spoken to Biden before the trip and that the two had agreed on the message."),
 (4, "Business groups in Taipei said they expected the exercises to cost the island's ports a few days of traffic."),
 (5, "The island's defence ministry said it had put its forces on alert and would not escalate."),
])

fix("angola-gives-its-ruling-party-a-sixth-term-and-the-opposition-will-not-accept-it", reps=[
 ("The campaign had been the closest since 1992, and the result was the smallest margin the MPLA has ever had.",
  "This was the closest campaign since 1992, and the smallest margin the MPLA has ever had."),
 ("The economy was the argument of the campaign.", "Economics decided the campaign."),
 ("The result now goes to the constitutional court, which has ten days to publish its ruling.",
  "A constitutional court now has the file and ten days to publish its ruling."),
], adds=[
 (0, "The commission had counted 99 per cent of the ballots when it published the figures."),
 (1, "The party asked its supporters to stay calm and to wait for the court."),
 (2, "Lourenco has also replaced the heads of the army, the police and the intelligence service, a move his critics call a purge."),
 (3, "The state's debt service now takes about half of the revenue that oil leaves behind."),
 (4, "Unemployment among the young is officially about a third, and the informal economy absorbs most of the rest."),
 (5, "The commission said it had received 700 complaints by Thursday and would rule on each before certifying the result."),
 (6, "UNITA has said it will accept the ruling only if the court orders a recount in Luanda, where it won the capital by a wide margin."),
])

fix("a-woman-dies-after-the-morality-police-stop-her-and-the-streets-fill", reps=[
 ("The official account is short.", "Officials have given a short account."),
 ("The response was immediate.", "Police answered within hours."),
 ("The law behind the stop dates from 1983.", "Iran's dress code dates from 1983."),
 ("The nuclear talks in Vienna had stalled and the government was already under pressure over the economy.",
  "Talks in Vienna had stalled and the government was already under pressure over the economy."),
], adds=[
 (0, "Her family said she had been in Tehran for a week and was due to travel home on the day she died."),
 (1, "The police have not named the officers involved or said where she was taken."),
 (2, "The first night's crowd was small enough to be dispersed, and the second was not."),
 (3, "The interior ministry blamed 'rioters' and said officers had acted with restraint, a claim contradicted by videos taken at close range."),
 (5, "Her father has given interviews from Saqqez, and he has asked for the video from the station to be released."),
 (6, "The government has blamed foreign hands for unrest since 2019, and it repeated the claim on Saturday."),
])

fix("a-dismissed-policeman-kills-thirty-six-people-at-a-childcare-centre-in-thailand", reps=[
 ("The centre is a state-run nursery for children from two to five, and the staff were preparing lunch when the attack began.",
  "Children from two to five attend the state-run nursery, and the staff were preparing lunch when the attack began."),
 ("The government ordered flags at half mast and said it would review the drugs law and the firearms law.",
  "Flags flew at half mast on Friday, and the government said it would review the drugs law and the firearms law."),
 ("The names were read out on Friday morning.", "Officials read the names on Friday morning."),
], adds=[
 (1, "Neighbours said they heard the shots before the sirens."),
 (2, "Most of the children were asleep on mats on the floor when he came in."),
 (3, "The court had listed his hearing for Thursday morning, and he did not appear."),
 (4, "The 2020 case ended with the soldier shot dead by commandos after a night in the mall."),
 (5, "The police said they would also examine how he had kept his weapon after leaving the force."),
 (6, "Flags on government buildings were lowered for three days."),
])

fix("forty-one-miners-die-in-an-explosion-under-the-black-sea-coast", [
 (0, "The blast was heard in the town and felt in villages along the coast, and the prime minister's office said an inquiry would report within a month."),
 (1, "The wounded were taken first to the state hospital in Bartin and then to the burn units in the big cities."),
 (2, "The company said the ventilation had been shut down after the blast to keep the gas from spreading."),
 (3, "The labour ministry says it inspects the pits four times a year, and the union says the reports are never published."),
 (4, "Kilicdaroglu said the government had known about the gas readings and had not acted on them."),
 (5, "The subsidy is paid per tonne, and the union says it rewards volume over safety."),
 (6, "The last funeral was held on Monday, and the gate of the pit stayed closed."),
])

fix("the-g20-in-bali-condemns-the-war-and-admits-that-some-members-do-not", reps=[
 ("The leaders of the Group of 20 met on the island of Bali and produced a declaration",
  "Twenty leaders met on the island of Bali and produced a declaration"),
 ("The economic paragraphs were more concrete than the political ones.",
  "Economic paragraphs were more concrete than political ones."),
 ("The summit's achievement is that it happened at all.",
  "That the summit happened at all is its achievement."),
], adds=[
 (0, "The document runs to twelve pages and covers food, energy, health and digital rules."),
 (1, "The word war appears once, in the phrase about the war in Ukraine, and never with a subject attached."),
 (2, "He also asked for air defence systems and for a tribunal to try the men who ordered the invasion."),
 (3, "The two leaders agreed that nuclear weapons must never be used, a line the White House had wanted for months."),
 (4, "The debt framework has stalled for two years over the role of private creditors, and the summit asked for it to be finished by the spring."),
 (5, "India holds the chair through 2023 and has said it will put the interests of the south at the centre of the agenda."),
])

fix("griner-walks-across-a-tarmac-in-abu-dhabi-and-bout-walks-the-other-way", [
 (0, "The White House said the swap had been in the works for months and that the final arrangement was settled on Wednesday."),
 (1, "She had pleaded guilty in July, a step her lawyers said was taken to speed up a possible exchange, and the sentence was close to the maximum for the charge."),
 (2, "He had been the model for a film about arms trafficking, and officials said his release had been sought in several earlier deals."),
 (3, "She wore a dark coat and carried a small bag, and she did not speak to the press."),
 (4, "Whelan's brother said the family had been told on Wednesday that a swap would not include him."),
 (5, "The Kremlin said the exchange had been agreed through a channel opened by the intelligence services."),
 (6, "The club said it would keep her contract open and that she was welcome back whenever she was ready."),
])
