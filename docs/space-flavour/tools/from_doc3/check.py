# check.py: checks of the assembled Document 3, "The Two Circumstances in Which Einstein's Definition of Conservation Holds",
# that a program can make. Read only (it writes its own output to doc3\CHECKS_check.txt).
# Adapted from doc6\tools\check.py (3 December 2026); doc6 is not changed. The checks, as the
# specification's D.3 item 2 and the brief of DOC-3-TOOLS list them:
#   (a) every link to the Lean library (class "ll"): the line named by #L, read in the local clone of
#       the public repository (what the link opens), holds a declaration whose name is the link's
#       text (a card's link "file, line n" only needs a declaration there);
#   (b) the pending links (class "ph pend", "Lean proof being written"; class "ph pc", "Lean proof to
#       come"): each to a file under Proofs/General/, with no status word within 60 characters after
#       it; all listed with their names;
#   (c) placeholders: no "{{" and no unfilled insert left; the only links to work to come are the
#       stubs "ph5", the pending links "ph pend" and "ph pc", and "ph" from {{D:key}} (to an address
#       of project\stubs.json); the stubs' numbers are 1 to N with none missing; no status word
#       directly after a "ph5" or a "ph";
#   (d) ids unique; every in-page link resolves; the ids p3-1 to p3-6, E1, E2, E3, appxA to appxD
#       exist; every link to a local file is listed (a file not built yet, or a counterexample page
#       without the id, is reported, not failed; an existing other file without the id fails);
#   (e) E1 to E3: each a <div class="e" id="Ek"> with the five labelled parts in order, part 1
#       labelled IMPORT, part 3 holding a link;
#   (f) word counts, reported, never a failure: each result (div#p2-k with div#p3-k; goal about
#       1,000), the claim box with the header (from <div class="claim" to <h2 class="dep"; goal about
#       1,600), the whole page, and each counterexample page that exists (goal 1,350 to 1,450);
#   (g) every sentence that holds "solution" or "Lösung", with the id of its nearest element that has
#       one; it fails outside: the claim box, #p2-5, #p3-5, #cs5, #appxA, #appxB, #appxD, the dd of
#       "1. The premise of general relativity", the author's quoted words, .objs, #fig1, #i-objects,
#       #d-objects, the items #nu-...; his printed lines (span.pr: the specification's D.3 (g)
#       allows quotations); and the title of result 3.5 that build.py writes (#s4-list-35 in
#       Section 4's list, #cg-35 in Appendix C). Two places are reported as NOTE, not failed, because their text is
#       copied by program and is not a sentence of ours: Appendix C (the Lean's own text) and the
#       table of 3.4 (table.t34, the exhibit's cells);
#   (h) the three object sentences (doc3\tools\object_sentences.txt, one per line, written by the
#       builder) word for word in the page's visible text; for each counterexample page that exists,
#       whether page n holds sentence n (NOTE);
#   (i) no toy box on Document 3; for each counterexample page that exists, its boxes headed
#       "WORKED EXAMPLE · TOY CALCULATION (not load bearing)" and whether each opens with the gate's
#       sentence (NOTE);
#   (j) no roadmap box on Document 3; for each counterexample page that exists, its roadmap boxes and
#       whether the next sentence is "This thought experiment sets the order of the steps." (NOTE);
#   (k) every div.blk#p3-k (k = 1 to 6) holds a table whose class holds "hyp" and whose header row
#       holds "Hypothesis", "Label", "With it", "Without it";
#   (l) no message number ("msg_" and digits) anywhere in the page, visible or not;
#   (m) the words of the specification's D.5 in our own sentences (Document 6's list without its
#       check 7, with ledger, shape, light cone, tune, the approximation words, the verdict words and
#       "arrives", "travels", "spreads", "comes late"). Left out, and reported apart: Appendix C,
#       Appendix D, his printed lines (span.pr), the objectors' words (p.obj, and Appendix A's quoted
#       titles, as Document 6 did), the subtitle (p.sub, the author's agreed sentence), the author's
#       quoted words (after "The author (" on the line), code (Lean names), <style>, SVG <title> and
#       <desc>. Two readings of this program, each reported where it applies: an approximation word
#       with a negation just before it in its sentence ("no approximation", "without approximation",
#       "No step here uses an approximation") is reported as NOTE, not failed, because it says that
#       none is used (set NEGATED_APPROX_OK = False to fail it); "clocks agree" is reported, not failed
#       (Document 6 failed it under "far away"; on Document 3 it may state where the clocks agree
#       exactly). A third reading (D3-FINISH, 4 December 2026): a verdict word with a negation before it in its
#       sentence ("Nothing here shows his equations wrong as mathematics.") is reported as NOTE, not
#       failed (set NEGATED_VERDICT_OK = False to fail it).
# Prints PROBLEMS n and exits 1 when n > 0.
# Run: python -I -B -X utf8 check.py
import hashlib
import html
import json
import os
import re
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
ROOT = os.path.dirname(ART)
sys.path.insert(0, HERE)
from pagetext import Page, nearest_id, words, norm, element_by_id, element_html  # noqa: E402

PAGE = os.path.join(ROOT, "Document_3_The_Two_Circumstances_in_Which_Einsteins_Definition_of_Conservation_Holds.html")
OUTFILE = os.path.join(ART, "CHECKS_check.txt")
CE_FILES = {1: "Document_3_Counterexample_1_A_Force_Between_Places.html",
            2: "Document_3_Counterexample_2_Relative_Motion.html",
            3: "Document_3_Counterexample_3_A_Change_During_the_Time_Light_Takes.html"}
GEM = r"LEAN\gemini"
PUB = r"SITES\lean-proofs\general-relativity"
PUB_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/"
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)")
LABELS = ["1. The premise of general relativity", "2. This document says", "3. Our mathematics",
          "4. Why the burden is on the premise", "5. What would decide"]
REQUIRED_IDS = ["p3-%d" % k for k in range(1, 7)] + ["E1", "E2", "E3", "appxA", "appxB", "appxC", "appxD"]
TOY_HEAD = "WORKED EXAMPLE · TOY CALCULATION (not load bearing)"
TOY_OPEN = ("This is a toy calculation to help explain the general counterexample above. It is not load "
            "bearing and is not required for the proof.")
ROAD_HEAD = "THOUGHT EXPERIMENT: the roadmap (not load bearing)"
ROAD_FIRST = "This thought experiment sets the order of the steps."
HYP_COLS = ["Hypothesis", "Label", "With it", "Without it"]
NEGATED_APPROX_OK = True
# D3-FINISH, 4 December 2026: the author's softer tone asks, in our own voice, for "Nothing here shows his
# equations wrong as mathematics." (specs\TONE_2026-12-04.md, item 1): a verdict word under a negation, which
# says that none is shown. Reported as NOTE, as the negated approximation words are (False fails it).
NEGATED_VERDICT_OK = True

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def sha(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read().replace(b"\r", b"")).hexdigest()


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def ctx(text, a, b, n=60):
    return re.sub(r"\s+", " ", text[max(0, a - n): b + n])


# --- (m) the words ------------------------------------------------------------------------------
# (name, pattern, fails?, flags)
APPROX_PAT = r"\bfirst[ -]order\b|\bsecond[ -]order\b|\bleading[ -]order\b|\bapproximat\w*"
WORDS_M = [
    # the message number is failed by (l), anywhere in the page, visible or not
    ("event horizon, horizon", r"\bevent[ -]horizons?\b|\bhorizons?\b", True),
    ("frame at rest, held frame", r"\bframes? at rest\b|\bheld frames?\b", True),
    ("far away", r"\bfar away\b|\bfar from\b", True),
    ("rule", r"\brul(?:e|es|ed|ing)\b", True),
    ("count", r"\bcount(?:s|ed|ing)?\b", True),
    ("flux", r"\bflux", True),
    ("pull", r"\bpull", True),
    ("mass", r"\bmass(?:es)?\b", True),
    ("field (not field equations)", r"\bfields?\b(?![ -]equations?\b)", True),
    ("light cone", r"\blight[ -]cones?\b", True),
    ("ledger", r"\bledgers?\b", True),
    ("bookkeeping", r"\bbookkeep", True),
    ("process", r"\bprocess", True),
    ("stage", r"\bstage", True),
    ("weight", r"\bweigh", True),
    ("fit, tune", r"\bfit(?:s|ted|ting)?\b|\btun(?:e|es|ed|ing)\b", True),
    ("Codex, builder, agent, reviewer, session", r"Codex|\bbuilders?\b|\bagents?\b|\breviewers?\b|\bsession", True),
    ("verdict words", r"\b(?:wrong|refuted?|unphysical|falsified|impossible)\b", True),
    ("approximation words", APPROX_PAT, True),
    ("arrives, travels, spreads, comes late (fails unless \"premise under test\" is within 200 characters)",
     r"\barriv(?:e|es|ed|ing)\b|\btravel(?:s|ed|led|ing|ling)?\b|\bspread(?:s|ing)?\b|\bcomes? late\b", "near"),
    ("clocks agree (reported)", r"\bclocks? agree", False),
    ("shape (allowed in \"of arbitrary shape\")", r"\bshapes?\b", False),
    ("parameter", r"\bparameter", False),
    ("mapping", r"\bmapping", False),
    ("record", r"\brecord", False),
    ("draft, version", r"\bdraft|\bversion\b", False),
    ("speed of light as c", r"(?<![A-Za-z_.])c[²⁴]|/c\b|\bc\s*[=≠>]", False),
    ("hedges", r"\b(?:perhaps|might|may be|seems?|arguably|presumably|likely|roughly)\b", False),
    ("agrees, reduces to, matches, confirms", r"\b(?:agrees?|reduces? to|match(?:es)?|confirms?)\b", False),
    ("rods (write rulers)", r"\brods?\b", False),
]


def quoted_at(line, rel):
    """True if position rel of the line lies inside double quotation marks."""
    qs = [i for i, ch in enumerate(line) if ch == '"']
    for a, b in zip(qs[0::2], qs[1::2]):
        if a < rel < b:
            return True
    return False


def place_m(stack, line, rel):
    for e in stack:
        if e.id == "appxC":
            return "appxC"
        if e.id == "appxD":
            return "appxD"
    for e in stack:
        if e.tag == "span" and "pr" in e.cls:
            return "his printed lines (span.pr)"
        if e.tag == "p" and "obj" in e.cls:
            return "the objectors' words (p.obj)"
        if e.tag == "p" and "sub" in e.cls:
            return "the subtitle (p.sub)"
        if e.tag == "code":
            return "code (Lean names)"
    if any(e.tag == "h3" for e in stack) and any(re.fullmatch(r"A\d+", e.id) for e in stack) and quoted_at(line, rel):
        return "the objectors' words (Appendix A's quoted titles)"
    if "The author (" in line[:rel]:
        return "the author's quoted words"
    return None


def place_g(stack, line, rel):
    for e in stack:
        if e.tag == "div" and "claim" in e.cls:
            return "ALLOWED the claim box"
        if e.id in ("p2-5", "p3-5", "cs5", "appxA", "appxB", "appxD", "fig1", "i-objects", "d-objects"):
            return "ALLOWED #" + e.id
        # Added by the builder (3 December 2026, after REVISION 2 and the controller's message of
        # 21:12): E3, whose parts 3 and 4 the specification's A.5 (REVISION 2) writes with the word;
        # 3.3's "It does not show" sentence (ATONCE-FIX_HANDBACK 3.2, which the controller directs);
        # and the physics proof of 3.5 (iv) in 7.1, which is 3.5's carrier.
        if e.id in ("E3", "r33-nshow", "pp-still"):
            return "ALLOWED #" + e.id + " (added after REVISION 2; see doc3/NOTES.md)"
        if e.id.startswith("nu-"):
            return "ALLOWED 7.3 item #" + e.id
        if "objs" in e.cls:
            return "ALLOWED the pages' object sentences (.objs)"
        if e.tag == "dd" and (e.after_dt or "").startswith("1. The premise of general relativity"):
            return "ALLOWED an E-block's part 1"
        if e.tag == "span" and "pr" in e.cls:
            return "ALLOWED his printed lines (span.pr)"
        if e.id in ("s4-list-35", "cg-35"):
            return "ALLOWED the title of result 3.5, written by build.py (Section 4's list, Appendix C's heading)"
    if "The author (" in line[:rel]:
        return "ALLOWED the author's quoted words"
    for e in stack:
        if e.id == "appxC":
            return "NOTE Appendix C (the Lean's own text, copied by program)"
        if e.tag == "table" and "t34" in e.cls:
            return "NOTE the table of 3.4 (the exhibit's cells, copied by program)"
    return None


def ids_in(path, cache={}):
    if path not in cache:
        cache[path] = set(re.findall(r'\sid="([^"]+)"', read(path))) if os.path.isfile(path) else None
    return cache[path]


def main():
    page = read(PAGE)
    pg = Page(page)
    with open(os.path.join(ROOT, "project", "stubs.json"), encoding="utf-8") as fh:
        stubs = json.load(fh)
    bad = 0
    say("check.py on", os.path.basename(PAGE))

    # (a) Lean links
    say("\n(a) Lean links")
    links = re.findall(r'<a class="ll" href="([^"]+)">(.*?)</a>', page, flags=re.S)
    seen = {}
    noted = set()
    for href, inner in links:
        href = html.unescape(href)
        text = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        if not href.startswith(PUB_URL):
            say("FAIL link not to the library:", href)
            bad += 1
            continue
        rel, _, frag = href[len(PUB_URL):].partition("#")
        m = re.fullmatch(r"L(\d+)", frag)
        if not m:
            say("FAIL no line in", href)
            bad += 1
            continue
        ln = int(m.group(1))
        pub = os.path.join(PUB, rel.replace("/", os.sep))
        work = os.path.join(GEM, rel.replace("/", os.sep))
        if not os.path.isfile(pub):
            say("FAIL file not in the public clone:", rel)
            bad += 1
            continue
        if os.path.isfile(work) and sha(pub) != sha(work) and rel not in noted:
            noted.add(rel)
            say("NOTE the working copy of %s differs from the public clone (links are checked in the "
                "public clone, which is what they open)" % rel)
        lines = read(pub).replace("\r", "").split("\n")
        decl = lines[ln - 1] if 0 < ln <= len(lines) else ""
        d = DECL.match(decl)
        cardform = re.fullmatch(r".*\.lean, line (\d+)", text)
        want = None if cardform else text.split(".")[-1]
        if cardform and int(cardform.group(1)) != ln:
            say("FAIL a card's link says line %s and opens line %d: %s" % (cardform.group(1), ln, href))
            bad += 1
        if not d:
            say("FAIL line %d of %s is not a declaration: %r" % (ln, rel, decl[:80]))
            bad += 1
        elif want is not None and d.group(2) != want:
            say("FAIL %s#L%d declares %s, the link says %s" % (rel, ln, d.group(2), text))
            bad += 1
        seen[(rel, ln)] = d.group(2) if d else None
    say("Lean links: %d; %d different declarations in %d files" % (len(links), len(seen), len({r for r, _ in seen})))

    # (b) pending links
    say("\n(b) pending links")
    # PAGES-B (4 December 2026): the kind "pr", proved and reviewed, its file not yet public ({{PR:name|file}})
    pend = re.findall(r'<a class="ph (pend|pc|pr)" href="([^"]+)"><code>([^<]+)</code>, '
                      r'(Lean proof being written|Lean proof to come|proved in Lean and reviewed; its file is '
                      r'public with the next release)</a>(?=(.{0,60}))', page, flags=re.S)
    n_any = len(re.findall(r'class="ph (?:pend|pc|pr)"', page))
    if n_any != len(pend):
        say("FAIL %d pending links are not in the form the build writes" % (n_any - len(pend)))
        bad += 1
    for kind, href, name, words_, after in pend:
        href = html.unescape(href)
        if not href.startswith(PUB_URL + "Proofs/General/") or not href.endswith(".lean"):
            say("FAIL pending link not to a general file:", name, href)
            bad += 1
        if words_ != {"pend": "Lean proof being written", "pc": "Lean proof to come"}.get(
                kind, "proved in Lean and reviewed; its file is public with the next release"):
            say("FAIL pending link of", name, "has class", kind, "and the words", words_)
            bad += 1
        if 'class="pill' in after:
            say("FAIL a status word follows the pending link of", name)
            bad += 1
    for kind in ("pend", "pc", "pr"):
        names = sorted({html.unescape(n) for k, _h, n, _w, _a in pend if k == kind})
        say("ph %s (%s): %d places; names: %s" % (kind, {"pend": "being written", "pc": "to come"}.get(
                                                      kind, "proved and reviewed, not yet public"),
                                                  sum(1 for p in pend if p[0] == kind), ", ".join(names) or "none"))

    # (c) placeholders
    say("\n(c) placeholders")
    for m in re.finditer(r"\{\{", page):
        say("FAIL placeholder left: ...%s..." % ctx(page, m.start(), m.end(), 40))
        bad += 1
    for m in re.finditer(r"<!--(?:FIG|EXHIBIT|TABLE34|APPXC|S5TABLE|LEANLIST|N[A-Z]+)[^>]*-->", page):
        say("FAIL insert left:", m.group(0))
        bad += 1
    for m in re.finditer(r'class="(ph[^"]*)"', page):
        if m.group(1) not in ("ph5", "ph pend", "ph pc", "ph pr", "ph"):
            say("FAIL a link to work to come of another kind: class=%r" % m.group(1))
            bad += 1
    stub_urls = {v["url"] for v in stubs.values()}
    ph = re.findall(r'<a class="ph" href="([^"]+)">(.*?)</a>(.{0,60})', page, flags=re.S)
    for href, _txt, after in ph:
        if html.unescape(href) not in stub_urls:
            say("FAIL a \"ph\" link not to an address of project\\stubs.json:", href)
            bad += 1
        if 'class="pill' in after:
            say("FAIL a status word follows the Lean proof to come", href)
            bad += 1
    stubs5 = re.findall(r'<a class="ph5" data-stub="STUB-D5-(\d+)" href="([^"]+)">([^<]+)</a>(?=(.{0,60}))', page, flags=re.S)
    if len(stubs5) != page.count('class="ph5"'):
        say("FAIL %d stubs are not in the form the build writes" % (page.count('class="ph5"') - len(stubs5)))
        bad += 1
    for num, href, txt, after in stubs5:
        if html.unescape(href) != stubs["at-once"]["url"] or \
                "Conservation Requires That Changes Are Instantaneous" not in html.unescape(txt):
            say("FAIL stub", num, "malformed")
            bad += 1
        if 'class="pill' in after:
            say("FAIL a status word follows stub", num)
            bad += 1
    nums = sorted({int(n) for n, _h, _t, _a in stubs5})
    missing = [k for k in range(1, (max(nums) if nums else 0) + 1) if k not in nums]
    if missing:
        say("FAIL stubs missing from 1 to %d: %s" % (max(nums), ", ".join(map(str, missing))))
        bad += 1
    say("stubs to \"Conservation Requires That Changes Are Instantaneous\": %d places, numbers 1 to %d, none missing: %s; "
        "Lean proofs to come ({{D:}}): %d places" % (len(stubs5), max(nums) if nums else 0, not missing, len(ph)))

    # (d) ids and links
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
    for r in REQUIRED_IDS:
        if r not in idset:
            say("FAIL the id %s is not on the page" % r)
            bad += 1
    say("ids: %d, unique: %s; in-page links: %d; required ids present: %s"
        % (len(ids), not dup, n_in, all(r in idset for r in REQUIRED_IDS)))
    local = {}
    for h in re.findall(r'href="([^"#][^"]*)"', page):
        h = html.unescape(h)
        if re.match(r"[A-Za-z][A-Za-z0-9+.-]*:", h):
            continue
        path, _, frag = h.partition("#")
        local.setdefault(path, []).append(frag)
    ce_names = set(CE_FILES.values())
    for path in sorted(local):
        f = os.path.join(ROOT, urllib.parse.unquote(path).replace("/", os.sep))
        frags = local[path]
        idsf = ids_in(f)
        if idsf is None:
            say("NOTE local link to a file not built yet: %s (%d links)" % (path, len(frags)))
            continue
        miss = sorted({x for x in frags if x and x not in idsf})
        if miss and path in ce_names:
            say("NOTE %s exists; ids not on it (the other builder's page): %s" % (path, ", ".join(miss)))
        elif miss:
            say("FAIL %s exists and has no id: %s" % (path, ", ".join(miss)))
            bad += len(miss)
        else:
            say("local link: %s (%d links%s), resolves" % (path, len(frags),
                                                          ", ids " + ", ".join(sorted({x for x in frags if x})) if any(frags) else ""))

    # (e) the entries
    say("\n(e) the entries E1 to E3")
    entries = re.findall(r'<div class="e" id="(E\d+)">', page)
    if entries != ["E1", "E2", "E3"]:
        say("FAIL the entries are %s, not E1 to E3" % (entries,))
        bad += 1
    for eid in entries:
        body = element_by_id(page, eid) or ""
        dts = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<dt[^>]*>(.*?)</dt>", body, flags=re.S)]
        if dts != LABELS:
            say("FAIL", eid, "parts:", dts)
            bad += 1
        p3 = re.search(r"<dt[^>]*>3\. Our mathematics</dt>\s*<dd[^>]*>(.*?)</dd>", body, flags=re.S)
        if not p3 or not re.search(r'class="(?:ll|ph pend|ph pc|ph5|ph)"|href="#', p3.group(1)):
            say("FAIL", eid, "part 3 has no link to its carrier")
            bad += 1
        if 'class="label">IMPORT' not in body.split("<dt>2.")[0]:
            say("FAIL", eid, "part 1 is not labelled IMPORT")
            bad += 1
    say("entries:", ", ".join(entries) or "none")

    # (f) word counts
    say("\n(f) word counts (reported, never a failure)")
    if '<div class="claim"' in page and '<h2 class="dep"' in page:
        a, b = page.index('<div class="claim"'), page.index('<h2 class="dep"')
        n_top = len(words(Page(page[a:b]).text)) if a < b else 0
        say("claim box + header: %d words (goal about 1,600)" % n_top)
    else:
        say("NOTE claim box or <h2 class=\"dep\"> not found: no count")
    for k in range(1, 7):
        n2 = len(words(pg.text_where(lambda e, k=k: e.id == "p2-%d" % k)))
        n3 = len(words(pg.text_where(lambda e, k=k: e.id == "p3-%d" % k)))
        say("result %d: 2.%d %d + 3.%d %d = %d words (goal about 1,000)" % (k, k, n2, k, n3, n2 + n3))
    say("the whole page: %d visible words" % len(words(pg.text)))
    ce_pages = {}
    for n, f in CE_FILES.items():
        p = os.path.join(ROOT, f)
        if os.path.isfile(p):
            ce_pages[n] = Page(read(p))
            say("NOTE Counterexample %d (%s): %d visible words (goal 1,350 to 1,450)" % (n, f, len(words(ce_pages[n].text))))
        else:
            say("NOTE Counterexample %d not built yet: %s" % (n, f))

    # (g) solution
    say("\n(g) sentences that hold \"solution\" or \"Lösung\"")
    n_g = 0
    for s0, _e0, line in pg.lines():
        pos = 0
        for sent in re.split(r"(?<=\.) ", line):
            ms = list(re.finditer(r"\b(?:solution|lösung)", sent, flags=re.I))
            if ms:
                n_g += 1
                verdicts = []
                for m in ms:
                    rel = pos + m.start()
                    st = pg.stack_at(s0 + rel)
                    verdicts.append((place_g(st, line, rel), nearest_id(st)))
                fails = [v for v in verdicts if v[0] is None]
                notes = [v for v in verdicts if v[0] and v[0].startswith("NOTE")]
                v = fails[0] if fails else (notes[0] if notes else verdicts[0])
                head = "FAIL" if fails else (v[0] if v[0] else "")
                if fails:
                    bad += 1
                    head = "FAIL outside the allowed places"
                say("  %s  #%s  %s" % (head, v[1], norm(sent)[:220]))
            pos += len(sent) + 1
    say("sentences with \"solution\" or \"Lösung\": %d" % n_g)

    # (h) the object sentences
    say("\n(h) the object sentences")
    objs_file = os.path.join(HERE, "object_sentences.txt")
    vis_n = norm(pg.text)
    if not os.path.isfile(objs_file):
        say("FAIL doc3\\tools\\object_sentences.txt is not there (the builder writes it: one object sentence per line)")
        bad += 1
        objs = []
    else:
        objs = [norm(x) for x in read(objs_file).split("\n") if x.strip()]
        if len(objs) != 3:
            say("FAIL object_sentences.txt holds %d sentences, not 3" % len(objs))
            bad += 1
    for i, s in enumerate(objs, 1):
        ok = s in vis_n
        if not ok:
            bad += 1
        say("%s object sentence %d on Document 3: %s" % ("ok  " if ok else "FAIL", i, s[:120]))
        if i in ce_pages:
            say("NOTE Counterexample %d holds object sentence %d word for word: %s" % (i, i, s in norm(ce_pages[i].text)))

    # (i) toy boxes, (j) roadmap boxes
    say("\n(i) toy boxes and (j) roadmap boxes")
    if 'class="toy"' in page or "TOY CALCULATION" in pg.text:
        say("FAIL a toy box stands on Document 3")
        bad += 1
    if "THOUGHT EXPERIMENT" in pg.text:
        say("FAIL a roadmap box (THOUGHT EXPERIMENT) stands on Document 3")
        bad += 1
    say("Document 3: toy box: %s; roadmap box: %s" % ('class="toy"' in page or "TOY CALCULATION" in pg.text,
                                                      "THOUGHT EXPERIMENT" in pg.text))
    for n, cp in ce_pages.items():
        t = norm(cp.text)
        toys = [m.end() for m in re.finditer(re.escape(TOY_HEAD), t)]
        opens = [t[e:].lstrip().startswith(TOY_OPEN) for e in toys]
        roads = [m.end() for m in re.finditer(re.escape(ROAD_HEAD), t)]
        firsts = [t[e:].lstrip().startswith(ROAD_FIRST) for e in roads]
        say("NOTE Counterexample %d: %d toy box(es), each opening with the gate's sentence: %s; "
            "%d roadmap box(es), next sentence as B.0: %s" % (n, len(toys), opens, len(roads), firsts))

    # (k) hypotheses tables
    say("\n(k) hypotheses tables in 3.1 to 3.6")
    for k in range(1, 7):
        el = element_by_id(page, "p3-%d" % k)
        if el is None:
            say("FAIL no element #p3-%d" % k)
            bad += 1
            continue
        if not re.match(r'<div\b[^>]*class="[^"]*\bblk\b', el):
            say("NOTE #p3-%d is not a div.blk" % k)
        found = 0
        for m in re.finditer(r"<table\b[^>]*>", el):
            cls = re.search(r'class="([^"]*)"', m.group(0))
            if not cls or "hyp" not in cls.group(1):
                continue
            tab = element_html(el, m.start())
            row = re.search(r"<tr\b[^>]*>(.*?)</tr>", tab, flags=re.S)
            cells = [norm(html.unescape(re.sub(r"<[^>]+>", "", c)))
                     for c in re.findall(r"<t[hd]\b[^>]*>(.*?)</t[hd]>", row.group(1) if row else "", flags=re.S)]
            if all(any(w in c for c in cells) for w in HYP_COLS):
                found += 1
            else:
                say("NOTE a hyp table in #p3-%d whose header row is %s" % (k, cells))
        if not found:
            say("FAIL #p3-%d has no hypotheses table with the columns %s" % (k, ", ".join(HYP_COLS)))
            bad += 1
        else:
            say("3.%d: %d hypotheses table(s)" % (k, found))

    # (l) message numbers
    say("\n(l) message numbers")
    msgs = list(re.finditer(r"msg_\d+", page))
    for m in msgs:
        say("FAIL message number: ...%s..." % ctx(page, m.start(), m.end(), 50))
    bad += len(msgs)
    say("message numbers in the page (visible or not): %d" % len(msgs))

    # (m) words
    say("\n(m) the words of D.5 in our own sentences")
    lines = pg.lines()
    for name, pat, fails in WORDS_M:
        flags = 0 if name == "speed of light as c" else re.I
        own, apart, exempt, negated, near = [], {"appxC": 0, "appxD": 0}, {}, [], []
        for s0, _e0, line in lines:
            for m in re.finditer(pat, line, flags=flags):
                rel = m.start()
                g0 = s0 + rel
                where = place_m(pg.stack_at(g0), line, rel)
                if where in ("appxC", "appxD"):
                    apart[where] += 1
                    continue
                if where:
                    exempt[where] = exempt.get(where, 0) + 1
                    continue
                if name.startswith("shape") and re.search(r"of arbitrary\s+$", line[:rel], flags=re.I):
                    exempt["of arbitrary shape"] = exempt.get("of arbitrary shape", 0) + 1
                    continue
                c = ctx(line, m.start(), m.end())
                if name == "approximation words" and NEGATED_APPROX_OK:
                    sent_start = max(line.rfind(". ", 0, rel), 0)
                    if re.search(r"\b(?:no|not|without|never|nor)\b", line[sent_start:rel][-60:], flags=re.I):
                        negated.append(c)
                        continue
                if name == "verdict words" and NEGATED_VERDICT_OK:
                    sent_start = max(line.rfind(". ", 0, rel), 0)
                    if re.search(r"\b(?:no|not|without|never|nor|nothing)\b", line[sent_start:rel], flags=re.I):
                        negated.append(c)
                        continue
                if fails == "near":
                    t = pg.text
                    if "premise under test" in t[max(0, g0 - 200): g0 + 200]:
                        near.append(c)
                        continue
                own.append(c)
        if own or negated or near or any(apart.values()) or exempt:
            fail_here = fails is True or fails == "near"
            say("%s %s: %d in our own sentences" % ("WORD" if own else "word", name, len(own)))
            for h in own[:12]:
                say("     %s ...%s..." % ("FAIL" if fail_here else "    ", h))
            if len(own) > 12:
                say("     ... and %d more" % (len(own) - 12))
            if fail_here:
                bad += len(own)
            for h in near:
                say("     ok (\"premise under test\" within 200 characters) ...%s..." % h)
            for h in negated:
                say("     NOTE negated, says none is used (or, for a verdict word, none is shown) ...%s..." % h)
            if exempt:
                say("     left out: " + "; ".join("%s %d" % (k, v) for k, v in sorted(exempt.items())))
            if any(apart.values()):
                say("     (in Appendix C, the Lean's own text: %d; in Appendix D, the exhibit: %d)" % (apart["appxC"], apart["appxD"]))
    say("\nPROBLEMS", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
