# check_quotes.py: the quotations on quark-charm.html against their sources, word for word. Read only (it
# writes ..\reviews\CHECKS_quotes.txt). Adapted from TR\docs\quark-attributes\tools\check_quotes.py by
# BUILD-quark-charm, 6 December 2026; the source is not changed. Changed: the page and the list FILE_QUOTES.
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for quotations
#      in curly quotation marks; each is looked up in the two archives of his messages, with runs of white
#      space read as one space and straight and curly quotation marks read alike.
#   2. The quotations of files (FILE_QUOTES below): each must be on the page and in its file, read the same way.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "quark-charm.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
TRD = os.path.join(GR, "theory_repo", "docs")
III = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\appendices\III-charm.md"
FILE_QUOTES = [
    ("Neither conventional calculation measures a separated charge or a baryon third.", III),
    ("In the conventional quark comparison, charm has strong", III),
    ("Flavour is observed to change in weak decays, so it is not among the conserved totals.",
     r"LEAN\patterns\reports\unified\QUESTIONS_FOR_CHRIS_2026-12-01.md"),
    ("the exact data will be provided with the output of lean proof Quarks.All.Constants.",
     os.path.join(TRD, "quark-charm", "SPEC.md")),
    ("the exact data will be provided with the output of lean proof Quarks.All.Table.",
     os.path.join(TRD, "quark-up", "SPEC.md")),
    ("the rest amount does not enter", os.path.join(TRD, "quark-up", "SPEC.md")),
    ("with zero velocity", os.path.join(TRD, "quark-charm", "SPEC.md")),
    ("6.674 30(15) x 10-11 m3 kg-1 s-2", os.path.join(GR, "theory_repo", "specs", "THEORY_COMMON.md")),
    ("To be written.",
     r"SITES\A-Theory-of-Geometry-granularity-and-collapse\README.md"),
    ("The charmed Quark", os.path.join(GR, "chris_words", "msg_1326_2026-12-04_theory_repo_index_outline.txt")),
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
