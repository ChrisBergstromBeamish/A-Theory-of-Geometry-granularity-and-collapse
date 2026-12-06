# check_quotes.py: the quotations on particle-w.html against their sources, word for word. Read only (it writes
# ..\reviews\BUILD-particle-w_work\CHECKS_quotes.txt). Adapted from TR\docs\particle-electron\tools\check_quotes.py
# by BUILD-particle-w, 6 December 2026; no source is changed.
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for quotations
#      in curly quotation marks; each is looked up in the two archives of his messages, with runs of white
#      space read as one space and straight and curly quotation marks read alike.
#   2. The quotations of files (FILE_QUOTES below; on the page each is a q.qs element or a quoted line): each must
#      be on the page and in its file, read the same way.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "particle-w.html")
OUTFILE = os.path.join(ART, "reviews", "BUILD-particle-w_work", "CHECKS_quotes.txt")
APX = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\appendices"
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
ED5 = r"LEAN\patterns\quarks\evidence\census-ed5"
LST = r"LEAN\patterns\quarks\evidence\census-ed2\work\text\rpp2026-list-w-boson.pdf.txt"
HAND = r"SITES\general-relativity\Attributes\Handedness\Handedness.md"
TRD = os.path.join(GR, "theory_repo", "docs")
BOS = os.path.join(APX, "III-bosons.md")
CEN = os.path.join(ED5, "census.csv")
FILE_QUOTES = [
    # the agreed appendix on the bosons
    ("missing sign-resolved UA1/UA2 candidate data and response", BOS),
    ("conditional on the invisible partner being neutral", BOS),
    ("is not one of the two conservation laws", BOS),
    ("possible internal spin-one sector", BOS),
    ("the charged and neutral weak distinctions use existing spin, charge, flavour and kinematic readings", BOS),
    ("The colour, gravitational-receiver and electric-receiver occupations of either W sign have no independent "
     "determination in these samples.", BOS),
    ("at [the W opportunity, daughter support and complete map for each sign]", BOS),
    ("an interaction varying the actual partner actions and supplying the work", BOS),
    # the earlier Handedness page
    ("Four free constants match two energies and two widths. The definition yields the half-height relation. It "
     "predicts none of the four constants.", HAND),
    ("They demonstrate that these distinctions can be expressed without an independent state of weak coupling.", HAND),
    ("Constraint on a charged process.", HAND),
    ("The physical parent and decay overlap remain to be constructed.", HAND),
    # the listing's text layer
    ("W − modes are charge conjugates of the modes below.", LST),
    ("3.23M W − → µ− νµ and 2.49M W − → e− νe events", LST),
    ("Test of CPT invariance.", LST),
    ("assuming no correlations", LST),
    ("corrected to a common theory description and PDF set", LST),
    ("has a probability of compatibility of 0.06% only", LST),
    ("OUR AVERAGE Error includes scale factor of 1.7", LST),
    ("ℓ indicates average over e, µ, and τ modes", LST),
    ("B(W → hadrons) = 1 − 3 B(W → ℓ ν)", LST),
    # census edition 5
    ("OBSERVED via daughters, on charge conservation (named premise)", CEN),
    ("W+ --> e+ nu = (10.71+-0.16)E-2 [D] [node S043.1]", CEN),
    ("OBSERVED through an electroweak model", CEN),
    ("OBSERVED (source-measured)", CEN),
    ("J=1 printed in header only", CEN),
    ("the database's family flag (Gauge and Higgs Bosons) with the row's cc_type", CEN),
    ("decoded from the Monte Carlo number by the numbering scheme's convention", CEN),
    ("default node for all charge states (flags 'D')", CEN),
    ("the mean of Q cos theta* (Q the W charge) was formed: 0.43 +- 0.07", CEN),
    ("<Q cos theta*> = <lambda><mu>/(J(J+1)), and 0 for J = 0 (rotation of angular-momentum states, conservation "
     "of J; M. Jacob, Lett. Nuovo Cimento 9, 826 (1958); law)", CEN),
    ("quark-antiquark and e-nu systems fully polarised with helicity +-1 (V-A coupling to fermions of negligible rest "
     "energy; IMPORT)", CEN),
    ("sea-sea contribution from structure functions (IMPORT)", CEN),
    ("MEASURED (conditional): the paper states agreement with spin 1; the exclusion of 0 and 2 is the agent's "
     "computation from the paper's formula", CEN),
    ("none on file: without the V-A polarisation the measured <Q cos theta*> constrains only "
     "<lambda><mu>/(J(J+1))", CEN),
    ("none on file, as for the W+", CEN),
    ("OUR EVALUATION: not from direct measurement, but evaluated from measurements of related quantities", CEN),
    ("(LHC-TeVatron M_{{W}} Working Group)", CEN),
    ("OUR AVERAGE: from weighted average of selected data", CEN),
    ("no node of this kind under the entry for this charge state", CEN),
    ("this is our step from the paper's formula, not the paper's statement", os.path.join(ED5, "measured_sources.csv")),
    ("none on file: the 1 + cos^2 theta form needs the +-1 spin components that the coupling premise supplies",
     os.path.join(ED5, "ew_relabel.csv")),
    # the Geometry's object file
    ("The W and Z rest energies and their ratio", os.path.join(AX, "OBJECT_GEOMETRY_v0.1.md")),
    ("Test 2: can M_W, M_Z and their ratio be written from a store's rest energy (IN1) and the strengths (CC3)?",
     os.path.join(AX, "OBJECT_GEOMETRY_v0.1.md")),
    ("NOT YET SHOWN.", os.path.join(AX, "OBJECT_GEOMETRY_v0.1.md")),
    # this document's specification
    ("the exact data will be provided with the output of lean proof w_instance.",
     os.path.join(TRD, "particle-w", "SPEC.md")),
    ("the exact data will be provided with the output of lean proof wz_rest_energies.",
     os.path.join(TRD, "particle-w", "SPEC.md")),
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
    nf = 0
    for q, path in FILE_QUOTES:
        with open(path, encoding="utf-8", errors="replace") as fh:
            src = norm(fh.read())
        on_page = norm(q) in text
        in_src = norm(q) in src
        if not (on_page and in_src):
            bad += 1
            nf += 1
        say("%s on the page: %s; in %s: %s  %s" % ("ok  " if on_page and in_src else "FAIL", on_page,
                                                   os.path.basename(path), in_src, q[:100]))
    say("quotations of files: %d, not found: %d" % (len(FILE_QUOTES), nf))
    say("\nNOT FOUND", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
