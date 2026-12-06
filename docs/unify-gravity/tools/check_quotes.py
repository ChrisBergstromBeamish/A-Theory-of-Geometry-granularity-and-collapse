# check_quotes.py: the quotations on unify-gravity.html against their sources, word for word.
# Read only (it writes ..\reviews\CHECKS_quotes.txt). Adapted from docs\object-collapse\tools\check_quotes.py
# (BUILD-unify-gravity, 6 December 2026), itself from GR-Dec 3\doc3\tools by way of
# docs\force-gravity-overlap\tools; none is changed. Changed here: the page's quotations of files are listed
# in FILE_QUOTES, and an HTML source is read as its visible text (tags removed, entities read).
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for
#      quotations in curly quotation marks; each is looked up in the two archives of his messages
#      (GR-Dec 3\chris_words\ and PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\), with runs of
#      white space read as one space and straight and curly quotation marks read alike.
#   2. The quotations of files (FILE_QUOTES below): each looked up in its file the same way.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "unify-gravity.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
TR = os.path.join(GR, "theory_repo")
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
D5 = os.path.join(GR, "Document_5_Conservation_Requires_That_Changes_Are_Instantaneous.html")
D10 = os.path.join(GR, "Document_10_One_Causal_Boundary_for_Every_Observer_Holds_Exactly_Where_the_Integral_of_f_dr_"
                       "Between_Them_Is_Zero.html")
FILE_QUOTES = [
    ("no observation of what an observer receives separates one surface for all from each observer's own", D10),
    ("the observers' different surfaces are merged into one by laying one observer's number over every place", D10),
    ("That what is registered comes with the light is not carried: only what light brings comes with the light", D5),
    ("every clock at one place runs at one rate, whatever it is made of",
     os.path.join(TR, "docs", "space-gravitational-coupling", "SPEC.md")),
    ("Potentials add: each body's clock deficit adds on one set of rulers.", os.path.join(GR, "AXIOMS_GR_v0.4.html")),
    ("None needed", os.path.join(AX, "FIELDS.md")),
    ("noted in your words in each document that needs them, and no index item is named",
     os.path.join(TR, "plan", "04_QUESTIONS_FOR_CHRIS.md")),
    ("the boundary comes out the same whichever route is taken (curvature plus f dot dr, or overlaps), and it is set "
     "by the same condition in each observer's own units; not that every observer gets the same distance (that would "
     "be the merge)", os.path.join(GR, "chris_words",
                                   "msg_1407_2026-12-05_yes_clock_rate_zero_at_edge_invariant_same_boundary_both_routes.txt")),
    ("the exact data will be provided with the output of lean proof standing_states_on_curvature.",
     os.path.join(TR, "docs", "unify-gravity", "SPEC.md")),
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
            raw = fh.read()
        if path.endswith(".html"):
            raw = html.unescape(re.sub(r"<[^>]+>", "", raw))
        src = norm(raw)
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
