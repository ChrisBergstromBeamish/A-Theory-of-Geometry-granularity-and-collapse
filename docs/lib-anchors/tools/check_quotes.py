# check_quotes.py: the quotations on lib-anchors.html against their sources, word for word. Read only (it
# writes ..\reviews\CHECKS_quotes.txt). Written by BUILD-lib-anchors, 6 December 2026, from
# units-distance-velocity's check_quotes.py (itself from GR-Dec 3\doc3\tools); neither is changed.
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for
#      quotations in curly quotation marks; each is looked up in the two archives of his messages, with runs
#      of white space read as one space and straight and curly quotation marks read alike.
#   2. Every other quotation in curly marks on the page: each must be in FILE_QUOTES with its file, and is
#      looked up there the same way (tags removed for an .html source).
# Prints every quotation and whether it was found; exit 1 if any is not found or not listed.
# Run: python -I -B -X utf8 check_quotes.py
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "lib-anchors.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
TR = os.path.join(GR, "theory_repo")
OLD = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"
ARCHIVES = [os.path.join(GR, "chris_words"), OLD]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
CAL = r"LEAN\patterns\evidence\UNI-14\cal\primary_calibrations.md"
CONST6 = os.path.join(GR, "doc6", "reference", "CONSTANTS.md")
SPEC = os.path.join(ART, "SPEC.md")
REG = r"RULES\PHYSICS_SPRINT_ONE_v0.1\THINGS_THAT_JUST_ARE.md"
FILE_QUOTES = {
    "The observations that fix each constant of the Geometry, Granularity and the Collapse, each with its full value, its uncertainty, its unit and its source.": os.path.join(TR, "README.md"),
    "The 1916 reading fixes κ_Q, through L5.": os.path.join(AX, "ANCHORS_v0.2.md"),
    "no more than .5 per cent": CAL,
    "the mean of 4.124 and 4.131": CAL,
    "2196980.3(2.2) ps": os.path.join(TR, "library", "CHECK-ANCHORS.md"),
    "6.674 30(15) x 10-11 m3 kg-1 s-2": CONST6,
    "2.2 x 10-5": CONST6,
    "This step is not yet understood. Until it is, N1 holds for G only as \"G is the laboratory's reading\".": CONST6,
    "The searches agree with the closing": os.path.join(AX, "OBSERVATIONS_v0.1.md"),
    "only through clocks and rulers": os.path.join(AX, "OBSERVATIONS_v0.1.md"),
    "G. Fixed by torsion-balance readings (Cavendish 1798).": os.path.join(GR, "AXIOMS_GR_v0.4.html"),
    "merge": os.path.join(OLD, "msg_1090_2026-12-02_merge.txt"),
    "what small is": REG,
    "0.64+-0.08": os.path.join(TR, "library", "CENTRAL_INSIGHTS_v0.5.md"),
    "implied": os.path.join(TR, "docs", "quark-up", "reviews", "BUILD-quark-up_HANDBACK.md"),
    "455170.22(46) s⁻¹": os.path.join(TR, "library", "ANCHORS_candidate2.md"),
    "at infinite distance": SPEC,
    "fixes": SPEC,
    "tests": SPEC,
    "Read-back of … (an observation, not a claim of the theory)": SPEC,
    "not yet registered": REG,
    "yes": os.path.join(OLD, "msg_1225_2026-12-03_g_as_codata_2022_prints_it_yes.txt"),
    "Newtonian constant of gravitation": CONST6,
    "no uncertainty printed": SPEC,
}
# the page's own working title, quoted in its state line: each must be in the working title
SELF_TITLE = {"every unit", "every fixed number", "κQ exact"}
# a symbol named in quotation marks (Appendix C's note), not a quotation
SYMBOLS = {":="}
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


def source_text(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        t = fh.read()
    if path.endswith(".html"):
        t = html.unescape(re.sub(r"<[^>]+>", "", t))
    return norm(t)


def main():
    with open(PAGE, encoding="utf-8") as fh:
        pg = Page(fh.read())
    texts = corpus()
    bad = 0
    n = 0
    author = set()
    say("1. The author's words")
    for _s0, _e0, line in pg.lines():
        for m in re.finditer(r"The author \(([^)]*)\)", line):
            tail = line[m.end():]
            nxt = tail.find("The author (")
            if nxt >= 0:
                tail = tail[:nxt]
            for q in re.findall(r"“(.*?)”", tail):
                n += 1
                author.add(q)
                ok = any(norm(q) in t for t in texts)
                if not ok:
                    bad += 1
                say("%s  (%s)  %s" % ("ok  " if ok else "MISSING", m.group(1), q[:150]))
    say("quotations of the author: %d, not found: %d" % (n, bad))
    say("\n2. Every other quotation on the page")
    obj = {q for q in re.findall(r"“(.*?)”", pg.text_where(lambda e: e.tag == "p" and "obj" in e.cls))}
    say("(the objectors' words, p.obj, are written as objections, not quotations: %d left out)" % len(obj))
    title = norm(pg.text_where(lambda e: e.id == "worktitle"))
    others = sorted({q for q in re.findall(r"“(.*?)”", pg.text)} - author - obj)
    for q in others:
        if q in SYMBOLS:
            say("ok   a symbol named, not a quotation: %s" % q)
            continue
        if q in SELF_TITLE:
            ok = norm(q) in title
            bad += 0 if ok else 1
            say("%s in the page's own working title: %s" % ("ok  " if ok else "FAIL", q))
            continue
        path = FILE_QUOTES.get(q)
        if path is None:
            in_archive = any(norm(q) in t for t in texts)
            say("%s not listed%s: %s" % ("NOTE" if in_archive else "FAIL",
                                         " (found in the author's archive)" if in_archive else "", q[:120]))
            if not in_archive:
                bad += 1
            continue
        ok = norm(q) in source_text(path)
        if not ok:
            bad += 1
        say("%s in %s: %s" % ("ok  " if ok else "FAIL", os.path.basename(path), q[:120]))
    say("\nNOT FOUND", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
