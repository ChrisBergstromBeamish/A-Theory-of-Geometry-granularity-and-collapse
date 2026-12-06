# check.py: the checks a program can make on hk-verification.html. Read only (it writes its own output to
# ..\reviews\BUILD-hk-verification_work\CHECKS_check.txt). Adapted from TR\docs\particle-z\tools\check.py by
# BUILD-hk-verification, 6 December 2026; no source is changed. Changes: the page and output names; two entries
# E1, E2 with this page's five labels; eleven points; no hypotheses tables (the page states no mathematics);
# public Lean links to lean-proofs at gr-site-v2.26.0; (m) leaves out, and reports apart, the words the build
# copies from other files into Appendix C (span.cp, ul.blocks, q.src) and the objectors' words (p.obj); (n) no
# local path.
#   (a) every public Lean link (class "ll"): the line named by #L, read in the local clone of lean-proofs (its HEAD
#       is the tag gr-site-v2.26.0), declares the theorem the link names;
#   (b) every link to a file of the index repository (class "wc"): the file exists;
#   (c) placeholders: no "{{" and no unfilled insert left;
#   (d) ids unique; every in-page link resolves; every SVG reference resolves; the required ids exist; every
#       local link resolves;
#   (e) E1, E2: each a <div class="e" id="Ek"> with the five labelled parts in order, part 1 labelled IMPORT,
#       part 3 holding a link or a Lean name;
#   (f) word counts, reported;
#   (g) no worked example and no toy calculation on the page (G8: W = T = 0);
#   (l) no message number ("msg_" and digits) anywhere in the page, visible or not;
#   (m) the words of the brief (BUILD_WAVE_1_MESSAGE, hard limits) and of the model's list, in our own sentences;
#   (n) no local path (a drive letter, a home folder, the Desktop) anywhere in the page.
# Prints PROBLEMS n and exits 1 when n > 0.
# Run: python -I -B -X utf8 check.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from pagetext import Page, words  # noqa: E402

PAGE = os.path.join(ART, "hk-verification.html")
OUTFILE = os.path.join(ART, "reviews", "BUILD-hk-verification_work", "CHECKS_check.txt")
LP = r"SITES\lean-proofs"
LP_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/gr-site-v2.26.0/"
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class|namespace)\s+([^\s:({\[]+)")
LABELS = ["1. The premise of established physics", "2. This page says", "3. The mathematics that carries it",
          "4. Why the burden is on the premise", "5. What would decide"]
NE = 2
NP = 11
REQUIRED_IDS = (["claim", "header", "against", "contents", "s1", "s2", "s3", "s4", "s5", "s6", "s7",
                 "appxA", "appxB", "appxC", "fig1", "fig2", "fig3", "card-p1", "s5-1", "s5-2", "s5-3"]
                + ["p2-%d" % k for k in range(1, NP + 1)] + ["p3-%d" % k for k in range(1, NP + 1)]
                + ["E%d" % k for k in range(1, NE + 1)] + ["s7-%d" % k for k in range(1, 8)]
                + ["appxC-%d" % k for k in range(1, 7)])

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
    ("stored, released, release", r"\bstored\b|\breleas\w*", True),
    ("Born rule, square rule", r"\bBorn\b", True),
    ("orthogonal (of spaces)", r"\borthogonal", True),
    ("speed of light as c (reported)", r"(?<![A-Za-z_.])c[²⁴]|/c\b", False),
    ("hedges (reported)", r"\b(?:perhaps|might|may be|seems?|arguably|presumably|likely|roughly)\b", False),
    ("agrees, reduces to, matches, confirms (reported)", r"\b(?:agrees?|reduces? to|match(?:es)?|confirms?)\b", False),
]


def place_m(stack, line, rel):
    for e in stack:
        if e.tag == "p" and "obj" in e.cls:
            return "the objectors' words (p.obj)"
        if e.tag == "code":
            return "code (Lean names, file names)"
        if e.tag == "q" and "src" in e.cls:
            return "a source's quoted words (q.src)"
        if e.tag == "span" and "cp" in e.cls:
            return "a file's words copied into Appendix C (span.cp)"
        if e.tag == "ul" and "blocks" in e.cls:
            return "the pages' own headings and the register's own lines (ul.blocks)"
    if "The author (" in line[:rel]:
        return "the author's quoted words"
    return None


def main():
    page = read(PAGE)
    pg = Page(page)
    bad = 0
    say("check.py on", os.path.basename(PAGE))

    say("\n(a) public Lean links")
    links = re.findall(r'<a class="ll" href="([^"]+)"[^>]*>(.*?)</a>', page, flags=re.S)
    seen = set()
    for href, inner in links:
        if not href.startswith(LP_URL):
            bad += 1
            say("FAIL link not to lean-proofs at gr-site-v2.26.0:", href)
            continue
        m = re.match(re.escape(LP_URL) + r"(.+?)#L(\d+)$", href)
        if not m:
            bad += 1
            say("FAIL no line in", href)
            continue
        rel, ln = m.group(1), int(m.group(2))
        lines = read(os.path.join(LP, rel.replace("/", os.sep))).split("\n")
        d = DECL.match(lines[ln - 1]) if ln <= len(lines) else None
        text = re.sub(r"<[^>]+>", "", inner).strip()
        if not d or d.group(2) != text:
            bad += 1
            say("FAIL %s#L%d does not declare %s" % (rel, ln, text))
        seen.add(href)
    say("public Lean links: %d; %d different" % (len(links), len(seen)))

    say("\n(b) index-repository links")
    wcs = re.findall(r'<a class="wc" href="([^"#]+)(?:#[^"]*)?"', page)
    for h in wcs:
        if not os.path.exists(os.path.normpath(os.path.join(ART, h))):
            bad += 1
            say("FAIL file not found:", h)
    say("index-repository links: %d, files: %d" % (len(wcs), len(set(wcs))))

    say("\n(c) placeholders")
    for m in re.finditer(r"\{\{", page):
        bad += 1
        say("FAIL placeholder left: ...%s..." % page[max(0, m.start() - 40): m.end() + 40])
    for m in re.finditer(r"<!--(?:FIG|DATA)[^>]*-->", page):
        bad += 1
        say("FAIL insert left:", m.group(0))
    say("placeholders left: %d" % len(re.findall(r"\{\{", page)))

    say("\n(d) ids and links")
    ids = re.findall(r'\sid="([^"]+)"', page)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    for d_ in dup:
        bad += 1
        say("FAIL duplicate id:", d_)
    idset = set(ids)
    inpage = re.findall(r'href="#([^"]+)"', page)
    for h in inpage:
        if h not in idset:
            bad += 1
            say("FAIL in-page link to a missing id:", h)
    for marker in re.findall(r"url\(#([^)]+)\)", page):
        if marker not in idset:
            bad += 1
            say("FAIL an SVG reference to a missing id:", marker)
    missing = [r for r in REQUIRED_IDS if r not in idset]
    for r in missing:
        bad += 1
        say("FAIL the id %s is not on the page" % r)
    say("ids: %d, unique: %s; in-page links: %d; required ids present: %s"
        % (len(ids), "yes" if not dup else "no", len(inpage), "all" if not missing else "not all"))
    nloc = 0
    for h in re.findall(r'href="([^"]+)"', page):
        if h.startswith(("http://", "https://", "mailto:", "#")):
            continue
        nloc += 1
        f = h.split("#")[0]
        if not os.path.exists(os.path.normpath(os.path.join(ART, f))):
            bad += 1
            say("FAIL local link to a missing file:", h)
    say("local links: %d" % nloc)

    say("\n(e) the entries E1 to E%d" % NE)
    entries = re.findall(r'<div class="e" id="(E\d+)">', page)
    if entries != ["E%d" % k for k in range(1, NE + 1)]:
        bad += 1
        say("FAIL the entries are %s" % (entries,))
    for eid in entries:
        m = re.search(r'<div class="e" id="%s">(.*?)</dl>\s*</div>' % eid, page, flags=re.S)
        body = m.group(1) if m else ""
        dts = [re.sub(r"<[^>]+>", "", t).strip() for t in re.findall(r"<dt>(.*?)</dt>", body, flags=re.S)]
        if dts != LABELS:
            bad += 1
            say("FAIL", eid, "parts:", dts)
        dds = re.findall(r"<dd>(.*?)</dd>", body, flags=re.S)
        if len(dds) < 3 or not re.search(r'<a |<code>', dds[2]):
            if eid == "E1":
                bad += 1
                say("FAIL", eid, "part 3 names no carrier")
            else:
                say("note", eid, "part 3 names no Lean (the page's own mathematics: none)")
        if not dds or "IMPORT" not in dds[0]:
            bad += 1
            say("FAIL", eid, "part 1 is not labelled IMPORT")
    say("entries:", ", ".join(entries))

    say("\n(f) word counts (reported)")
    a, b = page.find('id="claim"'), page.find('id="header"')
    say("claim box: %d words" % len(words(Page(page[a:b]).text)))
    s2 = page.find('<section id="s2">')
    ax = page.find('<section id="appxC"')
    say("Sections 1 to 7 and Appendices A, B: %d words" % len(words(Page(page[page.find('<section id="s1">'):ax]).text)))
    say("Appendix C (generated): %d words" % len(words(Page(page[ax:]).text)))
    say("the whole page: %d visible words" % len(words(pg.text)))
    _ = s2

    say("\n(g) worked examples and toy calculations")
    n_we = len(re.findall(r'class="(?:we|toy)"', page))
    if n_we:
        bad += n_we
        say("FAIL a worked example or toy box on a page that carries none")
    say("worked examples and toy calculations: %d" % n_we)

    say("\n(l) message numbers")
    msgs = list(re.finditer(r"msg_?\d", page))
    for m in msgs:
        bad += 1
        say("FAIL message number: ...%s..." % page[max(0, m.start() - 50): m.end() + 50])
    say("message numbers in the page: %d" % len(msgs))

    say("\n(n) local paths")
    lp = list(re.finditer(r"(?<![A-Za-z])[A-Za-z]:[\\/]|\\Users\\|/Users/|user|Desktop|Claude Code Handoff|"
                          r"theory_repo|GR-Dec", page))
    for m in lp:
        bad += 1
        say("FAIL local path: ...%s..." % page[max(0, m.start() - 50): m.end() + 50])
    say("local paths in the page: %d" % len(lp))

    say("\n(m) words in our own sentences")
    lines = pg.lines()
    for name, pat, fails in WORDS_M:
        flags = 0 if name.startswith("speed of light") or name.startswith("Codex") else re.I
        own, exempt, negated = [], {}, []
        for s0, _e0, line in lines:
            for m in re.finditer(pat, line, flags=flags):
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
    say("\nPROBLEMS", bad)
    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
