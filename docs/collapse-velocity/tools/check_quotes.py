# check_quotes.py: the quotations on collapse-velocity.html against their sources, word for word.
# Read only (it writes ..\reviews\CHECKS_quotes.txt). Adapted (BUILD-collapse-velocity, 6 December 2026)
# from force-gravity-overlap's copy of GR-Dec 3\doc3\tools\check_quotes.py; neither is changed.
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for
#      quotations in curly quotation marks; each is looked up in the two archives of his messages
#      (GR-Dec 3\chris_words\ and PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\), with runs of
#      white space read as one space and straight and curly quotation marks read alike.
#   2. The quotations of files (FILE_QUOTES below): each looked up in its file the same way.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "collapse-velocity.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
OLD = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"
ARCHIVES = [os.path.join(GR, "chris_words"), OLD]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
REG = r"RULES\PHYSICS_SPRINT_ONE_v0.1\THINGS_THAT_JUST_ARE.md"
FILE_QUOTES = [
    ("one common label", os.path.join(AX, "OBJECT_COLLAPSE_v0.1.md")),
    ("the outcome at all history times", os.path.join(AX, "OBJECT_COLLAPSE_v0.1.md")),
    ("It happens at all times, and carries motion to the next frame", REG),
    # the author's words quoted without "The author (" on their line (7.8), each against its message
    ("something close to 0.5", os.path.join(OLD, "msg_46_2026-11-13_yes_exactly_and_the_collapse_example.txt")),
    ("I deliberately didn't move all +.5", os.path.join(OLD, "msg_46_2026-11-13_yes_exactly_and_the_collapse_example.txt")),
    ("within the causal boundary (this includes in the past and future)",
     os.path.join(GR, "chris_words", "msg_1381_2026-12-05_overlap_nonzero_wave_spreads_past_future_uncertainty_universe.txt")),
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
