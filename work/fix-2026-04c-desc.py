import os
R = "content/posts"
p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-iran-says-the-strait-is-back-under-its-control.md")][0]
t = open(p).read()
old = "description: A day after the waterway reopened, the Iranian military said the arrangement had reverted because Washington had broken its promises, and the tankers that had turned north began to turn back.*"
import re
m = re.search(r"^description:.*$", t, re.M)
print(len(m.group(0)) - len("description: "))
new = "description: A day after the waterway reopened, Iran's military said the arrangement had reverted, accusing Washington of broken promises, and the tankers heading north turned back."
t = t[:m.start()] + new + t[m.end():]
open(p, "w").write(t)
print(new)
print(len(new[len("description: "):]))
