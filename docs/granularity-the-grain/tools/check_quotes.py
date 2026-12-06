# check_quotes.py: the quotations on granularity-the-grain.html against their sources, word for word.
# Read only (it writes ..\reviews\CHECKS_quotes.txt). Adapted from docs\force-gravity-overlap\tools\
# check_quotes.py, itself from GR-Dec 3\doc3\tools\check_quotes.py (BUILD-granularity-the-grain,
# 6 December 2026); neither is changed. The author's words of 17 October 2026 predate his archives and
# are checked as a quotation of the object file that holds them; the derivation's section 10, quoted
# word for word in Appendix B, is checked item by item against the derivation.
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
PAGE = os.path.join(ART, "granularity-the-grain.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
ARC = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"
ARCHIVES = [os.path.join(GR, "chris_words"), ARC]
DER = os.path.join(GR, "theory_repo", "docs", "object-granularity", "derive", "DERIVE-GRAIN-PREMISE.md")
OBJ3 = os.path.join(GR, "theory_repo", "library", "objects_candidate", "OBJECT_GRANULARITY_v0.3_candidate.md")
PZ2 = r"SITES\lean-proofs\general-relativity\Proofs\General\PastZero2.lean"
M1048 = os.path.join(ARC, "msg_1048_2026-12-02_question_4_premise_the_universe_is_fundamentally_granular.txt")
M1102 = os.path.join(ARC, "msg_1102_2026-12-02_A5_least_step_is_my_intuition_prove_it_or_label_it_an_axiom_that_just_is.txt")
FILE_QUOTES = [
    ("I don't think space necessarily has a grain. The allowable positions on the space is quantisized (and has a "
     "grain). It's a subtle, but potentially important distinction.", OBJ3),
    ("UNTRACED as physics", PZ2),
    ("successive collapse configurations of one registered particle, their displacement measured on one observer's "
     "registered rulers, compared with the floor for its class", r"LEAN\patterns\minimum-scale\README.md"),
    ("We showed that the math works if the universe if fundamentally granular", M1048),
    ("This might be a premise", M1048),
    ("the PREMISE and proof", M1048),
    ("something that just is", M1102),
    ("apparently settled", DER),
    ("1. From the three objects: A3 (how a displacement acts on each mode of a pattern); A4 as read here (that every "
     "change physics registers is to a configuration distinguishable at some η < 1); A6 (a cap for each observer's "
     "class); A7 (one threshold η_max < 1 for each observer's class); CB-INSIDE for a physical packet; K-X.7 (J = Q "
     "for a packet's own cycle), on which A1 rests for a packet. GRAIN-U rests on them: for one pattern on A3 and A4 "
     "only; for the explicit values and the class floors also on A6, A7, K-X.7 and, in space, CB-INSIDE (and A2 for "
     "an interacting pattern).", DER),
    ("2. Whether a band of a wave that occupies more than one band makes its own trips of the standing-wave axiom "
     "(TRIP-DOMAIN); with it, U-v follows (c4); without it, the files carry no statement that makes every wave a "
     "finite sum (c3).", DER),
    ("3. The admission, hence an action floor, on colour, flavour, inertia and the two couplings, and on the "
     "electric zero sector (card c6; GRN-34): U-iv waits on it there.", DER),
    ("4. A grain common to every observer and epoch (MS §6.3; K-M3.8); the space part of the conversion of each "
     "observer's grain to another observer's instruments (a6).", DER),
    ("5. How overlaps of several patterns, and of several spaces, combine (PROD-OV).", DER),
    ("6. Whether every collapse step takes at least τ_O of O's time (4.8).", DER),
    ("7. Which top frequency RL-622's ω_max is; whether Ω*_O is the author's F (section 6).", DER),
    ('8. How "Granularity is smallest at the persent, and grows in the past and future" (5 December 2026) enters: '
     "it would enter through E and η as O reads configurations in its past and future; no statement on file.", DER),
    ("9. Whether the physical pairing of A4 is the action-weighted one (`canonical_pairing`); the explicit grains "
     "depend on it (the check's correction 20); the existence of a grain for one pattern holds for every finite "
     "weighting.", DER),
    ("10. The status of the Navier–Stokes problem as of 6 December 2026 (the gap list's \"apparently settled ... not "
     "yet verified\"); a10 reads it at source. Either answer carries no proof about the universe (section 14).", DER),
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
