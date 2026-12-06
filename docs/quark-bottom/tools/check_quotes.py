# check_quotes.py: the quotations on quark-bottom.html against their sources, word for word. Read only (it
# writes ..\reviews\CHECKS_quotes.txt). Adapted from TR\docs\quark-attributes\tools\check_quotes.py by
# BUILD-quark-bottom, 6 December 2026 (its list of file quotations is this page's); the source is not changed.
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
PAGE = os.path.join(ART, "quark-bottom.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
SITE = r"SITES\general-relativity\Internal-Spaces"
CHK = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\scratchpad_copy\attributes\check"
TRD = os.path.join(GR, "theory_repo", "docs")
IIIB = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\appendices\III-bottom.md"
QS16 = r"LEAN\patterns\quarks\reports\QS-16"
FILE_QUOTES = [
    ("No instrument in the packet resolves those signed electric modes inside a tagged whole.",
     os.path.join(SITE, "Electric-Charge", "Patterns.md")),
    ("The twelve quark rows are assignments of", os.path.join(SITE, "Electric-Charge", "Patterns.md")),
    ("III-09 ends with a conditionally constructed registered preparation and an unresolved particle identity.", IIIB),
    ("Conditionally constructed on electric P1–P6 and the specified preparation", IIIB),
    ("Thus even full recovery of the assigned labels after encoding cannot choose", IIIB),
    ("More generally AS shows that preserving all tabulated total charges in a five-by-five coding fixes five column "
     "sums and leaves 20 real entries free before a modal identification.", IIIB),
    ("The index has no intrinsic bottom sign.", IIIB),
    ("Whole calorimetry would need the state and ownership information to resolve these preparations.", IIIB),
    ("No bottom tag supplied here selects the colour operation.", IIIB),
    ("The equality of calculated electric energies holds exactly for the reflected pair. Physical rest-energy or "
     "lifetime equality needs its own evidence.", IIIB),
    ("supplies no whole-meson or bottom-baryon spin measurement", IIIB),
    ("No eligible anchor for ρ is on file", os.path.join(QS16, "gaps.json")),
    ("a tagged reading of a bottom whole's internal fifth or second mode is not an anchor", os.path.join(QS16, "gaps.json")),
    ("Not yet understood: an observation on whole systems whose value depends on ρ, to fix it, and a second named "
     "observation to test it", os.path.join(QS16, "gaps.json")),
    ("is labelled IMPORT, an assignment: thirds agree with it and halves do not, and as an assignment it fixes no number",
     os.path.join(QS16, "gaps.json")),
    ("stops at registry entry 2.1 (just is); how the collapse works is out of scope", os.path.join(QS16, "gaps.json")),
    ("differential acceleration at a calibrated tidal gradient against independently measured receiver "
     "susceptibilities, ordinary moments matched", os.path.join(QS16, "receipt.json")),
    ("the onsets of the local changes at separated participants of one prepared correlated configuration on "
     "registered clocks, latencies removed", os.path.join(QS16, "receipt.json")),
    ("an internal-interval reading on a tagged antiparticle beside a matter reference", os.path.join(QS16, "receipt.json")),
    ("the Δ inverse fixes only the two light shares", os.path.join(AX, "QUARK_MODEL_CHECK.md")),
    ("Which reading is physical is not yet understood.", os.path.join(TRD, "attr-antiparticle", "SPEC.md")),
    ("the exact data will be provided with the output of lean proof Quarks.All.Constants.",
     os.path.join(TRD, "quark-bottom", "SPEC.md")),
    ("the exact data will be provided with the output of lean proof Quarks.All.Table.",
     os.path.join(TRD, "quark-bottom", "SPEC.md")),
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
