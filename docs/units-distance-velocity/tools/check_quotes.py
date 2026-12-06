# check_quotes.py: the quotations on units-distance-velocity.html against their sources, word for word.
# Read only (it writes ..\reviews\CHECKS_quotes.txt). Adapted (BUILD-units-distance-velocity, 6 December
# 2026) from collapse-velocity's copy of GR-Dec 3\doc3\tools\check_quotes.py; neither is changed. Changed
# here: the page and the quotations of files (the earlier page, Documents 6 and 11, SA-4's source, two
# checks, a README).
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for
#      quotations in curly quotation marks; each is looked up in the two archives of his messages
#      (GR-Dec 3\chris_words\ and PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\), with runs of
#      white space read as one space and straight and curly quotation marks read alike.
#   2. The quotations of files (FILE_QUOTES below): each looked up in its file the same way.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "units-distance-velocity.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
OLD = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"
ARCHIVES = [os.path.join(GR, "chris_words"), OLD]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
TR = os.path.join(GR, "theory_repo")
EARLIER = (r"SITES\general-relativity\Relativity"
           r"\The-Fundamental-Units-of-Distance-and-Velocity\index.html")
D6 = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D11 = os.path.join(GR, "Document_11_As_Time_Along_a_Body_Has_No_Bound_Where_the_Clock_Rate_Is_Zero_and_Runs_the_"
                       "Other_Way_Past_It_in_Every_Continued_Account_of_an_Observer_in_Free_Motion.html")
IWS_README = r"SITES\particle-reconstruction-lean-proofs\internal-wave-speed\README.md"
FILE_QUOTES = [
    # the earlier page (7.5)
    ("this rests on an imported clock", EARLIER),
    ("Taking it to be the speed of light timed with lamps and mirrors is an imported premise", EARLIER),
    ("no step carries them to another observer", EARLIER),
    ("The proofs trace it to Millikan's oil drops", EARLIER),
    ("0.86% and 0.82%", EARLIER),
    ("one free scale remains", EARLIER),
    # published pages (7.8)
    ("The holding force per unit rest amount is the same for every body at a place", D6),
    ("a clock, ruler or quantum of a given make reads the same own value at every place", D11),
    # general relativity's premises as SA-4's source names them (E2, E3, 6)
    ("every clock at one place runs at one rate, whatever it is made of", os.path.join(AX, "SECONDARY_AXIOMS_v0.6.md")),
    ("clocks and rulers read components of one metric shared by every observer",
     os.path.join(AX, "SECONDARY_AXIOMS_v0.6.md")),
    # files (3.3, 5)
    ("No derivation on file makes the unit a floor, and none shows that it is not one.",
     os.path.join(TR, "docs", "cosmo-closure", "reviews", "CHECK-COSMO-CLOSURE.md")),
    ("No kernel replay or guard audit was run in the project for this unit", IWS_README),
    ("6.674 30(15) x 10-11 m3 kg-1 s-2", os.path.join(TR, "specs", "THEORY_COMMON.md")),
]
sys.path.insert(0, HERE)
from pagetext import Page  # noqa: E402

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip().lower()


def corpus():
    texts = []
    for root in ARCHIVES:
        for dp, _dn, fns in os.walk(root):
            for fn in fns:
                if fn.endswith((".txt", ".md")):
                    with open(os.path.join(dp, fn), encoding="utf-8", errors="replace") as fh:
                        texts.append(norm(fh.read()))
    return texts


def main():
    with open(PAGE, encoding="utf-8") as fh:
        pg = Page(fh.read())
    texts = corpus()
    bad = 0
    n = 0
    say("1. The author's words")
    for _s0, _e0, line in pg.lines():
        for m in re.finditer(r"The author \(([^)]*)\)", line):
            tail = line[m.end():]
            nxt = tail.find("The author (")
            if nxt >= 0:
                tail = tail[:nxt]
            for q in re.findall(r"“(.*?)”", tail):
                n += 1
                ok = any(norm(q) in t for t in texts)
                if not ok:
                    bad += 1
                say("%s  (%s)  %s" % ("ok  " if ok else "MISSING", m.group(1), q[:150]))
            if not re.search(r"“", tail):
                say("NOTE no quotation after: The author (%s)" % m.group(1))
    say("quotations of the author: %d, not found: %d" % (n, bad))
    say("\n2. Quotations of files")
    text = norm(pg.text)
    for q, path in FILE_QUOTES:
        with open(path, encoding="utf-8", errors="replace") as fh:
            src = norm(fh.read())
        on_page = norm(q) in text
        in_src = norm(q) in src
        if not (on_page and in_src):
            bad += 1
        say("%s on the page: %s; in %s: %s  %s" % ("ok  " if on_page and in_src else "FAIL", on_page,
                                                   os.path.basename(path), in_src, q[:100]))
    say("\nNOT FOUND", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
