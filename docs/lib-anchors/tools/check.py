# check.py: the checks a program can make on lib-anchors.html. Read only (it writes its own output to
# ..\reviews\CHECKS_check.txt). Written by BUILD-lib-anchors, 6 December 2026, from units-distance-velocity's
# check.py (itself from GR-Dec 3\doc3\tools\check.py); neither is changed. The checks:
#   (a) every public Lean link (class "ll"): the line named by #L, read in the local clone of the public
#       repository (particle-reconstruction-lean-proofs at v1.2.0, lean-proofs at gr-site-v2.26.0; each
#       clone's HEAD is that tag, checked), holds a declaration whose name is the link's text;
#   (b) every link to an index-repository file (class "wc"): the file exists; an #anchor exists in it;
#   (c) placeholders: no "{{" and no unfilled insert left;
#   (d) ids unique; every in-page link resolves; the required ids exist; every local link resolves;
#   (e) E1 to E4: each a <div class="e" id="Ek"> with the five labelled parts in order, part 1 labelled
#       IMPORT, part 3 holding a link;
#   (f) word counts, reported;
#   (k) a hypotheses table (Hypothesis, Label, With it, Without it) in 3.2, 3.3, 3.6, 3.7 and 3.8;
#   (l) no message number ("msg_" and digits) anywhere in the page;
#   (m) the words of the brief (BUILD_WAVE_1_MESSAGE, hard limits) and of COMMON_RULES in our own
#       sentences. Left out and reported apart: Appendix C (the Lean's own text), code, the objectors' words
#       (p.obj), the author's quoted words (after "The author (" on the line), a table of a file's own
#       words (table.filewords), <style>, SVG <title> and <desc>. A word under a negation in its sentence
#       is reported as NOTE for the approximation and verdict words, not failed;
#   (n) every number of the data companion's evaluations is on the page as values.py writes it, and the
#       page's anchors table has one row per row of values.ANCHOR_ROWS.
# Prints PROBLEMS n and exits 1 when n > 0.
# Run: python -I -B -X utf8 check.py
import html
import json
import os
import re
import subprocess
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from pagetext import Page, words, norm, element_by_id, element_html  # noqa: E402
import values  # noqa: E402

PAGE = os.path.join(ART, "lib-anchors.html")
DATA = os.path.join(ART, "lib-anchors_data.json")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_check.txt")
ROOTS = [("https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/",
          r"SITES\particle-reconstruction-lean-proofs", "v1.2.0"),
         ("https://github.com/ChrisBergstromBeamish/lean-proofs/blob/gr-site-v2.26.0/",
          r"SITES\lean-proofs", "gr-site-v2.26.0")]
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)")
LABELS = ["1. The premise of established physics", "2. This document says", "3. Our mathematics",
          "4. Why the burden is on the premise", "5. What would decide"]
NPTS = 10
REQUIRED_IDS = (["claim", "header", "against", "contents", "s1", "s2", "s3", "s4", "s5", "s6", "s7",
                 "appxA", "appxB", "appxC", "fig1", "fig2", "fig3", "fig4", "anchor-table", "layer3"]
                + ["p2-%d" % k for k in range(1, NPTS + 1)] + ["p3-%d" % k for k in range(1, NPTS + 1)]
                + ["E%d" % k for k in range(1, 5)] + ["C%d" % k for k in range(1, 12)])
HYP_IN = [2, 3, 6, 7, 8]
HYP_COLS = ["Hypothesis", "Label", "With it", "Without it"]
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
    ("frame at rest, held frame", r"\bframes? at rest\b|\bheld frames?\b|\bframes? held\b", True),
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
    ("orthogonal", r"\borthogonal", True),
    ("Codex, builder, agent, reviewer, session", r"Codex|\bbuilders?\b|\bagents?\b|\breviewers?\b|\bsession", True),
    ("verdict words", r"\b(?:wrong|incorrect|refut\w*|disprov\w*|contradict\w*|unphysical|falsified|impossible)\b", True),
    ("approximation words", APPROX_PAT, True),
    ("arrives, travels, late, spreads (a change)", r"\barriv(?:e|es|ed|ing)\b|\btravel\w*|\blate\b|\bspreads\b|\bspreading\b", True),
    ("stored, released", r"\bstored\b|\breleas\w*", True),
    ("Born rule, square rule", r"\bBorn\b", True),
    ("hedges (reported)", r"\b(?:perhaps|might|may be|seems?|arguably|presumably|likely|roughly|possibly)\b", False),
    ("agrees, reduces to, matches, confirms (reported)", r"\b(?:agrees?|reduces? to|match(?:es)?|confirms?)\b", False),
    ("rods (write rulers; reported)", r"\brods?\b", False),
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
        if e.tag == "table" and "filewords" in e.cls:
            return "a table of a file's own words"
    if "The author (" in line[:rel]:
        return "the author's quoted words"
    return None


def main():
    page = read(PAGE)
    pg = Page(page)
    bad = 0
    say("check.py on", os.path.basename(PAGE))

    say("\n(a) public Lean links")
    for _url, root, tag in ROOTS:
        r = subprocess.run(["git", "-C", root, "describe", "--tags", "--exact-match", "HEAD"], capture_output=True,
                           text=True)
        tags = subprocess.run(["git", "-C", root, "tag", "--points-at", "HEAD"], capture_output=True,
                              text=True).stdout.split()
        if tag not in tags:
            say("FAIL the clone %s is not at %s (HEAD tags: %s %s)" % (root, tag, tags, r.stdout.strip()))
            bad += 1
        else:
            say("clone at %s: %s" % (tag, os.path.basename(root)))
    links = re.findall(r'<a class="ll" href="([^"]+)">(.*?)</a>', page, flags=re.S)
    seen = set()
    for href, inner in links:
        href = html.unescape(href)
        text = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        hit = [(u, r) for u, r, _t in ROOTS if href.startswith(u)]
        if not hit:
            say("FAIL link not to a public release:", href)
            bad += 1
            continue
        base, root = hit[0]
        rel, _, frag = href[len(base):].partition("#")
        m = re.fullmatch(r"L(\d+)", frag)
        if not m:
            say("FAIL no line in", href)
            bad += 1
            continue
        ln = int(m.group(1))
        pub = os.path.join(root, rel.replace("/", os.sep))
        if not os.path.isfile(pub):
            say("FAIL file not in the public clone:", rel)
            bad += 1
            continue
        lines = read(pub).replace("\r", "").split("\n")
        decl = lines[ln - 1] if 0 < ln <= len(lines) else ""
        d = DECL.match(decl)
        if not d:
            say("FAIL line %d of %s is not a declaration" % (ln, rel))
            bad += 1
        elif d.group(2) not in (text, text.split(".")[-1]):
            say("FAIL %s#L%d declares %s, the link says %s" % (rel, ln, d.group(2), text))
            bad += 1
        seen.add((rel, ln))
    say("public Lean links: %d; %d different declarations" % (len(links), len(seen)))

    say("\n(b) index-repository links")
    wcs = re.findall(r'<a class="wc" href="([^"]+)">(.*?)</a>', page, flags=re.S)
    for href, _inner in wcs:
        h = urllib.parse.unquote(html.unescape(href))
        path = os.path.normpath(os.path.join(ART, h.partition("#")[0].replace("/", os.sep)))
        if not os.path.isfile(path):
            say("FAIL file not found:", href)
            bad += 1
            continue
        frag = h.partition("#")[2]
        if frag and path.endswith(".html") and ('id="%s"' % frag) not in read(path):
            say("FAIL no id %s in %s" % (frag, href))
            bad += 1
    say("index-repository links: %d, files: %d" % (len(wcs), len({h.partition('#')[0] for h, _ in wcs})))

    say("\n(c) placeholders")
    n_left = 0
    for m in re.finditer(r"\{\{|<!--(?:FIG|ANCHORTABLE|LAYER3|S5TABLE|APPXC)[^>]*-->", page):
        say("FAIL left: ...%s..." % page[max(0, m.start() - 40): m.end() + 40])
        n_left += 1
    bad += n_left
    say("placeholders left: %d" % n_left)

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

    say("\n(e) the entries E1 to E4")
    entries = re.findall(r'<div class="e" id="(E\d+)">', page)
    if entries != ["E1", "E2", "E3", "E4"]:
        say("FAIL the entries are %s" % (entries,))
        bad += 1
    for eid in entries:
        body = element_by_id(page, eid) or ""
        dts = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<dt[^>]*>(.*?)</dt>", body, flags=re.S)]
        if dts != LABELS:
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
    a, b = page.index('<div class="claim"'), page.index('<dl class="dep" id="header"')
    say("claim box: %d words" % len(words(Page(page[a:b]).text)))
    for k in range(1, NPTS + 1):
        n2 = len(words(pg.text_where(lambda e, k=k: e.id == "p2-%d" % k)))
        n3 = len(words(pg.text_where(lambda e, k=k: e.id == "p3-%d" % k)))
        say("point %d: 2.%d %d + 3.%d %d words" % (k, k, n2, k, n3))
    say("the whole page: %d visible words" % len(words(pg.text)))

    say("\n(k) hypotheses tables")
    for k in HYP_IN:
        el = element_by_id(page, "p3-%d" % k)
        found = 0
        for m in re.finditer(r'<table\b[^>]*class="hyp"[^>]*>', el or ""):
            tab = element_html(el, m.start())
            row = re.search(r"<tr\b[^>]*>(.*?)</tr>", tab, flags=re.S)
            cells = [norm(html.unescape(re.sub(r"<[^>]+>", "", c)))
                     for c in re.findall(r"<t[hd]\b[^>]*>(.*?)</t[hd]>", row.group(1) if row else "", flags=re.S)]
            if all(any(w.lower() in c.lower() for c in cells) for w in HYP_COLS):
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
        own, exempt, negated = [], {}, []
        for s0, _e0, line in lines:
            for m in re.finditer(pat, line, flags=re.I if name != "Codex, builder, agent, reviewer, session" else 0):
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

    say("\n(n) the one table: values and anchor rows")
    text = html.unescape(page)
    comp = json.loads(read(DATA))
    missing = [k for k, v in values.S.items() if v not in text and k in comp["evaluations_40_digits"]]
    used = set(re.findall(r"\{\{V:([^}]+)\}\}", "".join(read(os.path.join(ART, "parts", f))
                                                         for f in os.listdir(os.path.join(ART, "parts")))))
    used |= set(re.findall(r"\{\{V:([^}]+)\}\}", json.dumps([r for r in values.ANCHOR_ROWS], ensure_ascii=False)))
    for k in sorted(used):
        if values.S[k] not in text:
            say("FAIL value %s not on the page as written: %s" % (k, values.S[k]))
            bad += 1
    say("values used on the page: %d; every one present: %s; companion evaluations: %d (not all printed: %d)"
        % (len(used), all(values.S[k] in text for k in used), len(comp["evaluations_40_digits"]), len(missing)))
    rows = re.findall(r'<tr id="row-([^"]+)">', page)
    want = [r["id"] for r in values.ANCHOR_ROWS]
    if rows != want:
        say("FAIL anchor rows on the page %s, in the table %s" % (rows, want))
        bad += 1
    if [r["id"] for r in comp["anchor_rows"]] != want:
        say("FAIL anchor rows in the companion differ")
        bad += 1
    say("anchor rows: page %d, table %d, companion %d" % (len(rows), len(want), len(comp["anchor_rows"])))

    say("\nPROBLEMS", bad)
    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
