# check.py: the checks of the built page wf-curvature that a program can make. Read only (it writes its own
# output to ..\CHECKS_check.txt). Adapted from GR-Dec 3\doc3\tools\check.py; doc3 is not changed. The checks:
#   (a) every Lean link (class "ll") opens lean-proofs at the release tag, and the line it names, read at that
#       tag with git show, declares the name the link shows (a card's link "file, line n" needs a declaration);
#   (b) every physics-proof link (class "pp") names a file that exists at the same tag of physics-proofs;
#       every link to the relativity site (class "site") names a page of the published clone and an id on it;
#   (c) no placeholder or insert left;
#   (d) ids unique; every in-page link resolves; the required ids exist;
#   (e) E1 to E3: each a <div class="e" id="Ek"> with the five labelled parts in order, part 1 labelled
#       IMPORT, part 3 holding a link;
#   (k) every div#p3-k (k = 1 to 5) holds a table of class "hyp" whose header row is Hypothesis, Label,
#       With it, Without it;
#   (l) no message number ("msg_" and digits) anywhere in the page, visible or not; no local path;
#   (m) the words the brief and WORDS.md never allow, in our own sentences. Left out, and reported apart:
#       Appendix C (the Lean's own text), code, the objectors' words (p.obj), the author's quoted words (after
#       "The author (" on the line), <style>, SVG <title> and <desc>. A verdict word or an approximation word
#       under a negation in its sentence is reported as NOTE;
#   (n) no version number ("v" and digits with a dot) in the visible text outside Appendix C;
#   (o) the owed item W1 is marked TO COME wherever its card is named, and no PROVED pill follows its name;
#   (f) word counts, reported, never a failure.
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
from pagetext import Page, nearest_id, words, norm, element_by_id, element_html  # noqa: E402

PAGE = os.path.join(ART, "wf-curvature.html")
OUTFILE = os.path.join(ART, "CHECKS_check.txt")
TAG = "gr-site-v2.26.0"
LEAN = r"SITES\lean-proofs"
PHYS = r"SITES\physics-proofs"
SITECLONE = r"SITES\general-relativity\Relativity\Textbook-Solution-Does-Not-Conserve-Energy"
LEAN_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/%s/general-relativity/" % TAG
PP_URL = "https://github.com/ChrisBergstromBeamish/physics-proofs/blob/%s/general-relativity/" % TAG
SITE = "https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-Conserve-Energy/"
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)")
LABELS = ["1. The premise of general relativity", "2. This document says", "3. Our mathematics",
          "4. Why the burden is on the premise", "5. What would decide"]
REQUIRED = (["claim", "header", "against", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "appxA", "appxB", "appxC",
             "fig1", "fig2", "fig3", "fig4", "E1", "E2", "E3"] + ["p2-%d" % k for k in range(1, 6)]
            + ["p3-%d" % k for k in range(1, 6)] + ["p4-%d" % k for k in range(1, 6)])
HYP_COLS = ["Hypothesis", "Label", "With it", "Without it"]

# (name, pattern, fails?)
APPROX_PAT = r"\bfirst[ -]order\b|\bsecond[ -]order\b|\bleading[ -]order\b|\bapproximat\w*|≈|\bneglect\w*|\blineari[sz]\w*"
WORDS_M = [
    ("count", r"\bcount(?:s|ed|ing)?\b", True),
    ("event horizon, horizon", r"\bevent[ -]horizons?\b|\bhorizons?\b", True),
    ("frame at rest, held frame", r"\bframes? at rest\b|\bheld frames?\b", True),
    ("far away, far from", r"\bfar away\b|\bfar from\b", True),
    ("rule", r"\brul(?:e|es|ed|ing)\b", True),
    ("mass", r"\bmass(?:es|ive)?\b", True),
    ("field (not field equations)", r"\bfields?\b(?![ -]equations?\b)", True),
    ("pull", r"\bpull", True),
    ("first order and other approximation words", APPROX_PAT, True),
    ("light cone, timelike, spacelike", r"\blight[ -]cones?\b|\btimelike\b|\bspacelike\b", True),
    ("fit, tune", r"\bfit(?:s|ted|ting)?\b|\btun(?:e|es|ed|ing)\b", True),
    ("process", r"\bprocess", True),
    ("record", r"\brecord", True),
    ("flux", r"\bflux", True),
    ("weight", r"\bweigh", True),
    ("parameters", r"\bparameter", True),
    ("verdict words", r"\b(?:wrong|incorrect|disproves?|refutes?|refuted|contradicts?|unphysical|falsified|impossible)\b", True),
    ("no finite value", r"\bno finite value\b", True),
    ("shape", r"\bshapes?\b", True),
    ("stage", r"\bstages?\b", True),
    ("bookkeeping, ledger", r"\bbookkeep|\bledgers?\b", True),
    ("arrives, travels, is late, propagates", r"\barriv(?:e|es|ed|ing)\b|\btravel(?:s|ed|led|ing|ling)?\b|\bcomes? late\b|\bis late\b|\bpropagat", True),
    ("Codex, builder, agent, reviewer, session", r"Codex|\bbuilders?\b|\bagents?\b|\breviewers?\b|\bsession", True),
    ("mapping", r"\bmapping", True),
    ("speed of light as c", r"(?<![A-Za-z_.])c[²⁴]|/c\b|\bc\s*[=≠>]", True),
    ("hedges (reported)", r"\b(?:perhaps|might|may be|seems?|arguably|presumably|likely|roughly)\b", False),
    ("agrees, reduces to, matches, confirms (reported)", r"\b(?:agrees?|reduces? to|match(?:es)?|confirms?)\b", False),
    ("rods (reported; write rulers)", r"\brods?\b", False),
    ("solution (reported)", r"\bsolutions?\b", False),
]
OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def git_show(repo, path, cache={}):
    key = (repo, path)
    if key not in cache:
        r = subprocess.run(["git", "-C", repo, "show", "%s:%s" % (TAG, path)], capture_output=True, text=True,
                           encoding="utf-8")
        cache[key] = r.stdout.replace("\r", "") if r.returncode == 0 else None
    return cache[key]


def place_m(stack, line, rel):
    for e in stack:
        if e.id == "appxC":
            return "appxC"
    for e in stack:
        if e.tag == "p" and "obj" in e.cls:
            return "the objectors' words (p.obj)"
        if e.tag == "code":
            return "code (Lean names)"
    if "The author (" in line[:rel]:
        return "the author's quoted words"
    return None


def main():
    with open(PAGE, encoding="utf-8") as fh:
        page = fh.read()
    pg = Page(page)
    bad = 0
    say("check.py on", os.path.basename(PAGE))

    # (a) Lean links
    say("\n(a) Lean links, at the release tag", TAG)
    links = re.findall(r'<a class="ll" href="([^"]+)">(.*?)</a>', page, flags=re.S)
    seen = set()
    for href, inner in links:
        href = html.unescape(href)
        text = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        if not href.startswith(LEAN_URL):
            say("FAIL a Lean link not to lean-proofs at the tag:", href)
            bad += 1
            continue
        rel, _, frag = href[len(LEAN_URL):].partition("#")
        m = re.fullmatch(r"L(\d+)", frag)
        src = git_show(LEAN, "general-relativity/" + rel)
        if not m or src is None:
            say("FAIL no line, or no file at the tag:", href)
            bad += 1
            continue
        ln = int(m.group(1))
        lines = src.split("\n")
        d = DECL.match(lines[ln - 1]) if 0 < ln <= len(lines) else None
        cardform = re.fullmatch(r".*\.lean, line (\d+)", text)
        if not d:
            say("FAIL line %d of %s is not a declaration" % (ln, rel))
            bad += 1
        elif cardform:
            if int(cardform.group(1)) != ln:
                say("FAIL a card's link says line %s and opens line %d" % (cardform.group(1), ln))
                bad += 1
        elif d.group(2) != text.split(".")[-1]:
            say("FAIL %s#L%d declares %s, the link says %s" % (rel, ln, d.group(2), text))
            bad += 1
        seen.add((rel, ln))
    say("Lean links: %d; %d different declarations" % (len(links), len(seen)))

    # (b) physics proofs and the relativity site
    say("\n(b) physics-proof links and links to the relativity site")
    pps = re.findall(r'<a class="pp" href="([^"]+)">', page)
    for href in sorted(set(pps)):
        href = html.unescape(href)
        if not href.startswith(PP_URL) or git_show(PHYS, "general-relativity/" + href[len(PP_URL):].split("#")[0]) is None:
            say("FAIL physics-proof link not at the tag, or no such file:", href)
            bad += 1
    say("physics-proof links: %d to %d files" % (len(pps), len(set(pps))))
    sites = re.findall(r'href="(%s[^"]*)"' % re.escape(SITE), page)
    for href in sorted(set(sites)):
        f, _, a = html.unescape(href)[len(SITE):].partition("#")
        path = os.path.join(SITECLONE, urllib.parse.unquote(f))
        if not os.path.isfile(path):
            say("FAIL no such page in the published clone:", f)
            bad += 1
            continue
        if a:
            with open(path, encoding="utf-8") as fh:
                if ('id="%s"' % a) not in fh.read():
                    say("FAIL %s has no id %s" % (f, a))
                    bad += 1
    say("links to the relativity site: %d (%d different), each page and id found" % (len(sites), len(set(sites))))
    other = [h for h in re.findall(r'href="([^"#][^"]*)"', page)
             if not h.startswith(("https://github.com/ChrisBergstromBeamish/", SITE))]
    for h in other:
        say("NOTE another link:", h)

    # (c) placeholders
    say("\n(c) placeholders")
    for m in re.finditer(r"\{\{|<!--(?:FIG|APPXC|S5TABLE|N[A-Z]+)[^>]*-->", page):
        say("FAIL left:", page[m.start():m.start() + 60])
        bad += 1

    # (d) ids and in-page links
    say("\n(d) ids and in-page links")
    ids = re.findall(r'\sid="([^"]+)"', page)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    for x in dup:
        say("FAIL duplicate id:", x)
        bad += 1
    idset = set(ids)
    n_in = 0
    for h in re.findall(r'href="#([^"]*)"', page):
        n_in += 1
        if html.unescape(h) not in idset:
            say("FAIL in-page link to a missing id: #" + h)
            bad += 1
    for r in REQUIRED:
        if r not in idset:
            say("FAIL required id missing:", r)
            bad += 1
    say("ids %d, unique %s; in-page links %d; required ids present %s" % (len(ids), not dup, n_in,
                                                                         all(r in idset for r in REQUIRED)))

    # (e) the entries
    say("\n(e) E1 to E3")
    entries = re.findall(r'<div class="e" id="(E\d+)">', page)
    if entries != ["E1", "E2", "E3"]:
        say("FAIL the entries are", entries)
        bad += 1
    for eid in entries:
        body = element_by_id(page, eid) or ""
        dts = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<dt[^>]*>(.*?)</dt>", body, flags=re.S)]
        if dts != LABELS:
            say("FAIL", eid, "parts:", dts)
            bad += 1
        p3 = re.search(r"<dt[^>]*>3\. Our mathematics</dt>\s*<dd[^>]*>(.*?)</dd>", body, flags=re.S)
        if not p3 or not re.search(r'<a\b', p3.group(1)):
            say("FAIL", eid, "part 3 has no link")
            bad += 1
        if 'class="label">IMPORT' not in body.split("<dt>2.")[0]:
            say("FAIL", eid, "part 1 is not labelled IMPORT")
            bad += 1
    say("entries:", ", ".join(entries))

    # (k) hypotheses tables
    say("\n(k) hypotheses tables in 3.1 to 3.5")
    for k in range(1, 6):
        el = element_by_id(page, "p3-%d" % k) or ""
        found = 0
        for m in re.finditer(r'<table class="hyp"[^>]*>', el):
            tab = element_html(el, m.start())
            row = re.search(r"<tr\b[^>]*>(.*?)</tr>", tab, flags=re.S)
            cells = [norm(html.unescape(re.sub(r"<[^>]+>", "", c)))
                     for c in re.findall(r"<t[hd]\b[^>]*>(.*?)</t[hd]>", row.group(1) if row else "", flags=re.S)]
            if cells == HYP_COLS:
                found += 1
        if not found:
            say("FAIL #p3-%d has no hypotheses table" % k)
            bad += 1
        else:
            say("3.%d: %d hypotheses table(s)" % (k, found))

    # (l) message numbers and local paths
    say("\n(l) message numbers and local paths")
    for m in re.finditer(r"msg_\d+|[A-Za-z]:\\\\?Users|\\Users\\|/Users/|user", page):
        say("FAIL:", page[max(0, m.start() - 40):m.end() + 40].replace("\n", " "))
        bad += 1

    # (m) words
    say("\n(m) words in our own sentences")
    lines = pg.lines()
    for name, pat, fails in WORDS_M:
        flags = 0 if name.startswith("speed of light") else re.I
        own, apart, negated = [], {}, []
        for s0, _e0, line in lines:
            for m in re.finditer(pat, line, flags=flags):
                rel = m.start()
                where = place_m(pg.stack_at(s0 + rel), line, rel)
                if where:
                    apart[where] = apart.get(where, 0) + 1
                    continue
                c = re.sub(r"\s+", " ", line[max(0, rel - 60): m.end() + 60])
                if name.startswith(("verdict", "first order")):
                    st = max(line.rfind(". ", 0, rel), 0)
                    if re.search(r"\b(?:no|not|without|never|nor|nothing)\b", line[st:rel], flags=re.I):
                        negated.append(c)
                        continue
                own.append(c)
        if own or negated or apart:
            say("%s %s: %d in our own sentences" % ("WORD" if (own and fails) else "word", name, len(own)))
            for h in own[:15]:
                say("     %s ...%s..." % ("FAIL" if fails else "    ", h))
            if fails:
                bad += len(own)
            for h in negated:
                say("     NOTE under a negation ...%s..." % h)
            if apart:
                say("     left out: " + "; ".join("%s %d" % kv for kv in sorted(apart.items())))

    # (n) version numbers in the visible text
    say("\n(n) version numbers in the visible text")
    n_v = 0
    for s0, _e0, line in lines:
        for m in re.finditer(r"\bv\d+\.\d+", line):
            if place_m(pg.stack_at(s0 + m.start()), line, m.start()) == "appxC":
                continue
            say("FAIL a version number:", line[max(0, m.start() - 40):m.end() + 40])
            n_v += 1
    bad += n_v
    say("version numbers outside Appendix C: %d" % n_v)

    # (o) W1 never marked proved
    say("\n(o) W1 is marked as to come")
    for m in re.finditer(r"curvature_read_by_waves</code>(.{0,160})", page, flags=re.S):
        if "PROVED" in m.group(1):
            say("FAIL a PROVED pill follows W1's name")
            bad += 1
    say("W1 named %d times; TO COME pills on the page: %d" % (page.count("curvature_read_by_waves"),
                                                             page.count('class="pill open">TO COME')))

    # (f) word counts
    say("\n(f) word counts (reported)")
    say("visible words: %d; Appendix C: %d" % (len(words(pg.text)),
                                               len(words(pg.text_where(lambda e: e.id == "appxC")))))
    for k in range(1, 6):
        n2 = len(words(pg.text_where(lambda e, k=k: e.id == "p2-%d" % k)))
        n3 = len(words(pg.text_where(lambda e, k=k: e.id == "p3-%d" % k)))
        say("point %d: 2.%d %d + 3.%d %d words" % (k, k, n2, k, n3))
    say("\nPROBLEMS", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
