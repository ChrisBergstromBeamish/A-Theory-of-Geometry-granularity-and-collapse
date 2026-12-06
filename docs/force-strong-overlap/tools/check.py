# check.py: the checks of the built page ..\force-strong-overlap.html that a program can make. Read only
# (it writes its own output to ..\CHECKS_check.txt).
# Adapted from GR-Dec 3\doc3\tools\check.py (Document 3's checks) for the index document
# force-strong-overlap (BUILD WAVE 1, 6 December 2026); doc3 is not changed. Kept from doc3: (a) the
# Lean links, read at their release tags in the local clones; (c) placeholders; (d) ids and links; (e)
# the blocks on established physics; (f) word counts (reported); (k) the hypothesis tables; (l) no
# message number; (m) the words. Changed or added for this page:
#   (b) the links to frozen statements (class "lf") open the index repository's working copy, and the
#       line they name declares the statement;
#   (m) a word in the author's quoted words is left out only when it lies inside <span class="aq">
#       (the build marks them), not anywhere after "The author (" on the line; words added to doc3's
#       list from BUILD_WAVE_1_MESSAGE ("record", "parameters", "shape", "no finite value",
#       "orthogonal", the verdict words incorrect, disproves, contradicts);
#   (q) every span.aq is found, whitespace and quote marks normalised, in one of the author's two
#       archives (the work of doc3's check_quotes.py, folded in here);
#   (r) the parts the brief asks for: the claim box, the header, E1 to E4, s1 to s7, p2-1 to p2-8,
#       p3-1 to p3-8, the four figures, appendices A to C; every figure has an SVG with a title and a
#       desc; the state line says first pass.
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
TR = os.path.dirname(os.path.dirname(ART))
sys.path.insert(0, HERE)
from pagetext import Page, nearest_id, words  # noqa: E402

PAGE = os.path.join(ART, "force-strong-overlap.html")
OUTFILE = os.path.join(ART, "CHECKS_check.txt")
CLONES = {
    "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/gr-site-v2.26.0/general-relativity/":
        (r"SITES\lean-proofs", "gr-site-v2.26.0", "general-relativity/"),
    "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/":
        (r"SITES\particle-reconstruction-lean-proofs", "v1.2.0", ""),
}
ARCHIVES = [r"GR\chris_words",
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure)\s+([^\s:({\[]+)")
REQUIRED = (["claim", "header", "against", "E1", "E2", "E3", "E4", "toc"] + ["s%d" % k for k in range(1, 8)]
            + ["p2-%d" % k for k in range(1, 9)] + ["p3-%d" % k for k in range(1, 9)]
            + ["fig1", "fig2", "fig3", "fig4", "appxA", "appxB", "appxC", "state"])
LABELS = ["1. The premise", "2. The bridge", "3. The extension", "4. The burden", "5. What would decide"]
HYP_COLS = ["Hypothesis", "Label", "With it", "Without it"]
HYP_BLOCKS = ["p3-1", "p3-3", "p3-4", "p3-5"]
APPROX = r"\bfirst[ -]order\b|\bsecond[ -]order\b|\bleading[ -]order\b|\bapproximat\w*|≈|\blineari[sz]\w*|\bneglect\w*"
WORDS_M = [
    ("event horizon, horizon", r"\bevent[ -]horizons?\b|\bhorizons?\b", True),
    ("frame at rest, held frame", r"\bframes? at rest\b|\bheld frames?\b", True),
    ("far away, far from", r"\bfar away\b|\bfar from\b", True),
    ("rule", r"\brul(?:e|es|ed|ing)\b", True),
    ("count", r"\bcount(?:s|ed|ing)?\b", True),
    ("flux", r"\bflux", True),
    ("pull", r"\bpull", True),
    ("mass", r"\bmass(?:es)?\b", True),
    ("field (not field equations)", r"\bfields?\b(?![ -]equations?\b)", True),
    ("light cone", r"\blight[ -]cones?\b", True),
    ("ledger, bookkeeping", r"\bledgers?\b|\bbookkeep", True),
    ("process", r"\bprocess", True),
    ("stage", r"\bstage", True),
    ("weight", r"\bweigh", True),
    ("fit, tune", r"\bfit(?:s|ted|ting)?\b|\btun(?:e|es|ed|ing)\b", True),
    ("record", r"\brecord", True),
    ("parameter", r"\bparameter", True),
    ("shape", r"\bshapes?\b", True),
    ("no finite value", r"\bno finite value", True),
    ("orthogonal, right angles", r"\borthogonal|\bright angles?\b|\bperpendicular", True),
    ("Codex, builder, agent, reviewer, session", r"Codex|\bbuilders?\b|\bagents?\b|\breviewers?\b|\bsession", True),
    ("verdict words", r"\b(?:wrong|incorrect|refut\w*|disprov\w*|contradict\w*|unphysical|falsified|impossible)\b", True),
    ("approximation words", APPROX, True),
    ("arrives, travels, spreads, comes late", r"\barriv(?:e|es|ed|ing)\b|\btravel(?:s|ed|led|ing|ling)?\b|\bspread(?:s|ing)?\b|\bcomes? late\b|\blate\b", True),
    ("clocks agree (reported)", r"\bclocks? agree", False),
    ("mapping (reported)", r"\bmapping", False),
    ("draft, version (reported)", r"\bdraft|\bversion\b", False),
    ("hedges (reported)", r"\b(?:perhaps|might|may be|seems?|arguably|presumably|likely|roughly)\b", False),
    ("agrees, reduces to, matches, confirms (reported)", r"\b(?:agrees?|reduces? to|match(?:es)?|confirms?)\b", False),
    ("rods (reported; write rulers)", r"\brods?\b", False),
]
OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def read(p):
    with open(p, encoding="utf-8") as fh:
        return fh.read()


def qnorm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", s).strip()


def main():
    page = read(PAGE)
    pg = Page(page)
    bad = 0
    say("check.py on", os.path.basename(PAGE))

    # (a) Lean links at release tags
    say("\n(a) Lean links")
    cache = {}
    links = re.findall(r'<a class="ll" href="([^"]+)"><code>([^<]+)</code></a>', page)
    if len(links) != page.count('class="ll"'):
        say("FAIL %d Lean links are not in the form the build writes" % (page.count('class="ll"') - len(links)))
        bad += 1
    seen = set()
    for href, name in links:
        href = html.unescape(href)
        base = next((b for b in CLONES if href.startswith(b)), None)
        if not base:
            say("FAIL link not at a release tag of a public clone:", href)
            bad += 1
            continue
        rel, _, frag = href[len(base):].partition("#")
        m = re.fullmatch(r"L(\d+)", frag)
        clone, tag, prefix = CLONES[base]
        if (clone, rel) not in cache:
            r = subprocess.run(["git", "-C", clone, "show", "%s:%s%s" % (tag, prefix, rel)],
                               capture_output=True, text=True, encoding="utf-8")
            cache[(clone, rel)] = r.stdout.replace("\r", "").split("\n") if r.returncode == 0 else None
        lines = cache[(clone, rel)]
        if lines is None or not m:
            say("FAIL file or line not found at the tag:", href)
            bad += 1
            continue
        d = DECL.match(lines[int(m.group(1)) - 1]) if int(m.group(1)) <= len(lines) else None
        if not d or d.group(2) != name:
            say("FAIL %s opens %r, not the declaration %s" % (href, (lines[int(m.group(1)) - 1] if d is None else d.group(2))[:60], name))
            bad += 1
        seen.add((rel, name))
    say("Lean links: %d; %d different declarations" % (len(links), len(seen)))

    # (b) frozen statements
    say("\n(b) frozen statements (index working copies)")
    fl = re.findall(r'<a class="lf" href="([^"]+)"><code>([^<]+)</code></a> \(frozen, line (\d+)\)', page)
    if len(fl) != page.count('class="lf"'):
        say("FAIL %d frozen links not in the form the build writes" % (page.count('class="lf"') - len(fl)))
        bad += 1
    for href, name, line in fl:
        p = os.path.normpath(os.path.join(ART, href))
        if not os.path.isfile(p):
            say("FAIL file missing:", href)
            bad += 1
            continue
        ln = read(p).replace("\r", "").split("\n")[int(line) - 1]
        d = DECL.match(ln)
        if not d or d.group(2) != name:
            say("FAIL %s line %s does not declare %s" % (href, line, name))
            bad += 1
    say("frozen links: %d (%s)" % (len(fl), ", ".join(sorted({n for _, n, _ in fl}))))
    wl = re.findall(r'<a class="lw" href="([^"]+)"><code>([^<]+)</code></a> \([^,]+, line (\d+)\)', page)
    if len(wl) != page.count('class="lw"'):
        say("FAIL %d working-copy links not in the form the build writes" % (page.count('class="lw"') - len(wl)))
        bad += 1
    for href, name, line in wl:
        p = os.path.normpath(os.path.join(ART, href))
        ln = read(p).replace("\r", "").split("\n")[int(line) - 1] if os.path.isfile(p) else ""
        d = DECL.match(ln)
        if not d or d.group(2) != name:
            say("FAIL %s line %s does not declare %s" % (href, line, name))
            bad += 1
    say("theorems of checked drafts in a frozen file, linked: %d (%s)" % (len(wl), ", ".join(sorted({n for _, n, _ in wl}))))

    # (c) placeholders
    say("\n(c) placeholders")
    for m in re.finditer(r"\{\{", page):
        say("FAIL placeholder left near: %s" % re.sub(r"\s+", " ", page[max(0, m.start() - 40): m.end() + 40]))
        bad += 1
    say("placeholders left: none" if "{{" not in page else "placeholders left")

    # (d) ids and links
    say("\n(d) ids and links")
    ids = re.findall(r'\sid="([^"]+)"', page)
    for d_ in sorted({i for i in ids if ids.count(i) > 1}):
        say("FAIL duplicate id:", d_)
        bad += 1
    for r in REQUIRED:
        if r not in ids:
            say("FAIL required id missing:", r)
            bad += 1
    for m in re.finditer(r'href="#([^"]+)"', page):
        if m.group(1) not in ids:
            say("FAIL in-page link to a missing id:", m.group(1))
            bad += 1
    local = [h for h in re.findall(r'href="([^"#]+)(?:#[^"]*)?"', page) if not re.match(r"(?i)https?:|mailto:", h)]
    for h in sorted(set(local)):
        p = os.path.normpath(os.path.join(ART, urllib.parse.unquote(h)))
        if not os.path.exists(p):
            say("FAIL local link to a missing file:", h)
            bad += 1
    web = sorted(set(h for h in re.findall(r'href="(https?:[^"]+)"', page)))
    say("ids: %d unique; required present; local links: %d files; web links: %d addresses (not fetched)"
        % (len(set(ids)), len(set(local)), len(web)))

    # (e) the blocks on established physics
    say("\n(e) E1 to E4")
    for k in range(1, 5):
        m = re.search(r'<div class="e" id="E%d">(.*?)</dl>\s*</div>' % k, page, flags=re.S)
        if not m:
            say("FAIL E%d not found" % k)
            bad += 1
            continue
        dts = [html.unescape(re.sub(r"<[^>]+>", "", t)).strip() for t in re.findall(r"<dt>(.*?)</dt>", m.group(1), flags=re.S)]
        if dts != LABELS:
            say("FAIL E%d parts: %s" % (k, dts))
            bad += 1
        if "IMPORT" not in m.group(1) and k != 4:
            say("FAIL E%d holds no IMPORT label" % k)
            bad += 1
    say("E1 to E4 checked")

    # (f) word counts (reported)
    say("\n(f) word counts (reported)")
    say("whole page: %d words" % len(words(pg.text)))
    for i in ["claim", "against", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "appxA", "appxB", "appxC"]:
        g = pg.groups(lambda e, i=i: e.id == i)
        say("  #%s: %d words" % (i, len(words(g[0])) if g else 0))

    # (k) hypothesis tables
    say("\n(k) hypothesis tables")
    for b in HYP_BLOCKS:
        m = re.search(r'<div class="blk" id="%s">(.*?)(?=<div class="blk" id=|</section>)' % b, page, flags=re.S)
        t = re.search(r'<table class="hyp">\s*<tr>(.*?)</tr>', m.group(1), flags=re.S) if m else None
        cols = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<th>(.*?)</th>", t.group(1))] if t else []
        if cols != HYP_COLS:
            say("FAIL %s: no hypothesis table with %s" % (b, HYP_COLS))
            bad += 1
    say("hypothesis tables in %s; none in 3.2 (a definition), 3.6 (target and stop), 3.7, 3.8 (cited)" % ", ".join(HYP_BLOCKS))

    # (l) message numbers
    say("\n(l) message numbers")
    for m in re.finditer(r"msg_\d+", page):
        say("FAIL message number:", m.group(0))
        bad += 1
    say("message numbers: %d" % len(re.findall(r"msg_\d+", page)))

    # (m) the words
    say("\n(m) the words in our own sentences")
    text = pg.text
    for name, pat, fails in WORDS_M:
        for m in re.finditer(pat, text, flags=re.I):
            st = pg.stack_at(m.start())
            if any(e.tag == "code" for e in st):
                where = "code"
            elif any(e.tag == "span" and "aq" in e.cls for e in st):
                where = "the author's quoted words (span.aq)"
            elif any(e.tag == "h4" for e in st) and any(re.fullmatch(r"A\d", e.id or "") for e in st):
                where = "an objection's own words (Appendix A heading)"
            else:
                where = None
            line_s = text.rfind("\n", 0, m.start()) + 1
            line_e = text.find("\n", m.end())
            ctx = re.sub(r"\s+", " ", text[max(line_s, m.start() - 60): min(line_e if line_e > 0 else len(text), m.end() + 60)])
            if where:
                say("  apart [%s] %r in %s: ...%s..." % (name, m.group(0), where, ctx))
            elif fails:
                say("FAIL [%s] %r at #%s: ...%s..." % (name, m.group(0), nearest_id(st), ctx))
                bad += 1
            else:
                say("  NOTE [%s] %r at #%s: ...%s..." % (name, m.group(0), nearest_id(st), ctx))

    # (q) the author's quotations
    say("\n(q) the author's quotations against his archives")
    arch = {}
    for a in ARCHIVES:
        for fn in os.listdir(a):
            p = os.path.join(a, fn)
            if os.path.isfile(p):
                arch[fn] = qnorm(open(p, encoding="utf-8", errors="replace").read())
    aqs = pg.groups(lambda e: e.tag == "span" and "aq" in e.cls)
    found = 0
    for q in aqs:
        n = qnorm(q)
        hits = [fn for fn, t in arch.items() if n in t]
        if hits:
            found += 1
            say("  found: %r in %s" % (n[:70], hits[0][:70]))
        else:
            say("FAIL not in the archives: %r" % n)
            bad += 1
    say("quotations: %d marked, %d found" % (len(aqs), found))

    # (r) figures
    say("\n(r) figures")
    for f in ["fig1", "fig2", "fig3", "fig4"]:
        m = re.search(r'<figure id="%s">(.*?)</figure>' % f, page, flags=re.S)
        if not m or "<svg" not in m.group(1) or "<title" not in m.group(1) or "<desc" not in m.group(1) \
                or "<figcaption>" not in m.group(1):
            say("FAIL %s lacks an svg with title, desc and caption" % f)
            bad += 1
    if "first pass" not in page[page.find('id="state"'):page.find('id="state"') + 600]:
        say("FAIL the state line does not say first pass")
        bad += 1
    say("figures checked; animated: %d" % page.count("<animate"))

    say("\nPROBLEMS %d" % bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
