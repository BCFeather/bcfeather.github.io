import os
R = "content/posts"
p = [os.path.join(R, n) for n in os.listdir(R) if n.endswith("-the-hunger-numbers-get-worse-while-the-strait-is-shut.md")][0]
t = open(p).read()
a = "A farmer in Malawi who buys fertiliser at planting pays about 40 per cent more than last season for the same harvest."
b = "A farmer in Malawi who buys fertiliser at planting pays about 40 per cent more than last season for the same harvest, and the cooperative that extends the credit has raised its rate twice."
assert a in t
t = t.replace(a, b, 1)
open(p, "w").write(t)
print(len(t.partition("\n---\n")[2].split()))
