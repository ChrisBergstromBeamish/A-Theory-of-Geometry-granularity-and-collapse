# check_quotes.py: the quotations on particle-electron.html against their sources, word for word. Read only (it
# writes ..\reviews\CHECKS_quotes.txt). Adapted from TR\docs\force-gravity-overlap\tools\check_quotes.py by
# BUILD-quark-attributes, 6 December 2026, and for quark-up by BUILD-quark-up the same day; no source is changed.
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
PAGE = os.path.join(ART, "particle-electron-neutrino.html")
OUTFILE = os.path.join(ART, "reviews", "BUILD-particle-electron-neutrino_work", "CHECKS_quotes.txt")
# Adapted for particle-electron-neutrino by BUILD-particle-electron-neutrino, 6 December 2026: its own file quotes;
# a source that is an HTML page is read as its visible text (pagetext.Page).
APX = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\appendices"
WP18 = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp18_construction"
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
SITE = r"SITES\general-relativity\Internal-Spaces"
CHK = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\scratchpad_copy\attributes\check"
TRD = os.path.join(GR, "theory_repo", "docs")
NU = (r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp39_second_paper\codex_engine"
      r"\exchanges\pat_III-pat-fl\ws_empty\evidence\III-pat\neutrinos.md")
CEN = r"LEAN\patterns\particle-patterns\ParticlePatterns\CensusEd3\Batch01.lean"
HANDL = r"LEAN\patterns\particle-patterns\ParticlePatterns\Handedness.lean"
III = os.path.join(APX, "III-leptons.md")
FILE_QUOTES = [
    ("no node of this kind under the entry for this charge state", CEN),
    ("decoded from the Monte Carlo number by the numbering scheme's convention", CEN),
    ("ASSUMED: the helicity experiment measures the sign of the spin component, not J", CEN),
    ("and 100% negative helicity of the neutrinos emitted in orbital electron capture.", CEN),
    ("Limit assumes that charge asymmetries between particles are not anti-correlated.", NU),
    ("Given troubling systematics which result in improbably negative estimators of m(nu_{{e}})**2(eff)"
     "==Sum(i)|U(ei)|**2 mass**2(nu_{{i}}), in many experiments, we use only KRAUS 2005, LOBASHEV 1999, and "
     "AKER 2025A for our average.", NU),
    ("The quoted 90% is for Credibility, not Confidence Level.", NU),
    ("Measurements of delta come from atmospheric and accelarator experiments looking at nu_{{e}} appearance.", NU),
    ("ADAMSON 2013B quotes this difference as a negative of our convention.", NU),
    ("Depending on interaction strength G(R) where G(R) <G(F).", NU),
    ("The masses can be different for a Dirac neutrino in the absence of CPT invariance.", NU),
    ("[Sum|U(lepton j)|**2 Gamma(j) mass(j)]**-1", NU),
    ("SK combined; Based on phi_{{ES}}", NU),
    ("On free coherent propagation alone there is no split on the given evolution", III),
    ("Converting it into a neutrino identity or an absolute energy would require a specific nuclear and leptonic "
     "transition amplitude and its calibration.", III),
    ("stopped at its actual emitted profile", III),
    ("On that branch a tag that changes by free beating on the pattern's own clock belongs to a pattern of positive "
     "rest energy", III),
    ("conditionally constructed on", III),
    ("It is a statement about room.", os.path.join(TRD, "attr-mixing", "attr-mixing.html")),
    ("Full one-bin support for the neutrino pair requires a zero opposite-helicity bin and a positive populated bin.",
     HANDL),
    ("the exact data will be provided with the output of lean proof electron_neutrino_instance.",
     os.path.join(TRD, "particle-electron-neutrino", "SPEC.md")),
    ("(Γν/Γℓ)SM = 1.991±0.001", os.path.join(TRD, "particle-electron-neutrino", "SPEC.md")),
    ("The listings specify effective kinematic combinations. For example the tritium interpretation uses "
     "Σj|Uej|²Dj². The associated estimator, S066M2E, is −0.14 (+0.13, −0.15) eV², AC. A negative central "
     "estimator for that quantity supplies no negative-energy observation.",
     os.path.join(TRD, "pattern-inertia", "pattern-inertia.html")),
    ("Which reading is physical is not yet understood.", os.path.join(TRD, "attr-antiparticle", "attr-antiparticle.html")),
    ("a whole whose flavour reading changes in flight has positive elapsed own time over the flight, hence",
     os.path.join(GR, "theory_repo", "plan", "OPEN_PROOFS_REGISTER.md")),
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
            raw = fh.read()
        src = norm(Page(raw).text if path.endswith(".html") else raw)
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
