# check_quotes.py: the quotations on particle-tau-neutrino.html against their sources, word for word. Read only (it
# writes ..\reviews\BUILD-particle-tau-neutrino_work\CHECKS_quotes.txt). Adapted from TR\docs\particle-electron\
# tools\check_quotes.py (itself from force-gravity-overlap's) by BUILD-particle-tau-neutrino, 6 December 2026; no
# source is changed. Changes: the page and output names; the file quotations below; a third pass that lists every
# other quotation in curly marks on the page and says whether it is registered below (reported, not failed).
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for quotations
#      in curly quotation marks; each is looked up in the two archives of his messages, with runs of white
#      space read as one space and straight and curly quotation marks read alike.
#   2. The quotations of files (FILE_QUOTES below): each must be on the page and in its file, read the same way.
#   3. Every other curly quotation on the page: registered in FILE_QUOTES (as a whole or as a part) or not.
# Prints every quotation and whether it was found; exit 1 if any of 1 or 2 is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "particle-tau-neutrino.html")
OUTFILE = os.path.join(ART, "reviews", "BUILD-particle-tau-neutrino_work", "CHECKS_quotes.txt")
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
TRD = os.path.join(GR, "theory_repo", "docs")
SPEC = os.path.join(ART, "SPEC.md")
EN = os.path.join(TRD, "particle-electron-neutrino", "SPEC.md")
TAU = os.path.join(TRD, "particle-tau", "SPEC.md")
NU = (r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp39_second_paper\codex_engine"
      r"\exchanges\pat_III-pat-fl\ws_empty\evidence\III-pat\neutrinos.md")
CEN = r"LEAN\patterns\quarks\evidence\census-ed5\census.csv"
FILE_QUOTES = [
    ("Result assumes mν = 0", TAU),
    ("header text is cut off at 'Other properties (mean lifetime, magnetic moment, charge and'; no status given", CEN),
    ("no quantum-number line printed", CEN),
    ("no node of this kind under the entry for this charge state", CEN),
    ("decoded from the Monte Carlo number by the numbering scheme's convention", CEN),
    ("SLAC e- beam dump", NU),
    ("BEBC beam dump", NU),
    ("use COOPER-SARKAR 1992 limit on nu magnetic moment to derive quoted result.", NU),
    ("AGAFONOVA 2015A result is based on 5 nu_mu --> nu_tau appearance candidates with an expected background of "
     "0.25+-0.05 events.", NU),
    ("SCHWIENHORST 2001 quote an experimental sensitivity of 4.9E-7.", NU),
    ("depend strongly on decay mode", NU),
    ("for a Dirac neutrino", NU),
    ("light enough (<5 keV)", NU),
    ("(<1 keV)", NU),
    ("The limit applies to all flavors.", NU),
    ("Stopped at the tau production threshold, admitted vertex, daughter efficiency and direct survival exposure for "
     "the incident tag.", SPEC),
    ("Stopped at the sign-resolved source and detector preparation, changed nuclear recipient and parent-specific "
     "decay exposure.", SPEC),
    ("Which reading is physical is not yet understood.", EN),
    ("the exact data will be provided with the output of lean proof tau_neutrino_instance.", SPEC),
    ("Balance, S035.12", SPEC),
    ("The extract prints no confidence level for that line.", SPEC),
    ("A sign-tagged conjugate tau channel would give a balance", SPEC),
    ("(V −A) theory predicts", SPEC),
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
    authors = set()
    say("1. The author's words")
    for _s0, _e0, line in pg.lines():
        for m in re.finditer(r"The author \(([^)]*)\)", line):
            tail = line[m.end():]
            nxt = tail.find("The author (")
            if nxt >= 0:
                tail = tail[:nxt]
            for q in re.findall(r"“(.*?)”", tail):
                n += 1
                authors.add(norm(q))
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
    say("\n3. Every other quotation in curly marks on the page (reported)")
    reg = [norm(q) for q, _p in FILE_QUOTES]
    seen = set()
    for q in re.findall(r"“(.*?)”", pg.text, flags=re.S):
        k = norm(q)
        if k in seen or k in authors:
            continue
        seen.add(k)
        hit = any(k in r or r in k for r in reg)
        say("%s  %s" % ("registered  " if hit else "not listed  ", q[:120]))
    say("\nNOT FOUND", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
