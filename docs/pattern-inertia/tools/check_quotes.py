# check_quotes.py: the quotations on pattern-inertia.html against their sources, word for word.
# Read only (it writes ..\reviews\CHECKS_quotes.txt). Adapted (BUILD-pattern-inertia, 6 December 2026)
# from space-inertia's copy (itself from collapse-velocity's copy of GR-Dec 3\doc3\tools\check_quotes.py);
# neither is changed.
#   1. The author's words outside the approved prose: every stretch of the visible text led by "The author ("
#      is searched for quotations in curly quotation marks; each is looked up in the two archives of his
#      messages (GR-Dec 3\chris_words\ and PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\), with runs
#      of white space read as one space and straight and curly quotation marks read alike.
#   2. The approved prose (every element of class "approved"): the published page's Markdown source
#      (Internal-Spaces\Inertia\Patterns.md in the site's clone) is read with every inline formula \( \) and
#      every display formula \[ \] put as one mark "§", links put as their text, and bold and code marks
#      taken away; on the page, every formula span (class "m") is put as the same mark. Then every element of
#      class "aq" is looked up whole (its outer quotation marks taken away), and every other quotation in
#      curly marks inside the approved prose is looked up.
#   3. The quotations of files (FILE_QUOTES below), and the published words of the L list (cells of class
#      "apq"), each against its file.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "pattern-inertia.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
OLD = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"
ARCHIVES = [os.path.join(GR, "chris_words"), OLD]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
PUBMD = (r"SITES\general-relativity\Internal-Spaces\Inertia"
         r"\Patterns.md")
FILE_QUOTES = [
    ("Derive which operation a reference can compare on an independently complete inertia wave. Measure that "
     "comparison on the two-mode example alongside its centre energy and frequencies.",
     os.path.join(AX, "OBJECT_GRANULARITY_v0.1.md")),
    ("It does not identify that allocation in the particle", PUBMD),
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
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace(" ", " ")
    s = re.sub(r"§(\s*§)+", "§", s)
    return re.sub(r"\s+", " ", s.translate(SUP)).strip().lower()


def md_text(path):
    with open(path, encoding="utf-8") as fh:
        s = fh.read()
    s = re.sub(r"\\\[.*?\\\]", " § ", s, flags=re.S)
    s = re.sub(r"\\\(.*?\\\)", "§", s, flags=re.S)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = s.replace("**", "").replace("`", "")
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("|", " ")
    return norm(s)


def math_marked(page_html):
    """The page with every formula span (class "m") put as one mark."""
    out = []
    i = 0
    pat = re.compile(r'<span class="m">')
    while True:
        m = pat.search(page_html, i)
        if not m:
            out.append(page_html[i:])
            break
        out.append(page_html[i:m.start()])
        j = m.end()
        depth = 1
        while depth:
            a = page_html.find("<span", j)
            b = page_html.find("</span>", j)
            if a != -1 and a < b:
                depth += 1
                j = a + 5
            else:
                depth -= 1
                j = b + len("</span>")
        out.append("§")
        i = j
    return "".join(out)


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
        raw = fh.read()
    pg = Page(math_marked(raw))
    texts = corpus()
    pub = md_text(PUBMD)
    bad = 0
    n = 0
    say("1. The author's words outside the approved prose, against his archives")
    for s0, _e0, line in pg.lines():
        if any("approved" in e.cls for e in pg.stack_at(s0)):
            continue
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
    say("quotations of the author: %d, not found: %d" % (n, bad))

    say("\n2. The approved prose, against the published page's source")
    na = 0
    for cell in pg.groups(lambda e: "aq" in e.cls):
        q = cell.strip()
        if q.startswith("“") and q.endswith("”"):
            q = q[1:-1]
        na += 1
        ok = norm(q) in pub
        if not ok:
            bad += 1
        say("%s  [aq] %s" % ("ok  " if ok else "MISSING", q[:140]))
    rest = Page(math_marked(re.sub(r'<td class="aq">.*?</td>', "<td></td>", raw, flags=re.S)))
    for block in rest.groups(lambda e: "approved" in e.cls):
        for q in re.findall(r"“(.*?)”", block, flags=re.S):
            na += 1
            ok = norm(q) in pub
            if not ok:
                bad += 1
            say("%s  %s" % ("ok  " if ok else "MISSING", q[:140]))
    say("approved quotations: %d" % na)

    say("\n3. Quotations of files, and the published words of the L list")
    text = norm(pg.text)
    for q, path in FILE_QUOTES:
        src = md_text(path) if path == PUBMD else norm(open(path, encoding="utf-8", errors="replace").read())
        on_page = norm(q) in text
        in_src = norm(q) in src
        if not (on_page and in_src):
            bad += 1
        say("%s on the page: %s; in %s: %s  %s" % ("ok  " if on_page and in_src else "FAIL", on_page,
                                                   os.path.basename(path), in_src, q[:100]))
    for cell in pg.groups(lambda e: "apq" in e.cls):
        for q in re.findall(r"“(.*?)”", cell):
            ok = norm(q) in pub
            if not ok:
                bad += 1
            say("%s  [L] %s" % ("ok  " if ok else "MISSING", q[:120]))
    say("\nNOT FOUND", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
