# check.py: the checks a program can make of the built page ..\space-charge.html. Read only.
# Written on 6 December 2026 (BUILD wave 3, space-charge), adapted from
# docs\force-electrostatic-overlap\tools\check.py (from GR-Dec 3\doc3\tools\check.py); neither is changed.
# Output also to ..\reviews\BUILD-space-charge_work\CHECKS_check.txt.
#   (a) every public Lean link (class "ll"): the tag's file, read with git show in the local clone of
#       particle-reconstruction-lean-proofs, holds at line #Ln a declaration whose name is the link's last part;
#   (b) every working-copy Lean link (class "lw"): the file exists in this folder, its named line declares data-name;
#   (b2) every Lean-root reference (span.where): the root file's named line declares data-name;
#   (c) no placeholder "{{" left;
#   (d) ids unique; every in-page link resolves; the required ids exist; every local link's file (and anchor) exists;
#   (e) the block E1: a div.e with the five labelled parts in order, part 1 labelled IMPORT;
#   (f) word counts, reported;
#   (g) Appendix C: every pre[data-frozen] equals plan\FROZEN.json's statement, as many as the document's rows;
#       every pre[data-root-stmt] equals the statement in its root file today;
#   (h) no message number ("msg_" and digits);
#   (i) the brief's words in our own sentences (excluded and reported apart: the author's words, span.au; the
#       approved summary of Section 1 and Appendix D's two sentence columns; quotations of files, span.fq; code,
#       pre, Appendix C; reported only: hedges, agreement words);
#   (j) every point 2.k (k = 1 to 14) has its 3.k, 4.k and 5.k; every 3.k holds a label or a carrier;
#   (k) every figure has an svg with role="img" and an accessible name; the animated figures' scripts honour
#       reduced motion;
#   (l) every span.au (the author's words) is found, word for word, white space joined, in his archives.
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
DOC = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(DOC))
DOC_ID = "space-charge"
PAGE = os.path.join(DOC, DOC_ID + ".html")
WORK = os.path.join(DOC, "reviews", "BUILD-%s_work" % DOC_ID)
OUTFILE = os.path.join(WORK, "CHECKS_check.txt")
ROOT = r"LEAN\patterns"
CLONES = {"particle-reconstruction-lean-proofs":
          r"SITES\particle-reconstruction-lean-proofs",
          "lean-proofs": r"SITES\lean-proofs"}
ARCHIVES = [r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12",
            r"GR\chris_words"]
PUB_RE = re.compile(r"https://github\.com/ChrisBergstromBeamish/([a-z-]+)/blob/([^/]+)/(.+)#L(\d+)$")
sys.path.insert(0, HERE)
from pagetext import Page, nearest_id, words  # noqa: E402

N_POINTS = 14
REQUIRED_IDS = (["title", "claim", "header", "against", "E1", "s1", "s1-text", "s2", "s3", "s4", "s5", "s6", "s7",
                 "appxA", "appxB", "appxC", "appxD", "figA", "figB", "foot"] +
                ["p2-%d" % k for k in range(1, N_POINTS + 1)] + ["p3-%d" % k for k in range(1, N_POINTS + 1)] +
                ["p4-%d" % k for k in range(1, N_POINTS + 1)] + ["p5-%d" % k for k in range(1, N_POINTS + 1)] +
                ["p7-%d" % k for k in range(1, 11)])
E_LABELS = ["1. The premise", "2. This document says", "3. Our mathematics",
            "4. Why the burden is on the premise", "5. What would decide"]
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*"
                  r"(?:theorem|lemma|def|abbrev|structure)\s+([^\s:({\[]+)")
FAIL_WORDS = [
    ("count", r"\bcount(?:s|ed|ing)?\b"),
    ("event horizon, horizon", r"\bevent[ -]horizons?\b|\bhorizons?\b"),
    ("frame at rest", r"\bframes? at rest\b|\bheld frames?\b"),
    ("far away", r"\bfar away\b|\bfar from\b"),
    ("rule", r"\brul(?:e|es|ed|ing)\b"),
    ("mass", r"\bmass(?:es)?\b"),
    ("field", r"\bfields?\b"),
    ("pull", r"\bpull"),
    ("first order, approximation", r"\bfirst[ -]order\b|\bsecond[ -]order\b|\bapproximat\w*|≈"),
    ("light cone", r"\blight[ -]cones?\b"),
    ("fit, tune", r"\bfit(?:s|ted|ting)?\b|\btun(?:e|es|ed|ing)\b"),
    ("process", r"\bprocess"),
    ("stage", r"\bstage"),
    ("record", r"\brecord"),
    ("flux", r"\bflux"),
    ("weight", r"\bweigh"),
    ("parameter", r"\bparameter"),
    ("verdict words", r"\b(?:wrong|incorrect|disproves?|refutes?|refuted|contradicts?|contradicted)\b"),
    ("no finite value", r"\bno finite value\b"),
    ("shape", r"\bshapes?\b"),
    ("arrives, travels, late, spreads", r"\barriv(?:e|es|ed|ing)\b|\btravel(?:s|ed|led|ing|ling)?\b|"
                                        r"\bis late\b|\bcomes? late\b|\bspread(?:s|ing)?\b"),
    ("bookkeeping, ledger", r"\bbookkeep|\bledgers?\b"),
    ("orthogonal, of spaces (read each)", r"\borthogonal\b"),
    ("Codex, agent, session, reviewer, builder", r"\bagents?\b|\bsession|\breviewers?\b|\bbuilders?\b"),
]
REPORT_WORDS = [
    ("hedges", r"\b(?:perhaps|might|may be|seems?|arguably|presumably|likely|roughly)\b"),
    ("rods (write rulers)", r"\brods?\b"),
    ("agrees, reduces to, matches, confirms", r"\b(?:agrees?|reduces? to|match(?:es)?|confirms?)\b"),
    ("Codex (allowed only as the writer of a named task)", r"Codex"),
]
# "orthogonal" is allowed of profiles or modes on the line (a property of functions), never of spaces
ORTHO_OK = re.compile(r"(standing waves are orthogonal as profiles|modes are orthogonal|orthogonal as profiles|"
                      r"orthogonal to every row|shift orthogonal|"
                      r"nothing on this page says that K\s*Q is orthogonal to space and time or to the other "
                      r"internal spaces, or that it is not)", re.I)
OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


_cache = {}


def git_show(repo, tag, path):
    key = (repo, tag, path)
    if key not in _cache:
        r = subprocess.run(["git", "-C", CLONES[repo], "show", "%s:%s" % (tag, path)], capture_output=True)
        _cache[key] = r.stdout.decode("utf-8") if r.returncode == 0 else None
    return _cache[key]


def excluded(stack):
    for e in stack:
        if e.id in ("appxC",) or e.id.startswith("cg-") or e.id.startswith("cr-") or e.id.startswith("appxC"):
            return "Appendix C (the Lean's text)"
        if e.tag in ("code", "pre"):
            return "code"
        if "au" in e.cls:
            return "the author's words"
        if "fq" in e.cls:
            return "a quotation of a file"
        if e.id == "s1-text":
            return "the approved summary (Section 1)"
    return None


def appx_d_cell(stack):
    """Appendix D's columns 2 and 3 (the published and today's sentences of the summary)."""
    if not any(e.id == "appxD-table" for e in stack):
        return False
    return False


def main():
    os.makedirs(WORK, exist_ok=True)
    page = read(PAGE)
    pg = Page(page)
    bad = 0
    say("check.py on", os.path.basename(PAGE))

    say("\n(a) public Lean links")
    n = 0
    for href, inner in re.findall(r'<a class="ll" href="([^"]+)">(.*?)</a>', page, flags=re.S):
        n += 1
        text = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        m = PUB_RE.match(html.unescape(href))
        if not m or m.group(1) not in CLONES:
            say("FAIL not a link to a release tag of a public Lean repository:", href)
            bad += 1
            continue
        repo, tag, path, ln = m.group(1), m.group(2), m.group(3), int(m.group(4))
        if tag == "main":
            say("FAIL a link to main, not to a release tag:", href)
            bad += 1
        src = git_show(repo, tag, path)
        if src is None:
            say("FAIL file not at tag:", repo, tag, path)
            bad += 1
            continue
        lines = src.split("\n")
        d = DECL.match(lines[ln - 1]) if 0 < ln <= len(lines) else None
        if not d or d.group(1).split(".")[-1] != text.split(".")[-1]:
            say("FAIL", text, "not declared at", repo, tag, path, "line", ln)
            bad += 1
    say("public links checked:", n)

    say("\n(b) working-copy Lean links")
    k = 0
    for href, name, inner in re.findall(r'<a class="lw" href="([^"]+)" data-name="([^"]+)">(.*?)</a>', page):
        k += 1
        p = os.path.normpath(os.path.join(DOC, urllib.parse.unquote(html.unescape(href))))
        m = re.search(r"line (\d+)", inner)
        if not os.path.isfile(p) or not m:
            say("FAIL", name, "file or line missing:", href)
            bad += 1
            continue
        lines = read(p).split("\n")
        ln = int(m.group(1))
        d = DECL.match(lines[ln - 1]) if 0 < ln <= len(lines) else None
        if not d or d.group(1) != name:
            say("FAIL", name, "not declared at", href, "line", ln)
            bad += 1
    say("working-copy links checked:", k)

    say("\n(b2) Lean-root references")
    k = 0
    for path, ln, name in re.findall(r'<span class="where" data-root="([^"]+)" data-line="(\d+)" data-name="([^"]+)">',
                                     page):
        k += 1
        p = os.path.join(ROOT, *path.split("/"))
        if not os.path.isfile(p):
            say("FAIL root file missing:", path)
            bad += 1
            continue
        lines = read(p).split("\n")
        ln = int(ln)
        d = DECL.match(lines[ln - 1]) if 0 < ln <= len(lines) else None
        if not d or d.group(1) != name:
            say("FAIL", name, "not declared at root", path, "line", ln)
            bad += 1
    say("root references checked:", k)

    say("\n(c) placeholders")
    left = re.findall(r"\{\{[^}]*\}\}", page)
    if left:
        say("FAIL placeholders left:", left[:5])
        bad += 1
    else:
        say("ok none left")

    say("\n(d) ids and links")
    ids = re.findall(r'\sid="([^"]+)"', page)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        say("FAIL duplicate ids:", dup)
        bad += 1
    idset = set(ids)
    for need in REQUIRED_IDS:
        if need not in idset:
            say("FAIL required id missing:", need)
            bad += 1
    for frag in re.findall(r'href="#([^"]+)"', page):
        if frag not in idset:
            say("FAIL in-page link to a missing id:", frag)
            bad += 1
    local = [h for h in re.findall(r'href="([^"#][^"]*)"', page) if not re.match(r"https?:|mailto:", h)]
    for h in sorted(set(local)):
        path, _, frag = html.unescape(h).partition("#")
        p = os.path.normpath(os.path.join(DOC, urllib.parse.unquote(path)))
        if not os.path.exists(p):
            say("FAIL local link to a missing file:", h)
            bad += 1
        elif frag and frag not in set(re.findall(r'\sid="([^"]+)"', read(p))):
            say("FAIL local link to a missing anchor:", h)
            bad += 1
        else:
            say("ok local", h)

    say("\n(e) the block E1")
    m = re.search(r'<div class="e" id="E1">(.*?)</dl></div>', page, flags=re.S)
    if not m:
        say("FAIL E1 missing")
        bad += 1
    else:
        dts = [html.unescape(re.sub(r"<[^>]+>", "", t)).strip() for t in re.findall(r"<dt>(.*?)</dt>", m.group(1))]
        dds = re.findall(r"<dd>(.*?)</dd>", m.group(1), flags=re.S)
        if dts != E_LABELS or not dds or "IMPORT" not in dds[0]:
            say("FAIL E1 parts:", dts)
            bad += 1
        else:
            say("ok E1")

    say("\n(f) word counts (reported)")
    say("whole page:", len(words(pg.text)))
    say("  claim box:", len(words(pg.text_where(lambda e: e.id == "claim"))))
    order = ["against", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "appxA", "appxB", "appxC", "appxD", "foot"]
    starts = [page.find('id="%s"' % i) for i in order]
    for k, sid in enumerate(order[:-1]):
        a, b = starts[k], starts[k + 1]
        if a > 0 and b > a:
            say(" ", sid, len(words(Page(page[page.rfind("<", 0, a):b]).text)))
        else:
            say(" ", sid, "not found")

    say("\n(g) Appendix C")
    rows = [r for r in json.load(open(os.path.join(TR, "plan", "FROZEN.json"), encoding="utf-8"))["rows"]
            if r.get("doc") == DOC_ID]
    shown = {nm: html.unescape(s) for nm, s in re.findall(r'<pre class="src" data-frozen="([^"]+)">(.*?)</pre>', page,
                                                          flags=re.S)}
    for r in rows:
        if shown.get(r["name"]) != r["statement"]:
            say("FAIL frozen statement differs or missing:", r["name"])
            bad += 1
    say("frozen rows:", len(rows), "shown:", len(shown))
    if len(shown) != len(rows):
        bad += 1
    sys.path.insert(0, HERE)
    import build  # noqa: E402
    for path, name, kind, _card in build.ROOT_STATEMENTS:
        lines = build.root_lines(path)
        ln = build.find_decl(lines, name, "theorem|lemma" if kind == "theorem" else "def|abbrev|noncomputable def")
        want = build.statement_text(lines, ln) if kind == "theorem" else build.def_text(lines, ln)
        m = re.search(r'<pre class="src" data-root-stmt="%s">(.*?)</pre>' % re.escape(name), page, flags=re.S)
        if not m or html.unescape(m.group(1)) != want:
            say("FAIL root statement differs or missing:", name)
            bad += 1
    say("root statements checked:", len(build.ROOT_STATEMENTS))

    say("\n(h) message numbers")
    hits = re.findall(r"msg_\d+", page)
    if hits:
        say("FAIL message numbers:", hits[:5])
        bad += 1
    else:
        say("ok none")

    say("\n(i) words")
    for name, pat in FAIL_WORDS + REPORT_WORDS:
        fails = name in [nm for nm, _ in FAIL_WORDS]
        flags = 0 if name.startswith("Codex") else re.I
        for (a, b, line) in pg.lines():
            for m in re.finditer(pat, line, flags=flags):
                st = pg.stack_at(a + m.start())
                why = excluded(st)
                if not why and any(e.id == "appxD-table" for e in st):
                    # columns 2 and 3 hold the summary's sentences, published and today's
                    why = "Appendix D (the summary's sentences)"
                if not why and name.startswith("orthogonal"):
                    ctx_ok = ORTHO_OK.search(line)
                    if ctx_ok:
                        why = "of profiles or rows, not of spaces"
                where = nearest_id(st)
                ctx = re.sub(r"\s+", " ", line[max(0, m.start() - 60): m.end() + 60])
                if why:
                    say("  NOTE %s [%s] (%s): ...%s..." % (name, where, why, ctx))
                elif fails:
                    say("  FAIL %s [%s]: ...%s..." % (name, where, ctx))
                    bad += 1
                else:
                    say("  REPORT %s [%s]: ...%s..." % (name, where, ctx))

    say("\n(j) points")
    for k in range(1, N_POINTS + 1):
        for pre in ("p2", "p3", "p4", "p5"):
            if 'id="%s-%d"' % (pre, k) not in page:
                say("FAIL %s-%d missing" % (pre, k))
                bad += 1
        m = re.search(r'<div class="blk" id="p3-%d">(.*?)(?=<div class="blk" id="p3-|</section>)' % k, page, flags=re.S)
        body = m.group(1) if m else ""
        if not re.search(r'class="label"|Carried by|DERIVED|AXIOM|DEFINITION', body):
            say("FAIL p3-%d has no label or carrier" % k)
            bad += 1
    say("points checked:", N_POINTS)

    say("\n(k) figures")
    figs = re.findall(r'<figure\b[^>]*>(.*?)</figure>', page, flags=re.S)
    for i, f in enumerate(figs, 1):
        svg = re.search(r"<svg\b([^>]*)>", f)
        if not svg or 'role="img"' not in svg.group(1) or not re.search(r'aria-label="[^"]{20,}"|<title', f):
            say("FAIL figure %d: svg, role or accessible name missing" % i)
            bad += 1
    scripts = "".join(re.findall(r"<script>(.*?)</script>", page, flags=re.S))
    if scripts.count("prefers-reduced-motion") < 2:
        say("FAIL the animated figures' scripts do not both honour reduced motion")
        bad += 1
    say("figures checked:", len(figs))

    say("\n(l) the author's quotations against his archives")
    arch = []
    for folder in ARCHIVES:
        for root, _, files in os.walk(folder):
            for f in files:
                if f.lower().endswith((".txt", ".md")):
                    try:
                        arch.append(re.sub(r"\s+", " ", read(os.path.join(root, f))))
                    except UnicodeDecodeError:
                        pass
    blob = "\n".join(arch)
    nq = 0
    for q in pg.groups(lambda e: "au" in e.cls):
        q = re.sub(r"\s+", " ", q).strip()
        q = q.strip('"“”')
        nq += 1
        if q not in blob:
            say("FAIL not in the archives:", q[:100])
            bad += 1
    say("quotations checked:", nq)

    say("\nPROBLEMS", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
