#!/usr/bin/env python3
import os
R = "content/posts"
P = os.path.join(R, "2025-10-01-a-shutdown-begins-after-the-stopgap-fails.md")
t = open(P).read()
pairs = [
("The dispute is about health insurance and about the standing of the two chambers.", "Health insurance and the standing of the two chambers are what the dispute is about."),
("The economic arithmetic is small in the first weeks and larger later.", "Arithmetic is small in the first weeks and larger later."),
("The politics are where both sides have placed their bets.", "Politics is where both sides have placed their bets."),
]
for a, b in pairs:
    if a not in t:
        print("MISS", a[:40])
        continue
    t = t.replace(a, b, 1)
open(P, "w").write(t)
print("shutdown words", len(t.partition("\n---\n")[2].split()))
