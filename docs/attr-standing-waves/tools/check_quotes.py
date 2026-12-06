# check_quotes.py: the quotations on attr-standing-waves.html against their sources, word for word.
# Read only (it writes ..\reviews\CHECKS_quotes.txt). Adapted (BUILD-attr-standing-waves, 6 December 2026)
# from collapse-velocity's copy (from force-gravity-overlap's copy of GR-Dec 3\doc3\tools\
# check_quotes.py); none of them is changed. Added here: part 3, the approved table, cell by cell.
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for
#      quotations in curly quotation marks; each is looked up in the two archives of his messages
#      (GR-Dec 3\chris_words\ and PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\), with runs of
#      white space read as one space and straight and curly quotation marks read alike.
#   2. The quotations of files (FILE_QUOTES below): each looked up in its file the same way.
#   3. The approved table (#approved-table): every row, its cells joined by " | ", is a row of section 2
#      of ATTRIBUTES_BY_SPACE_v0.1.md, character for character after the same reading of white space.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "attr-standing-waves.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
OLD = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"
ARCHIVES = [os.path.join(GR, "chris_words"), OLD]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
SWA = os.path.join(AX, "AXIOM_STANDING_WAVES_v0.5.md")
DEF = os.path.join(AX, "DEFINITIONS_ATTRIBUTES_v0.1.md")
ABS = os.path.join(AX, "ATTRIBUTES_BY_SPACE_v0.1.md")
M1047 = os.path.join(OLD, "msg_1047_2026-12-02_yes_to_the_standing_wave_axiom_wording.txt")
FILE_QUOTES = [
    # the axiom in the wording the author confirmed: the message he answered "yes" to
    ("Only standing waves exist. A wave that makes trips round a closed turn of its Geometry exists only if "
     "its trips add in step. Otherwise it interferes with itself and cancels. Math: one trip multiplies the "
     "wave by e^(iA/s), with no loss. A is the trip's action (2πJ for a turn with reading J), and s is the "
     "unit fixed by Planck's action. The wave exists ⟺ e^(2πiJ/s) = 1 ⟺ J = n·s.", M1047),
    ("(A = 2πJ for a turn with reading J)", SWA),
    (", with n an integer", SWA),
    ("Math (load bearing,", SWA),
    ("(2πJ for a turn with reading J)", M1047),
    ("this axiom in that document's words", SWA),
    ("The release acceleration of the centre of a store carrying the complete energy E on its centre's clock, "
     "from L = −E q", DEF),
    ("a tagged centre displacement in a calibrated gravity comparison for an unmeasured kind, and a matched "
     "differential release after an independently measured change of carried storage", DEF),
    ("General relativity's equal-fall premise gives the same value there, so this number is no place where "
     "the two part.", DEF),
    ("a found fractional charge whose opposite phase is carried by another internal space would select "
     "D-JOINT", os.path.join(AX, "SECONDARY_AXIOMS_v0.6.md")),
    ("No choice for these quantities or law turning the integral into a force follows from writing the "
     "expression.", os.path.join(AX, "OBJECT_GEOMETRY_v0.1.md")),
    ("TURN-Q, the turn that reads the charge: unique among the two closed turns on file, on the domain "
     "D-SPACE", os.path.join(AX, "SELECTORS_v0.1.md")),
    ("Q1 conserved", ABS), ("near 1/137", ABS), ("held receiver", ABS), ("Two readings", ABS),
    ("the baryon count", ABS),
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
    say("\n3. The approved table, row by row")
    with open(PAGE, encoding="utf-8") as fh:
        raw = fh.read()
    with open(ABS, encoding="utf-8") as fh:
        abs_src = norm(fh.read())
    m = re.search(r'<table id="approved-table">(.*?)</table>', raw, flags=re.S)
    rows = re.findall(r"<tr>(.*?)</tr>", m.group(1), flags=re.S) if m else []
    if not rows:
        bad += 1
        say("FAIL no approved table on the page")
    for r in rows:
        cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip()
                 for c in re.findall(r"<t[hd]\b[^>]*>(.*?)</t[hd]>", r, flags=re.S)]
        line = norm("| " + " | ".join(cells) + " |")
        ok = line in abs_src
        if not ok:
            bad += 1
        say("%s  %s" % ("ok  " if ok else "FAIL", line[:110]))
    say("\nNOT FOUND", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
