# check_quotes.py: the quotations on quark-attributes.html against their sources, word for word. Read only (it
# writes ..\reviews\CHECKS_quotes.txt). Adapted from TR\docs\force-gravity-overlap\tools\check_quotes.py by
# BUILD-quark-attributes, 6 December 2026; the source is not changed.
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for quotations
#      in curly quotation marks; each is looked up in the two archives of his messages, with runs of white
#      space read as one space and straight and curly quotation marks read alike.
#   2. The quotations of files and the approved prose (FILE_QUOTES below): each must be on the page and in its
#      file, read the same way.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "quark-attributes.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
SITE = r"SITES\general-relativity\Internal-Spaces"
CHK = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\scratchpad_copy\attributes\check"
TRD = os.path.join(GR, "theory_repo", "docs")
FILE_QUOTES = [
    ("No instrument in the packet resolves those signed electric modes inside a tagged whole.",
     os.path.join(SITE, "Electric-Charge", "Patterns.md")),
    ("The twelve quark rows are assignments of", os.path.join(SITE, "Electric-Charge", "Patterns.md")),
    ("These net multiplicities do not determine how many separate objects propagate.",
     os.path.join(SITE, "Color", "Color.html")),
    ("The quark or antiquark label refers to a share interpreted inside a whole.",
     os.path.join(SITE, "Color", "Patterns.md")),
    ("Neither route derives \"three\" from A1 to A6", os.path.join(AX, "SECONDARY_AXIOMS_v0.6.md")),
    ("the sizes 2/3 and −1/3 are not derived from G1", os.path.join(AX, "SECONDARY_AXIOMS_v0.6.md")),
    ("Nothing on file derives those sizes: they are the catalogue's contents (uud, udd)",
     r"LEAN\patterns\reports\unified\premise_audit_2026-12-01\AUDIT_C_particles_forces.md"),
    ("A fixed fractional charge per quark species",
     r"LEAN\patterns\reports\unified\premise_audit_2026-12-01\AUDIT_C_particles_forces.md"),
    ("The Δ(1232) inputs are -1 (IMPORT), 0 (IMPORT), 1 (OBSERVED via daughters, on charge conservation (named "
     "premise)), 2 (IMPORT).", r"LEAN\patterns\particle-patterns\README.md"),
    ("no new internal space is shown to be needed", os.path.join(CHK, "CHECK_at95_K4.md")),
    ("For one group of rows the question is still open", os.path.join(CHK, "CHECK_at95_K4.md")),
    ("This is the row that comes closest to needing a new space (finding H2).", os.path.join(CHK, "CHECK_at95_K4.md")),
    ("No new internal space is shown to be needed. I agree with that, in those words.",
     os.path.join(CHK, "CHECK_cu1.md")),
    ("no whole particle has yet been given its state on all seven spaces",
     os.path.join(TRD, "attr-standing-waves", "SPEC.md")),
    ("Which reading is physical is not yet understood.", os.path.join(TRD, "attr-antiparticle", "SPEC.md")),
    ("the exact data will be provided with the output of lean proof Quarks.All.Table.",
     os.path.join(TRD, "quark-attributes", "SPEC.md")),
    ("the rest amount does not enter", os.path.join(TRD, "quark-up", "SPEC.md")),
    ("the collapse acts separately on each internal space", os.path.join(TRD, "quark-attributes", "SPEC.md")),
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
    say("\n2. Quotations of files and the approved prose")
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
