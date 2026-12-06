# check_quotes.py: the quotations on attr-amount-of-energy.html against their sources, word for word.
# Read only (it writes ..\reviews\CHECKS_quotes.txt). Adapted (BUILD-attr-amount-of-energy, 6 December 2026)
# from space-inertia's copy, itself from collapse-velocity's copy of GR-Dec 3\doc3\tools\check_quotes.py;
# none of them is changed.
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for
#      quotations in curly quotation marks; each is looked up in the two archives of his messages
#      (GR-Dec 3\chris_words\ and PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\), with runs of
#      white space read as one space and straight and curly quotation marks read alike.
#   2. The quotations of files (FILE_QUOTES below): each must be on the page and in its file, read the same
#      way, with Markdown's bold marks (**) and back quotes left out of the file's text; an HTML file is read
#      as its visible text.
#   3. The approved table (Section 1, the element with id "approved"): every cell of its rows against
#      ATTRIBUTES_BY_SPACE_v0.1.md, section 2, read the same way.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "attr-amount-of-energy.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
OLD = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"
ARCHIVES = [os.path.join(GR, "chris_words"), OLD]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
CHK = (r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence"
       r"\scratchpad_copy\attributes\check")
D6 = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
FILE_QUOTES = [
    ("AGREE AFTER THE LISTED CORRECTIONS", os.path.join(CHK, "CHECK_ms1.md")),
    ("The answer stands: no attribute bundled under the word needs a new internal space.",
     os.path.join(CHK, "CHECK_ms1.md")),
    ("The inertia circle carries no inertia of its own", os.path.join(CHK, "CHECK_ms1.md")),
    ("READY AFTER THE LISTED WORDING CORRECTIONS (2)", os.path.join(CHK, "RECHECK_ms1.md")),
    ("The amplitude is assigned from the observation, not derived", os.path.join(CHK, "CHECK_hg1.md")),
    ("on a body at rest on a platform the force is −μ·a", D6),
    ("the rest amount does not enter", D6),
    ("E₀ = Σ_s E_s", os.path.join(AX, "SECONDARY_AXIOMS_v0.6.md")),
    ("Not included", os.path.join(AX, "SECONDARY_AXIOMS_v0.6.md")),
    ("6.674 30(15) x 10-11 m3 kg-1 s-2", os.path.join(GR, "doc6", "reference", "CONSTANTS.md")),
    ("members pointing one way give 0", os.path.join(ART, "SPEC.md")),
]
APPROVED_SRC = os.path.join(AX, "ATTRIBUTES_BY_SPACE_v0.1.md")
sys.path.insert(0, HERE)
from pagetext import Page, element_by_id  # noqa: E402

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace(" ", " ")
    return re.sub(r"\s+", " ", s.translate(SUP)).strip().lower()


def source_text(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        raw = fh.read()
    if path.endswith(".html"):
        return norm(Page(raw).text)
    return norm(raw.replace("**", "").replace("`", ""))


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
    pg = Page(page)
    texts = corpus()
    bad = 0
    n = 0
    say("1. The author's words, against his two archives")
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
        src = source_text(path)
        on_page = norm(q) in text
        in_src = norm(q) in src
        if not (on_page and in_src):
            bad += 1
        say("%s on the page: %s; in %s: %s  %s" % ("ok  " if on_page and in_src else "FAIL", on_page,
                                                   os.path.basename(path), in_src, q[:100]))
    say("\n3. The approved table, cell by cell, against " + os.path.basename(APPROVED_SRC))
    src = source_text(APPROVED_SRC)
    block = element_by_id(page, "approved") or ""
    cells = [html.unescape(re.sub(r"<[^>]+>", "", c)) for c in re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>", block, flags=re.S)]
    if not cells:
        bad += 1
        say("FAIL no cells in the element #approved")
    for c in cells:
        ok = norm(c) in src
        if not ok:
            bad += 1
        say("%s  %s" % ("ok  " if ok else "MISSING", c[:120]))
    rows = re.findall(r"<tr>(.*?)</tr>", block, flags=re.S)
    for r in rows[1:]:
        cs = [norm(html.unescape(re.sub(r"<[^>]+>", "", c))) for c in re.findall(r"<td\b[^>]*>(.*?)</td>", r, flags=re.S)]
        line = "| " + " | ".join(cs) + " |"
        ok = line in src
        if not ok:
            bad += 1
        say("%s  row as one line: %s" % ("ok  " if ok else "MISSING", cs[0] if cs else "?"))
    say("\nNOT FOUND", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
