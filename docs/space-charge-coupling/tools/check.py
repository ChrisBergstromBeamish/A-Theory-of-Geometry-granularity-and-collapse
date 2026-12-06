# check.py: the checks a program can make of the built page ..\space-charge-coupling.html.
# Adapted on 6 December 2026 (BUILD of space-charge-coupling, wave 3) from
# theory_repo\docs\force-electrostatic-overlap\tools\check.py (itself from GR-Dec 3\doc3\tools\check.py); neither
# is changed. Read only; it writes its output to ..\reviews\BUILD-space-charge-coupling_work\CHECKS_check.txt.
#   (a) every public Lean link (class "ll"): the release tag's file, read with git show in the local clone of
#       lean-proofs, holds at line #Ln a declaration whose name is the link's text;
#   (b) every working-copy Lean link (class "lw"): the file exists in the index repository and the line named in
#       the link's text holds the declaration named by data-name;
#   (c) no placeholder "{{" left;
#   (d) ids unique; every in-page link resolves; the required ids exist; every local link's file exists;
#   (e) E1 to E4: each a div.e with the five labelled parts in order, part 1 labelled IMPORT;
#   (f) word counts, reported, never a failure;
#   (g) this document's rows in plan\FROZEN.json (none expected) and Appendix D: every pre[data-lean] equals the
#       statement copied again from its file now;
#   (h) no message number ("msg_" and digits) anywhere in the page;
#   (i) the words of the brief's list in our own sentences (left out and reported apart: the author's quoted
#       words after "The author (" on the line, the approved prose of 1.1, the listed quotations of 7.6, code,
#       Appendix D); reported only: hedges, "rods", agreement words;
#   (j) every block p3-1 to p3-16 holds a label or a carrier; every point p2-k has its p3-k;
#   (k) every figure has an svg with a title and a desc;
#   (l) every quotation of 12 characters or more after "The author (" in the visible text is found, word for word
#       (white space joined), in one of the author's two archives;
#   (m) the approved prose of 1.1 is the published summary's paragraph, word for word, with only L1's sentence
#       left out;
#   (n) every patterns-root citation (span.pr): the file exists in LEAN\patterns and the named line
#       holds the declaration; reported apart: whether the public clone particle-reconstruction-lean-proofs (tag
#       v1.2.0) holds the same file byte for byte.
# Prints PROBLEMS n and exits 1 when n > 0.
# Run: python -I -B -X utf8 check.py
import filecmp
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
DOC_ID = "space-charge-coupling"
PAGE = os.path.join(DOC, DOC_ID + ".html")
WORK = os.path.join(DOC, "reviews", "BUILD-%s_work" % DOC_ID)
OUTFILE = os.path.join(WORK, "CHECKS_check.txt")
PUBCLONE = r"SITES\lean-proofs"
PRCLONE = r"SITES\particle-reconstruction-lean-proofs"
ROOT = r"LEAN\patterns"
SUMMARY = (r"SITES\general-relativity\Internal-Spaces"
           r"\Charge-Coupling\Summary.html")
L1_SENTENCE = "It's orthogonal to space and time, and all other internal dimensions."
ARCHIVES = [r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12",
            r"GR\chris_words"]
PUB_RE = re.compile(r"https://github\.com/ChrisBergstromBeamish/lean-proofs/blob/([^/]+)/(.+)#L(\d+)$")
sys.path.insert(0, HERE)
from pagetext import Page, nearest_id, words  # noqa: E402
import build  # noqa: E402

NPTS = 16
REQUIRED_IDS = (["title", "claim", "header", "against", "s1", "s2", "s3", "s4", "s5", "s6", "s7",
                 "appxA", "appxB", "appxC", "appxD", "p7-3", "p7-6", "approved", "listed", "foot"] +
                ["E%d" % k for k in range(1, 5)] + ["fig%d" % k for k in range(1, 6)] +
                ["p2-%d" % k for k in range(1, NPTS + 1)] + ["p3-%d" % k for k in range(1, NPTS + 1)])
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
    ("Codex, agent, session, reviewer, builder", r"Codex|\bagents?\b|\bsession|\breviewers?\b|\bbuilders?\b"),
]
REPORT_WORDS = [
    ("orthogonal said of spaces (read each)", r"\borthogonal\b|\bat right angles\b"),
    ("hedges", r"\b(?:perhaps|might|may be|seems?|arguably|presumably|likely|roughly)\b"),
    ("rods (write rulers)", r"\brods?\b"),
    ("agrees, reduces to, matches, confirms", r"\b(?:agrees?|reduces? to|match(?:es)?|confirms?)\b"),
]
OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def git_show(repo, tag, path, cache={}):
    key = (repo, tag, path)
    if key not in cache:
        r = subprocess.run(["git", "-C", repo, "show", "%s:%s" % (tag, path)], capture_output=True)
        cache[key] = r.stdout.decode("utf-8") if r.returncode == 0 else None
    return cache[key]


def quoted_at(line, rel):
    qs = [i for i, ch in enumerate(line) if ch == '"']
    for a, b in zip(qs[0::2], qs[1::2]):
        if a < rel < b:
            return True
    return False


def excluded(stack, line, rel):
    for e in stack:
        if e.id == "appxD" or e.id.startswith("ld-"):
            return "Appendix D (the Lean's text)"
        if e.id == "approved":
            return "the approved prose of 1.1"
        if e.id == "listed":
            return "a listed quotation of the published pages (7.6)"
        if e.tag in ("code", "pre"):
            return "code"
    if "The author (" in line[:rel] and quoted_at(line, rel):
        return "the author's quoted words"
    if "The author (" in line[:rel] and line[:rel].count('"') % 2 == 1:
        return "the author's quoted words"
    return None


def visible(fragment):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


def main():
    os.makedirs(WORK, exist_ok=True)
    page = read(PAGE)
    pg = Page(page)
    bad = 0
    say("check.py on", os.path.basename(PAGE))

    say("\n(a) public Lean links")
    for href, inner in re.findall(r'<a class="ll" href="([^"]+)">(.*?)</a>', page, flags=re.S):
        text = visible(inner)
        m = PUB_RE.match(html.unescape(href))
        if not m:
            say("FAIL not a link to a release tag of lean-proofs:", href)
            bad += 1
            continue
        tag, path, ln = m.group(1), m.group(2), int(m.group(3))
        src = git_show(PUBCLONE, tag, path)
        if src is None:
            say("FAIL file not at tag:", tag, path)
            bad += 1
            continue
        lines = src.split("\n")
        d = DECL.match(lines[ln - 1]) if 0 < ln <= len(lines) else None
        if not d or d.group(1).split(".")[-1] != text:
            say("FAIL", text, "not declared at", tag, path, "line", ln)
            bad += 1
        else:
            say("ok", text, "at", tag, path, "line", ln)

    say("\n(b) working-copy Lean links")
    nlw = 0
    for href, name, inner in re.findall(r'<a class="lw" href="([^"]+)" data-name="([^"]+)">(.*?)</a>', page):
        nlw += 1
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
    say("working-copy links checked:", nlw)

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

    say("\n(e) the blocks E1 to E4")
    for k in range(1, 5):
        m = re.search(r'<div class="e" id="E%d">(.*?)</dl></div>' % k, page, flags=re.S)
        if not m:
            say("FAIL E%d missing" % k)
            bad += 1
            continue
        dts = [visible(t) for t in re.findall(r"<dt>(.*?)</dt>", m.group(1))]
        dds = re.findall(r"<dd>(.*?)</dd>", m.group(1), flags=re.S)
        if not (dts == E_LABELS and dds and "IMPORT" in dds[0]):
            say("FAIL E%d parts:" % k, dts)
            bad += 1
        else:
            say("ok E%d" % k)

    say("\n(f) word counts (reported)")
    say("whole page:", len(words(pg.text)))
    say("  claim box:", len(words(pg.text_where(lambda e: e.id == "claim"))))
    order = ["against", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "appxA", "appxB", "appxC", "appxD", "foot"]
    starts = [(i, page.find('id="%s"' % i)) for i in order]
    for k, (i, a) in enumerate(starts[:-1]):
        b = starts[k + 1][1]
        say(" ", i, len(words(Page(page[page.rfind("<", 0, a):b]).text)) if a > 0 and b > a else "not found")

    say("\n(g) plan/FROZEN.json and Appendix D")
    rows = [r for r in json.load(open(os.path.join(TR, "plan", "FROZEN.json"), encoding="utf-8"))["rows"]
            if r.get("doc") == DOC_ID]
    say("frozen rows of this document:", len(rows), "(none expected: e1 to e5 are not frozen)")
    if rows:
        say("FAIL this document now has frozen rows; Appendix C must show them")
        bad += 1
    shown = {html.unescape(k): html.unescape(s) for k, s in
             re.findall(r'<pre class="src" data-lean="([^"]+)">(.*?)</pre>', page, flags=re.S)}
    for k, s in shown.items():
        if k in build.PR:
            rel, name = build.PR[k]
            path = os.path.join(ROOT, *rel.split("/"))
        else:
            path, name = build.WC[k], k
        now = build.statement(path, name)
        if now != s:
            say("FAIL Appendix D statement differs from its file:", k)
            bad += 1
    say("Appendix D statements compared:", len(shown))

    say("\n(h) message numbers")
    hits = re.findall(r"msg_\d+", page)
    if hits:
        say("FAIL message numbers:", hits[:5])
        bad += 1
    else:
        say("ok none")

    say("\n(i) words")
    for name, pat in FAIL_WORDS + REPORT_WORDS:
        fails = name in [n for n, _ in FAIL_WORDS]
        for (a, b, line) in pg.lines():
            flags = 0 if name.startswith("Codex") else re.I
            for m in re.finditer(pat, line, flags=flags):
                st = pg.stack_at(a + m.start())
                why = excluded(st, line, m.start())
                where = nearest_id(st)
                ctx = re.sub(r"\s+", " ", line[max(0, m.start() - 50): m.end() + 50])
                if why:
                    say("  NOTE %s [%s] (%s): ...%s..." % (name, where, why, ctx))
                elif fails:
                    say("  FAIL %s [%s]: ...%s..." % (name, where, ctx))
                    bad += 1
                else:
                    say("  REPORT %s [%s]: ...%s..." % (name, where, ctx))

    say("\n(j) points and their mathematics")
    for k in range(1, NPTS + 1):
        m = re.search(r'<div class="blk" id="p3-%d">(.*?)</div>\s*(?=<div class="blk"|$|\n<h2)' % k, page, flags=re.S)
        body = m.group(1) if m else ""
        if not body or not re.search(r'class="label"|class="pr"|class="lw"|class="ll"|cited|DERIVED|owed', body):
            say("FAIL p3-%d has no label or carrier" % k)
            bad += 1
    say("points checked:", NPTS)

    say("\n(k) figures")
    for k in range(1, 6):
        m = re.search(r'<figure id="fig%d">(.*?)</figure>' % k, page, flags=re.S)
        f = m.group(1) if m else ""
        if "<svg" not in f or "<title" not in f or "<desc" not in f:
            say("FAIL fig%d: svg, title or desc missing" % k)
            bad += 1
    say("figures checked: 5")

    say("\n(l) the author's quotations, in the visible text, against his archives")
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
    for (a, b, line) in pg.lines():
        ks = [k for k in (line.find("The author ("), line.find("the author (")) if k >= 0]
        if not ks:
            continue
        for m in re.finditer(r'"([^"]{12,}?)"', line[min(ks):]):
            q = re.sub(r"\s+", " ", m.group(1)).strip()
            nq += 1
            if q not in blob:
                say("FAIL not in the archives:", q[:90])
                bad += 1
    say("quotations checked:", nq)

    say("\n(m) the approved prose of 1.1 against the published summary")
    src = read(SUMMARY)
    i = src.find("Charge coupling lives")
    para = visible(src[i:src.find("</p>", i)])
    m = re.search(r'<blockquote class="approved" id="approved">(.*?)</blockquote>', page, flags=re.S)
    body = m.group(1) if m else ""
    body = re.sub(r'<p class="src-note">.*?</p>', "", body, flags=re.S)
    body = re.sub(r'<span class="omit">.*?</span>', "", body, flags=re.S)
    mine = visible(body)
    want = re.sub(r"\s+", " ", para.replace(L1_SENTENCE, "")).strip()
    if L1_SENTENCE not in para:
        say("FAIL the published paragraph no longer holds L1's sentence; re-read it")
        bad += 1
    elif mine != want:
        say("FAIL approved prose differs from the summary (with L1's sentence left out)")
        bad += 1
    else:
        say("ok word for word,", len(mine.split()), "words; L1's sentence left out")

    say("\n(n) patterns-root citations")
    spans = re.findall(r'<span class="pr" data-name="([^"]+)" data-file="([^"]+)" data-line="(\d+)">', page)
    files = {}
    for name, rel, ln in spans:
        name = html.unescape(name)
        p = os.path.join(ROOT, *rel.split("/"))
        if not os.path.isfile(p):
            say("FAIL patterns-root file missing:", rel)
            bad += 1
            continue
        lines = read(p).split("\n")
        n = int(ln)
        d = DECL.match(lines[n - 1]) if 0 < n <= len(lines) else None
        if not d or d.group(1) != name:
            say("FAIL", name, "not declared at", rel, "line", n)
            bad += 1
        files[rel] = files.get(rel, 0) + 1
    say("patterns-root citations checked:", len(spans), "in", len(files), "files")
    say("public copies (particle-reconstruction-lean-proofs, working tree at its tag v1.2.0), reported only:")
    tag = subprocess.run(["git", "-C", PRCLONE, "describe", "--tags"], capture_output=True, text=True).stdout.strip()
    say("  clone at:", tag or "unknown")
    for rel in sorted(files):
        q = os.path.join(PRCLONE, *rel.replace("quarks/", "", 1).split("/")) if rel.startswith("quarks/") \
            else os.path.join(PRCLONE, *rel.split("/"))
        if not os.path.isfile(q):
            say("  absent  ", rel)
        elif filecmp.cmp(q, os.path.join(ROOT, *rel.split("/")), shallow=False):
            say("  same    ", rel)
        else:
            say("  differs ", rel)

    say("\nPROBLEMS", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
