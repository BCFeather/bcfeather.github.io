import os
import re
import sys

sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import check

D = "/home/user/Doubao/chats/38448924076113666/repo/content/posts"

FIX = {
    "2022-01-04-xian-locks-down-13-million-people-and-its-delivery-networks-buckle": [
        ("as something that happened to them rather than something they could comply with",
         "as something that happened to them, and not as something they could comply with"),
        ("is a limit rather than an accident", "is a limit, and not an accident"),
    ],
    "2022-01-24-webb-fires-its-thrusters-and-settles-into-an-orbit-at-l2": [
        ("circling a point in space rather than orbiting a body",
         "circling a point in space instead of orbiting a body"),
        ("a wide loop around the point rather than a fixed position",
         "a wide loop around the point, and not a fixed position"),
    ],
    "2022-01-18-hong-kong-culls-two-thousand-hamsters-after-a-pet-shop-worker-catches-delta": [
        ("would not remove the risk of the virus returning through other imports.",
         "would not remove the risk of the virus returning through other imports, since the trade had many routes and few inspectors."),
    ],
    "2022-01-27-a-tankers-spill-coats-peruvian-beaches-and-repsol-blames-the-waves": [
        ("the first disbursements had not arrived by the end of January.",
         "the first disbursements had not arrived by the end of January, and the boats stayed tied up."),
    ],
    "2022-01-07-a-pig-heart-with-ten-gene-edits-keeps-a-dying-man-alive-at-maryland": [
        ("for antibodies to read.", "for antibodies to read, and the immune system reads all of it."),
    ],
}


def parse(path):
    text = open(path).read()
    _, fm, body = text.split("---", 2)
    return dict(
        slug=re.search(r'slug: "([^"]+)"', fm).group(1),
        title=re.search(r'title: "([^"]+)"', fm).group(1),
        date=re.search(r'date: "([^"]+)"', fm).group(1),
        cat=re.search(r"categories: \[([^\]]+)\]", fm).group(1),
        description=re.search(r'description: "(.*)"', fm).group(1),
        body=body.strip(),
    )


bad = 0
for stem, reps in FIX.items():
    path = os.path.join(D, stem + ".md")
    text = open(path).read()
    for old, new in reps:
        if old not in text:
            print("MISS", stem[:38], "|", old[:50])
            bad += 1
            continue
        text = text.replace(old, new, 1)
    open(path, "w").write(text)

for stem in FIX:
    warns, words = check(parse(os.path.join(D, stem + ".md")))
    print("%-58s %4dw %s" % (stem[:58], words, " ".join(warns)))
    bad += bool(warns)
print("bad", bad)
raise SystemExit(1 if bad else 0)
