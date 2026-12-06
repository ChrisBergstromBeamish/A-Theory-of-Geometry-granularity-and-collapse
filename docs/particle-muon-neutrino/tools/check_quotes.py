# check_quotes.py: the quotations on particle-muon-neutrino.html against their sources, word for word. Read only
# (it writes ..\reviews\BUILD-particle-muon-neutrino_work\CHECKS_quotes.txt). Adapted from
# TR\docs\particle-electron\tools\check_quotes.py (itself from force-gravity-overlap's, quark-attributes' and
# quark-up's) by BUILD-particle-muon-neutrino, 6 December 2026; no source is changed. Changes: the page, the output
# and the list FILE_QUOTES.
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
PAGE = os.path.join(ART, "particle-muon-neutrino.html")
OUTFILE = os.path.join(ART, "reviews", "BUILD-particle-muon-neutrino_work", "CHECKS_quotes.txt")
NU = (r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp39_second_paper\codex_engine"
      r"\exchanges\pat_III-pat-fl\ws_empty\evidence\III-pat\neutrinos.md")
CENSUS = r"LEAN\patterns\quarks\evidence\census-ed5\census.csv"
SITE_GR = r"SITES\general-relativity\Internal-Spaces"
APX = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\appendices"
WP18 = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp18_construction"
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
SITE = r"SITES\general-relativity\Internal-Spaces"
CHK = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\scratchpad_copy\attributes\check"
TRD = os.path.join(GR, "theory_repo", "docs")
LEP = os.path.join(APX, "III-leptons.md")
FILE_QUOTES = [
    # the frozen database extraction
    ("This ratio is based on the observation of 215 events compared to an expectation of 336+-14 without "
     "oscillations.", NU),
    ("Based on the observation of 112 events when 158.1+9.2-8.6 were expected without oscillations.", NU),
    ("5 nu_mu --> nu_tau appearance candidates with an expected background of 0.25+-0.05 events", NU),
    ("applies to all neutrino flavors which are light enough (<5 keV) to be emitted from globular-cluster red "
     "giants", NU),
    ("light enough (<1 keV)", NU),
    ("The limit applies to all flavors.", NU),
    ("millicharge which is common for all three neutrino flavors", NU),
    ("ADAMSON 2013B quotes this difference as a negative of our convention.", NU),
    ("is performed independently", NU),
    # the census, edition 5
    ("header text is cut off at 'Other properties (mean lifetime, magnetic moment, charge and'; no status given",
     CENSUS),
    ("no node of this kind under the entry for this charge state", CENSUS),
    ("decoded from the Monte Carlo number by the numbering scheme's convention", CENSUS),
    ("MEASURED (conditional on detailed balance)", CENSUS),
    ("OBSERVED via daughters, on charge conservation (named premise)", CENSUS),
    ("no quantum-number line printed", CENSUS),
    # the agreed appendix on the leptons
    ("operational channel definitions", LEP),
    ("with the charged partner", LEP),
    ("conditionally constructed on the seven local interfaces", LEP),
    ("An unmeasured nuclear excitation or another invisible daughter changes this reading.", LEP),
    ("On free coherent propagation alone there is no split on the given evolution", LEP),
    ("the independently signed beam exposure, positive-target response and intrinsic daughter channel.", LEP),
    ("the tagged beam mixture and the physical source and detector rows distinguishing appearance from loss.", LEP),
    ("stopped at its actual emitted profile, energy ownership, recoil and baseline distribution", LEP),
    # this document's specification; the antiparticle page; the published pages (the approved prose)
    ("the exact data will be provided with the output of lean proof muon_neutrino_instance.",
     os.path.join(TRD, "particle-muon-neutrino", "SPEC.md")),
    ("Which reading is physical is not yet understood.", os.path.join(TRD, "attr-antiparticle", "SPEC.md")),
    ("from the pion reference and the outgoing muon momentum", os.path.join(SITE_GR, "Inertia", "Patterns.md")),
    ("None of those measurements identifies six absolute inertia energies",
     os.path.join(SITE_GR, "Inertia", "Patterns.md")),
    ("No separately tagged gravitational reading.", os.path.join(SITE_GR, "Gravitational-Coupling", "Patterns.md")),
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
