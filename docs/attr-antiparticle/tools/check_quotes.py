# check_quotes.py: the quotations on attr-antiparticle.html against their sources, word for word.
# Read only (it writes ..\reviews\CHECKS_quotes.txt). Adapted (BUILD-attr-antiparticle, 6 December 2026)
# from attr-standing-waves' copy (from collapse-velocity's, from force-gravity-overlap's copy of GR-Dec 3\doc3\
# tools\check_quotes.py); none of them is changed. Changed here: the page; the quotations of files; part 3 (the
# approved table) is dropped, since this page carries no approved prose.
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for
#      quotations in curly quotation marks; each is looked up in the two archives of his messages
#      (GR-Dec 3\chris_words\ and PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\), with runs of
#      white space read as one space and straight and curly quotation marks read alike.
#   2. The quotations of files (FILE_QUOTES below): each looked up on the page and in its file the same way.
#   3. Every quotation marked as a file's (span.fq) is listed, so none is left unchecked.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "attr-antiparticle.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
OLD = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"
ARCHIVES = [os.path.join(GR, "chris_words"), OLD]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
PRIN = os.path.join(AX, "PRINCIPLES_DRAFT_v0.6.md")
A3F = os.path.join(AX, "A3_AND_P0_v0.6.md")
PQC = os.path.join(AX, "POSITRONIUM_QED_CHECK.md")
README = r"LEAN\patterns\particle-patterns\README.md"
CHK = (r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence"
       r"\scratchpad_copy\attributes\check")
CHECK_AP1 = os.path.join(CHK, "CHECK_ap1.md")
RECHECK_AP1 = os.path.join(CHK, "RECHECK_ap1.md")
FILE_QUOTES = [
    ("Which reading is physical is not yet understood.", PRIN),
    ("Neither physical annihilation nor creation has been generated from the supplied support data.", README),
    ("an independent reading sensitive to the internal coordinate or an additional direction at identical "
     "old-space readings", README),
    ("as built, neutral mixing is exactly zero", RECHECK_AP1),
    ("READY AFTER THE LISTED WORDING CORRECTIONS", RECHECK_AP1),
    ("AGREE AFTER THE LISTED CORRECTIONS.", CHECK_AP1),
    ("no new internal space is shown to be needed", CHECK_AP1),
    ("Charge and the signed baryon count.", A3F),
    ("The totals of the readings are kept in every collapse", A3F),
    ("No step of the QED reading contradicts our physics. Not every step is shown consistent.", PQC),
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
    for q, path in FILE_QUOTES:
        with open(path, encoding="utf-8", errors="replace") as fh:
            src = norm(fh.read())
        on_page = norm(q) in text
        in_src = norm(q) in src
        if not (on_page and in_src):
            bad += 1
        say("%s on the page: %s; in %s: %s  %s" % ("ok  " if on_page and in_src else "FAIL", on_page,
                                                   os.path.basename(path), in_src, q[:100]))
    say("\n3. Every span.fq on the page is one of the quotations above")
    listed = [norm(q) for q, _p in FILE_QUOTES]
    for m in re.finditer(r'<span class="fq">(.*?)</span>', raw, flags=re.S):
        inner = norm(re.sub(r"<[^>]+>", "", m.group(1)).strip("“”\"' "))
        inner = inner.strip('"')
        ok = any(inner == q or inner.rstrip(".") == q.rstrip(".") for q in listed)
        if not ok:
            bad += 1
        say("%s  %s" % ("ok  " if ok else "UNLISTED", inner[:110]))
    say("\nNOT FOUND", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
