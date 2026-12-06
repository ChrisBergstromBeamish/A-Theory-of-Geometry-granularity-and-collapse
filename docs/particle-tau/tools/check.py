# check.py: the checks a program can make on particle-tau.html. Read only (it writes its own output to
# ..\reviews\BUILD-particle-tau_work\CHECKS_check.txt). Adapted from TR\docs\particle-electron\tools\check.py (itself
# from quark-up's, force-gravity-overlap's and GR-Dec 3\doc3\tools\check.py) by BUILD-particle-tau, 6 December 2026;
# no source is changed. Changes: the page and output names; seven entries E1 to E7; fourteen points; the required
# ids; (a2) the links of class "lg" to the public repository lean-proofs at its release gr-site-v2.26.0, read
# there with git show at the tag.
#   (a) every public Lean link (class "ll"): the line named by #L, read in the local clone of the public
#       repository particle-reconstruction-lean-proofs (its HEAD is release v1.2.0), holds a declaration or a
#       namespace; for a link whose text is a Lean name, the declaration's name is that name;
#   (a2) every link of class "lg": the same, read in lean-proofs at the tag gr-site-v2.26.0;
#   (b) every link to a file of the index repository (class "wc"): the file exists;
#   (c) placeholders: no "{{" and no unfilled insert left;
#   (d) ids unique; every in-page link resolves; the required ids exist; every local link resolves;
#   (e) E1 to E6: each a <div class="e" id="Ek"> with the five labelled parts in order, part 1 labelled
#       IMPORT, part 3 holding a link or a Lean name;
#   (f) word counts, reported;
#   (g) every worked example sits in a block <div class="we"> headed "WORKED EXAMPLE", and every toy
#       calculation in <div class="toy"> headed "TOY CALCULATION" whose first sentence is the proof gate's;
#   (k) every div.blk#p3-k (k = 1 to 11) holds a table of class "hyp" whose header row holds "Hypothesis",
#       "Label", "With it", "Without it";
#   (l) no message number ("msg_" and digits) anywhere in the page, visible or not;
#   (m) the words of the brief (BUILD_WAVE_1_MESSAGE, hard limits) and of COMMON_RULES in our own
#       sentences. Left out and reported apart: Appendix C (the Lean's own text), code (Lean names), the
#       objectors' words (p.obj), the author's quoted words (after "The author (" on the line), the author's
#       approved prose (blockquote.approved and div.approved), <style>, SVG <title> and <desc>. A word under
#       a negation in its sentence is reported as NOTE for the approximation and verdict words, not failed.
# Prints PROBLEMS n and exits 1 when n > 0.
# Run: python -I -B -X utf8 check.py
import html
import os
import re
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from pagetext import Page, words, norm, element_by_id, element_html  # noqa: E402

PAGE = os.path.join(ART, "particle-tau.html")
OUTFILE = os.path.join(ART, "reviews", "BUILD-particle-tau_work", "CHECKS_check.txt")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
GRP = r"SITES\lean-proofs"
GRP_TAG = "gr-site-v2.26.0"
GRP_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/%s/" % GRP_TAG
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class|namespace)\s+([^\s:({\[]+)")
LABELS = ["1. The premise of established physics", "2. This document says", "3. Our mathematics",
          "4. Why the burden is on the premise", "5. What would decide"]
NE = 7
NP3 = 14
REQUIRED_IDS = (["claim", "header", "against", "contents", "s1", "s2", "s3", "s4", "s5", "s6", "s7",
                 "appxA", "appxB", "appxC", "fig1", "fig2", "fig3", "fig4", "fig5"]
                + ["p2-%d" % k for k in range(1, NP3 + 1)] + ["p3-%d" % k for k in range(1, NP3 + 1)]
                + ["E%d" % k for k in range(1, NE + 1)]
                + ["card-c%d" % k for k in range(1, 5)] + ["s7-%d" % k for k in range(1, 11)])
HYP_COLS = ["Hypothesis", "Label", "With it", "Without it"]
TOY_FIRST = ("This is a toy calculation to help explain the general counterexample above. It is not load "
             "bearing and is not required for the proof.")

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


APPROX_PAT = r"\bfirst[ -]order\b|\bsecond[ -]order\b|\bleading[ -]order\b|\bapproximat\w*|\blineari[sz]\w*|\bneglect\w*"
WORDS_M = [
    ("event horizon, horizon", r"\bevent[ -]horizons?\b|\bhorizons?\b", True),
    ("frame at rest, held frame", r"\bframes? at rest\b|\bheld frames?\b", True),
    ("far away", r"\bfar away\b|\bfar from\b", True),
    ("rule", r"\brul(?:e|es|ed|ing)\b", True),
    ("count", r"\bcount(?:s|ed|ing)?\b", True),
    ("flux", r"\bflux", True),
    ("pull", r"\bpull", True),
    ("mass", r"\bmass(?:es)?\b", True),
    ("field (not field equations)", r"\bfields?\b(?![ -]equations?\b)", True),
    ("light cone, timelike, spacelike", r"\blight[ -]cones?\b|\btimelike\b|\bspacelike\b", True),
    ("ledger, bookkeeping", r"\bledgers?\b|\bbookkeep", True),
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
    ("stored, released", r"\bstored\b|\breleas\w*", True),
    ("Born rule, square rule", r"\bBorn\b", True),
    ("orthogonal (of spaces)", r"\borthogonal", True),
    ("speed of light as c (reported)", r"(?<![A-Za-z_.])c[²⁴]|/c\b", False),
    ("hedges (reported)", r"\b(?:perhaps|might|may be|seems?|arguably|presumably|likely|roughly)\b", False),
    ("agrees, reduces to, matches, confirms (reported)", r"\b(?:agrees?|reduces? to|match(?:es)?|confirms?)\b", False),
    ("constituent (comparison side only; reported)", r"\bconstituents?\b", False),
]


def place_m(stack, line, rel):
    for e in stack:
        if e.id == "appxC":
            return "appxC (the Lean's own text)"
    for e in stack:
        if e.tag == "p" and "obj" in e.cls:
            return "the objectors' words (p.obj)"
        if e.tag == "code":
            return "code (Lean names)"
        if "approved" in e.cls:
            return "the author's approved prose"
    if "The author (" in line[:rel]:
        return "the author's quoted words"
    return None


def main():
    page = read(PAGE)
    pg = Page(page)
    bad = 0
    say("check.py on", os.path.basename(PAGE))

    say("\n(a) public Lean links")
    links = re.findall(r'<a class="ll" href="([^"]+)">(.*?)</a>', page, flags=re.S)
    seen = set()
    for href, inner in links:
        href = html.unescape(href)
        text = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        if not href.startswith(PUB_URL):
            say("FAIL link not to the public repository at v1.2.0:", href)
            bad += 1
            continue
        rel, _, frag = href[len(PUB_URL):].partition("#")
        m = re.fullmatch(r"L(\d+)", frag)
        if not m:
            say("FAIL no line in", href)
            bad += 1
            continue
        ln = int(m.group(1))
        pub = os.path.join(PUB, rel.replace("/", os.sep))
        if not os.path.isfile(pub):
            say("FAIL file not in the public clone:", rel)
            bad += 1
            continue
        lines = read(pub).replace("\r", "").split("\n")
        decl = lines[ln - 1] if 0 < ln <= len(lines) else ""
        d = DECL.match(decl)
        cardform = re.fullmatch(r".*\.lean, line (\d+)", text)
        if not d:
            say("FAIL line %d of %s is not a declaration or namespace" % (ln, rel))
            bad += 1
        elif cardform:
            if int(cardform.group(1)) != ln:
                say("FAIL a link says line %s and opens line %d" % (cardform.group(1), ln))
                bad += 1
        elif d.group(1) == "namespace":
            if d.group(2).split(".")[-1] != text:
                say("FAIL %s#L%d opens namespace %s, the link says %s" % (rel, ln, d.group(2), text))
                bad += 1
        elif d.group(2) != text.split(".")[-1]:
            say("FAIL %s#L%d declares %s, the link says %s" % (rel, ln, d.group(2), text))
            bad += 1
        seen.add((rel, ln))
    say("public Lean links: %d; %d different lines" % (len(links), len(seen)))

    say("\n(a2) links to lean-proofs at %s" % GRP_TAG)
    import subprocess
    glinks = re.findall(r'<a class="lg" href="([^"]+)">(.*?)</a>', page, flags=re.S)
    for href, inner in glinks:
        href = html.unescape(href)
        text = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        if not href.startswith(GRP_URL):
            say("FAIL link not to lean-proofs at %s:" % GRP_TAG, href)
            bad += 1
            continue
        rel, _, frag = href[len(GRP_URL):].partition("#")
        m = re.fullmatch(r"L(\d+)", frag)
        r = subprocess.run(["git", "-C", GRP, "show", "%s:%s" % (GRP_TAG, rel)], capture_output=True)
        if not m or r.returncode != 0:
            say("FAIL no line, or no file at the tag:", href)
            bad += 1
            continue
        lines = r.stdout.decode("utf-8").replace("\r", "").split("\n")
        ln = int(m.group(1))
        d = DECL.match(lines[ln - 1] if 0 < ln <= len(lines) else "")
        name = re.fullmatch(r".*\.lean, line (\d+)", text)
        if not d:
            say("FAIL line %d of %s at the tag is not a declaration" % (ln, rel))
            bad += 1
        elif name:
            if int(name.group(1)) != ln:
                say("FAIL a link says line %s and opens line %d" % (name.group(1), ln))
                bad += 1
        elif d.group(2) != text.split(".")[-1]:
            say("FAIL %s#L%d declares %s, the link says %s" % (rel, ln, d.group(2), text))
            bad += 1
    say("lean-proofs links: %d" % len(glinks))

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
    for m in re.finditer(r"<!--(?:FIG|APPXC|S5TABLE|S5TOCOME|N[A-Z]+)[^>]*-->", page):
        say("FAIL insert left:", m.group(0))
        bad += 1
    say("placeholders left: %d" % len(re.findall(r"\{\{", page)))

    say("\n(d) ids and links")
    ids = re.findall(r'\sid="([^"]+)"', page)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    for d_ in dup:
        say("FAIL duplicate id:", d_)
        bad += 1
    idset = set(ids)
    n_in = 0
    for h in re.findall(r'href="(#[^"]*)"', page):
        n_in += 1
        if html.unescape(h[1:]) not in idset:
            say("FAIL in-page link to a missing id:", h)
            bad += 1
    for marker in re.findall(r'url\(#([^)]+)\)', page):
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
    for h in re.findall(r'href="([^"#][^"]*)"', page):
        h = html.unescape(h)
        if re.match(r"[A-Za-z][A-Za-z0-9+.-]*:", h):
            continue
        nloc += 1
        path = os.path.normpath(os.path.join(ART, urllib.parse.unquote(h.partition("#")[0]).replace("/", os.sep)))
        if not os.path.isfile(path):
            say("FAIL local link to a missing file:", h)
            bad += 1
    say("local links: %d" % nloc)

    say("\n(e) the entries E1 to E%d" % NE)
    entries = re.findall(r'<div class="e" id="(E\d+)">', page)
    if entries != ["E%d" % k for k in range(1, NE + 1)]:
        say("FAIL the entries are %s" % (entries,))
        bad += 1
    for eid in entries:
        body = element_by_id(page, eid) or ""
        dts = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<dt[^>]*>(.*?)</dt>", body, flags=re.S)]
        if dts != LABELS:
            say("FAIL", eid, "parts:", dts)
            bad += 1
        p3 = re.search(r"<dt[^>]*>3\. Our mathematics</dt>\s*<dd[^>]*>(.*?)</dd>", body, flags=re.S)
        if not p3 or not re.search(r'<a\b|<code', p3.group(1)):
            say("FAIL", eid, "part 3 names no carrier")
            bad += 1
        if 'class="label">IMPORT' not in body.split("<dt>2.")[0]:
            say("FAIL", eid, "part 1 is not labelled IMPORT")
            bad += 1
    say("entries:", ", ".join(entries))

    say("\n(f) word counts (reported)")
    a, b = page.index('<div class="claim"'), page.index('<dl class="dep"')
    say("claim box: %d words" % len(words(Page(page[a:b]).text)))
    for k in range(1, NP3 + 1):
        n2 = len(words(pg.text_where(lambda e, k=k: e.id == "p2-%d" % k)))
        n3 = len(words(pg.text_where(lambda e, k=k: e.id == "p3-%d" % k)))
        say("point %d: 2.%d %d + 3.%d %d words" % (k, k, n2, k, n3))
    say("the whole page: %d visible words" % len(words(pg.text)))

    say("\n(g) worked examples and toy calculations")
    for m in re.finditer(r'<div class="(we|toy)" id="([^"]+)">', page):
        body = element_by_id(page, m.group(2)) or ""
        txt = norm(html.unescape(re.sub(r"<[^>]+>", " ", body)))
        if m.group(1) == "we" and "WORKED EXAMPLE" not in txt:
            say("FAIL", m.group(2), "is not headed WORKED EXAMPLE")
            bad += 1
        if m.group(1) == "toy":
            if "TOY CALCULATION" not in txt or "(not load bearing)" not in txt or norm(TOY_FIRST) not in txt:
                say("FAIL", m.group(2), "lacks the toy box's heading or first sentence")
                bad += 1
        say("%s %s ok" % (m.group(1), m.group(2)))

    say("\n(k) hypotheses tables in 3.1 to 3.%d" % NP3)
    for k in range(1, NP3 + 1):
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
            for h in own[:15]:
                say("     %s ...%s..." % ("FAIL" if fails else "    ", h))
            if fails:
                bad += len(own)
            for h in negated:
                say("     NOTE negated ...%s..." % h)
            if exempt:
                say("     left out: " + "; ".join("%s %d" % (k, v) for k, v in sorted(exempt.items())))
    say("\nPROBLEMS", bad)
    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
