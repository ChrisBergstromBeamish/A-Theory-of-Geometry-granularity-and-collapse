# check_quotes.py: the quotations on pattern-gravitational-coupling.html against their sources, word for word.
# Read only (it writes ..\reviews\CHECKS_quotes.txt). Adapted on 6 December 2026 (BUILD-pattern-gravitational-
# coupling) from docs\space-gravitational-coupling\tools\check_quotes.py; that file is not changed.
#   1. The author's words: every quotation in curly quotation marks on a visible line that names the author
#      ("author", any case), outside the carried blocks (div.approved, checked by check.py (n)), is looked up
#      in the two archives of his messages, with runs of white space read as one space and straight and curly
#      quotation marks read alike.
#   2. The quotations of files (FILE_QUOTES): each looked up in its file the same way; for a file that writes
#      its mathematics in TeX, the dollar signs and "\approx" are read as the page writes them, and white space
#      is ignored.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import html
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "pattern-gravitational-coupling.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
D6 = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
PUB = r"SITES\general-relativity\Internal-Spaces\Gravitational-Coupling\Patterns.html"
EVID = r"HOME\Desktop\Claude Code Handoff docs\Internal_dimension_to_particles\evidence\III-pat\gravity_tests.md"
PRL = r"SITES\particle-reconstruction-lean-proofs"
FILE_QUOTES = [
    ("A probe in free motion at rest relative to the platform has the acceleration −a there with no R.", D6),
    ("the rest amount does not enter", D6),
    ("inside its reduction, one universal G sets the response of every energy.", os.path.join(AX, "ANCHORS_v0.2.md")),
    ("6.674 30(15) x 10-11 m3 kg-1 s-2", os.path.join(GR, "theory_repo", "specs", "THEORY_COMMON.md")),
    ("That is A3's", os.path.join(AX, "SECONDARY_AXIOMS_v0.6.md")),
    ("The inferred value for g at the experiment shows a systematic shift of δg≈3.9σ.", EVID),
    ("a systematic shift of δg≈3.9σ", EVID),
    ("carries motion to the next frame", os.path.join(GR, "theory_repo", "library", "LEDGER_COLLAPSE.md")),
    ("at monopole order", PUB),
    ("holds for every positive store on the own-clock branch, independently of its modal allocation", PUB),
    ("copied from the program", "git:" + PRL + "|v1.2.0:Patterns/Finite/Gravity.lean"),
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


def tight(s):
    s = norm(s).replace("$", "").replace("\\approx", "≈")
    return re.sub(r"\s+", "", s)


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
    if path.startswith("git:"):
        repo, spec = path[4:].split("|")
        r = subprocess.run(["git", "-C", repo, "show", spec], capture_output=True)
        return r.stdout.decode("utf-8")
    with open(path, encoding="utf-8", errors="replace") as fh:
        src = fh.read()
    if path.endswith(".html"):
        src = Page(src).text
    return html.unescape(src)


def main():
    with open(PAGE, encoding="utf-8") as fh:
        page = fh.read()
    # leave out the carried blocks (checked by check.py (n))
    page_wo = page
    while True:
        m = re.search(r'<div class="approved[^"]*"', page_wo)
        if not m:
            break
        from pagetext import element_html
        blk = element_html(page_wo, m.start())
        page_wo = page_wo[:m.start()] + page_wo[m.start() + len(blk):]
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
        src = source_text(path)
        ok = norm(q) in norm(src) or tight(q) in tight(src)
        say("%s %s  (%s)" % ("found    " if ok else "NOT FOUND", q, os.path.basename(path.split("|")[-1])))
        if not ok:
            bad += 1
    say("\nPROBLEMS", bad)
    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
