# check.py: the checks of the built page pattern-spin.html. Read only; writes ..\reviews\CHECKS_check.txt.
# Written by BUILD-pattern-spin, 6 December 2026, on the plan of the checks of TR\docs\quark-down\tools\check.py and
# TR\docs\space-spin\tools\check.py (not changed). Checks:
#   (a) ids unique; every in-page link (#id) resolves;
#   (b) the required ids are present (claim, header, E1 to E5, Sections 1 to 7 and 7.1 to 7.11, Appendices A to D,
#       Pictures A to D, cards c1 and c2);
#   (c) blocks 3.1 to 3.10: each has the four-column hypothesis table and a line "Carried by.";
#   (d) every public Lean link points to release v1.2.0 with a line, and that line of the file at the tag declares
#       the name shown; every not-public name names its file and line;
#   (e) every link to another document resolves to a file beside this page's folder;
#   (f) the brief's words in our own sentences: visible text outside the carried prose (class "carried"), code,
#       pre, and the author's quotations; carried prose is read and its hits are listed, not counted as problems;
#   (g) no message number and no local path in the visible text; no placeholder left;
#   (h) the title in <title> equals the h1; every figure has an SVG with a title;
#   (i) no "WORKED EXAMPLE" box and no toy box (W = 0; the toy is set aside).
# Prints PROBLEMS n. Run: python -I -B -X utf8 check.py
import html
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TRD = os.path.dirname(ART)
PAGE = os.path.join(ART, "pattern-spin.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_check.txt")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
sys.path.insert(0, HERE)
from pagetext import Page  # noqa: E402

REQUIRED = (["title", "claim", "hdr4", "against"] + ["e%d" % i for i in range(1, 6)] +
            ["s%d" % i for i in range(1, 8)] + ["p2-%d" % i for i in range(1, 13)] +
            ["p3-%d" % i for i in range(1, 11)] + ["s7-%d" % i for i in range(1, 12)] +
            ["appxA", "appxB", "appxC", "appxD", "figA", "figB", "figC", "figD", "card-c1", "card-c2", "s5-gaps",
             "s5-gate", "his-intro"])
WORDS = [r"\bcount(s|ed|ing)?\b", r"\bevent[ -]horizons?\b", r"\bhorizons?\b", r"\bframes? at rest\b",
         r"\brest[- ]frames?\b", r"\bfar away\b", r"\brules?\b", r"\bmass(es|ive)?\b", r"\bfields?\b", r"\bpull(s|ed|ing)?\b",
         r"\bfirst[- ]order\b", r"\blight[ -]cones?\b", r"\bfit(s|ted|ting)?\b", r"\btun(e|es|ed|ing)\b",
         r"\bprocess(es)?\b", r"\bstages?\b", r"\brecords?\b", r"\bflux(es)?\b", r"\bweights?\b",
         r"\bparameters?\b", r"\bwrong\b", r"\bincorrect\b", r"\bdisproves?\b", r"\brefutes?\b",
         r"\bcontradicts?\b", r"no finite value", r"\bshapes?\b", r"\bbookkeeping\b", r"\bledgers?\b",
         r"\barriv(e|es|ed|ing)\b", r"\btravel(s|led|ling)?\b", r"\blate\b", r"\borthogonal(ity)?\b"]
OUT = []
PROBLEMS = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def problem(*a):
    s = " ".join(str(x) for x in a)
    PROBLEMS.append(s)
    say("PROBLEM", s)


_TAG = {}


def tag_line(path, n):
    if path not in _TAG:
        r = subprocess.run(["git", "-C", PUB, "show", "v1.2.0:" + path], capture_output=True)
        _TAG[path] = r.stdout.decode("utf-8").split("\n") if r.returncode == 0 else None
    lines = _TAG[path]
    return None if lines is None or n > len(lines) else lines[n - 1]


def main():
    with open(PAGE, encoding="utf-8") as fh:
        src = fh.read()
    pg = Page(src)
    # (a) ids and in-page links
    ids = re.findall(r'\sid="([^"]+)"', src)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        problem("(a) duplicate ids:", dup)
    idset = set(ids)
    for h in re.findall(r'href="#([^"]+)"', src):
        if h not in idset:
            problem("(a) in-page link to a missing id:", h)
    say("(a) ids:", len(ids), "unique:", len(idset), "in-page links:", len(re.findall(r'href="#', src)))
    # (b)
    for r in REQUIRED:
        if r not in idset:
            problem("(b) required id missing:", r)
    say("(b) required ids checked:", len(REQUIRED))
    # (c) blocks 3.1 to 3.10
    for k in range(1, 11):
        m = re.search(r'<div class="blk" id="p3-%d">(.*?)</div>\s*(?=<div class="blk"|</section>)' % k, src, re.S)
        if not m:
            problem("(c) block 3.%d not found" % k)
            continue
        b = m.group(1)
        if not re.search(r"<th>Hypothesis</th><th>Label</th><th>With it</th><th>Without it</th>", b):
            problem("(c) 3.%d has no hypothesis table" % k)
        if "Carried by." not in b:
            problem("(c) 3.%d has no 'Carried by.'" % k)
    say("(c) blocks 3.1 to 3.10 checked")
    # (d) Lean links
    nl = 0
    for href, name in re.findall(r'<a class="ll" href="([^"]+)"><code>([^<]+)</code></a>', src):
        nl += 1
        if not href.startswith(PUB_URL) or "#L" not in href:
            problem("(d) Lean link not at v1.2.0 with a line:", href)
            continue
        path, line = href[len(PUB_URL):].split("#L")
        ln = tag_line(path, int(line))
        last = html.unescape(name).split(".")[-1]
        if ln is None or not re.search(r"(theorem|lemma|def|abbrev|structure|inductive)\s+(\S+\.)?" + re.escape(last)
                                       + r"\b", ln):
            problem("(d) line does not declare %s: %s" % (name, href))
    nlo = 0
    for title in re.findall(r'<code class="lo" title="([^"]+)">', src):
        nlo += 1
        if not re.search(r"not public: the patterns root, .+\.lean, line \d+", title):
            problem("(d) not-public name without file and line:", title)
    say("(d) public Lean links:", nl, "(each line read at the tag); not-public names:", nlo)
    # (e) document links
    nd = 0
    for href in re.findall(r'<a class="dl" href="([^"]+)"', src):
        nd += 1
        p = os.path.normpath(os.path.join(ART, href))
        if not os.path.exists(p):
            problem("(e) document link does not resolve:", href)
    say("(e) document links:", nd)
    # (f) words
    def own(e):
        return (e.tag in ("code", "pre") or "carried" in e.cls or e.tag == "title" or e.tag == "svg")
    own_hits, carried_hits = [], []
    text = pg.text
    for pat in WORDS:
        for m in re.finditer(pat, text, re.I):
            st = pg.stack_at(m.start())
            # inside a quotation of the author? (between curly quotes on the same line after "The author (")
            ls = text.rfind("\n", 0, m.start()) + 1
            le = text.find("\n", m.end())
            line = text[ls:le]
            pos = m.start() - ls
            inquote = False
            for q in re.finditer(r"“[^”]*”", line):
                if q.start() <= pos < q.end() and "The author (" in line[:q.start()]:
                    inquote = True
            ctx = line[max(0, pos - 50):pos + 50]
            if any("carried" in e.cls for e in st):
                carried_hits.append((m.group(0), ctx))
            elif any(own(e) for e in st) or inquote:
                continue
            else:
                own_hits.append((m.group(0), ctx))
    for w, c in own_hits:
        problem("(f) word in our own sentence: %r in ...%s..." % (w, c))
    say("(f) the brief's words: %d in our own sentences; %d inside the carried prose (listed below, read)" % (
        len(own_hits), len(carried_hits)))
    for w, c in carried_hits:
        say("    carried: %r  ...%s..." % (w, c))
    # (g)
    for m in re.finditer(r"\bmsg_\d+|\bRL-\d+\b", text):
        problem("(g) message number in the visible text:", m.group(0))
    for m in re.finditer(r"[A-Z]:\\|/c/Users|\\Users\\", text):
        problem("(g) local path in the visible text:", text[m.start():m.start() + 40])
    if "{{" in src or "<!--FIG" in src:
        problem("(g) placeholder left")
    say("(g) message numbers, local paths, placeholders checked")
    # (h)
    t = re.search(r"<title>(.*?)</title>", src, re.S).group(1)
    h1 = re.search(r'<h1 id="title">(.*?)</h1>', src, re.S).group(1)
    if t != h1:
        problem("(h) <title> and h1 differ")
    for f in ("figA", "figB", "figC", "figD"):
        m = re.search(r'<figure id="%s">(.*?)</figure>' % f, src, re.S)
        if not m or "<svg" not in m.group(1) or "<title" not in m.group(1):
            problem("(h) figure without an SVG title:", f)
    say("(h) title and figures checked")
    # (i)
    if re.search(r"WORKED EXAMPLE|TOY CALCULATION", text):
        problem("(i) a worked-example or toy box is on the page")
    say("(i) no worked-example or toy box")
    say("PROBLEMS", len(PROBLEMS))
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return len(PROBLEMS)


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
