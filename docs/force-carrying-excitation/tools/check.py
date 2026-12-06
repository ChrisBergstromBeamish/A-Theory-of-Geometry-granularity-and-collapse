# check.py: the checks of the built page of `force-carrying-excitation` that a program can make.
# Read only (it writes its own output to ..\CHECKS_check.txt).
# Adapted for BUILD-force-carrying-excitation (6 December 2026) from GR-Dec 3\doc3\tools\check.py, whose
# checks (a) to (m) were Document 3's; doc3 is not changed. Kept, with this page's names: (a) the Lean
# links, (c) the placeholders, (d) the ids and links, (k) the hypotheses tables, (l) no message number,
# (m) the words. Added: (e) every link to a published page of the relativity site resolves, file and
# anchor, in the local clone of that site; (f) the boxes that the gate allows only with the author's
# yes (worked examples, toy calculations, roadmaps): none on this page; (g) word counts, reported.
#   (a) every link of class "ll": its repository, release tag, file and line are read from the address;
#       the file AT THAT TAG (git show, in the local clone) holds at that line a declaration whose
#       name is the link's text. Every name written with "built in the patterns root, not public" is
#       found at its line in the local patterns root (LEAN table of build.py).
#   (c) no "{{" left; no "PENDING", "TODO" or "XXX".
#   (d) ids unique; every in-page link (#id) resolves; the ids of REQUIRED exist; every relative link
#       to a file resolves (file, and anchor if it is an .html file).
#   (e) every https link to chrisbergstrombeamish.github.io/general-relativity/...: the file exists in
#       the clone SITES\general-relativity and holds the
#       anchor, if any.
#   (f) no box headed WORKED EXAMPLE, TOY CALCULATION or THOUGHT EXPERIMENT (the gate's G8: W = T = 0).
#   (k) every div.blk#p3-k, k = 1 to 6, holds a table.hyp whose header row is Hypothesis, Label,
#       With it, Without it.
#   (l) no message number ("msg_" and digits) anywhere in the page, visible or not.
#   (m) the words of BUILD_WAVE_1_MESSAGE.md's hard limits in our own sentences: the text a reader sees
#       (project\tools\check_words.py's reading), less the author's quoted words (each "..." after
#       "The author (" on the line), code and Lean names. "field" is allowed only in "field equations";
#       "record" is not allowed in any form. Each hit fails.
#   (g) word counts: the claim box, each 3.k, the page (reported, never a failure).
# Prints PROBLEMS n and exits 1 when n > 0.
# Run: python -I -B -X utf8 check.py
import os
import re
import subprocess
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
PAGE = os.path.join(DOC, "force-carrying-excitation.html")
OUTFILE = os.path.join(DOC, "CHECKS_check.txt")
TOOLS = os.path.normpath(os.path.join(DOC, "..", "..", "..", "project", "tools"))
SITE = r"SITES\general-relativity"
SITE_URL = "https://chrisbergstrombeamish.github.io/general-relativity/"
CLONES = {
    "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/":
        r"SITES\lean-proofs",
    "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/":
        r"SITES\particle-reconstruction-lean-proofs",
}
sys.path.insert(0, TOOLS)
sys.path.insert(0, HERE)
from check_words import visible_text  # noqa: E402  (read only)
from pagetext import element_by_id  # noqa: E402
import build  # noqa: E402  (its LEAN table only; nothing is built)

DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)")
REQUIRED = (["claim", "time", "header", "against", "E1", "E2", "E3", "s1", "s2", "s3", "s4", "s5", "s6", "s7",
             "appxA", "appxB", "fig1", "fig2", "fig3", "fig4"]
            + ["p2-%d" % k for k in range(1, 10)] + ["p3-%d" % k for k in range(1, 8)]
            + ["p4-%d" % k for k in range(1, 4)] + ["s7-%d" % k for k in range(1, 9)]
            + ["n%d" % k for k in range(1, 7)])
HYP_COLS = ["Hypothesis", "Label", "With it", "Without it"]
WORDS = [
    (r"\bcount(?:s|ed|ing)?\b", "count"), (r"\bevent[ -]horizons?\b", "event horizon"),
    (r"\bhorizons?\b", "horizon"), (r"\bframes? at rest\b", "frame at rest"), (r"\bheld frames?\b", "held frame"),
    (r"\bfar away\b", "far away"), (r"\brules?\b", "rule"), (r"\bmass(?:es)?\b", "mass"),
    (r"\bfields?\b(?! equations)", "field"), (r"\bpull(?:s|ed|ing)?\b", "pull"),
    (r"\b(?:first|second|leading)[ -]order\b", "an order of approximation"),
    (r"\blight[ -]cones?\b", "light cone"), (r"\bfit(?:s|ted|ting)?\b", "fit"), (r"\btun(?:e|es|ed|ing)\b", "tune"),
    (r"\bprocess(?:es|ed|ing)?\b", "process"), (r"\bstages?\b", "stage"), (r"\brecord(?:s|ed|ing)?\b", "record"),
    (r"\bflux(?:es)?\b", "flux"), (r"\bweights?\b", "weight"), (r"\bparameters?\b", "parameters"),
    (r"\bwrong\b", "wrong"), (r"\bincorrect\b", "incorrect"), (r"\bdisprov(?:e|es|ed|ing)\b", "disproves"),
    (r"\brefut(?:e|es|ed|ing)\b", "refutes"), (r"\bcontradict(?:s|ed|ing|ion|ions)?\b", "contradicts"),
    (r"\bno finite value\b", "no finite value"), (r"\bshapes?\b", "shape"),
    (r"\barriv(?:e|es|ed|ing|al)\b", "arrives"), (r"\btravel(?:s|led|ling|ed|ing)?\b", "travels"),
    (r"\blate\b", "late"), (r"\bbookkeeping\b", "bookkeeping"), (r"\bledgers?\b", "ledger"),
    (r"\bapproximately\b|≈|\bneglect(?:s|ed|ing)?\b|\blineari[sz]ed\b|\bweak field\b", "approximation"),
]
CODE_SPAN = re.compile(r"`[^`]*`")
IDENT = re.compile(r"[A-Za-z0-9_.']*[_][A-Za-z0-9_.']*|\b\w+\.lean\b")

OUT = []
PROBLEMS = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def problem(*a):
    s = "PROBLEM " + " ".join(str(x) for x in a)
    PROBLEMS.append(s)
    say(s)


def git_show(clone, tag, path):
    r = subprocess.run(["git", "-C", clone, "show", "%s:%s" % (tag, path)], capture_output=True,
                       text=True, encoding="utf-8", errors="replace")
    return r.stdout if r.returncode == 0 else None


def decl_at(text, line):
    lines = text.split("\n")
    if not (1 <= line <= len(lines)):
        return None
    m = DECL.match(lines[line - 1].strip())
    return m.group(2) if m else None


def main():
    with open(PAGE, encoding="utf-8") as fh:
        page = fh.read()

    # (a) Lean links
    say("(a) Lean links")
    n_ll = 0
    for m in re.finditer(r'<a class="ll" href="([^"]+)"><code>([^<]+)</code></a>', page):
        href, name = m.group(1), m.group(2)
        n_ll += 1
        base = next((b for b in CLONES if href.startswith(b)), None)
        if not base:
            problem("(a) a Lean link to no known repository:", href)
            continue
        rest = href[len(base):]
        tag, _, rp = rest.partition("/")
        path, _, anchor = rp.partition("#L")
        text = git_show(CLONES[base], tag, path)
        if text is None:
            problem("(a) not found at tag", tag, path)
            continue
        got = decl_at(text, int(anchor))
        if got is None or got.split(".")[-1] != name:
            problem("(a)", name, "not declared at", tag, path, "line", anchor, "(found %r)" % got)
    say("  links of class ll: %d (each read at its tag)" % n_ll)
    n_loc = 0
    for name, (repo, path, line, st) in build.LEAN.items():
        if repo != "loc":
            continue
        if ("<code>%s</code>" % name) not in page:
            continue
        n_loc += 1
        fp = os.path.join(build.REPOS["loc"][1], path.replace("/", os.sep))
        with open(fp, encoding="utf-8") as fh:
            got = decl_at(fh.read(), line)
        if got != name:
            problem("(a) local", name, "not at", path, "line", line, "(found %r)" % got)
        if '<a class="ll"' in page and re.search(r'<a [^>]*><code>%s</code></a>' % re.escape(name), page):
            problem("(a) a statement that is not public has a link:", name)
    say("  statements not public, read in the patterns root: %d" % n_loc)

    # (c) placeholders
    say("(c) placeholders")
    for pat in (r"\{\{", r"\bTODO\b", r"\bXXX\b", r"\bPENDING\b"):
        for m in re.finditer(pat, page):
            problem("(c) placeholder", pat, "at", page[max(0, m.start() - 40):m.start() + 40].replace("\n", " "))

    # (d) ids and links
    say("(d) ids and links")
    ids = re.findall(r'\bid="([^"]+)"', page)
    seen = set()
    for i in ids:
        if i in seen:
            problem("(d) id twice:", i)
        seen.add(i)
    for r in REQUIRED:
        if r not in seen:
            problem("(d) required id missing:", r)
    hrefs = re.findall(r'href="([^"]+)"', page)
    n_in = n_rel = n_site = n_web = 0
    for h in hrefs:
        if h.startswith("#"):
            n_in += 1
            if h[1:] not in seen:
                problem("(d) in-page link to no id:", h)
        elif h.startswith(SITE_URL):
            n_site += 1
            rel, _, anc = h[len(SITE_URL):].partition("#")
            rel = urllib.parse.unquote(rel)
            fp = os.path.join(SITE, rel.replace("/", os.sep))
            if rel.endswith("/") or rel == "":
                fp = os.path.join(fp, "index.html")
            if not os.path.isfile(fp):
                problem("(e) site page not in the clone:", h)
                continue
            if anc:
                with open(fp, encoding="utf-8") as fh:
                    if ('id="%s"' % anc) not in fh.read():
                        problem("(e) anchor not on the site page:", h)
        elif re.match(r"(?i)(https?:|mailto:)", h):
            n_web += 1
        else:
            n_rel += 1
            rel, _, anc = h.partition("#")
            fp = os.path.normpath(os.path.join(DOC, urllib.parse.unquote(rel).replace("/", os.sep)))
            if not os.path.isfile(fp):
                problem("(d) relative link to no file:", h)
            elif anc and fp.endswith(".html"):
                with open(fp, encoding="utf-8") as fh:
                    if ('id="%s"' % anc) not in fh.read():
                        problem("(d) relative link to no anchor:", h)
    say("  ids %d; in-page links %d; relative links %d; site links %d (each read in the clone); other web "
        "links %d (listed, not fetched)" % (len(ids), n_in, n_rel, n_site, n_web))

    # (f) boxes the gate allows only with the author's yes
    say("(f) worked examples, toy calculations, roadmaps")
    for pat in ("WORKED EXAMPLE", "TOY CALCULATION", "THOUGHT EXPERIMENT"):
        if pat in page:
            problem("(f) a box the gate allows only with the author's yes:", pat)

    # (k) hypotheses tables
    say("(k) hypotheses tables")
    for k in range(1, 7):
        blk = element_by_id(page, "p3-%d" % k)
        if not blk:
            problem("(k) no block p3-%d" % k)
            continue
        m = re.search(r'<table class="hyp">\s*<tr>(.*?)</tr>', blk, re.S)
        if not m:
            problem("(k) p3-%d has no table.hyp" % k)
            continue
        cols = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<th>(.*?)</th>", m.group(1))]
        if cols != HYP_COLS:
            problem("(k) p3-%d header" % k, cols)

    # (l) message numbers
    say("(l) message numbers")
    for m in re.finditer(r"msg_\d+", page):
        problem("(l) message number", m.group(0))

    # (m) words
    say("(m) words in our own sentences")
    n_quoted = 0
    for n, line in enumerate(visible_text(PAGE), 1):
        if not line:
            continue
        own = line
        if "The author (" in line:
            head, tail = line.split("The author (", 1)
            q = re.findall(r'"[^"]*"', tail)
            n_quoted += len(q)
            tail = re.sub(r'"[^"]*"', " ", tail)
            own = head + "The author (" + tail
        own = CODE_SPAN.sub(" ", own)
        own = IDENT.sub(" ", own)
        for pat, word in WORDS:
            for mm in re.finditer(pat, own, re.I):
                problem("(m) line %d: %r (%s) in: %s" % (n, mm.group(0), word, own[max(0, mm.start() - 60):mm.end() + 40]))
    say("  quotations of the author set apart: %d" % n_quoted)

    # (g) word counts
    say("(g) word counts (reported)")
    def wc(html_part):
        t = re.sub(r"(?s)<(script|style)\b.*?</\1>", " ", html_part)
        t = re.sub(r"<[^>]+>", " ", t)
        return len(re.findall(r"\S+", t))
    claim = element_by_id(page, "claim") or ""
    say("  claim box: %d" % wc(claim))
    for k in range(1, 8):
        say("  3.%d: %d" % (k, wc(element_by_id(page, "p3-%d" % k) or "")))
    say("  the page: %d" % wc(page))

    say("PROBLEMS %d" % len(PROBLEMS))
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 1 if PROBLEMS else 0


if __name__ == "__main__":
    sys.exit(main())
