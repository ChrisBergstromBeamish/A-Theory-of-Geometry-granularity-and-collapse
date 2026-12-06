# check_quotes.py: the quotations on space-inertia.html against their sources, word for word.
# Read only (it writes ..\reviews\CHECKS_quotes.txt). Adapted (BUILD-space-inertia, 6 December 2026)
# from collapse-velocity's copy of GR-Dec 3\doc3\tools\check_quotes.py; neither is changed.
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for
#      quotations in curly quotation marks; each is looked up in the two archives of his messages
#      (GR-Dec 3\chris_words\ and PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\), with runs of
#      white space read as one space and straight and curly quotation marks read alike. Added here: a
#      stretch led by "The author (approved" is his approved prose, looked up in the visible text of the
#      published summary page "Inertia at a Glance" (the site's clone) instead.
#   2. The quotations of files (FILE_QUOTES below): each looked up in its file the same way; and every
#      quotation in the first column of 7.7 (cells of class "apq") against the summary page.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "space-inertia.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
OLD = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"
ARCHIVES = [os.path.join(GR, "chris_words"), OLD]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
SUMMARY = (r"SITES\general-relativity\Internal-Spaces\Inertia"
           r"\Summary.html")
FILE_QUOTES = [
    ("Derive which operation a reference can compare on an independently complete inertia wave. Measure that "
     "comparison on the two-mode example alongside its centre energy and frequencies.",
     os.path.join(AX, "OBJECT_GRANULARITY_v0.1.md")),
]
sys.path.insert(0, HERE)
from pagetext import Page  # noqa: E402

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace(" ", " ")
    return re.sub(r"\s+", " ", s.translate(SUP)).strip().lower()


def summary_text():
    with open(SUMMARY, encoding="utf-8") as fh:
        return norm(Page(fh.read()).text)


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
    summ = summary_text()
    bad = 0
    n = 0
    say("1. The author's words (approved prose against the published summary; the rest against his archives)")
    for _s0, _e0, line in pg.lines():
        for m in re.finditer(r"The author \(([^)]*)\)", line):
            tail = line[m.end():]
            nxt = tail.find("The author (")
            if nxt >= 0:
                tail = tail[:nxt]
            approved = m.group(1).startswith("approved")
            for q in re.findall(r"“(.*?)”", tail):
                n += 1
                ok = (norm(q) in summ) if approved else any(norm(q) in t for t in texts)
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
    say("\n3. The published words quoted in 7.7, against the summary page")
    for cell in pg.groups(lambda e: "apq" in e.cls):
        for q in re.findall(r"“(.*?)”", cell):
            frags = [f.strip() for f in q.split("…") if f.strip()]
            ok = all(norm(f) in summ for f in frags)
            if not ok:
                bad += 1
            say("%s  %s" % ("ok  " if ok else "MISSING", q[:120]))
    say("\nNOT FOUND", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
