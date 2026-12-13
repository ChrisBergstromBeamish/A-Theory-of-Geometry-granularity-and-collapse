"""hpm3_quotes.py -- DERIVE-HP-MOTION: every quotation of the author, found word for word in the archives.

Run: python -I -B -X utf8 hpm3_quotes.py   (writes hpm3_quotes_output.txt beside itself)
The archives: GR-Dec 3\\chris_words and design-engine-round-loop\\PHYSICS_SPRINT_ONE_v0.1\\wp10_gr\\chris_words_2026-11-12.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "hpm3_quotes_output.txt")
GRDEC3 = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", ".."))
ARCH = [os.path.join(GRDEC3, "chris_words"),
        os.path.join(os.path.expanduser("~"), "projects", "design-engine-round-loop", "PHYSICS_SPRINT_ONE_v0.1",
                     "wp10_gr", "chris_words_2026-11-12")]

QUOTES = [
    ("msg_534", "In our model, we can represent the gravitational curvature in a gausian surface by a point mass."),
    ("msg_641", "We can take anything, and represent it with a point mass. We can also find the mass equivalent of "
                "potential energy and represent that potential energy as a point mass."),
    ("msg_641", "Let's make sure we've solved the general case."),
    ("msg_1214", "For now, we don't know how the universe encodes the rest energy."),
    ("msg_1214", "we just know that the curvature is determined by the potential energy's rest-energy equivalent."),
    ("msg_1214", "The full proof will require several hundred pages and additional physics."),
    ("msg_1190", "The kinetic energy has a mass, and the curvature needs to cancel the mass."),
    ("msg_1190", "I would use the thought experiment of the time invariance of the force between two gaussian surfaces "
                 "for both a infinitely shell mass of objects falling inwards, and charged particles expending outwards."),
    ("msg_1190", "Don't even compare. If you do that, you might drift."),
    ("msg_1223", "It's just the mathematical definition of curvature on m3,1."),
    ("msg_1506", "What is rest energy? It's charge, momentum. Mass is kind of the ability to curve space."),
    ("msg_1506", "Mass is the amount of curvature of m3,1."),
    ("msg_1506", "We've said that the total energy has to show up in curvature."),
]


def files_for(tag):
    out = []
    for d in ARCH:
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if fn.startswith(tag + "_") and fn.endswith(".txt"):
                out.append(os.path.join(d, fn))
    return out


lines, res = [], []
for tag, q in QUOTES:
    found = []
    for path in files_for(tag):
        with open(path, encoding="utf-8") as fh:
            if q in fh.read():
                found.append(os.path.basename(os.path.dirname(path)) + "/" + os.path.basename(path))
    ok = len(found) > 0
    res.append(ok)
    lines.append(f"{tag}: {ok}  {q[:70]}{'...' if len(q) > 70 else ''}  -> {found}")
lines.append("")
lines.append(f"SUMMARY: {sum(res)} of {len(res)} quotations found word for word; all: {all(res)}")
with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
