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

edit("two-shocks-forty-seconds-apart-on-the-bocon-fault", [
 ("The seismology is what makes the sequence unusual.", "Seismology is what makes the sequence unusual."),
 ("The infrastructure is the part that will decide the recovery.", "Infrastructure is what will decide the recovery."),
 ("The political frame is unusual for the region.", "Politics makes the frame unusual for the region."),
 ("The comparison that the seismologists made is the one the country will remember.", "Seismologists made the comparison the country will remember."),
], [
 (1, " The depth is the reason the shaking reached so far."),
 (4, " Both systems were fragile before the ground moved."),
 (5, " The agencies are the channel the government has left."),
])

edit("the-senate-votes-and-then-votes-again", [
 ("The instrument is the interesting part of the story.", "Instrument is the interesting part of the story."),
 ("The substance that the votes were about is the war that the memorandum of 17 June has paused.", "Substance that the votes were about is the war the memorandum of 17 June has paused."),
 ("The public opinion behind the vote is the number the strategists watch.", "Public opinion behind the vote is the number the strategists watch."),
], [
 (2, " The reversal took two hours of debate."),
 (4, " The strikes on the ports began in April."),
 (5, " The coalition is governing on that number."),
 (6, " That is the arithmetic the leadership will keep in mind."),
])

edit("ouagadougou-cuts-the-last-western-thread", [
 ("The break is the last step of a sequence.", "Diplomatic rupture is the last step of a sequence."),
 ("The military reason is the war the government is losing.", "Its military reason is the war the government is losing."),
 ("The regional context is the one that makes the break less isolated than it looks.", "Regionally the break is less isolated than it looks."),
 ("The wider consequence is the one the Europeans will count.", "Wider consequences are what the Europeans will count."),
], [
 (1, " The statement named interference and it named no incidents."),
 (3, " The auxiliaries have suffered heavy casualties in the north."),
 (5, " Gold exports have been the channel that survived the sanctions."),
])

edit("a-light-aircraft-hits-the-tower-in-the-capital", [
 ("The airspace is the question the investigation will start with.", "Airspace is the question the investigation will start with."),
 ("The aircraft type has a short record and a domestic one.", "Its type has a short record and a domestic one."),
 ("The safety system that this event will test is the one that the country built after the accidents of the 2010s.", "Safety system that this event will test is the one built after the accidents of the 2010s."),
 ("run around the city rather than over it", "run around the city and not over it"),
 ("depends on the transponders and on the filings rather than on the controllers' eyes", "depends on the transponders and the filings, not on the controllers' eyes"),
], [
 (1, " The images that circulated showed the wing resting against the facade."),
 (3, " The district closed two streets for the afternoon."),
 (6, " The answers will come in the report."),
])

edit("pakistan-strikes-across-the-border-again", [
 ("The Afghan response was formal and it was limited.", "Afghan response was formal and limited."),
 ("The pattern is now established and it runs both ways.", "Its pattern is established and it runs both ways."),
 ("The domestic politics of the operation are the part that the government wanted.", "Domestic politics of the operation are the part the government wanted."),
 ("framed as counter-terrorism rather than as a border action", "framed as counter-terrorism and not as a border action"),
 ("names a faction rather than a country", "names a faction instead of a country"),
], [
 (1, " The operation lasted about six hours."),
 (2, " The group has claimed bombings through the spring."),
 (6, " That arrangement is now strained."),
])
