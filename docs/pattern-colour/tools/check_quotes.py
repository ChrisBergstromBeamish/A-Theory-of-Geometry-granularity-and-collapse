# check_quotes.py: the quotations on pattern-colour.html against their sources, word for word.
# Read only (it writes ..\reviews\CHECKS_quotes.txt). Adapted from docs\space-colour\tools\check_quotes.py
# (BUILD-pattern-colour, 6 December 2026); that file is not changed.
#   1. The author's words: every stretch of the visible text led by "the author (date)" or "the author
#      answered" is searched for quotations in curly quotation marks; each is looked up in the two archives
#      of his messages (GR-Dec 3\chris_words\ and PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\),
#      with runs of white space read as one space and straight and curly quotation marks read alike.
#   2. The approved prose carried word for word (every div.approved): its visible text, with the marks
#      (a.lmark) and the label (p.src-lab) left out, each replaced passage (span.repl) and each piece of
#      mathematics (span.m) as a cut, must be found piece by piece in the published page's markdown
#      (Patterns.md), read the same way: its mathematics \( \) and \[ \] as cuts, links to their text,
#      ** and backticks and table bars left out. The mathematics itself is converted by carry.py and is
#      looked at, not compared here.
#   3. The census's words quoted in 2.10 and 3.10, against the census README.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "pattern-colour.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
SRC = (r"SITES\general-relativity\Internal-Spaces\Color"
       r"\Patterns.md")
README = r"LEAN\patterns\particle-patterns\README.md"
CENSUS_QUOTE = "All allowed signed readings on every half-odd band, the occupied directional zero and the empty wave."
sys.path.insert(0, HERE)
from pagetext import Page  # noqa: E402

LEAD = r"[Tt]he author(?: \(([^)]*\d{4})\)| answered)"
CUT = "\u2016"
OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace("\u00a0", " ")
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


def source_text():
    with open(SRC, encoding="utf-8") as fh:
        md = fh.read()
    md = re.sub(r"\\\((.+?)\\\)|\\\[(.+?)\\\]", " " + CUT + " ", md, flags=re.S)
    md = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", md)
    md = md.replace("**", "").replace("`", "")
    md = re.sub(r"(?<![\w*])\*([^*]+?)\*(?![\w*])", r"\1", md)
    md = re.sub(r"^#+\s*", "", md, flags=re.M)
    md = md.replace("|", CUT)
    md = re.sub(r"<[^>]+>", " ", md)
    return norm(md)


def approved_blocks(page):
    return [m.start() for m in re.finditer(r'<div class="approved"', page)]


def block_html(page, start):
    depth = 0
    for t in re.finditer(r"<(/?)div\b[^>]*>", page[start:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            return page[start:start + t.end()]
    return page[start:]


def main():
    with open(PAGE, encoding="utf-8") as fh:
        page = fh.read()
    pg = Page(page)
    texts = corpus()
    bad = 0
    n = 0
    say("1. The author's words")
    for _s0, _e0, line in pg.lines():
        for m in re.finditer(LEAD, line):
            tail = line[m.end():]
            nx = re.search(LEAD, tail)
            if nx:
                tail = tail[:nx.start()]
            qs = re.findall(r"“(.*?)”", tail)
            for q in qs[:1]:          # the quotation that follows the lead
                n += 1
                ok = any(norm(q) in t for t in texts)
                if not ok:
                    bad += 1
                say("%s  (%s)  %s" % ("ok  " if ok else "MISSING", m.group(1) or "answered", q[:150]))
            if not qs:
                say("NOTE no quotation after: %s" % m.group(0))
    say("quotations of the author: %d, not found: %d" % (n, bad))

    say("\n2. The approved prose against the published page's markdown")
    src = source_text()
    nblocks = npieces = nfound = 0
    for start in approved_blocks(page):
        blk = block_html(page, start)
        bid = re.search(r'id="([^"]+)"', blk).group(1)
        nblocks += 1
        b = re.sub(r'<a class="lmark"[^>]*>.*?</a>', "", blk)
        b = re.sub(r'(?s)<p class="src-lab">.*?</p>', "", b)
        b = re.sub(r'(?s)<span class="repl">.*?</span>', " %s " % CUT, b)
        # mathematics: span.m may hold nested tags; cut from its start to its matching end
        out, i = [], 0
        for mm in re.finditer(r'<span class="(?:eq )?m">', b):
            if mm.start() < i:
                continue
            out.append(b[i:mm.start()])
            depth, j = 0, mm.start()
            for t in re.finditer(r"<(/?)span\b[^>]*>", b[mm.start():]):
                depth += -1 if t.group(1) else 1
                if depth == 0:
                    j = mm.start() + t.end()
                    break
            out.append(" %s " % CUT)
            i = j
        out.append(b[i:])
        text = Page("".join(out)).text
        miss = 0
        for p in re.split(CUT + r"|\n", text):
            q = norm(p)
            if len(q) < 3 or re.fullmatch(r"[\W\d]*", q):
                continue
            npieces += 1
            if q in src:
                nfound += 1
            else:
                miss += 1
                bad += 1
                say("NOT IN THE SOURCE (%s): %s" % (bid, p.strip()[:160]))
        say("%s: %s" % (bid, "ok" if not miss else "%d pieces not found" % miss))
    say("approved blocks: %d; pieces checked: %d, found: %d" % (nblocks, npieces, nfound))
    reps = re.findall(r'(?s)<span class="repl">(.*?)</span>', page)
    say("replaced passages (ours, listed as L10): %d" % len(reps))

    say("\n3. The census's words")
    with open(README, encoding="utf-8") as fh:
        rd = norm(fh.read())
    on_page = page.count("“" + CENSUS_QUOTE + "”")
    ok = norm(CENSUS_QUOTE) in rd
    say("%s  the census README: %s (on the page %d times)" % ("ok  " if ok else "MISSING", CENSUS_QUOTE, on_page))
    if not ok or on_page < 1:
        bad += 1
    say("\nNOT FOUND", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
