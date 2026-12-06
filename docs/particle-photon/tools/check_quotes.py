# check_quotes.py: the quotations on particle-photon.html against their sources, word for word. Read only (it
# writes ..\reviews\BUILD-particle-photon_work\CHECKS_quotes.txt). Adapted from TR\docs\particle-electron\tools\
# check_quotes.py (itself from force-gravity-overlap's) by BUILD-particle-photon, 6 December 2026; no source is changed.
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for quotations
#      in curly quotation marks; each is looked up in the two archives of his messages, with runs of white
#      space read as one space and straight and curly quotation marks read alike.
#   2. The quotations of files and the approved prose (FILE_QUOTES below): each must be on the page and in its
#      file, read the same way.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "particle-photon.html")
OUTFILE = os.path.join(ART, "reviews", "BUILD-particle-photon_work", "CHECKS_quotes.txt")
APX = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\appendices"
WP18 = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp18_construction"
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
SITE = r"SITES\general-relativity\Internal-Spaces"
CHK = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\scratchpad_copy\attributes\check"
TRD = os.path.join(GR, "theory_repo", "docs")
CEN = r"LEAN\patterns\quarks\evidence\census-ed5\census.csv"
D6 = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D10 = os.path.join(GR, "Document_10_One_Causal_Boundary_for_Every_Observer_Holds_Exactly_Where_the_Integral_of_f_dr_"
                       "Between_Them_Is_Zero.html")
SPEC = os.path.join(TRD, "particle-photon", "SPEC.md")
FILE_QUOTES = [
    ("IN2 every listed whole has a positive rest energy, and light has none resolved",
     os.path.join(AX, "ATTRIBUTES_BY_SPACE_v0.1.md")),
    ("gamma CHARGE = <1 E-46 e [L]", CEN),
    ("OBSERVED through a QED model", CEN),
    ("OBSERVED (source-measured)", CEN),
    ("ASSUMED: no measurement found", CEN),
    ("MEASURED (conditional on light being transverse)", CEN),
    ("<1 E-18", CEN),
    ("with no relation between energy and frequency", D6),
    ("no observation of what an observer receives separates one surface for all from each observer's own", D10),
    ("are not inputs of this statement",
     r"LEAN\patterns\Pilot\Pages\InternalSpaces\Electric\E1\Targets.lean"),
    ("Every reading that the operation reverses is empty for it, so however the operation acts on the spatial "
     "vector, the image is a preparation of the same pattern.", SPEC),
    ("no additional internal space for the photon's polarization", SPEC),
    ("Newtons Theorie als erste Näherung", os.path.join(GR, "doc3", "EXHIBIT.md")),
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
    say("\n2. Quotations of files and the approved prose")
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
