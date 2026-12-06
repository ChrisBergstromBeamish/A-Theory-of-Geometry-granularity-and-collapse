# check_quotes.py: the quotations on particle-muon.html against their sources, word for word. Read only (it
# writes ..\reviews\BUILD-particle-muon_work\CHECKS_quotes.txt). Adapted from TR\docs\force-gravity-overlap\tools\
# check_quotes.py by BUILD-quark-attributes, 6 December 2026, for quark-up and particle-electron the same day, and
# for particle-muon by BUILD-particle-muon (its FILE_QUOTES: the listing, the census, the decay draft, the
# handedness page, the SPEED-3 README, the Magnetism page); no source is changed.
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
PAGE = os.path.join(ART, "particle-muon.html")
OUTFILE = os.path.join(ART, "reviews", "BUILD-particle-muon_work", "CHECKS_quotes.txt")
LIST = r"LEAN\patterns\quarks\evidence\census-ed2\work\text\rpp2026-list-muon.pdf.txt"
CEN5 = r"LEAN\patterns\quarks\evidence\census-ed5\census.csv"
SITE_GR = r"SITES\general-relativity"
APX = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\appendices"
WP18 = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp18_construction"
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
SITE = r"SITES\general-relativity\Internal-Spaces"
CHK = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\scratchpad_copy\attributes\check"
TRD = os.path.join(GR, "theory_repo", "docs")
FILE_QUOTES = [
    ("fixes a dictionary by hand", os.path.join(APX, "III-leptons.md")),
    ("the exact data will be provided with the output of lean proof muon_instance.",
     os.path.join(TRD, "particle-muon", "SPEC.md")),
    ("OBSERVED through a QED model", os.path.join(TRD, "particle-muon", "SPEC.md")),
    ("OBSERVED via daughters, on charge conservation (named premise)", CEN5),
    ("cc_type S (self-conjugate state) on a charged row", CEN5),
    ("J=1/2 printed in header only", CEN5),
    ("not reached: R. L. Garwin, L. M. Lederman, M. Weinrich, Phys. Rev. 105, 1415 (1957), "
     "doi:10.1103/PhysRev.105.1415; V. W. Hughes, D. W. McColm, K. Ziock, R. Prepost, Phys. Rev. Lett. 5, 63 "
     "(1960), doi:10.1103/PhysRevLett.5.63", CEN5),
    ("decoded from the Monte Carlo number by the numbering scheme's convention", CEN5),
    ("default node for all charge states", CEN5),
    ("~100E-2 [V]", CEN5),
    ("interpret the result in terms of muon-electron charge ratio", LIST),
    ("(g−2)/2 = R/(λ−R)", LIST),
    ("A test of CPT invariance", LIST),
    ("supersedes WEBBER 11", LIST),
    ("Systematic error was increased by us.", LIST),
    ("additive conservation law for lepton family number", LIST),
    ("A nonzero value is forbidden by both T invariance and P invariance.", LIST),
    ("µ+ modes are charge conjugates of the modes below", LIST),
    ("The original evaluation and its uncertainties are not yet read at the source.",
     os.path.join(TRD, "collapse-decay", "codex_draft", "CollapseDecay.lean")),
    ("Muon decay (Garwin, Lederman and Weinrich): 3.6 for a source with no prepared hadron",
     os.path.join(TRD, "attr-handedness", "attr-handedness.html")),
    ("the extract does not state the bound-state theory in that ratio",
     r"LEAN\patterns\internal-wave-speed\README.md"),
    ("involves bound-state quantum electrodynamics", os.path.join(SITE_GR, "Attributes", "Magnetism", "Magnetism.md")),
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
