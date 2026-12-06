# check_quotes.py: the quotations on particle-tau.html against their sources, word for word. Read only (it
# writes ..\reviews\BUILD-particle-tau_work\CHECKS_quotes.txt). Adapted from TR\docs\force-gravity-overlap\tools\
# check_quotes.py by BUILD-quark-attributes, 6 December 2026, for quark-up and particle-electron the same day, and
# for particle-tau by BUILD-particle-tau (the tau's quotations; the ligatures of the listing's text layer read as
# letters); no source is changed.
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
PAGE = os.path.join(ART, "particle-tau.html")
OUTFILE = os.path.join(ART, "reviews", "BUILD-particle-tau_work", "CHECKS_quotes.txt")
APX = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\appendices"
WP18 = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp18_construction"
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
SITE = r"SITES\general-relativity\Internal-Spaces"
CHK = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\scratchpad_copy\attributes\check"
TRD = os.path.join(GR, "theory_repo", "docs")
LISTING = r"LEAN\patterns\quarks\evidence\census-ed2\work\text\rpp2026-list-tau.pdf.txt"
CENSUS = r"LEAN\patterns\particle-patterns\ParticlePatterns\CensusEd3\Batch01.lean"
III = os.path.join(APX, "III-leptons.md")
TSPEC = os.path.join(TRD, "particle-tau", "SPEC.md")
FILE_QUOTES = [
    ("A flight length measures distance. Conversion to age requires the parent momentum and a registered clock.", III),
    ("A combined lifetime supplies no independent test of equality between signs.", III),
    ("For the pion in a tau decay", III),
    ("with the last unit from", III),
    ("A nucleus, a lepton and a photon receive no invented hadronic", III),
    ("carried-clock premise", III),
    ("the exact data will be provided with the output of lean proof tau_instance.", TSPEC),
    ("OBSERVED through a QED model", TSPEC),
    ("OBSERVED via daughters, on charge conservation (named premise)", CENSUS),
    ("The abrupt threshold observed between EcM=3.52 and 3.57 GeV (Fig. 3) argues against the assignment of integer spin",
     CENSUS),
    ("MEASURED (conditional): integer spin argued against; spin 3/2 not explicitly excluded", CENSUS),
    ("cc_type S (self-conjugate state) on a charged row", CENSUS),
    ("lepton code: no quark content", CENSUS),
    ("decoded from the Monte Carlo number by the numbering scheme's convention", CENSUS),
    ("default node for all charge states", CENSUS),
    ("1.00115965218059(13)", os.path.join(WP18, "CA2b_RESULT_FOR_CHRIS_v0.1.md")),
    ("Result assumes mν = 0", LISTING),
    ("modes are charge conjugates of the modes below", LISTING),
    ("limits are obtained by comparing the inclusive", LISTING),
    ("to the Standard Model prediction", LISTING),
    ("test of CPT invariance", LISTING),
    ("dominated by a constraint on η", LISTING),
    ("assuming lepton universality for the total coupling strength", LISTING),
    ("(V −A) theory predicts", LISTING),
    ("A nonzero value is forbidden by both T invariance and P invariance", LISTING),
    ("A nonzero value is forbidden by CP invariance", LISTING),
    ("or Baryon number (B) violating modes", LISTING),
]
LIGATURES = {"ﬁ": "fi", "ﬀ": "ff", "ﬂ": "fl"}
sys.path.insert(0, HERE)
from pagetext import Page  # noqa: E402

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    for k, v in LIGATURES.items():
        s = s.replace(k, v)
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
