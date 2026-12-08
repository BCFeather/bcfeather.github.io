#!/usr/bin/env python3
import os
R = "content/posts"
p = [os.path.join(R, n) for n in os.listdir(R) if "the-white-house-moves" in n][0]
t = open(p).read()
t = t.replace("and she sued rather than resign", "and she chose to sue instead of resigning", 1)
t = t.replace("learned of it from the news rather than from the White House", "learned of it from the news, before any call came from the White House", 1)
open(p, "w").write(t)
print(len(" ".join(t.partition("\n---\n")[2].split()).split()))
