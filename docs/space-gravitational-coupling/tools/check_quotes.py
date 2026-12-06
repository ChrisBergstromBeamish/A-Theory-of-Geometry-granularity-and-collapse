# check_quotes.py: the quotations on space-gravitational-coupling.html against their sources, word for word.
# Read only (it writes ..\reviews\CHECKS_quotes.txt). Adapted on 6 December 2026 from
# docs\force-gravity-overlap\tools\check_quotes.py (itself from GR-Dec 3\doc3\tools); neither is changed.
#   1. The author's words: every quotation in curly quotation marks on a visible line that names the author
#      ("author", any case) is looked up in the two archives of his messages (GR-Dec 3\chris_words\ and
#      PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\), with runs of white space read as one space
#      and straight and curly quotation marks read alike. The approved summary (div.approved) is checked
#      by check.py (n) against the published page, not here.
#   2. The quotations of files (FILE_QUOTES below): each looked up in its file the same way.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "space-gravitational-coupling.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
D6 = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
FILE_QUOTES = [
    ("Planck's E = ħω carried to every internal mode.** Not derived", os.path.join(AX, "SECONDARY_AXIOMS_v0.6.md")),
    ("a probe of rest amount μ", D6),
    ("It does not calculate that tide's source", os.path.join(AX, "OBJECT_GEOMETRY_v0.1.md")),
    ("Two readings: the response to gravity, fall (G-1); the tidal response of a held receiver (G-2)",
     os.path.join(AX, "ATTRIBUTES_BY_SPACE_v0.1.md")),
    ("claims no product of spaces, no shared metric and no coupling", os.path.join(AX, "OBJECT_GEOMETRY_v0.1.md")),
    ("6.674 30(15) x 10-11 m3 kg-1 s-2", os.path.join(GR, "theory_repo", "specs", "THEORY_COMMON.md")),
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
        page = fh.read()
    # leave out the approved summary (checked by check.py (n))
    page_wo = re.sub(r'<div class="approved glance" id="glance">.*?<section id="s2">', '<section id="s2">',
                     page, flags=re.S)
    pg = Page(page_wo)
    texts = corpus()
    bad = 0
    n = 0
    say("1. The author's words")
    for _s, _e, line in pg.lines():
        if not re.search(r"author", line, flags=re.I):
            continue
        for q in re.findall(r"“(.*?)”", line):
            n += 1
            nq = norm(q)
            ok = any(nq in t for t in texts)
            say("%s %s" % ("found    " if ok else "NOT FOUND", q[:150]))
            if not ok:
                bad += 1
    say("quotations of the author: %d, not found: %d" % (n, bad))
    say("\n2. Quotations of files")
    for q, path in FILE_QUOTES:
        with open(path, encoding="utf-8", errors="replace") as fh:
            src = fh.read()
        if path.endswith(".html"):
            src = Page(src).text
        ok = norm(q) in norm(html.unescape(src))
        say("%s %s  (%s)" % ("found    " if ok else "NOT FOUND", q, os.path.basename(path)))
        if not ok:
            bad += 1
    say("\nPROBLEMS", bad)
    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
