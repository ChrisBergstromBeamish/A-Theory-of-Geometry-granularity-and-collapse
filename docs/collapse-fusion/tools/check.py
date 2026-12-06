# check.py: the checks of the built page collapse-fusion.html that a program can make. Read only (it
# writes its own output to ..\CHECKS_check.txt). Adapted 6 December 2026 from docs\force-weak-overlap\tools\check.py
# (itself adapted from GR-Dec 3\doc3\tools\check.py; neither is changed): the same kinds of check, with this
# document's ids, words and links, and (b2), the links to drafts and scratch files in the working copy.
#   (a) every Lean link (class "ll"): its address is a public repository at a release tag; the line named by
#       #L, read with git show TAG:path in the local clone, declares the name the link shows;
#   (b) every link to the index repository's working copy (freeze_cores): the file exists and declares the
#       name the link shows; every name marked "not public" is declared in the local Lean root and is NOT in
#       the public clone at its tag (so the mark is true);
#   (c) no placeholder "{{" left;
#   (d) ids unique; every in-page link "#x" resolves; the required ids exist;
#   (e) the block on established physics: each div.e holds dl.e5 with its five labelled parts in order,
#       part 1 labelled IMPORT, part 3 holding a link;
#   (f) word counts, reported, never a failure;
#   (b2) every draft link (class "dl"): the file exists in the working copy and its line #L declares the name;
#   (k) every div.blk#p3-k (k = 1 to 7) holds a table.hyp whose header row is Hypothesis, Label, With it,
#       Without it;
#   (l) no message number ("msg_" and digits) anywhere in the page;
#   (m) the words the brief forbids, in our own sentences (left out: the author's quoted words, after
#       "The author (" on the same line; code; Lean names). "field" is allowed only before "equations";
#       an approximation word is reported even under a negation;
#   (n) every figure: an svg with role="img" and a <title>; no colour written into the drawing (fill or
#       stroke as #hex, black or white), so that light and dark both read;
#   (o) no worked-example box and no toy box (the gate report: W = 0, T = 0).
# Prints PROBLEMS n and exits 1 when n > 0.
# Run: python -I -B -X utf8 check.py
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(ART))
PAGE = os.path.join(ART, "collapse-fusion.html")
OUTFILE = os.path.join(ART, "CHECKS_check.txt")
sys.path.insert(0, HERE)
from pagetext import Page, nearest_id, words  # noqa: E402
import build  # noqa: E402  (its tables of repositories and names; read only)

NPTS = 7
FIGS = ("fig1", "fig2", "fig3")
REQUIRED_IDS = (["claim", "header", "against", "E1", "E2", "E3", "E4", "EGR", "formula"]
                + ["s%d" % k for k in range(1, 8)] + ["p2-%d" % k for k in range(1, NPTS + 1)]
                + ["p3-%d" % k for k in range(1, NPTS + 1)] + ["c4-%d" % k for k in range(1, 8)]
                + list(FIGS) + ["s5-1", "s5-2", "stubs", "outline", "cases", "observations", "notyet", "alarm",
                                "setaside", "premises", "laws", "owed", "obligation", "appxA", "appxB", "appxC"])
E_LABELS = ["1. The premise of", "2. This document says", "3. Our mathematics",
            "4. Why the burden is on the premise", "5. What would decide"]
HYP_COLS = ["Hypothesis", "Label", "With it", "Without it"]
WORDS = [
    r"\bcount(?:s|ed|ing)?\b", r"\bevent[ -]horizons?\b", r"\bhorizons?\b", r"\bframes? at rest\b",
    r"\bfar away\b", r"\brules?\b", r"\bmass(?:es)?\b", r"\bfields?\b(?! equations)", r"\bpull(?:s|ed|ing)?\b",
    r"\b(?:first|second|third|leading|higher)[ -]order\b", r"\blight[ -]cones?\b", r"\bfit(?:s|ted|ting)?\b",
    r"\btun(?:e|es|ed|ing)\b", r"\bprocess(?:es)?\b", r"\bstages?\b", r"\brecord(?:s|ed)?\b", r"\bflux(?:es)?\b",
    r"\bweights?\b", r"\bparameters?\b", r"\bwrong\b", r"\bincorrect\b", r"\bdisprov\w*", r"\brefut\w*",
    r"\bcontradict\w*", r"\bno finite value\b", r"\bshapes?\b", r"\barriv\w*", r"\btravel\w*", r"\blate\b",
    r"\bbookkeeping\b", r"\bledgers?\b", r"\bapproximat\w*", r"≈",
]
IDENT = re.compile(r"[A-Za-z0-9_.']*[_][A-Za-z0-9_.']*|\b\w+\.lean\b|\b[A-Z][a-z]+[A-Z]\w*\b")
OUT = []
PROBLEMS = []


def say(s=""):
    print(s)
    OUT.append(s)


def problem(s):
    PROBLEMS.append(s)
    say("PROBLEM: " + s)


def git_show(clone, tag, path):
    r = subprocess.run(["git", "-C", clone, "show", "%s:%s" % (tag, path)], capture_output=True)
    return r.stdout.decode("utf-8") if r.returncode == 0 else None


def main():
    html = open(PAGE, encoding="utf-8").read()
    pg = Page(html)

    say("(a) Lean links")
    n = 0
    for m in re.finditer(r'<a class="ll" href="([^"]+)"><code>([^<]+)</code></a>', html):
        url, name = m.group(1), m.group(2)
        n += 1
        hit = None
        for key, (clone, tag, folder, base) in build.REPOS.items():
            if url.startswith(base):
                hit = (clone, tag, folder, url[len(base):])
        if not hit:
            problem("link not at a release tag of a public repository: " + url)
            continue
        clone, tag, folder, rest = hit
        path, _, line = rest.partition("#L")
        text = git_show(clone, tag, folder + path)
        if text is None or not line.isdigit():
            problem("cannot read %s at %s" % (path, tag))
            continue
        ln = text.split("\n")[int(line) - 1]
        dm = build.DECL.match(ln)
        if not dm or dm.group(1).split(".")[-1] != name:
            problem("%s: line %s of %s does not declare it" % (name, line, path))
    say("  Lean links checked: %d" % n)

    say("(b) working copies, and the names marked not public")
    for m in re.finditer(r'<a href="\.\./\.\./([^"]+)"><code>([^<]+)</code></a>', html):
        rel, name = m.group(1), m.group(2)
        p = os.path.join(TR, rel.replace("/", os.sep))
        if not os.path.exists(p) or build.decl_line(open(p, encoding="utf-8").read(), name) is None:
            problem("working copy %s does not declare %s" % (rel, name))
        else:
            say("  ok  %s in %s" % (name, rel))
    marked = sorted(set(re.findall(r'<code class="np" title="not public[^"]*">([^<]+)</code>', html)))
    pub_text = {}
    for key, (clone, tag, folder, base) in build.REPOS.items():
        r = subprocess.run(["git", "-C", clone, "grep", "-n", "-E", r"^(theorem|lemma|def) ", tag, "--", "*.lean"],
                           capture_output=True)
        pub_text[key] = r.stdout.decode("utf-8", "replace")
    for name in marked:
        local = build.NOT_PUBLIC.get(name)
        if not local:
            problem("no local file named for " + name)
            continue
        lp = os.path.join(build.LOCAL_ROOT, local.replace("/", os.sep))
        if build.decl_line(open(lp, encoding="utf-8").read(), name) is None:
            problem("%s not declared in the local root at %s" % (name, local))
        public_hits = [k for k, t in pub_text.items() if re.search(r"(?m)^\S+:\d+:(?:theorem|lemma|def) %s\b" % re.escape(name), t)]
        if public_hits:
            problem("%s is marked not public but is declared in the public clone %s" % (name, public_hits))
        else:
            say("  ok  %s: declared in the local root, not in the public clones at their tags" % name)

    say("(b2) links to drafts and scratch files in the working copy")
    nd = 0
    for m in re.finditer(r'<a class="dl" href="([^"#]+)#L(\d+)"><code>([^<]+)</code></a>', html):
        rel, line, name = m.group(1), int(m.group(2)), m.group(3)
        nd += 1
        p = os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
        if not os.path.exists(p):
            problem("draft link to a missing file: " + rel)
            continue
        lines = open(p, encoding="utf-8").read().split("\n")
        dm = build.DECL.match(lines[line - 1]) if 0 < line <= len(lines) else None
        if not dm or dm.group(1).split(".")[-1] != name:
            problem("%s: line %d of %s does not declare it" % (name, line, rel))
    say("  draft links checked: %d" % nd)

    say("(c) placeholders")
    left = re.findall(r"\{\{[^}]*\}\}", html)
    if left:
        problem("placeholders left: " + ", ".join(sorted(set(left))))
    else:
        say("  none left")

    say("(d) ids and in-page links")
    ids = re.findall(r'\sid="([^"]+)"', html)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        problem("ids not unique: " + ", ".join(dup))
    idset = set(ids)
    for ref in sorted(set(re.findall(r'href="#([^"]+)"', html))):
        if ref not in idset:
            problem("in-page link to a missing id: #" + ref)
    for r in REQUIRED_IDS:
        if r not in idset:
            problem("required id missing: " + r)
    say("  ids: %d; in-page links: %d" % (len(ids), len(set(re.findall(r'href="#([^"]+)"', html)))))

    say("(e) the block on established physics")
    for m in re.finditer(r'<div class="e" id="([^"]+)">(.*?)</dl></div>', html, re.S):
        eid, body = m.group(1), m.group(2)
        dts = re.findall(r"<dt>(.*?)</dt>", body, re.S)
        dds = re.findall(r"<dd>(.*?)</dd>", body, re.S)
        ok = len(dts) == 5 and all(dts[i].startswith(E_LABELS[i]) for i in range(5))
        if not ok:
            problem("%s: the five labelled parts are not in order: %s" % (eid, dts))
        elif 'class="label">IMPORT' not in dds[0]:
            problem("%s: part 1 is not labelled IMPORT" % eid)
        elif "<a " not in dds[2]:
            problem("%s: part 3 holds no link" % eid)
        else:
            say("  ok  " + eid)

    say("(f) word counts (reported)")
    for k in range(1, NPTS + 1):
        a = pg.groups(lambda e, k=k: e.id == "p2-%d" % k)
        b = pg.groups(lambda e, k=k: e.id == "p3-%d" % k)
        say("  %d: 2.%d %d words, 3.%d %d words" % (k, k, len(words("".join(a))), k, len(words("".join(b)))))
    say("  the claim box: %d words; the whole page: %d words"
        % (len(words("".join(pg.groups(lambda e: e.id == "claim")))), len(words(pg.text))))

    say("(k) the hypotheses tables of Section 3")
    for k in range(1, NPTS + 1):
        m = re.search(r'<div class="blk" id="p3-%d">(.*?)(?=<div class="blk" id="p3-|</section>)' % k, html, re.S)
        if not m:
            problem("no block p3-%d" % k)
            continue
        t = re.search(r'<table class="hyp[^"]*">\s*<tr>(.*?)</tr>', m.group(1), re.S)
        cols = re.findall(r"<th>(.*?)</th>", t.group(1)) if t else []
        if cols != HYP_COLS:
            problem("p3-%d: no hypotheses table with the four columns (found %s)" % (k, cols))
        else:
            say("  ok  p3-%d" % k)

    say("(l) message numbers")
    msgs = re.findall(r"msg_\d+", html)
    if msgs:
        problem("message numbers in the page: " + ", ".join(sorted(set(msgs))))
    else:
        say("  none")

    say("(m) words, in our own sentences")
    own = 0
    for start, end, line in pg.lines():
        if not line.strip():
            continue
        for pat in WORDS:
            for m in re.finditer(pat, line, flags=re.I):
                a = m.start()
                if "The author (" in line[:a]:
                    continue
                if any(c.start() <= a < c.end() for c in IDENT.finditer(line)):
                    continue
                st = pg.stack_at(start + a)
                if any(e.tag == "code" for e in st):
                    continue
                own += 1
                problem("word [%s] at #%s: ...%s..." % (m.group(0), nearest_id(st), line[max(0, a - 50): a + 50]))
    say("  in our own sentences: %d" % own)

    say("(n) figures")
    for fid in FIGS:
        m = re.search(r'<figure id="%s">(.*?)</figure>' % fid, html, re.S)
        if not m:
            problem("no figure " + fid)
            continue
        body = m.group(1)
        if 'role="img"' not in body or "<title" not in body:
            problem(fid + ": no role=img or no title")
        bad = re.findall(r'(?:fill|stroke)="(?:#[0-9A-Fa-f]{3,6}|black|white)"', body)
        if bad:
            problem("%s: colours written into the drawing: %s" % (fid, bad))
        else:
            say("  ok  " + fid)

    say("(o) worked examples and toy calculations")
    if re.search(r'class="(?:toy|wex)"', html) or "TOY CALCULATION" in html or "WORKED EXAMPLE ·" in html:
        problem("a toy or worked-example box is on the page (the gate report says W = 0, T = 0)")
    else:
        say("  none (W = 0, T = 0)")

    say()
    say("PROBLEMS %d" % len(PROBLEMS))
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 1 if PROBLEMS else 0


if __name__ == "__main__":
    raise SystemExit(main())
