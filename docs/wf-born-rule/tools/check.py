# check.py: the checks of the built page of `wf-born-rule` that a program can make. Read only (it writes its
# own output to ..\reviews\BUILD-wf-born-rule_work\CHECKS_check.txt).
# Adapted from GR-Dec 3\doc3\tools\check.py (the relativity series' checks, 3 and 4 December 2026), with the
# names of this document and the brief of BUILD WAVE 1 (6 December 2026). The checks:
#   (a) every link to Lean (class "ll"): the repository is one of the three allowed (lean-proofs and
#       particle-reconstruction-lean-proofs at a release tag; the index repository at main, its working copies);
#       the file is read at that tag (git show) or in the clone of the index repository, whose HEAD must be
#       origin/main; the line the link names declares the name the link shows;
#   (b) every link to a document (class "dl"): an index-repository file exists in the clone; a page of the
#       relativity site exists in its clone, and its anchor is an id there;
#   (c) no placeholder "{{" left;
#   (d) ids unique; every in-page link resolves; the required ids are present;
#   (e) every block #p3-1 to #p3-6 holds a table "hyp" whose header row is Hypothesis, Label, With it, Without it,
#       and a line "Carried by." with at least one link;
#   (f) word counts, reported, never a failure;
#   (g) no box headed "TOY CALCULATION" or "WORKED EXAMPLE" on the page (W = 0, T = 0 here);
#   (h) no message number ("msg_" and digits) anywhere in the page;
#   (i) no local path or private detail in the page (C:\, the user folder's name, /c/Users);
#   (j) the author's Section 1 text, word for word, as his archive holds it (msg 524's file);
#   (k) the title: the h1 and the <title> are build.py's TITLE;
#   (l) the words of the brief's list in our own sentences. Left out, and reported apart: the author's quoted
#       words (after "The author (" on the line), the objectors' words (p.obj), code (Lean names), Appendix C
#       (the Lean's own text), <style>, <script>, SVG <title> and <desc>. Two readings of this program, each
#       reported where it applies: a word of the approximation group or of the verdict group with a negation
#       before it in its sentence is reported as NOTE (it says none is used or shown); "spreads" and "spreading"
#       are reported, not failed: here they name the free motion of a wave (its intensity widening), not a
#       change that arrives (CHECK-ODDS section 1 reads them so).
# Prints PROBLEMS n and exits 1 when n > 0.
# Run: python -I -B -X utf8 check.py
import html
import os
import re
import subprocess
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from pagetext import Page, nearest_id, words, norm, element_by_id, element_html  # noqa: E402
import build  # noqa: E402  (TITLE and the clones; build.py's main() is not run)

PAGE = os.path.join(DOC, "wf-born-rule.html")
OUTFILE = os.path.join(DOC, "reviews", "BUILD-wf-born-rule_work", "CHECKS_check.txt")
ARCH524 = (r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr"
           r"\chris_words_2026-11-12\msg_524_2026-11-24_new_texts_sections_16_and_17.txt")
REPO = {"lean-proofs": "lp", "particle-reconstruction-lean-proofs": "pr",
        "A-Theory-of-Geometry-granularity-and-collapse": "ix"}
TAGS = {"lp": {"gr-site-v2.26.0"}, "pr": {"v1.2.0"}, "ix": {"main"}}
GRS = "https://chrisbergstrombeamish.github.io/general-relativity/"
REQUIRED = (["title", "claim", "header", "against", "E1", "E2", "E3", "s1", "s2", "s3", "s4", "s5", "s6", "s7",
             "appxA", "appxB", "appxC", "appxD", "fig1", "fig2", "fig3", "fig4", "his-child", "s7-nyu", "s7-inst"]
            + ["p2-%d" % k for k in range(1, 7)] + ["p3-%d" % k for k in range(1, 7)]
            + ["s4-%d" % k for k in range(1, 7)] + ["nyu-%d" % k for k in range(1, 10)])
HYP_COLS = ["Hypothesis", "Label", "With it", "Without it"]
APPROX = r"\bfirst[ -]order\b|\bsecond[ -]order\b|\bleading[ -]order\b|\bapproximat\w*|\bneglect\w*|\blineari[sz]\w*"
VERDICT = r"\b(?:wrong|incorrect|disprov\w*|refut\w*|contradict\w*|unphysical|falsified|impossible)\b"
WORDS_M = [
    ("count", r"\bcount(?:s|ed|ing)?\b", True),
    ("event horizon, horizon", r"\bevent[ -]horizons?\b|\bhorizons?\b", True),
    ("frame at rest, held frame", r"\bframes? at rest\b|\bheld frames?\b|\brest[ -]frames?\b", True),
    ("far away, far from", r"\bfar away\b|\bfar from\b", True),
    ("rule", r"\brul(?:e|es|ed|ing)\b", True),
    ("mass", r"\bmass(?:es)?\b", True),
    ("field (not field equations)", r"\bfields?\b(?![ -]equations?\b)", True),
    ("pull", r"\bpull", True),
    ("light cone", r"\blight[ -]cones?\b", True),
    ("fit, tune", r"\bfit(?:s|ted|ting)?\b|\btun(?:e|es|ed|ing)\b", True),
    ("process", r"\bprocess", True),
    ("stage", r"\bstage", True),
    ("record", r"\brecord", True),
    ("flux", r"\bflux", True),
    ("weight", r"\bweigh", True),
    ("parameters", r"\bparameter", True),
    ("bookkeeping, ledger", r"\bbookkeep|\bledgers?\b", True),
    ("no finite value", r"\bno finite value\b", True),
    ("shape", r"\bshapes?\b", True),
    ("Codex, builder, agent, reviewer, session", r"\bCodex\b|\bbuilders?\b|\bagents?\b|\bsession\b", True),
    ("verdict words", VERDICT, "neg"),
    ("approximation words", APPROX, "neg"),
    ("arrives, travels, comes late", r"\barriv(?:e|es|ed|ing)\b|\btravel(?:s|ed|led|ing|ling)?\b|\bcomes? late\b|\blate\b", True),
    ("spreads (the free motion of a wave; reported)", r"\bspread(?:s|ing)?\b", False),
    ("speed of light as c (reported)", r"(?<![A-Za-z_.])c[²⁴]|/c\b", False),
    ("hedges (reported)", r"\b(?:perhaps|might|may be|seems?|arguably|presumably|roughly)\b", False),
    ("agrees, matches, confirms (reported)", r"\b(?:agrees?|match(?:es)?|confirms?)\b", False),
    ("mapping (reported)", r"\bmapping", False),
]
OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def ctx(text, a, b, n=60):
    return re.sub(r"\s+", " ", text[max(0, a - n): b + n])


def git(clone, *args):
    r = subprocess.run(["git", "-C", build.CLONE[clone]] + list(args), capture_output=True)
    return r.returncode, r.stdout.decode("utf-8", "replace").replace("\r", "")


def apart(stack, line, rel):
    for e in stack:
        if e.id == "appxC":
            return "appxC (the Lean's own text)"
        if e.tag == "code":
            return "code (Lean names)"
        if e.tag == "p" and "obj" in e.cls:
            return "the objectors' words (p.obj)"
    if "The author (" in line[:rel]:
        return "the author's quoted words"
    return None


def main():
    page = read(PAGE)
    pg = Page(page)
    bad = 0
    say("check.py on", os.path.basename(PAGE))

    # (a) Lean links
    say("\n(a) Lean links")
    rc, head = git("ix", "rev-parse", "HEAD")
    rc2, orig = git("ix", "rev-parse", "origin/main")
    if head.strip() != orig.strip():
        say("FAIL the clone of the index repository is not at origin/main: links to main may not open what is checked")
        bad += 1
    seen = {}
    links = re.findall(r'<a class="ll" href="([^"]+)"><code>([^<]+)</code></a>', page)
    if len(links) != page.count('class="ll"'):
        say("FAIL %d Lean links are not in the form the build writes" % (page.count('class="ll"') - len(links)))
        bad += 1
    for href, name in links:
        href, name = html.unescape(href), html.unescape(name)
        m = re.fullmatch(r"https://github\.com/ChrisBergstromBeamish/([^/]+)/blob/([^/]+)/(.+)#L(\d+)", href)
        if not m or m.group(1) not in REPO:
            say("FAIL a Lean link to a repository that is not allowed:", href)
            bad += 1
            continue
        clone, ref, path, ln = REPO[m.group(1)], m.group(2), m.group(3), int(m.group(4))
        if ref not in TAGS[clone]:
            say("FAIL %s links at %s, not at its release tag" % (name, ref))
            bad += 1
        key = (clone, ref, path)
        if key not in seen:
            if ref == "main":
                p = os.path.join(build.CLONE[clone], path.replace("/", os.sep))
                seen[key] = read(p).replace("\r", "").split("\n") if os.path.isfile(p) else None
            else:
                rc, txt = git(clone, "show", "%s:%s" % (ref, path))
                seen[key] = txt.split("\n") if rc == 0 else None
        lines = seen[key]
        if lines is None:
            say("FAIL file not found at its reference:", m.group(1), ref, path)
            bad += 1
            continue
        decl = lines[ln - 1] if 0 < ln <= len(lines) else ""
        if not re.match(build.DECL % re.escape(name), decl):
            say("FAIL %s#L%d does not declare %s: %r" % (path, ln, name, decl[:90]))
            bad += 1
    names = {html.unescape(n) for _h, n in links}
    say("Lean links: %d places, %d names, %d files; each opens its declaration unless listed above"
        % (len(links), len(names), len(seen)))

    # (b) document links
    say("\n(b) document links")
    dls = re.findall(r'<a class="dl" href="([^"]+)">', page)
    for href in dls:
        href = html.unescape(href)
        if href.startswith(build.IXB):
            p = os.path.join(build.CLONE["ix"], urllib.parse.unquote(href[len(build.IXB):]).replace("/", os.sep))
            if not os.path.isfile(p):
                say("FAIL index-repository file not in the clone:", href)
                bad += 1
        elif href.startswith(GRS):
            rel, _, frag = href[len(GRS):].partition("#")
            p = os.path.join(build.CLONE["gr"], rel.replace("/", os.sep))
            if not os.path.isfile(p):
                say("FAIL relativity page not in its clone:", href)
                bad += 1
            elif frag and ('id="%s"' % frag) not in read(p):
                say("FAIL anchor not on the relativity page:", href)
                bad += 1
        elif href != "https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse":
            say("FAIL a document link of an unknown kind:", href)
            bad += 1
    say("document links: %d places, %d addresses" % (len(dls), len(set(dls))))
    other = [h for h in re.findall(r'href="(https?:[^"]+)"', page)
             if not re.search(r'class="(?:ll|dl)" href="%s"' % re.escape(h), page)]
    for h in other:
        say("FAIL a web link outside the classes ll and dl:", h)
        bad += 1

    # (c) placeholders
    say("\n(c) placeholders")
    for m in re.finditer(r"\{\{", page):
        say("FAIL placeholder left: ...%s..." % ctx(page, m.start(), m.end(), 40))
        bad += 1
    say("placeholders left: %d" % page.count("{{"))

    # (d) ids and links
    say("\n(d) ids and in-page links")
    ids = re.findall(r'\sid="([^"]+)"', page)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    for d_ in dup:
        say("FAIL duplicate id:", d_)
        bad += 1
    idset = set(ids)
    n_in = 0
    for h in re.findall(r'href="#([^"]*)"', page):
        n_in += 1
        if html.unescape(h) not in idset:
            say("FAIL in-page link to a missing id: #" + h)
            bad += 1
    miss = [r for r in REQUIRED if r not in idset]
    for r in miss:
        say("FAIL required id missing:", r)
        bad += 1
    say("ids: %d, unique: %s; in-page links: %d; required ids present: %s" % (len(ids), not dup, n_in, not miss))

    # (e) hypotheses tables and carriers
    say("\n(e) 3.1 to 3.6: hypotheses tables and carriers")
    for k in range(1, 7):
        el = element_by_id(page, "p3-%d" % k) or ""
        found = 0
        for m in re.finditer(r'<table\b[^>]*class="hyp"[^>]*>', el):
            tab = element_html(el, m.start())
            row = re.search(r"<tr\b[^>]*>(.*?)</tr>", tab, flags=re.S)
            cells = [norm(html.unescape(re.sub(r"<[^>]+>", "", c)))
                     for c in re.findall(r"<t[hd]\b[^>]*>(.*?)</t[hd]>", row.group(1) if row else "", flags=re.S)]
            if cells == HYP_COLS:
                found += 1
        carried = re.search(r"<b>Carried by\.</b>(.*?)</p>", el, flags=re.S)
        ok_c = bool(carried and re.search(r'<a class="(?:ll|dl)"|href="#', carried.group(1)))
        if not found:
            say("FAIL #p3-%d has no hypotheses table with the columns %s" % (k, ", ".join(HYP_COLS)))
            bad += 1
        if not ok_c:
            say("FAIL #p3-%d has no \"Carried by.\" line with a link" % k)
            bad += 1
        say("3.%d: hypotheses tables %d; carried by, with a link: %s" % (k, found, ok_c))

    # (f) word counts
    say("\n(f) word counts (reported, never a failure)")
    say("the whole page: %d visible words" % len(words(pg.text)))
    for i in ["claim", "header", "against", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "appxA", "appxB", "appxC", "appxD"]:
        say("  #%s: %d words" % (i, len(words(pg.text_where(lambda e, i=i: e.id == i)))))

    # (g) boxes
    say("\n(g) worked examples and toy calculations")
    boxes = re.findall(r"TOY CALCULATION|WORKED EXAMPLE", pg.text)
    if boxes or 'class="toy"' in page:
        say("FAIL a box for a worked example or a toy calculation stands on the page")
        bad += 1
    say("boxes: %d (W = 0, T = 0 on this page)" % len(boxes))

    # (h) message numbers
    say("\n(h) message numbers")
    msgs = list(re.finditer(r"msg_\d+", page))
    for m in msgs:
        say("FAIL message number: ...%s..." % ctx(page, m.start(), m.end(), 50))
    bad += len(msgs)
    say("message numbers: %d" % len(msgs))

    # (i) local paths
    say("\n(i) local paths and private details")
    priv = list(re.finditer(r"[A-Za-z]:\\\\|[A-Za-z]:\\|user|/c/Users|\\Users\\", page))
    for m in priv:
        say("FAIL local path: ...%s..." % ctx(page, m.start(), m.end(), 40))
    bad += len(priv)
    say("local paths: %d" % len(priv))

    # (j) the author's Section 1 text
    say("\n(j) the author's Section 1 text, against his archive")
    arch = norm(read(ARCH524))
    # the message holds two texts "For a Child"; this section's is the one after its own heading
    sec = arch[arch.index("Why the Probability Is the Square of the Wave Function"):]
    m = re.search(r"For a ChildImagine (.*?)For a High School Physics Teacher", sec)
    want = norm("Imagine " + m.group(1)) if m else None
    his = element_by_id(page, "his-child") or ""
    q = re.search(r'The author \(24 November 2026\): "(.*?)"</p>', html.unescape(his), flags=re.S)
    got = norm(q.group(1)) if q else None
    if not want or got != want:
        say("FAIL Section 1's text is not his word for word")
        say("  archive:", want)
        say("  page:   ", got)
        bad += 1
    else:
        say("ok   word for word (%d characters)" % len(got))

    # (k) the title
    say("\n(k) the title")
    h1 = re.search(r'<h1 class="art-title" id="title">(.*?)</h1>', page, flags=re.S)
    tt = re.search(r"<title>(.*?)</title>", page, flags=re.S)
    for what, mm in (("h1", h1), ("<title>", tt)):
        if not mm or html.unescape(mm.group(1)) != build.TITLE:
            say("FAIL the %s is not build.py's TITLE" % what)
            bad += 1
    say("title: %d words" % len(build.TITLE.split()))

    # (l) words
    say("\n(l) the words of the brief's list, in our own sentences")
    lines = pg.lines()
    for name, pat, fails in WORDS_M:
        own, neg, left = [], [], {}
        for s0, _e0, line in lines:
            for m in re.finditer(pat, line, flags=0 if name.startswith("speed") else re.I):
                rel = m.start()
                where = apart(pg.stack_at(s0 + rel), line, rel)
                if where:
                    left[where] = left.get(where, 0) + 1
                    continue
                c = ctx(line, m.start(), m.end())
                if fails == "neg":
                    sent_start = max(line.rfind(". ", 0, rel), 0)
                    if re.search(r"\b(?:no|not|without|never|nor|nothing|none)\b", line[sent_start:rel], flags=re.I):
                        neg.append(c)
                        continue
                own.append(c)
        if own or neg or left:
            fail_here = fails in (True, "neg")
            say("%s %s: %d in our own sentences" % ("WORD" if own and fail_here else "word", name, len(own)))
            for h in own[:12]:
                say("     %s ...%s..." % ("FAIL" if fail_here else "    ", h))
            if len(own) > 12:
                say("     ... and %d more" % (len(own) - 12))
            if fail_here:
                bad += len(own)
            for h in neg:
                say("     NOTE negated (says none is used or shown) ...%s..." % h)
            if left:
                say("     left out: " + "; ".join("%s %d" % (k, v) for k, v in sorted(left.items())))
    say("\nPROBLEMS", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
