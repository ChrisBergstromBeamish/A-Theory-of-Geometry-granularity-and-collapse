# check.py: the checks a program can make on lib-physics-proofs.html. Read only (it writes its own output to
# ..\reviews\BUILD-lib-physics-proofs_work\CHECKS_check.txt). Adapted from TR\docs\particle-higgs\tools\check.py
# (itself from particle-electron's, quark-up's, force-gravity-overlap's and GR-Dec 3\doc3\tools\check.py) by
# BUILD-lib-physics-proofs, 6 December 2026; no source is changed. Changes: the page and output names; the
# links are to two public repositories at the tag gr-site-v2.26.0, read with git from the local clones (never
# the working tree); no entries E1 to E6 and no hypotheses tables (this entry states no physics); (e) is now the
# index's numbers against the reading; in (m) "release" (of a repository) is reported, not failed, and "stored"
# still fails; (n) no private path.
#   (a) every Lean line link (class "ll"): the file exists at the tag and the line named by #L declares the
#       theorem the link names; every Lean file link (class "lf") and page link (class "pp"): the file exists
#       at the tag;
#   (b) every link to a file of the index repository (class "wc"): the file exists;
#   (c) placeholders: no "{{" left;
#   (d) ids unique; every in-page link resolves; the required ids exist; every local link resolves;
#   (e) the index table, the owed tables and the "Lean proof to come" table against the reading;
#   (f) word counts, reported;
#   (g) no worked example and no toy calculation (W = T = 0);
#   (l) no message number ("msg_" and digits) anywhere in the page;
#   (m) the words of the brief and of COMMON_RULES in our own sentences (left out and reported apart: code,
#       the author's quoted words after "The author (" on the line, blockquotes of the author or of a file,
#       <style>, SVG <title> and <desc>);
#   (n) no private path or user name.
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
from pagetext import Page, words, element_by_id  # noqa: E402

PAGE = os.path.join(ART, "lib-physics-proofs.html")
READING = os.path.join(ART, "reviews", "BUILD-lib-physics-proofs_INDEX_READING.json")
OUTFILE = os.path.join(ART, "reviews", "BUILD-lib-physics-proofs_work", "CHECKS_check.txt")
GH = r"SITES"
TAG = "gr-site-v2.26.0"
REPOS = {"lean-proofs": os.path.join(GH, "lean-proofs"), "physics-proofs": os.path.join(GH, "physics-proofs")}
URL = re.compile(r"https://github\.com/ChrisBergstromBeamish/(lean-proofs|physics-proofs)/blob/([^/]+)/(.+)")
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class|namespace)\s+([^\s:({\[]+)")
REQUIRED_IDS = (["worktitle", "state", "claim", "header", "contents", "against", "s1", "s2", "s3", "s4", "s5", "s6",
                 "s7", "appxA", "appxB", "fig1", "fig2", "fig3", "card-pp1", "t-pages", "t-tocome", "t-owed-proofs",
                 "t-owed-gemini", "t-six", "s5-1", "s5-2", "s5-3", "q-readme"]
                + ["p2-%d" % k for k in range(1, 6)] + ["p3-%d" % k for k in range(1, 6)]
                + ["a%d" % k for k in range(1, 9)] + ["s7-%d" % k for k in range(1, 8)]
                + ["kp%d" % k for k in range(1, 10)])
OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def at_tag(repo, tag, path):
    r = subprocess.run(["git", "-C", REPOS[repo], "-c", "core.longpaths=true", "show", "%s:%s" % (tag, path)],
                       capture_output=True, encoding="utf-8", errors="replace")
    return r.stdout if r.returncode == 0 else None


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
    ("stored (energy)", r"\bstored\b", True),
    ("release (of a repository; reported)", r"\breleas\w*", False),
    ("Born rule, square rule", r"\bBorn\b", True),
    ("orthogonal (of spaces)", r"\borthogonal", True),
    ("hedges (reported)", r"\b(?:perhaps|might|may be|seems?|arguably|presumably|likely|roughly)\b", False),
    ("agrees, reduces to, matches, confirms (reported)", r"\b(?:agrees?|reduces? to|match(?:es)?|confirms?)\b", False),
]


def place_m(stack, line, rel):
    for e in stack:
        if e.tag == "code":
            return "code (Lean names, file names)"
        if e.tag == "blockquote":
            return "a quotation (the author's or a file's)"
    if "The author (" in line[:rel]:
        return "the author's quoted words"
    return None


def main():
    page = read(PAGE)
    pg = Page(page)
    reading = json.load(open(READING, encoding="utf-8"))
    bad = 0
    say("check.py on", os.path.basename(PAGE))

    say("\n(a) public links")
    n_ll = n_lf = n_pp = 0
    cache = {}
    for cls, href, inner in re.findall(r'<a class="(ll|lf|pp)" href="([^"]+)">(.*?)</a>', page, flags=re.S):
        href = html.unescape(href)
        text = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        m = URL.fullmatch(href)
        if not m or m.group(2) != TAG:
            say("FAIL a public link not at the tag:", href)
            bad += 1
            continue
        repo, path, _, frag = m.group(1), m.group(3).partition("#")[0], None, href.partition("#")[2]
        if (cls in ("ll", "lf")) != (repo == "lean-proofs"):
            say("FAIL class %s links %s" % (cls, href))
            bad += 1
        key = (repo, path)
        if key not in cache:
            cache[key] = at_tag(repo, TAG, path)
        body = cache[key]
        if body is None:
            say("FAIL not in %s at %s: %s" % (repo, TAG, path))
            bad += 1
            continue
        if cls == "ll":
            n_ll += 1
            lm = re.fullmatch(r"L(\d+)", frag)
            lines = body.replace("\r", "").split("\n")
            d = DECL.match(lines[int(lm.group(1)) - 1]) if lm and 0 < int(lm.group(1)) <= len(lines) else None
            if not d or d.group(2).split(".")[-1] != text.split(".")[-1]:
                say("FAIL %s#%s does not declare %s" % (path, frag, text))
                bad += 1
        elif cls == "lf":
            n_lf += 1
        else:
            n_pp += 1
    say("Lean line links %d; Lean file links %d; page links %d; files read at the tag %d" % (n_ll, n_lf, n_pp, len(cache)))

    say("\n(b) index-repository links")
    wcs = re.findall(r'<a class="wc" href="([^"]+)">', page)
    for href in wcs:
        path = os.path.normpath(os.path.join(ART, urllib.parse.unquote(html.unescape(href)).replace("/", os.sep)))
        if not os.path.isfile(path):
            say("FAIL file not found:", href)
            bad += 1
    say("index-repository links: %d, files: %d" % (len(wcs), len(set(wcs))))

    say("\n(c) placeholders")
    left = re.findall(r"\{\{[^}]*\}\}", page)
    for x in left:
        say("FAIL placeholder left:", x)
    bad += len(left)
    say("placeholders left: %d" % len(left))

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
    say("ids: %d, unique: %s; in-page links: %d; required ids present: %s; local links: %d"
        % (len(ids), not dup, n_in, all(r in idset for r in REQUIRED_IDS), nloc))

    say("\n(e) the index against the reading")
    tp = element_by_id(page, "t-pages") or ""
    rows = re.findall(r"<tr><td class=\"n\">\d+</td>", tp)
    pills = re.findall(r'<span class="pill \w+">(\w+)</span>', tp)
    want = reading["pages_by_state"]
    got = {s: pills.count(s) for s in want}
    if len(rows) != reading["pages"] or got != want:
        say("FAIL the pages table: %d rows, %s; the reading: %d, %s" % (len(rows), got, reading["pages"], want))
        bad += 1
    owed = sum(len(re.findall(r'<a class="lf"', element_by_id(page, t) or "")) for t in ("t-owed-proofs", "t-owed-gemini"))
    if owed != reading["lean_files_without_a_page"]:
        say("FAIL owed tables hold %d files; the reading %d" % (owed, reading["lean_files_without_a_page"]))
        bad += 1
    tc = element_by_id(page, "t-tocome") or ""
    tcs = sum(int(x) for x in re.findall(r'<td class="n">(\d+)</td>', tc))
    if tcs != reading["lean_proof_to_come"]["links"] or "MISSING" in tc:
        say("FAIL the to-come table sums to %d; the reading %d" % (tcs, reading["lean_proof_to_come"]["links"]))
        bad += 1
    six = element_by_id(page, "t-six") or ""
    if len(re.findall(r'<a class="ll"', six)) != len(reading["six"]):
        say("FAIL the table of the six")
        bad += 1
    say("pages %d %s; owed files %d; to-come links %d; six %d" % (len(rows), got, owed, tcs, len(reading["six"])))

    say("\n(f) word counts (reported)")
    a, b = page.index('<div class="claim"'), page.index('<dl class="dep"')
    say("claim box: %d words" % len(words(Page(page[a:b]).text)))
    for k in range(1, 6):
        n2 = len(words(pg.text_where(lambda e, k=k: e.id == "p2-%d" % k)))
        n3 = len(words(pg.text_where(lambda e, k=k: e.id == "p3-%d" % k)))
        say("point %d: 2.%d %d + 3.%d %d words" % (k, k, n2, k, n3))
    say("the whole page: %d visible words" % len(words(pg.text)))

    say("\n(g) worked examples and toy calculations")
    boxes = re.findall(r'<div class="(we|toy)"', page)
    if boxes:
        say("FAIL a worked example or toy box on a page with W = T = 0:", boxes)
        bad += len(boxes)
    say("boxes: %d" % len(boxes))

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
            for m in re.finditer(pat, line, flags=re.I):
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
            for h in own[:12]:
                say("     %s ...%s..." % ("FAIL" if fails else "    ", h))
            if fails:
                bad += len(own)
            for h in negated:
                say("     NOTE negated ...%s..." % h)
            if exempt:
                say("     left out: " + "; ".join("%s %d" % (k, v) for k, v in sorted(exempt.items())))

    say("\n(n) private details")
    priv = re.findall(r"C:\\Users|C:/Users|/c/Users|user|Desktop", page)
    for p in priv:
        say("FAIL private detail:", p)
    bad += len(priv)
    say("private details: %d" % len(priv))

    say("\nPROBLEMS", bad)
    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
