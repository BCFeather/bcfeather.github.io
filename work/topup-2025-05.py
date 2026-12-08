#!/usr/bin/env python3
import os
R = "content/posts"
ADD = {
"two-embassy-staff-are-shot-outside-an-event-in-washington": (2, " The museum's director said the building would close for a week and that the lecture series would resume in a smaller room."),
"a-record-night-of-drones-and-missiles-falls-on-kyiv": (2, " The defence ministry's tally for the night was 213 drones destroyed and 41 missiles intercepted, and 12 missiles reached their targets."),
"aid-sites-open-inside-gaza-under-armed-guard": (6, " The foundation's spokesman said the model would extend to six sites by the end of June, and the agencies said they had no plans to return."),
"a-trade-court-blocks-the-tariffs-and-an-appeal-keeps-them": (5, " The treasury's receipts from the duties were running at about 8 billion dollars a month through the spring, which is what a refund would have to cover."),
}
for slug, (idx, s) in ADD.items():
    p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-" + slug + ".md")][0]
    t = open(p).read()
    head, sep, body = t.partition("\n---\n")
    paras = body.strip().split("\n\n")
    paras[idx-1] = paras[idx-1].rstrip() + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    print(slug[:56], len(" ".join(paras).split()))
