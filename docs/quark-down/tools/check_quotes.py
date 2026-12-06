# check_quotes.py: the quotations on quark-down.html against their sources, word for word. Read only (it
# writes ..\reviews\CHECKS_quotes.txt). Adapted from TR\docs\quark-attributes\tools\check_quotes.py by
# BUILD-quark-down, 6 December 2026; the source is not changed. Changed: the page and FILE_QUOTES.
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
PAGE = os.path.join(ART, "quark-down.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
SITE = r"SITES\general-relativity\Internal-Spaces"
CHK = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\scratchpad_copy\attributes\check"
TRD = os.path.join(GR, "theory_repo", "docs")
IDX = r"SITES\A-Theory-of-Geometry-granularity-and-collapse"
FILE_QUOTES = [
    ("Neither route derives \"three\" from A1 to A6", os.path.join(AX, "SECONDARY_AXIOMS_v0.6.md")),
    ("the sizes 2/3 and −1/3 are not derived from G1", os.path.join(AX, "SECONDARY_AXIOMS_v0.6.md")),
    ("PROVED ON H-ADD and DN_exhaust (both UNTRACED)", os.path.join(TRD, "quark-down", "SPEC.md")),
    ("the exact data will be provided with the output of lean proof Quarks.All.Constants.",
     os.path.join(TRD, "quark-down", "SPEC.md")),
    ("the exact data will be provided with the output of lean proof Quarks.All.Table.",
     os.path.join(TRD, "quark-down", "SPEC.md")),
    ("6.674 30(15) x 10-11 m3 kg-1 s-2", os.path.join(TRD, "quark-up", "SPEC.md")),
    ("the rest amount does not enter", os.path.join(TRD, "quark-up", "SPEC.md")),
    ("with no R", os.path.join(TRD, "quark-up", "SPEC.md")),
    ("With the energy read as a size, it comes out (−q, +E), which is what is measured. Which reading is physical "
     "is not yet understood.", os.path.join(TRD, "quark-up", "SPEC.md")),
    ("it's just f dot dr", os.path.join(GR, "theory_repo", "specs", "THEORY_COMMON.md")),
    ("To be written", os.path.join(IDX, "README.md")),
    ("6.739e-11 ± 0.041e-11", r"LEAN\patterns\quarks\pages\down\index.html"),
    ("η(Ti, Pt) = [−1.5 ± 2.3 (stat) ± 1.5 (syst)] × 10⁻¹⁵", os.path.join(AX, "OBSERVATIONS_v0.1.md")),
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
