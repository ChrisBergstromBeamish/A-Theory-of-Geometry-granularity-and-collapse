# check.py: the checks a program can make on hk-testing.html. Read only (it writes its own output to
# ..\reviews\BUILD-hk-testing_work\CHECKS_check.txt). Written by BUILD-hk-testing, 6 December 2026, after the
# pattern of TR\docs\particle-higgs\tools\check.py (itself from GR-Dec 3\doc3\tools\check.py); no source is changed.
# The page holds no Lean, so the model's checks of Lean cards and blocks of hypotheses are left out. Checks:
#   (a) every public Lean link (class "ll"): the file at the tag named in the link, read with `git show` in the
#       local clone of lean-proofs, holds at the linked line the declaration the link names;
#   (b) every link to a file of the index repository (class "wc"): the file exists;
#   (c) placeholders: no "{{" and no "<!--FIG" left;
#   (d) ids unique; every in-page link resolves; the required ids exist;
#   (e) the published texts: each blockquote.pub on the page equals, as text, the part of the published page
#       "The AI Reviews" it copies (the three paragraphs; the five items), character for character after runs of
#       white space are read as one; each span.pub is found in the published page's text;
#   (f) the requirements: every number R1 to R25 is named on the page (alone or inside a range "Rm to Rn"), and
#       no requirement's own sentence (the first ten words of each row of T.2 of lib-requirements' SPEC) is on it;
#   (g) the table of roles holds the steps P0 to P11 of the step table, in order;
#   (h) word counts, reported;
#   (l) no message number ("msg_" and digits) anywhere in the page; no local path or private detail;
#   (m) the words of the brief (BUILD_WAVE_1_MESSAGE, hard limits), COMMON_RULES and WORDS.md ("On a page, never")
#       in our own sentences. Left out and reported apart: code; the objectors' words (p.obj); the published page's
#       words (blockquote.pub, span.pub); the author's quoted words (after "The author (" on the line, either case);
#       text inside curly quotation marks (someone's words); <style>, SVG <title> and <desc>. "Codex" is allowed only
#       inside the parts that show the published debate (div.debate), B16's default. "pull" is reported, not failed,
#       on a line that does not speak of gravity (the page's subject is the pull toward textbook physics).
# Prints PROBLEMS n and exits 1 when n > 0.
# Run: python -I -B -X utf8 check.py
import html
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(ART))
GR = os.path.dirname(TR)
sys.path.insert(0, HERE)
from pagetext import Page, words, norm  # noqa: E402

PAGE = os.path.join(ART, "hk-testing.html")
OUTFILE = os.path.join(ART, "reviews", "BUILD-hk-testing_work", "CHECKS_check.txt")
PUB = os.path.join(GR, "AI-reviews", "index.html")
REQ_SPEC = os.path.join(TR, "docs", "lib-requirements", "SPEC.md")
STEPS = os.path.join(TR, "specs", "THEORY_STEP_BRIEFS.md")
LEAN_CLONE = r"SITES\lean-proofs"
LEAN_PREFIX = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/"
REQUIRED_IDS = (["claim", "header", "against", "contents", "s1", "s2", "s3", "s4", "s5", "s6", "s7",
                 "appxA", "appxB", "fig1", "fig2", "fig3", "roles", "waits"]
                + ["p2-%d" % k for k in range(1, 10)] + ["p3-%d" % k for k in range(1, 10)]
                + ["s7-%d" % k for k in range(1, 5)] + ["A%d" % k for k in range(1, 8)])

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
    ("builder, agent, reviewer, session", r"\bbuilders?\b|\bagents?\b|\breviewers?\b|\bsession", True),
    ("Codex (outside the debate)", r"Codex", True),
    ("verdict words", r"\b(?:wrong|incorrect|refut\w*|disprov\w*|contradict\w*|unphysical|falsified|impossible)\b", True),
    ("approximation words", APPROX_PAT, True),
    ("arrives, travels, late, spreads (a change)", r"\barriv(?:e|es|ed|ing)\b|\btravel\w*|\blate\b|\bspreads\b|\bspreading\b", True),
    ("stored, released", r"\bstored\b|\breleas\w*", True),
    ("Born rule, square rule", r"\bBorn\b", True),
    ("orthogonal (of spaces)", r"\borthogonal", True),
    ("pull (reported; failed only beside gravity)", r"\bpull", None),
    ("hedges (reported)", r"\b(?:perhaps|might|may be|seems?|arguably|presumably|likely|roughly)\b", False),
    ("agrees, reduces to, matches, confirms (reported)", r"\b(?:agrees?|reduces? to|match(?:es)?|confirms?)\b", False),
]


def in_curly(line, rel):
    """True when position rel of the line lies inside curly quotation marks (someone's words)."""
    depth = 0
    for ch in line[:rel]:
        if ch == "\u201c":
            depth += 1
        elif ch == "\u201d" and depth:
            depth -= 1
    return depth > 0


def place_m(stack, line, rel, name):
    for e in stack:
        if e.tag == "p" and "obj" in e.cls:
            return "the objectors' words (p.obj)"
        if e.tag == "code":
            return "code"
        if "pub" in e.cls:
            return "the published page's words (.pub)"
    if name.startswith("Codex") and any("debate" in e.cls for e in stack):
        return "the published debate (div.debate)"
    if re.search(r"the author \(", line[:rel], flags=re.I):
        return "the author's quoted words"
    if in_curly(line, rel):
        return "inside quotation marks"
    return None


def git_show(tag, path):
    r = subprocess.run(["git", "-C", LEAN_CLONE, "show", "%s:%s" % (tag, path)], capture_output=True, text=True,
                       encoding="utf-8")
    return r.stdout if r.returncode == 0 else None


def pub_text(fragment_html):
    return norm(html.unescape(re.sub(r"<[^>]+>", " ", fragment_html)))


def main():
    page = read(PAGE)
    pg = Page(page)
    bad = 0

    say("(a) public Lean links")
    for m in re.finditer(r'<a class="ll" href="([^"]+)"><code>([^<]+)</code></a>', page):
        url, name = m.group(1), m.group(2)
        mm = re.match(re.escape(LEAN_PREFIX) + r"([^/]+)/(.+)#L(\d+)$", url)
        if not mm:
            say("FAIL link not understood", url)
            bad += 1
            continue
        tag, path, line = mm.group(1), mm.group(2), int(mm.group(3))
        src = git_show(tag, path)
        ok = src is not None and line <= len(src.splitlines()) and re.match(
            r"^(?:theorem|lemma|def)\s+%s\b" % re.escape(name), src.splitlines()[line - 1])
        say("%s %s at %s:%s line %d" % ("ok  " if ok else "FAIL", name, tag, path, line))
        bad += 0 if ok else 1

    say("\n(b) links to files of the index repository")
    for href in re.findall(r'<a class="wc" href="([^"]+)"', page):
        p = os.path.normpath(os.path.join(ART, html.unescape(href)))
        ok = os.path.exists(p)
        say("%s %s" % ("ok  " if ok else "FAIL", href))
        bad += 0 if ok else 1

    say("\n(c) placeholders")
    left = re.findall(r"\{\{|<!--FIG", page)
    say("left: %d" % len(left))
    bad += len(left)

    say("\n(d) ids and in-page links")
    ids = re.findall(r'\bid="([^"]+)"', page)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    for i in dup:
        say("FAIL duplicate id", i)
    bad += len(dup)
    idset = set(ids)
    for h in re.findall(r'href="#([^"]+)"', page):
        if h not in idset:
            say("FAIL in-page link to a missing id: #" + h)
            bad += 1
    for i in REQUIRED_IDS:
        if i not in idset:
            say("FAIL required id missing:", i)
            bad += 1
    say("ids %d, in-page links %d, required %d" % (len(ids), len(re.findall(r'href="#', page)), len(REQUIRED_IDS)))

    say("\n(e) the published texts")
    pub = read(PUB)

    def sect(heading):
        i = pub.index("<h2>%s</h2>" % heading) + len("<h2>%s</h2>" % heading)
        return pub[i:pub.index("<h2>", i)]
    want = [pub_text(sect("Why an AI assistant has trouble with these documents")),
            pub_text(sect("How a review here works"))]
    got = []
    for m in re.finditer(r'<blockquote class="pub">(.*?)</blockquote>', page, flags=re.S):
        inner = re.sub(r'<span class="who">.*?</span>', "", m.group(1), flags=re.S)
        got.append(pub_text(inner))
    if len(got) != 2:
        say("FAIL expected two blockquotes of the published page, found %d" % len(got))
        bad += 1
    for k, (w, g) in enumerate(zip(want, got), 1):
        ok = w == g
        say("%s blockquote %d: %d characters%s" % ("ok  " if ok else "FAIL", k, len(g),
                                                    "" if ok else " (differs from the published text)"))
        bad += 0 if ok else 1
    pubtxt = pub_text(pub)
    for m in re.finditer(r'<span class="pub">(.*?)</span>', page, flags=re.S):
        q = pub_text(m.group(1)).strip("\u201c\u201d")
        ok = q in pubtxt
        say("%s span.pub: %s" % ("ok  " if ok else "FAIL", q[:80]))
        bad += 0 if ok else 1

    say("\n(f) the requirements: named by number, stated nowhere")
    text = pg.text
    named = set()
    for a, b in re.findall(r"\bR(\d+) to R(\d+)\b", text):
        named.update(range(int(a), int(b) + 1))
    named.update(int(n) for n in re.findall(r"\bR(\d+)\b", text))
    missing = [k for k in range(1, 26) if k not in named]
    say("named: %d of 25%s" % (len(set(range(1, 26)) & named), (" ; FAIL missing " + str(missing)) if missing else ""))
    bad += len(missing)
    spec = read(REQ_SPEC)
    ntext = norm(text).lower()
    stated = 0
    for rid, req in re.findall(r"^\| (R\d+) \| (.+?) \| ", spec, flags=re.M):
        req = re.sub(r"\*\*|`", "", req)
        first = " ".join(req.split()[:10]).lower()
        if first and first in ntext:
            say("FAIL the page states %s: %s" % (rid, first))
            stated += 1
    say("requirement sentences found on the page: %d" % stated)
    bad += stated

    say("\n(g) the table of roles against the step table")
    steps = re.findall(r"^\| (P\d+) \| ", read(STEPS), flags=re.M)
    m = re.search(r'<table id="roles">(.*?)</table>', page, flags=re.S)
    rows = re.findall(r"<tr><td>(P\d+)</td>", m.group(1)) if m else []
    ok = rows == steps and len(rows) == 12
    say("%s roles %s; step table %s" % ("ok  " if ok else "FAIL", rows, steps))
    bad += 0 if ok else 1

    say("\n(h) words")
    main_txt = pg.text_where(lambda e: e.tag == "main")
    say("visible words in <main>: %d" % len(words(main_txt)))
    for sid in ("s1", "s2", "s3", "s5", "s6", "s7", "appxA", "appxB"):
        say("  %s: %d" % (sid, len(words(pg.text_where(lambda e, s=sid: e.id == s)))))

    say("\n(l) message numbers, local paths, private details")
    for pat, what in [(r"msg_\d+", "message number"), (r"(?i)c:[\\/]+users", "local path"), (r"(?i)\buser\b", "user name"),
                      (r"(?i)file:///", "local file link"), (r"(?i)[a-z0-9._+-]+@[a-z0-9-]+\.[a-z.]+", "address")]:
        hits = re.findall(pat, page)
        if hits:
            say("FAIL %s: %d" % (what, len(hits)))
            bad += len(hits)
    say("done")

    say("\n(m) words in our own sentences")
    lines = pg.lines()
    for name, pat, fails in WORDS_M:
        flags = 0 if name.startswith("Codex") else re.I
        own, exempt, negated = [], {}, []
        for s0, _e0, line in lines:
            for m in re.finditer(pat, line, flags=flags):
                rel = m.start()
                where = place_m(pg.stack_at(s0 + rel), line, rel, name)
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
        f = fails
        if fails is None:  # pull: fail only on a line that speaks of gravity
            f = any(re.search(r"gravit", h, flags=re.I) for h in own)
        if own or negated or exempt:
            say("%s %s: %d in our own sentences" % ("WORD" if (own and f) else "word", name, len(own)))
            for h in own[:15]:
                say("     %s ...%s..." % ("FAIL" if f else "    ", h))
            if f:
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
