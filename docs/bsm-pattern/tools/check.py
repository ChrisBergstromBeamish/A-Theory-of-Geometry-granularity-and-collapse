# check.py: the checks of the built page ..\bsm-pattern.html that a program can make.
# Read only (it writes its own output to ..\reviews\BUILD-bsm-pattern_work\CHECKS_check.txt).
# Adapted (6 December 2026, build wave 8) from pattern-overview\tools\check.py, itself from
# build-particle-overview's, particle-standing-waves' and doc3's; none of them is changed. Changed here:
# (a) also checks working-copy links (class "lw") into the index repository at its HEAD; (e) reports
# the approved prose (class "aq") and the marked quotations of files (q class "fq") apart instead of
# failing them; (f) allows no toy box and exactly one TEXTBOOK CASE box, headed and opened as this page
# says, with the proof gate's sentence; (i) names this page's local Lean and read-backs; (j) the approved
# prose against The Seven Spaces at its release tag; (k) every marked quotation of a file is found
# word for word in its source.
#   (a) every link to a public Lean file (class "ll", a release tag, with #Ln) or to a working copy in
#       the index repository (class "lw", with #Ln): the file holds a declaration at line n, named in
#       the same table row;
#   (b) no placeholder "{{" left;
#   (c) ids unique; every in-page link "#id" resolves; the required ids exist;
#   (d) no message number ("msg_" and digits) anywhere in the page;
#   (e) the brief's words in our own sentences (code, pre, the author's quoted words, approved prose
#       and marked quotations of files left out and reported); the words never on a page; "orthogonal";
#   (f) no WORKED EXAMPLE, no TOY CALCULATION; exactly one TEXTBOOK CASE box;
#   (g) every quotation of the author (a double-quoted span after "The author (") is found word for
#       word in his archives;
#   (i) the local Lean names the page calls are at the lines it gives, and the read-backs' values;
#   (j) the approved prose is found word for word in the published page at its tag;
#   (k) every marked quotation of a file is found word for word in its source.
# Prints PROBLEMS n and exits 1 when n > 0.
# Run: python -I -B -X utf8 check.py
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(ART))
GR = os.path.dirname(TR)
sys.path.insert(0, HERE)
from pagetext import Page  # noqa: E402

PAGE = os.path.join(ART, "bsm-pattern.html")
WORK = os.path.join(ART, "reviews", "BUILD-bsm-pattern_work")
OUTFILE = os.path.join(WORK, "CHECKS_check.txt")
GH = r"SITES"
CLONES = {
    "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/": os.path.join(GH, "lean-proofs"),
    "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/":
        os.path.join(GH, "particle-reconstruction-lean-proofs"),
}
INDEX = ("https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse/blob/main/",
         os.path.join(GH, "A-Theory-of-Geometry-granularity-and-collapse"))
SITE = os.path.join(GH, "general-relativity")
SITE_TAG, SITE_PATH = "v2.18.0", "Internal-Spaces/The-Seven-Spaces/Manuscript.md"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)")
REQUIRED = (["title", "claim", "header", "against", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "appxA",
             "appxB", "appxC", "figA", "figB", "figC", "figD", "t5", "t6", "c1", "textbook1", "audit"] +
            ["E%d" % k for k in range(1, 7)] + ["aq%d" % k for k in range(1, 6)] +
            ["p2-%d" % k for k in range(1, 11)] + ["p3-%d" % k for k in range(1, 11)] +
            ["p4-%d" % k for k in range(1, 11)] + ["s7-%d" % k for k in range(1, 11)])
WORDS = [
    (r"\bcount(?:s|ed|ing)?\b", "amount, number"),
    (r"\bevent[ -]horizons?\b|\bhorizons?\b", "causal boundary"),
    (r"\bframes? at rest\b|\bheld frames?\b", "an observer on a platform"),
    (r"\bfar away\b", "only at infinity, or where the integral of f · dr is zero"),
    (r"\brules?\b", "axiom, law, relation; or not yet understood"),
    (r"\bmass(?:es)?\b", "the amount of energy; rest amount"),
    (r"\bfields?\b", "no field as a thing"),
    (r"\bpull(?:s|ed|ing)?\b", "gravity acts through clocks and rulers"),
    (r"\bfirst[ -]order\b|\bsecond[ -]order\b|\bapproximat\w*\b", "the general calculation"),
    (r"\blight[ -]cones?\b", "the causal boundary"),
    (r"\bfit(?:s|ted|ting)?\b|\btun(?:e|es|ed|ing)\b", "fix"),
    (r"\bprocess(?:es)?\b", "collapse"),
    (r"\bstages?\b", "step"),
    (r"\brecords?\b|\brecorded\b", "observation"),
    (r"\bflux(?:es)?\b", "the amount of energy as each observer reads it"),
    (r"\bweights?\b", "the amount of energy"),
    (r"\bparameters?\b", "constants"),
    (r"\bwrong\b|\bincorrect\b|\bdisprov\w*\b|\brefut\w*\b|\bcontradict\w*\b", "say what the mathematics shows"),
    (r"no finite value", "each observer's own surface"),
    (r"\bshapes?\b", "Geometry; arrangement"),
    (r"\barriv\w*\b|\btravel\w*\b|\blate\b", "changes act at once"),
    (r"\bbookkeeping\b|\bledgers?\b", "the amount of energy"),
    (r"\borthogonal\w*\b", "never, either way (the author, 6 December 2026)"),
    (r"\bcodex\b|\bclaude\b|\bbuilders?\b|\breviewers?\b|\bagents?\b", "never on a page (WORDS.md)"),
    (r"\bv\d+\.\d+(?:\.\d+)?\b", "no version number on a page (WORDS.md)"),
    (r"\bChris\b", "the author"),
]
AX = r"LEAN\patterns\reports\unified\axioms_premises"
PAT = r"LEAN\patterns"
DE = r"RULES"
README = os.path.join(PAT, "particle-patterns", "README.md")
# (k) every marked quotation of a file (q class "fq"): text -> (source, strip). A tuple source is
# (repository, tag, path) read with git show. strip "md": the source's "**" removed; "html": the source's
# tags removed.
QUOTES = {
    "The prose there is perfect.":
        (os.path.join(ARCHIVES[1], "msg_1029_2026-12-01_workflow_documents_like_software_lean_functions.txt"), None),
    "We did not find any drops with residual charge between 0.15 e and 0.85 e":
        (os.path.join(AX, "OBSERVATIONS_v0.1.md"), None),
    "It is a statement about an assignment, never about an observation.": (README, None),
    "All 1,181 populated whole charges are integral; one is blank (CEN-0159).": (README, None),
    "The charge space has room for any finite list of additive signs, and so for baryon number, isospin and "
    "signed flavour of every listed hadron.":
        (os.path.join(TR, "docs", "attr-antiparticle", "attr-antiparticle.html"), "html"),
    "For every one of the 31 attributes on the list, no new internal space is shown to be needed, and for most "
    "of them the documents show that none is needed": ((SITE, SITE_TAG, "Attributes/Attributes.md"), "md"),
    "Move everything else here. We'll use this to build the math, and anything else we need to build.":
        (os.path.join(DE, "PHYSICS_SPRINT_ONE_v0.1", "PHYSICS_ARTICLE_TEMPLATE_v0.1.md"), None),
    "if, and only if it shows that a specific use case that is commonly referenced in textbooks is invalid and "
    "names the general case that must be solved instead AND points to the general case":
        (os.path.join(DE, "PROOF_GATE.md"), None),
    "Each is arithmetic on the listing's columns (DERIVED counts on IMPORT assignments).":
        ((SITE, SITE_TAG, SITE_PATH), "md"),
    "variable colour harmonic count": ((SITE, SITE_TAG, SITE_PATH), "md"),
    "an independently counted index": ((SITE, SITE_TAG, SITE_PATH), "md"),
}
# (j) the approved prose: element id -> the manuscript's text, exactly as it stands at the tag.
AQ = {
    "aq1": "**The hadron roster.** On 41 wholes, with \\(t=2I_3\\) and the signed classification entries \\(B,S,C_h,B'\\), every row satisfies \\(2Q-t-B-S-C_h-B'=0\\). The 205 assigned components give 33 distinct five-tuples. On the signed five-mode assignment AS-P11 an explicit electric wave realizes each tuple. Replacing \\(r_2\\) by \\(r_2+2r_3\\) and \\(r_4\\) by \\(r_4-2r_3\\) keeps every charge sum and changes 15 roster entries (14 distinct vectors). So the charge sums identify **zero** of the 205 components. Resolving phase and sign at each harmonic would tell them apart.",
    "aq2": "Daughter sums alone recover \\(\\Delta^{++}\\), \\(\\Delta^-\\) and \\(T_{cc}^+\\) uniquely within the 41 names.",
    "aq3": "**The 205 signed electric components** of the 41 roster wholes. A total alone identifies none of them. Both quadratures at a common epoch, \\(J_i=\\det(X_i,P_i)\\), would.",
    "aq4": "Standard Model representations, component charges and flavours (IMPORT)",
    "aq5": "The charge-preserving shear, the variable colour harmonic count and the flavour-index dilation give different internal preparations with the same summary observations. Decided by signed quadratures, an independently counted index, or a calibrated marked-loop response.",
}
# The page's rendering of the manuscript's mathematics and emphasis (applied to the source text only).
TEX = [("\\(t=2I_3\\)", "t = 2I3"), ("\\(B,S,C_h,B'\\)", "B, S, Ch, B′"),
       ("\\(2Q-t-B-S-C_h-B'=0\\)", "2Q − t − B − S − Ch − B′ = 0"), ("\\(r_2+2r_3\\)", "r2 + 2r3"),
       ("\\(r_4-2r_3\\)", "r4 − 2r3"), ("\\(r_2\\)", "r2"), ("\\(r_4\\)", "r4"),
       ("\\(\\Delta^{++}\\)", "Δ++"), ("\\(\\Delta^-\\)", "Δ−"), ("\\(T_{cc}^+\\)", "Tcc+"),
       ("\\(J_i=\\det(X_i,P_i)\\)", "Ji = det(Xi, Pi)"), ("**", "")]
OUT = []
PROBLEMS = 0


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def bad(*a):
    global PROBLEMS
    PROBLEMS += 1
    say("PROBLEM", *a)


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip()


def nearest_id(stack):
    for e in reversed(stack):
        if e.id:
            return e.id
    return "(no id)"


def git_show(repo, ref, path):
    r = subprocess.run(["git", "-C", repo, "show", "%s:%s" % (ref, path)], capture_output=True)
    return r.stdout.decode("utf-8", "replace") if r.returncode == 0 else None


def read_source(src):
    if isinstance(src, tuple):
        return git_show(*src)
    p = src
    if os.name == "nt" and len(os.path.abspath(p)) >= 250:
        p = "\\\\?\\" + os.path.abspath(p)
    with open(p, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def plain(fragment):
    s = re.sub(r"<[^>]+>", "", fragment)
    return (s.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
            .replace("&nbsp;", " ").replace("&#x27;", "'"))


def decl_at(src, n, row_html, where):
    lines = src.split("\n")
    if n > len(lines):
        bad("line beyond the file:", where)
        return
    d = DECL.match(lines[n - 1].strip())
    names = set(re.findall(r"<code>([^<]+)</code>", row_html))
    short = set(x.split(".")[-1] for x in names)
    if not d:
        bad("no declaration at", where)
    elif d.group(2) not in names and d.group(2).split(".")[-1] not in short:
        bad("declaration %s at %s is not named in its row %s" % (d.group(2), where, sorted(names)))
    else:
        say("  OK", d.group(2), "at", where)


def main():
    with open(PAGE, encoding="utf-8") as fh:
        html = fh.read()
    pg = Page(html)

    say("(a) links to public Lean files and to working copies")
    n_ll = n_lw = 0
    for row in re.findall(r"<tr>.*?</tr>", html, flags=re.S):
        for cls, href in re.findall(r'<a class="(ll|lw)" href="([^"]+)"', row):
            if cls == "ll":
                n_ll += 1
                base = next((b for b in CLONES if href.startswith(b)), None)
                if not base:
                    bad("ll link to an unknown repository:", href)
                    continue
                rest = href[len(base):]
                ref, _, path = rest.partition("/")
                repo = CLONES[base]
                if ref in ("main", "master"):
                    bad("ll link not at a release tag:", href)
            else:
                n_lw += 1
                if not href.startswith(INDEX[0]):
                    bad("lw link outside the index repository:", href)
                    continue
                ref, path, repo = "HEAD", href[len(INDEX[0]):], INDEX[1]
            path, _, anchor = path.partition("#")
            src = git_show(repo, ref, path)
            if src is None:
                bad("file not found at its ref:", href)
                continue
            m = re.match(r"L(\d+)$", anchor)
            if not m:
                bad("link without a line:", href)
                continue
            decl_at(src, int(m.group(1)), row, "%s %s#%s" % (ref, path, anchor))
    say("  ll links:", n_ll, " lw links:", n_lw)

    say("(b) placeholders")
    if "{{" in html:
        bad("placeholder left")

    say("(c) ids and in-page links")
    ids = re.findall(r'\bid="([^"]+)"', html)
    seen = set()
    for i in ids:
        if i in seen:
            bad("duplicate id", i)
        seen.add(i)
    for h in re.findall(r'href="#([^"]+)"', html):
        if h not in seen:
            bad("in-page link to a missing id:", h)
    for r in REQUIRED:
        if r not in seen:
            bad("required id missing:", r)
    say("  ids:", len(ids), "in-page links:", len(re.findall(r'href="#', html)))

    say("(d) message numbers")
    for m in re.finditer(r"msg_\d+", html):
        bad("message number in the page:", m.group(0))

    say("(e) words in our own sentences")
    n_hits = 0
    for start, end, line in pg.lines():
        if not line.strip():
            continue
        cut = line.find("The author (")
        for pat, instead in WORDS:
            for m in re.finditer(pat, line, flags=re.I):
                st = pg.stack_at(start + m.start())
                if any(e.tag in ("code", "pre") for e in st):
                    continue
                if any("aq" in e.cls for e in st):
                    say("  approved prose (listed):", m.group(0), "in", nearest_id(st))
                    continue
                if any(e.tag == "q" and "fq" in e.cls for e in st):
                    say("  quotation of a file (listed):", m.group(0), "|", line[max(0, m.start() - 40):m.end() + 30])
                    continue
                if cut >= 0 and m.start() > cut:
                    seg = line[cut:]
                    pos = m.start() - cut
                    if any(q.start() <= pos < q.end() for q in re.finditer(r'"[^"]*"', seg)):
                        say("  quoted (the author's words):", m.group(0), "|", line[max(0, m.start() - 40):m.end() + 40])
                        continue
                n_hits += 1
                bad("word '%s' in %s (say: %s): %s" % (m.group(0), nearest_id(st), instead,
                                                      line[max(0, m.start() - 60):m.end() + 60]))
    say("  word hits failed:", n_hits)

    say("(f) worked examples, toy boxes and the textbook case")
    if "WORKED EXAMPLE" in pg.text:
        bad("a WORKED EXAMPLE is on the page; the specification carries none")
    if "TOY CALCULATION" in pg.text:
        bad("a TOY CALCULATION is on the page; the specification carries none")
    boxes = re.findall(r'<div class="tbx" id="(textbook\d+)">(.*?)</div>', html, flags=re.S)
    if len(boxes) != 1 or pg.text.count("TEXTBOOK CASE (not load bearing)") != 1:
        bad("expected exactly one textbook box, found", len(boxes), "boxes and",
            pg.text.count("TEXTBOOK CASE (not load bearing)"), "headings")
    else:
        body = norm(plain(boxes[0][1]))
        want = "TEXTBOOK CASE (not load bearing) This is a specific case kept because textbooks use it"
        gate = ("if, and only if it shows that a specific use case that is commonly referenced in textbooks is "
                "invalid and names the general case that must be solved instead AND points to the general case")
        if not body.startswith(want):
            bad("the textbook box does not open as this page says:", body[:160])
        elif gate not in body or "sum_fixes_no_part" not in body:
            bad("the textbook box lacks the proof gate's sentence or the general case")
        else:
            say("  OK one textbook box, headed, with the proof gate's sentence and the general case named")

    say("(g) the author's quotations against his archives")
    blob = []
    for a in ARCHIVES:
        for name in sorted(os.listdir(a)):
            if name.lower().endswith(".txt"):
                blob.append(norm(read_source(os.path.join(a, name))))
    blob = "\n".join(blob)
    total = 0
    for start, end, line in pg.lines():
        if "The author (" not in line:
            continue
        for seg in line.split("The author (")[1:]:
            q = re.search(r'"(.+?)"(?=\s*(?:$|[.;,)]|\s(?:[A-Z(]|and\b|to\b|is\b|It\b)))', seg)
            if not q:
                bad("a line names the author with no quotation found:", seg[:100])
                continue
            words = norm(q.group(1))
            pieces = [p.strip() for p in re.split(r"\.\.\.|…", words) if p.strip()]
            for piece in pieces:
                total += 1
                if piece in blob:
                    say("  FOUND    ", piece[:100])
                else:
                    bad("quotation not found in the archives:", piece[:140])
    say("  quotations checked:", total)

    say("(i) local Lean names at their lines, and the read-backs")
    PP = os.path.join(PAT, "particle-patterns", "ParticlePatterns")
    GB1 = os.path.join(TR, "docs", "general-batch-1", "codex_draft", "GeneralBatch1.lean")
    local = [
        (os.path.join(PP, "Reconciliation.lean"), [(214, "CensusRow.readings"), (228, "alarm_iff"),
                                                   (236, "Certifies"), (247, "admitted_every_value")]),
        (os.path.join(PP, "CensusEd3", "Coverage.lean"), [(108, "family_light_meson"),
                                                          (112, "family_exotic_or_candidate"),
                                                          (116, "family_heavy_meson"), (120, "family_baryon"),
                                                          (136, "whole_sectors")]),
        (os.path.join(PP, "Composition.lean"), [(57, "charge_at_position"), (82, "net_count_integrality"),
                                                (107, "signed_images")]),
        (os.path.join(PP, "Confinement.lean"), [(59, "electric_thirds"), (94, "separated_electric")]),
        (os.path.join(PAT, "quarks", "Quarks", "Up", "Wholes.lean"), [(108, "triality")]),
        (GB1, [(371, "sum_fixes_no_part"), (391, "sole_part"), (405, "whole_charge_range"),
               (438, "total_fixes_no_component"), (443, "allocation_freedom"), (458, "signed_choice_range"),
               (482, "signed_images")]),
    ]
    for path, items in local:
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().split("\n")
        for n, name in items:
            d = DECL.match(lines[n - 1].strip())
            if d and d.group(2) == name:
                say("  OK", name, "line", n, os.path.basename(path))
            else:
                bad("%s not at line %d of %s: %s" % (name, n, os.path.basename(path), lines[n - 1][:80]))
    with open(os.path.join(PP, "CensusEd3", "Coverage.lean"), encoding="utf-8") as fh:
        cov = fh.read()
    for name, val in (("family_light_meson", "(662, 0, 976)"), ("family_heavy_meson", "(470, 0, 692)"),
                      ("family_baryon", "(1864, 0, 3092)"), ("family_exotic_or_candidate", "(138, 0, 254)"),
                      ("whole_sectors", "[0, 1, (-1), 2, (-2)]")):
        m = re.search(r"theorem %s\b[^\n]*" % name, cov)
        if m and val in m.group(0):
            say("  OK", name, val)
        else:
            bad("read-back differs from the page:", name, val)
    rd = read_source(README)
    for frag in ("| light meson | 234 | 662 / 0 / 976 |", "| heavy meson | 166 | 470 / 0 / 692 |",
                 "| baryon | 708 | 1,864 / 0 / 3,092 |", "| exotic or candidate | 56 | 138 / 0 / 254 |",
                 "observation 92; observation on a named premise 62; attribution 138; assignment 370 |",
                 "observation 112; observation on a named premise 69; attribution 83; assignment 206 |",
                 "observation 143; observation on a named premise 88; attribution 479; assignment 1,150; no test 4 |",
                 "observation 44; observation on a named premise 23; attribution 56; assignment 15 |"):
        if frag in rd:
            say("  OK report:", frag[:70])
        else:
            bad("the census report lacks:", frag)

    say("(j) approved prose against the published page at its tag")
    ms = git_show(SITE, SITE_TAG, SITE_PATH)
    if ms is None:
        bad("the published page is not readable at its tag")
    else:
        n_aq = 0
        for m in re.finditer(r'<(p|td) class="aq" id="(aq\d+)">(.*?)</\1>', html, flags=re.S):
            n_aq += 1
            ident, text = m.group(2), norm(plain(m.group(3)))
            src = AQ.get(ident)
            if src is None:
                bad("approved passage with no source entry:", ident)
                continue
            if src not in ms:
                bad("source text not in the published page:", ident, src[:80])
                continue
            rendered = src
            for a, b in TEX:
                rendered = rendered.replace(a, b)
            if norm(rendered) != text:
                bad("approved prose differs:", ident, "| page:", text[:160], "| source:", norm(rendered)[:160])
            else:
                say("  OK", ident, text[:70])
        if n_aq != len(AQ):
            bad("expected %d approved passages, found %d" % (len(AQ), n_aq))

    say("(k) quotations of files")
    vis = norm(pg.text)
    found_q = [norm(plain(x)) for x in re.findall(r'<q class="fq">(.*?)</q>', html, flags=re.S)]
    for q in found_q:
        if q not in {norm(k) for k in QUOTES}:
            bad("a marked quotation with no source entry:", q[:90])
    for q, (src, strip) in QUOTES.items():
        body = read_source(src)
        where = src if isinstance(src, str) else "%s@%s:%s" % (os.path.basename(src[0]), src[1], src[2])
        if body is None:
            bad("source not readable:", where)
            continue
        if strip == "md":
            body = body.replace("**", "")
        elif strip == "html":
            body = plain(body)
        if norm(q) not in norm(body):
            bad("quotation not in its source:", q[:90], "|", where)
            continue
        if norm(q) not in vis:
            bad("quotation not on the page as checked:", q[:90])
            continue
        say("  FOUND", q[:80], "|", os.path.basename(where))

    say("PROBLEMS %d" % PROBLEMS)
    os.makedirs(WORK, exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 1 if PROBLEMS else 0


if __name__ == "__main__":
    sys.exit(main())
