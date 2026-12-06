# check_quotes.py: the quotations on space-colour.html against their sources, word for word.
# Read only (it writes ..\reviews\CHECKS_quotes.txt). Adapted from GR-Dec 3\doc3\tools\check_quotes.py
# through its adaptation for force-gravity-overlap (BUILD-space-colour, 6 December 2026).
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for
#      quotations in curly quotation marks; each is looked up in the two archives of his messages
#      (GR-Dec 3\chris_words\ and PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\), with runs of
#      white space read as one space and straight and curly quotation marks read alike.
#   2. The approved prose carried word for word (div.approved): its visible text, with the lines'
#      marks (a.lmark) left out and each replaced sentence (span.repl) as a cut, must be found piece by
#      piece in the visible text of the published colour summary (Summary.html of the published clone).
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "space-colour.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
SUMMARY = (r"SITES\general-relativity\Internal-Spaces"
           r"\Color\Summary.html")
sys.path.insert(0, HERE)
from pagetext import Page, element_by_id  # noqa: E402

# A stretch of the author's words is led by "The author (date)", "the author (date)", "The author's question (date)", "His words ... (date)" or "the author, date:".
LEAD = (r"(?:[Tt]he author(?:'s [a-z ]+)?|His words[a-z ]*) \(([^)]*\d{4})\)|"
        r"[Tt]he author, (\d{1,2} [A-Z][a-z]+ \d{4})")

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
            for q in re.findall(r"“(.*?)”", tail):
                n += 1
                ok = any(norm(q) in t for t in texts)
                if not ok:
                    bad += 1
                say("%s  (%s)  %s" % ("ok  " if ok else "MISSING", m.group(1) or m.group(2), q[:150]))
            if not re.search(r"“", tail):
                say("NOTE no quotation after: %s" % m.group(0))
    say("quotations of the author: %d, not found: %d" % (n, bad))

    say("\n2. The approved prose against the published summary")
    with open(SUMMARY, encoding="utf-8") as fh:
        summ = fh.read()
    summ = re.sub(r"(?s)<script\b.*?</script>|<style\b.*?</style>", "", summ)
    src = norm(Page(summ).text)
    block = element_by_id(page, "approved") or ""
    block = re.sub(r'<a class="lmark"[^>]*>.*?</a>', "", block)
    block = re.sub(r'(?s)<span class="repl">.*?</span>', " \u2016 ", block)
    block = re.sub(r'(?s)<p class="src-lab">.*?</p>', "", block)
    block = re.sub(r"(?s)<svg\b.*?</svg>", " \u2016 ", block)
    text = Page(block).text
    pieces = [p for p in re.split(r"\u2016|\n", text) if norm(p)]
    found = 0
    for p in pieces:
        q = norm(p)
        if len(q) < 3:
            continue
        if q in src or q.replace(" ", "") in src.replace(" ", ""):
            found += 1
        else:
            bad += 1
            say("NOT IN THE SUMMARY: %s" % p.strip()[:160])
    say("approved pieces checked: %d, found: %d" % (len([p for p in pieces if len(norm(p)) >= 3]), found))
    reps = re.findall(r'(?s)<span class="repl">(.*?)</span>', element_by_id(page, "approved") or "")
    say("replaced sentences (ours, listed as L1): %d" % len(reps))
    say("\nNOT FOUND", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
