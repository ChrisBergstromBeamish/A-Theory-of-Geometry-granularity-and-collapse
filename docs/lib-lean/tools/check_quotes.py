# check_quotes.py: the quotations on lib-lean.html against their sources, word for word. Read only (it writes
# ..\reviews\BUILD-lib-lean_work\CHECKS_quotes.txt). Adapted from TR\docs\particle-w\tools\check_quotes.py by
# BUILD-lib-lean, 6 December 2026; no source is changed.
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for quotations in
#      curly quotation marks; each is looked up in the two archives of his messages, with runs of white space read
#      as one space and straight and curly quotation marks read alike.
#   2. The quotations of files (FILE_QUOTES below; on the page each is a q.qs element): each must be on the page
#      and in its file, read the same way.
#   3. Every q.qs element of the page is in FILE_QUOTES (no quotation of a file goes unchecked).
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "lib-lean.html")
OUTFILE = os.path.join(ART, "reviews", "BUILD-lib-lean_work", "CHECKS_quotes.txt")
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
CLONES = r"SITES"
GRREADME = os.path.join(CLONES, "lean-proofs", "general-relativity", "README.md")
TOPREADME = os.path.join(CLONES, "lean-proofs", "README.md")
ROSTER = os.path.join(CLONES, "particle-reconstruction-lean-proofs", "Patterns", "Finite", "Roster.lean")
FILE_QUOTES = [
    ("For one body the clock is F = 1 − L/r", GRREADME),
    ("for two bodies the clock is 1 − q₁ − q₂", GRREADME),
    ("general relativity's R₀₀ = 0 holds only for n = 1", GRREADME),
    ("A physics proof is NOT load bearing.", TOPREADME),
    ("on all 41 names `2Q = t + B + S + C_h + B'`", ROSTER),
    ("Setting: **AS-P11** signed assignments", ROSTER),
    ("the theorems are the finite arithmetic of those assignments, conditional on them, and add no premise.", ROSTER),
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
        raw = fh.read()
    pg = Page(raw)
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
    nf = 0
    for q, path in FILE_QUOTES:
        with open(path, encoding="utf-8", errors="replace") as fh:
            src = norm(fh.read())
        on_page = norm(q) in text
        in_src = norm(q) in src
        if not (on_page and in_src):
            bad += 1
            nf += 1
        say("%s on the page: %s; in %s: %s  %s" % ("ok  " if on_page and in_src else "FAIL", on_page,
                                                   os.path.basename(path), in_src, q[:100]))
    say("quotations of files: %d, not found: %d" % (len(FILE_QUOTES), nf))
    say("\n3. Every quotation of a file on the page is listed")
    listed = {norm(q) for q, _p in FILE_QUOTES}
    for q in re.findall(r'<q class="qs">(.*?)</q>', raw, flags=re.S):
        t = norm(html.unescape(re.sub(r"<[^>]+>", "", q)))
        if t not in listed:
            bad += 1
            say("FAIL not listed:", t[:120])
    say("\nNOT FOUND", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
