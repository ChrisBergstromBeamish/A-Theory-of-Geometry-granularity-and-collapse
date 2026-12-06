# check.py: the checks a program can make on pattern-gravitational-coupling.html. Read only (it writes its
# own output to ..\reviews\CHECKS_check.txt). Adapted on 6 December 2026 (BUILD-pattern-gravitational-
# coupling) from docs\space-gravitational-coupling\tools\check.py (itself from force-gravity-overlap and
# GR-Dec 3\doc3); none of them is changed. The checks:
#   (a) every public Lean link (class "ll"): its address is a release tag of particle-reconstruction-lean-
#       proofs or lean-proofs; the file at that tag (git show, read only) holds a declaration at the line
#       named by #L, and its name is the last part of the link's text (a "file, line n" link only needs a
#       declaration there, at that line);
#   (b) every link to an index-repository file (class "wc"): the file exists;
#   (c) placeholders: no "{{" and no unfilled insert left;
#   (d) ids unique; every in-page link resolves; every SVG url(#id) resolves; the required ids exist;
#       every local link resolves;
#   (e) E1 to E4: each a <div class="e" id="Ek"> with the five labelled parts in order, part 1 labelled
#       IMPORT, part 3 holding a link;
#   (f) word counts, reported;
#   (h) the word "orthogonal", in any form, nowhere in the page (the standing exception of 2 December 2026);
#   (k) every div.blk#p3-k (k = 1 to 10) holds a table of class "hyp" whose header row holds
#       "Hypothesis", "Label", "With it", "Without it";
#   (l) no message number ("msg_" and digits) anywhere in the page;
#   (m) the words of the brief in our own sentences. Left out and reported apart: Appendix C (the Lean's own
#       text), code and pre, the objectors' words (p.obj), every block of the author's approved prose carried
#       word for word (div.approved), the list of the approved sentences (tr#L1 to tr#L14), the author's
#       quoted words (a quotation in curly marks on a line that names the author). A word under a negation in
#       its sentence is reported as NOTE for the approximation and verdict words, not failed;
#   (n) every div.approved, word for word: every stretch of its visible text between the inline mathematics
#       (span.m), the flags (a.lflag), the marks of an omission (span.omit) and its heading (p.glance-h) is
#       found in the visible text of the published page Patterns.html (white space read as one space); no
#       replacement (span.repl) occurs.
# Prints PROBLEMS n and exits 1 when n > 0.
# Run: python -I -B -X utf8 check.py
import html
import os
import re
import subprocess
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from pagetext import Page, words, norm, element_by_id, element_html  # noqa: E402

PAGE = os.path.join(ART, "pattern-gravitational-coupling.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_check.txt")
GH = r"SITES"
PUBLISHED = os.path.join(GH, "general-relativity", "Internal-Spaces", "Gravitational-Coupling", "Patterns.html")
REPOS = {
    "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/":
        os.path.join(GH, "particle-reconstruction-lean-proofs"),
    "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/": os.path.join(GH, "lean-proofs"),
}
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)")
LABELS_REST = ["2. This document says", "3. Our mathematics", "4. Why the burden is on the premise",
               "5. What would decide"]
LABEL1 = ("1. The premise of general relativity", "1. The premise of established physics")
REQUIRED_IDS = (["claim", "header", "against", "contents", "s1", "s2", "s3", "s4", "s5", "s6", "s7",
                 "appxA", "appxB", "appxC", "appxE", "figA", "figB", "figC", "glance", "summaries",
                 "s7-1", "s7-2", "s7-3", "s7-4", "s7-5", "s7-6", "s7-7", "s5-gate", "s5-gaps", "values-carried"]
                + ["p2-%d" % k for k in range(1, 12)] + ["p3-%d" % k for k in range(1, 11)]
                + ["E%d" % k for k in range(1, 5)] + ["L%d" % k for k in range(1, 15)])
HYP_COLS = ["Hypothesis", "Label", "With it", "Without it"]

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


_GIT = {}


def git_lines(repo, tag, rel):
    key = (repo, tag, rel)
    if key not in _GIT:
        r = subprocess.run(["git", "-C", repo, "show", "%s:%s" % (tag, rel)], capture_output=True)
        _GIT[key] = None if r.returncode else r.stdout.decode("utf-8").replace("\r", "").split("\n")
    return _GIT[key]


APPROX_PAT = r"\bfirst[ -]order\b|\bsecond[ -]order\b|\bleading[ -]order\b|\bapproximat\w*|\blineari[sz]\w*|\bneglect\w*"
WORDS_M = [
    ("event horizon, horizon", r"\bevent[ -]horizons?\b|\bhorizons?\b", True),
    ("frame at rest, held frame", r"\bframes? at rest\b|\bheld frames?\b", True),
    ("far away", r"\bfar away\b|\bfar from\b", True),
    ("rule", r"\brul(?:e|es|ed|ing)\b", True),
    ("count", r"\bcount(?:s|ed|ing)?\b", True),
    ("flux", r"\bflux", True),
    ("pull", r"\bpull", True),
    ("mass", r"\bmass(?:es|less)?\b", True),
    ("field (not field equations)", r"\bfields?\b(?![ -]equations?\b)", True),
    ("light cone, timelike, spacelike", r"\blight[ -]cones?\b|\btimelike\b|\bspacelike\b", True),
    ("ledger, bookkeeping", r"\bbookkeep", True),
    ("process", r"\bprocess", True),
    ("stage", r"\bstage", True),
    ("weight", r"\bweigh", True),
    ("fit, tune", r"\bfit(?:s|ted|ting)?\b|\btun(?:e|es|ed|ing)\b", True),
    ("parameters", r"\bparameters?\b", True),
    ("record", r"\brecord", True),
    ("shape", r"\bshapes?\b", True),
    ("mapping", r"\bmapping", True),
    ("no finite value", r"\bno finite value", True),
    ("Codex, builder, agent, reviewer, session", r"Codex|\bbuilders?\b|\bagents?\b|\breviewers?\b|\bsession", True),
    ("verdict words", r"\b(?:wrong|incorrect|refut\w*|disprov\w*|contradict\w*|unphysical|falsified|impossible)\b", True),
    ("approximation words", APPROX_PAT, True),
    ("arrives, travels, late, spreads (a change)", r"\barriv(?:e|es|ed|ing)\b|\btravel\w*|\blate\b|\bspreads\b|\bspreading\b", True),
    ("energy stored or released", r"\bstored\b|\breleas(?:ed|ing)\b|\benergy release", True),
    ("Born rule, square rule", r"\bBorn\b", True),
    ("speed of light as c (reported)", r"(?<![A-Za-z_.])c[²⁴]|/c\b", False),
    ("hedges (reported)", r"\b(?:perhaps|might|may be|seems?|arguably|presumably|likely|roughly|about)\b", False),
    ("agrees, reduces to, matches, confirms (reported)", r"\b(?:agrees?|reduces? to|match(?:es)?|confirms?)\b", False),
    ("held (reported; write on a platform)", r"\bheld\b", False),
    ("release (of a body: write let go; reported)", r"\brelease\b", False),
]


def place_m(stack, line, rel):
    for e in stack:
        if e.id == "appxC":
            return "appxC (the Lean's own text)"
    for e in stack:
        if e.tag == "div" and "approved" in e.cls:
            return "the author's approved prose (div.approved)"
        if e.tag == "p" and "obj" in e.cls:
            return "the objectors' words (p.obj)"
        if e.tag in ("code", "pre"):
            return "code (Lean names)"
        if e.tag == "tr" and e.id.startswith("L") and e.id[1:].isdigit():
            return "the list of the approved sentences (7.5)"
    if re.search(r"author", line, flags=re.I):
        opened = line.rfind("“", 0, rel)
        closed = line.rfind("”", 0, rel)
        if opened > closed:
            return "the author's quoted words"
    return None


def main():
    page = read(PAGE)
    pg = Page(page)
    bad = 0
    say("check.py on", os.path.basename(PAGE))

    say("\n(a) public Lean links (release tags)")
    links = re.findall(r'<a class="ll" href="([^"]+)">(.*?)</a>', page, flags=re.S)
    seen = set()
    for href, inner in links:
        href = html.unescape(href)
        text = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        base = next((b for b in REPOS if href.startswith(b)), None)
        if not base:
            say("FAIL link not to a public Lean repository:", href)
            bad += 1
            continue
        rest = href[len(base):]
        tag, _, pathfrag = rest.partition("/")
        if tag == "main":
            say("FAIL link to main, not to a release tag:", href)
            bad += 1
        rel, _, frag = pathfrag.partition("#")
        m = re.fullmatch(r"L(\d+)", frag)
        if not m:
            say("FAIL no line in", href)
            bad += 1
            continue
        ln = int(m.group(1))
        lines = git_lines(REPOS[base], tag, rel)
        if lines is None:
            say("FAIL no file %s at %s" % (rel, tag))
            bad += 1
            continue
        decl = lines[ln - 1] if 0 < ln <= len(lines) else ""
        d = DECL.match(decl)
        cardform = re.match(r"(.*\.lean), line (\d+)", text)
        if not d:
            say("FAIL line %d of %s at %s is not a declaration" % (ln, rel, tag))
            bad += 1
        elif cardform:
            if int(cardform.group(2)) != ln:
                say("FAIL a link says line %s and opens line %d" % (cardform.group(2), ln))
                bad += 1
        elif d.group(2).split(".")[-1] != text.split(".")[-1]:
            say("FAIL %s#L%d declares %s, the link says %s" % (rel, ln, d.group(2), text))
            bad += 1
        seen.add((tag, rel, ln))
    say("public Lean links: %d; %d different declarations" % (len(links), len(seen)))

    say("\n(b) index-repository links")
    wcs = re.findall(r'<a class="wc" href="([^"]+)">(.*?)</a>', page, flags=re.S)
    for href, _inner in wcs:
        path = os.path.normpath(os.path.join(ART, urllib.parse.unquote(html.unescape(href)).replace("/", os.sep)))
        if not os.path.isfile(path):
            say("FAIL file not found:", href)
            bad += 1
    say("index-repository links: %d, files: %d" % (len(wcs), len({h for h, _ in wcs})))

    say("\n(c) placeholders")
    for m in re.finditer(r"\{\{", page):
        say("FAIL placeholder left: ...%s..." % page[max(0, m.start() - 40): m.end() + 40])
        bad += 1
    for m in re.finditer(r"<!--(?:FIG|APPXC|APPXE|ZTABLE|S5TABLE|S5DEFS|N[A-Z]+)[^>]*-->", page):
        say("FAIL insert left:", m.group(0))
        bad += 1
    say("placeholders left: %d" % len(re.findall(r"\{\{", page)))

    say("\n(d) ids and links")
    noscript = re.sub(r"<script\b.*?</script>", "", page, flags=re.S)
    ids = re.findall(r'\sid="([^"]+)"', noscript)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    for d_ in dup:
        say("FAIL duplicate id:", d_)
        bad += 1
    idset = set(ids)
    n_in = 0
    for h in re.findall(r'href="(#[^"]*)"', noscript):
        n_in += 1
        if html.unescape(h[1:]) not in idset:
            say("FAIL in-page link to a missing id:", h)
            bad += 1
    for marker in re.findall(r'url\(#([^)]+)\)', noscript):
        if marker not in idset:
            say("FAIL an SVG reference to a missing id:", marker)
            bad += 1
    for r in REQUIRED_IDS:
        if r not in idset:
            say("FAIL the id %s is not on the page" % r)
            bad += 1
    say("ids: %d, unique: %s; in-page links: %d; required ids present: %s"
        % (len(ids), not dup, n_in, all(r in idset for r in REQUIRED_IDS)))
    nloc = 0
    for h in re.findall(r'href="([^"#][^"]*)"', noscript):
        h = html.unescape(h)
        if re.match(r"[A-Za-z][A-Za-z0-9+.-]*:", h):
            continue
        nloc += 1
        path = os.path.normpath(os.path.join(ART, urllib.parse.unquote(h.partition("#")[0]).replace("/", os.sep)))
        if not os.path.isfile(path):
            say("FAIL local link to a missing file:", h)
            bad += 1
    say("local links: %d" % nloc)

    say("\n(e) the entries E1 to E4")
    entries = re.findall(r'<div class="e" id="(E\d+)">', page)
    if entries != ["E1", "E2", "E3", "E4"]:
        say("FAIL the entries are %s" % (entries,))
        bad += 1
    for eid in entries:
        body = element_by_id(page, eid) or ""
        dts = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<dt[^>]*>(.*?)</dt>", body, flags=re.S)]
        if len(dts) != 5 or dts[0] not in LABEL1 or dts[1:] != LABELS_REST:
            say("FAIL", eid, "parts:", dts)
            bad += 1
        p3 = re.search(r"<dt[^>]*>3\. Our mathematics</dt>\s*<dd[^>]*>(.*?)</dd>", body, flags=re.S)
        if not p3 or not re.search(r'<a\b', p3.group(1)):
            say("FAIL", eid, "part 3 has no link to its carrier")
            bad += 1
        if 'class="label">IMPORT' not in body.split("<dt>2.")[0]:
            say("FAIL", eid, "part 1 is not labelled IMPORT")
            bad += 1
    say("entries:", ", ".join(entries))

    say("\n(f) word counts (reported)")
    a, b = page.index('<div class="claim"'), page.index('<dl class="dep"')
    say("claim box: %d words" % len(words(Page(page[a:b]).text)))
    for k in range(1, 12):
        n2 = len(words(pg.text_where(lambda e, k=k: e.id == "p2-%d" % k)))
        n3 = len(words(pg.text_where(lambda e, k=k: e.id == "p3-%d" % k)))
        say("point %d: 2.%d %d + 3.%d %d words" % (k, k, n2, k, n3))
    say("the whole page: %d visible words" % len(words(pg.text)))

    say("\n(h) the word orthogonal")
    orth = [m.start() for m in re.finditer(r"orthogon", page, flags=re.I)]
    for i in orth:
        say("FAIL 'orthogon' at ...%s..." % page[max(0, i - 60): i + 40])
    bad += len(orth)
    say("occurrences: %d" % len(orth))

    say("\n(k) hypotheses tables in 3.1 to 3.10")
    for k in range(1, 11):
        el = element_by_id(page, "p3-%d" % k)
        if el is None:
            say("FAIL no element #p3-%d" % k)
            bad += 1
            continue
        found = 0
        for m in re.finditer(r'<table\b[^>]*class="hyp"[^>]*>', el):
            tab = element_html(el, m.start())
            row = re.search(r"<tr\b[^>]*>(.*?)</tr>", tab, flags=re.S)
            cells = [norm(html.unescape(re.sub(r"<[^>]+>", "", c)))
                     for c in re.findall(r"<t[hd]\b[^>]*>(.*?)</t[hd]>", row.group(1) if row else "", flags=re.S)]
            if all(any(w in c for c in cells) for w in HYP_COLS):
                found += 1
        if not found:
            say("FAIL #p3-%d has no hypotheses table" % k)
            bad += 1
        else:
            say("3.%d: %d hypotheses table(s)" % (k, found))

    say("\n(l) message numbers")
    msgs = list(re.finditer(r"msg_\d+", page))
    for m in msgs:
        say("FAIL message number: ...%s..." % page[max(0, m.start() - 50): m.end() + 50])
    bad += len(msgs)
    say("message numbers in the page: %d" % len(msgs))

    say("\n(m) words in our own sentences")
    lines = pg.lines()
    for name, pat, fails in WORDS_M:
        flags = 0 if name.startswith("speed of light") else re.I
        own, exempt, negated = [], {}, []
        for s0, _e0, line in lines:
            for m in re.finditer(pat, line, flags=flags):
                rel = m.start()
                where = place_m(pg.stack_at(s0 + rel), line, rel)
                if where:
                    exempt[where] = exempt.get(where, 0) + 1
                    continue
                c = re.sub(r"\s+", " ", line[max(0, rel - 60): m.end() + 60])
                if name in ("approximation words", "verdict words"):
                    sent_start = max(line.rfind(". ", 0, rel), 0)
                    if re.search(r"\b(?:no|not|without|never|nor|nothing)\b", line[sent_start:rel], flags=re.I):
                        negated.append(c)
                        continue
                own.append(c)
        if own or negated or exempt:
            say("%s %s: %d in our own sentences" % ("WORD" if (own and fails) else "word", name, len(own)))
            for h in own[:20]:
                say("     %s ...%s..." % ("FAIL" if fails else "    ", h))
            if fails:
                bad += len(own)
            for h in negated:
                say("     NOTE negated ...%s..." % h)
            if exempt:
                say("     left out: " + "; ".join("%s %d" % (k, v) for k, v in sorted(exempt.items())))

    say("\n(n) the author's approved prose, word for word")
    src = Page(read(PUBLISHED))
    srctext = re.sub(r"\s+", " ", html.unescape(src.text)).strip()
    blocks = [m.start() for m in re.finditer(r'<div class="approved[^"]*"', page)]
    nfound, nblocks = 0, 0
    for start in blocks:
        blk = element_html(page, start)
        nblocks += 1
        bid = re.match(r'<div[^>]*\sid="([^"]+)"', blk)
        bid = bid.group(1) if bid else "?"
        if '<span class="repl">' in blk:
            say("FAIL a replacement inside", bid)
            bad += 1
        marked = re.sub(r'<span class="m">.*?</span>', "\x00", blk, flags=re.S)
        marked = re.sub(r'<a class="lflag"[^>]*>.*?</a>', "\x00", marked, flags=re.S)
        marked = re.sub(r'<span class="omit">.*?</span>', "\x00", marked, flags=re.S)
        marked = re.sub(r'<p class="glance-h">.*?</p>', "\x00", marked, flags=re.S)
        gtext = html.unescape(Page(marked).text)
        # a block boundary (a new line of the visible text) ends a stretch, as a mark does
        for p in [re.sub(r"\s+", " ", p).strip() for p in re.split(r"[\x00\n]", gtext)]:
            for chunk in [c.strip() for c in re.split(r"(?<=[.;:])\s+", p) if len(c.strip()) > 12]:
                if chunk in srctext:
                    nfound += 1
                else:
                    say("FAIL in %s, not found in the published page: ...%s..." % (bid, chunk[:160]))
                    bad += 1
    say("approved blocks: %d; stretches found in the published page: %d" % (nblocks, nfound))

    say("\nPROBLEMS", bad)
    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
