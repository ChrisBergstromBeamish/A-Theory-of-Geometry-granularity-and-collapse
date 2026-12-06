# check_quotes.py: the quotations on attr-exclusion.html against their sources, word for word.
# Read only (it writes ..\reviews\CHECKS_quotes.txt). Adapted (BUILD-attr-exclusion, 6 December 2026) from
# attr-standing-waves's copy (from collapse-velocity's and force-gravity-overlap's copies of
# GR-Dec 3\doc3\tools\check_quotes.py); none of them is changed. Changed here: the page, the quotations of
# files, and no approved table (none is on file for this page).
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for
#      quotations in curly quotation marks; each is looked up in the two archives of his messages
#      (GR-Dec 3\chris_words\ and PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\), with runs of
#      white space read as one space and straight and curly quotation marks read alike.
#   2. The quotations of files (FILE_QUOTES below): each looked up on the page and in its file the same way.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "attr-exclusion.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
OLD = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"
ARCHIVES = [os.path.join(GR, "chris_words"), OLD]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
EXCL = r"SITES\general-relativity\Attributes\Exclusion\Exclusion.md"
SURVEY3 = os.path.join(GR, "theory_repo", "surveys", "SURVEY_THREE.md")
M683 = os.path.join(OLD, "msg_683_2026-11-27_resolve_three_possibilities_constraints_consequences_new_spaces_before_more_particles.txt")
FILE_QUOTES = [
    ("Each attribute keeps its own geometry.", EXCL),
    ("A common internal manifold, universal wave equation, prescribed tensor product, shared particle symmetry "
     "group, amplitude lattice or probability postulate would add a physical commitment",
     os.path.join(AX, "OBJECT_GEOMETRY_v0.1.md")),
    ("It bounds separation, not action", os.path.join(AX, "OBJECT_GRANULARITY_v0.1.md")),
    ("Conditional on EX-P05–P07", os.path.join(AX, "OBJECT_GRANULARITY_v0.1.md")),
    ("two identical packets cannot share one complete state", SURVEY3),
    ("It should follow from spin's 4π return together with overlap and collapse", M683),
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
