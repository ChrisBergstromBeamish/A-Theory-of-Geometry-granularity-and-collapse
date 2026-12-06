# check.py: the checks of the built page of `collapse-minimum-step` that a program can make. Read only (it writes its
# own output to ..\reviews\BUILD-collapse-minimum-step_work\CHECKS_check.txt).
# Adapted from docs\object-granularity\tools\check.py (itself from GR-Dec 3\doc3\tools\check.py by way of
# docs\wf-born-rule\tools\check.py), with the names of this document. The checks:
#   (a) every link to Lean (class "ll"): the repository is one of the three allowed (lean-proofs and
#       particle-reconstruction-lean-proofs at a release tag; the index repository at main, its working copies);
#       the file is read at that tag (git show) or in the clone of the index repository, whose HEAD must be
#       origin/main; the line the link names declares the name the link shows;
#   (b) every link to a document (class "dl"): an index-repository file exists in its clone; a page of the
#       relativity site exists in its clone, and its anchor is an id there;
#   (c) no placeholder "{{" left;
#   (d) ids unique; every in-page link resolves; the required ids are present;
#   (e) every block #p3-1 to #p3-7 holds a table "hyp" whose header row is Hypothesis, Label, With it, Without it;
#       every block #p3-1 to #p3-8 has a line "Carried by." with at least one link;
#   (f) word counts, reported, never a failure;
#   (g) no box headed "TOY CALCULATION" or "WORKED EXAMPLE" on the page (W = 0, T = 0 here);
#   (h) no message number ("msg_" and digits) anywhere in the page;
#   (i) no local path or private detail in the page (C:\, the user folder's name, /c/Users);
#   (j) no link to a frozen-core file for a statement the round-3 freeze did not freeze (the freeze's rows read
#       from TR\plan\FROZEN.json): a link into freeze_cores\ must name a frozen or placed row;
#   (k) the title: the h1 and the <title> are build.py's TITLE;
#   (l) the words of the brief's list in our own sentences. Left out: the author's quoted words (the double-quoted
#       spans after "The author (" on the same line), the objectors' words (p.obj), code (Lean names), Appendix C
#       (the Lean's own text), <style>, <script>.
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
sys.path.insert(0, HERE)
import build  # noqa: E402  (its maps and TITLE; it writes nothing on import)

PAGE = os.path.join(DOC, "collapse-minimum-step.html")
WORK = os.path.join(DOC, "reviews", "BUILD-collapse-minimum-step_work")
GRSITE = os.path.join(build.GH, "general-relativity")
OUT = []
PROBLEMS = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def problem(*a):
    s = " ".join(str(x) for x in a)
    PROBLEMS.append(s)
    say("PROBLEM:", s)


def visible_lines(raw):
    s = re.sub(r"(?s)<(script|style)\b.*?</\1>", " ", raw)
    s = re.sub(r"(?i)<wbr\s*/?>", "", s)
    s = re.sub(r"(?i)</(p|li|h[1-6]|td|th|tr|div|pre|figcaption|summary|dialog|table|dd|dt|text|title|desc)>", "\n", s)
    s = re.sub(r"(?i)<br\s*/?>", "\n", s)
    s = re.sub(r"<[^>]+>", " ", s)
    return [re.sub(r"[ \t]+", " ", ln).strip() for ln in html.unescape(s).split("\n")]


BRIEF_WORDS = [
    r"\bcount(?:s|ed|ing)?\b", r"\bevent[ -]horizons?\b", r"\bhorizons?\b", r"\bframes? at rest\b",
    r"\bfar away\b", r"\brules?\b", r"\bmass(?:es)?\b", r"\bfields?\b", r"\bpull\w*", r"\bfirst[ -]order\b",
    r"\bsecond[ -]order\b", r"\blight[ -]cones?\b", r"\bfit(?:s|ted|ting)?\b", r"\btun(?:e|es|ed|ing)\b",
    r"\bprocess\w*", r"\bstages?\b", r"\brecord(?:s|ed|ing)?\b", r"\bflux\w*", r"\bweight\w*", r"\bparameters?\b",
    r"\bwrong\b", r"\bincorrect\w*", r"\bdisprove\w*", r"\brefute\w*", r"\bcontradict\w*", r"no finite value",
    r"\bshapes?\b", r"\bbookkeeping\b", r"\bledgers?\b", r"\bapproximat\w*", r"≈", r"\bneglect\w*",
    r"\blineari[sz]\w*", r"\barriv\w*", r"\btravel\w*", r"\blate\b", r"\bheld frames?\b",
]


def main():
    raw = open(PAGE, encoding="utf-8").read()
    os.makedirs(WORK, exist_ok=True)
    # (c)
    if "{{" in raw:
        problem("(c) a placeholder is left")
    # (a)
    head = subprocess.run(["git", "-C", build.CLONE["ix"], "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    orig = subprocess.run(["git", "-C", build.CLONE["ix"], "rev-parse", "origin/main"], capture_output=True, text=True).stdout.strip()
    if head != orig:
        problem("(a) the index repository's clone is not at origin/main", head, orig)
    frozen = json.load(open(os.path.join(TR, "plan", "FROZEN.json"), encoding="utf-8"))["rows"]
    frozen_names = {r["name"] for r in frozen if r.get("state") in ("frozen", "sent", "proved", "verified", "placed")}
    n_ll = n_core = 0
    for m in re.finditer(r'<a class="ll" href="([^"]+)"><code>([^<]+)</code></a>', raw):
        n_ll += 1
        url, name = html.unescape(m.group(1)), html.unescape(m.group(2))
        mm = re.match(r"https://github\.com/ChrisBergstromBeamish/([^/]+)/blob/([^/]+)/(.+)#L(\d+)$", url)
        if not mm:
            problem("(a) not a GitHub file link", url)
            continue
        repo, ref, path, ln = mm.group(1), mm.group(2), urllib.parse.unquote(mm.group(3)), int(mm.group(4))
        clone = {"lean-proofs": "lp", "particle-reconstruction-lean-proofs": "pr",
                 "A-Theory-of-Geometry-granularity-and-collapse": "ix"}.get(repo)
        if clone is None or ref != build.REF[clone]:
            problem("(a) repository or tag not allowed", repo, ref)
            continue
        text = build.file_text(clone, path)
        line = text.split("\n")[ln - 1]
        if not re.match(build.DECL % re.escape(name), line):
            problem("(a) line %d of %s does not declare %s" % (ln, path, name))
        # (j)
        if path.startswith("freeze_cores/"):
            n_core += 1
            if name not in frozen_names:
                problem("(j) a link into a freeze file for a statement not frozen:", name, path)
    say("(a) Lean links checked:", n_ll, "; (j) links into freeze files:", n_core)
    # (b)
    n_dl = 0
    for m in re.finditer(r'<a class="dl" href="([^"]+)">', raw):
        n_dl += 1
        url = html.unescape(m.group(1))
        if url.startswith("https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse"):
            rest = url.split("/blob/main/", 1)
            if len(rest) == 2:
                p = os.path.join(build.CLONE["ix"], urllib.parse.unquote(rest[1]).replace("/", os.sep))
                if not os.path.isfile(p):
                    problem("(b) not in the index clone:", rest[1])
        elif url.startswith(build.GRS):
            rel, _, anchor = url[len(build.GRS):].partition("#")
            p = os.path.join(GRSITE, urllib.parse.unquote(rel).replace("/", os.sep))
            if not os.path.isfile(p):
                problem("(b) not in the relativity site's clone:", rel)
            elif anchor and ('id="%s"' % anchor) not in open(p, encoding="utf-8", errors="replace").read():
                problem("(b) no anchor", anchor, "in", rel)
        else:
            problem("(b) a document link outside the two sites:", url)
    say("(b) document links checked:", n_dl)
    # (d)
    ids = re.findall(r'\bid="([^"]+)"', raw)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        problem("(d) duplicate ids:", ", ".join(dup))
    for h in set(re.findall(r'href="#([^"]+)"', raw)):
        if h not in ids:
            problem("(d) in-page link to a missing id:", h)
    need = (["title", "claim", "hdr4", "against", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "appxA", "appxB", "appxC",
             "fig1", "fig2", "fig3", "fig4", "f2-play"] + ["e%d" % k for k in range(1, 7)]
            + ["p2-%d" % k for k in range(1, 9)] + ["p3-%d" % k for k in range(1, 9)])
    for i in need:
        if i not in ids:
            problem("(d) a required id is missing:", i)
    # (e)
    for k in range(1, 9):
        a = raw.find('<div class="blk" id="p3-%d">' % k)
        b = raw.find('<div class="blk" id="p3-%d">' % (k + 1)) if k < 8 else raw.find('<h2 class="art-h" id="s4"')
        blk = raw[a:b]
        if k <= 7:
            hm = re.search(r'<table class="hyp">\s*<tr><th>Hypothesis</th><th>Label</th><th>With it</th><th>Without it</th></tr>', blk)
            if not hm:
                problem("(e) block 3.%d has no hypothesis table with the four columns" % k)
        cb = re.search(r"<p><b>Carried by\.</b>(.*?)</p>", blk, re.S)
        if not cb or 'href="' not in cb.group(1):
            problem("(e) block 3.%d has no line 'Carried by.' with a link" % k)
    # (f)
    vis = [ln for ln in visible_lines(raw) if ln]
    say("(f) visible words:", sum(len(ln.split()) for ln in vis))
    # (g)
    for w in ("TOY CALCULATION", "WORKED EXAMPLE"):
        if w in raw:
            problem("(g) a box headed", w)
    # (h)
    if re.search(r"msg_\d", raw):
        problem("(h) a message number on the page")
    # (i)
    for w in ("C:\\", "user", "/c/Users", "Users\\"):
        if w in raw:
            problem("(i) a local path or private detail:", w)
    # (k)
    t = re.search(r"<title>(.*?)</title>", raw, re.S)
    h1 = re.search(r'<h1 class="art-title" id="title">(.*?)</h1>', raw, re.S)
    want = html.escape(build.TITLE, quote=False)
    if not t or t.group(1) != want or not h1 or h1.group(1) != want:
        problem("(k) the title differs from build.py's TITLE")
    # (l)
    body = raw
    a = body.find('<h2 class="art-h" id="appxC"')
    b = body.find('<footer')
    body = body[:a] + body[b:]
    body = re.sub(r'(?s)<p class="obj">.*?</p>', " ", body)
    body = re.sub(r"(?s)<code\b[^>]*>.*?</code>", " ", body)
    n_hits = 0
    for n, ln in enumerate(visible_lines(body), 1):
        if not ln:
            continue
        if "The author (" in ln:
            i = ln.index("The author (")
            ln = ln[:i] + re.sub(r'"[^"]*"', " ", ln[i:])
        for pat in BRIEF_WORDS:
            for mm in re.finditer(pat, ln, flags=re.I):
                n_hits += 1
                problem("(l) word '%s' in our own sentence: ...%s..." % (mm.group(0), ln[max(0, mm.start() - 50): mm.end() + 50]))
    say("(l) listed words in our own sentences:", n_hits)
    say("PROBLEMS", len(PROBLEMS))
    with open(os.path.join(WORK, "CHECKS_check.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 1 if PROBLEMS else 0


if __name__ == "__main__":
    sys.exit(main())
