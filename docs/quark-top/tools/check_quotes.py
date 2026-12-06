# check_quotes.py: the quotations on quark-top.html against their sources, word for word. Read only (it
# writes ..\reviews\CHECKS_quotes.txt). Adapted from TR\docs\quark-bottom\tools\check_quotes.py by
# BUILD-quark-top, 6 December 2026 (its list of file quotations is this page's); the source is not changed.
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
PAGE = os.path.join(ART, "quark-top.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
SITE = r"SITES\general-relativity\Internal-Spaces"
TRD = os.path.join(GR, "theory_repo", "docs")
IIIT = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\appendices\III-top.md"
QS17 = r"LEAN\patterns\quarks\reports\QS-17"
TOPL = r"LEAN\patterns\quarks\Quarks\Top"
UNI = r"LEAN\patterns\evidence\UNI-13"
FILE_QUOTES = [
    ("No instrument in the packet resolves those signed electric modes inside a tagged whole.",
     os.path.join(SITE, "Electric-Charge", "Patterns.md")),
    ("The twelve quark rows are assignments of", os.path.join(SITE, "Electric-Charge", "Patterns.md")),
    ("Assigning a particular jet to a particular parent is an inference.", IIIT),
    ("None of this calculation singles out a top flavour.", IIIT),
    ("the seven specified local actions and preparations, electric P5", IIIT),
    ("The hadron residual has no top row on which to test them.", IIIT),
    ("Thus even the signed electric reading, spin doublet and all seven unsigned energies together leave the species "
     "unidentified.", IIIT),
    ("A finite null observation alone does not establish empty mathematical support.", IIIT),
    ("In the neutral case the electric receiver force is zero even though the addressed mode has circulation", IIIT),
    ("No increase in the precision of these rows can measure", IIIT),
    ("At zero determinant an inversion cannot distinguish the two true signs.", IIIT),
    ("Without either input, a histogram filled from the conventional intermediate chain would test the supplied chain "
     "against itself.", IIIT),
    ("is a fixture energy, with no conversion to a top rest energy", IIIT),
    ("A signed and spatially registered probe would distinguish these two colour operations.", IIIT),
    ("Equal candidate energies supply no equality test of the two physical lifetimes.", IIIT),
    ("conditional on CU-P11 and", IIIT),
    ("A lepton sign alone supplies neither a jet's initiating signed flavour nor the invisible particle's identity.", IIIT),
    ("An independently measured angular bin distinguishes two candidate", IIIT),
    ("Sign-resolved rest-energy reductions and decay-time distributions from independently tagged top and antitop "
     "samples, with each extraction traced as in III-21.", IIIT),
    ("Independently calibrated signed flavour association and lepton-sign, energy, angle and recoil distributions for "
     "both parents, with the actual cuts and backgrounds.", IIIT),
    ("Charge-separated CDF and DØ samples with exposure and response.", os.path.join(QS17, "gaps.json")),
    ("Which decoder reads the physical antiparticle, and where the imaginary unit sits.", os.path.join(QS17, "gaps.json")),
    ("How an outside probe registers an internal mode is not yet understood.", os.path.join(QS17, "gaps.json")),
    ("stops at registry entry 2.1 (just is); how the collapse works is out of scope", os.path.join(QS17, "gaps.json")),
    ("differential acceleration at a calibrated tidal gradient against independently measured receiver "
     "susceptibilities, with ordinary moments matched", os.path.join(QS17, "receipt.json")),
    ("the onsets of the local changes at separated participants of one prepared correlated configuration on "
     "registered clocks, latencies removed", os.path.join(QS17, "receipt.json")),
    ("an internal-interval reading on a tagged antiparticle beside a matter reference", os.path.join(QS17, "receipt.json")),
    ("separately calibrated signed lepton-energy endpoints at independently supplied rest energies",
     os.path.join(QS17, "receipt.json")),
    ("No frozen roster file carries a topness column", os.path.join(TOPL, "Wholes.lean")),
    ("Its occupation and full decoder would be new input", os.path.join(TOPL, "Anti.lean")),
    ("f = 0.88 ± 0.13 (stat)±0.11 (syst)", os.path.join(UNI, "top", "top_charge_primary.json")),
    ("0.64+-0.08", os.path.join(UNI, "pd", "census_ed5_top_rows.csv")),
    ("172.60+-0.27", os.path.join(UNI, "pd", "census_ed5_top_rows.csv")),
    ("1.42+0.19-0.15", os.path.join(UNI, "pd", "census_ed5_top_rows.csv")),
    ("-0.15+-0.20", os.path.join(UNI, "pd", "top_pdg_nodes.csv")),
    ("Which reading is physical is not yet understood.", os.path.join(TRD, "attr-antiparticle", "SPEC.md")),
    ("the exact data will be provided with the output of lean proof Quarks.All.Constants.",
     os.path.join(TRD, "quark-top", "SPEC.md")),
    ("the exact data will be provided with the output of lean proof Quarks.All.Table.",
     os.path.join(TRD, "quark-top", "SPEC.md")),
    ("the rest amount does not enter", os.path.join(TRD, "quark-up", "SPEC.md")),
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
