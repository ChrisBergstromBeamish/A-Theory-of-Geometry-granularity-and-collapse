# check_quotes.py: the quotations on particle-z.html against their sources, word for word. Read only (it writes
# ..\reviews\BUILD-particle-z_work\CHECKS_quotes.txt). Adapted from TR\docs\particle-electron\tools\check_quotes.py
# (itself from force-gravity-overlap's) by BUILD-particle-z, 6 December 2026; no source is changed. Changes: the
# page; part 2 reads every quotation of a source marked on the page (q.src) and looks for it in the named source
# files, instead of a fixed list.
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for quotations
#      in curly quotation marks; each is looked up in the two archives of his messages, with runs of white
#      space read as one space and straight and curly quotation marks read alike.
#   2. The quotations of sources (q.src): each is looked up in the source files below, read the same way, with
#      markdown's bold marks (**) taken out of the sources.
# Prints every quotation and where it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "particle-z.html")
OUTFILE = os.path.join(ART, "reviews", "BUILD-particle-z_work", "CHECKS_quotes.txt")
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
EV = r"LEAN\patterns\quarks\evidence"
SOURCES = [
    os.path.join(EV, "census-ed2", "work", "text", "rpp2026-list-z-boson.pdf.txt"),
    os.path.join(EV, "census-ed2", "work", "text", "rpp2026-list-w-boson.pdf.txt"),
    os.path.join(EV, "census-ed5", "census.csv"),
    r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\appendices"
    r"\III-bosons.md",
    r"SITES\general-relativity\Attributes\Handedness\Handedness.md",
    os.path.join(GR, "theory_repo", "docs", "particle-higgs", "SPEC.md"),
    r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp39_second_paper\codex_engine"
    r"\exchanges\lean_LEAN-1\ws_empty\evidence\III-pat\neutrinos.md",
    r"LEAN\patterns\particle-patterns\ParticlePatterns\Handedness.lean",
]
sys.path.insert(0, HERE)
from pagetext import Page  # noqa: E402

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace("**", "")
    return re.sub(r"\s+", " ", s).strip().lower()


def corpus(roots):
    texts = []
    for root in roots:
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
    texts = corpus(ARCHIVES)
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
    say("\n2. Quotations of sources (q.src)")
    srcs = []
    for p in SOURCES:
        with open(p, encoding="utf-8", errors="replace") as fh:
            srcs.append((os.path.basename(p), norm(fh.read())))
    seen = set()
    nq = nbad = 0
    for m in re.finditer(r'<q class="src">(.*?)</q>', raw, flags=re.S):
        q = html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))
        key = norm(q)
        if key in seen:
            continue
        seen.add(key)
        nq += 1
        where = [name for name, t in srcs if key in t]
        if not where:
            nbad += 1
        say("%s  [%s]  %s" % ("ok  " if where else "MISSING", ", ".join(where) or "-", q[:140]))
    say("quotations of sources: %d different, not found: %d" % (nq, nbad))
    bad += nbad
    say("\nNOT FOUND", bad)
    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
