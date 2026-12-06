# build.py: assemble the working page unify-gravity.html ("The Complete Quantum Theory of Gravity") from
# ..\parts\. Adapted from docs\object-collapse\tools\build.py (itself from GR-Dec 3\doc3\tools by way of
# docs\force-gravity-overlap\tools), BUILD-unify-gravity, Sunday 6 December 2026; none of those is changed.
# What it does:
#   1. reads every cited Lean declaration from its own file: the public repositories at their release tags
#      (lean-proofs at gr-site-v2.26.0, particle-reconstruction-lean-proofs at v1.2.0, read with git show),
#      a working copy in the index repository (theory_repo, read from disk), or the patterns root (local only,
#      not public); finds its line; copies its statement (from the keyword to the ":=" that opens the proof at
#      bracket depth 0, or a definition to its first blank line) character for character;
#   2. writes Appendix C (the statements, HTML-escaped only; docstrings are not printed: they are the
#      library's narrative and carry nothing), Section 5's table of the Lean with its status, and Section 5's
#      table of this document's own cards;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders of the hand-written parts:
#        {{L:name}}    a cited declaration: public -> its line at the release tag; working copy -> its file in
#                      the index repository, relative to this page; patterns root -> code, "not public";
#        {{LS:name}}   the same, followed by its status word;
#        {{S:name}}    the status word alone;
#        {{C:name}}    a link to its statement in Appendix C;
#        {{T:name}}    a Lean statement of this document still to come (its card in Section 4);
#        {{R:path|text}}  a link to a file of the index repository, relative to this page; the file must exist;
#        {{G:key|text}}   a link to a public page of the relativity series (GPAGES); an anchor is checked on
#                      the local copy of that page;
#   5. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
import subprocess
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\unify-gravity
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "unify-gravity.html")
WORK = os.path.join(ART, "reviews", "BUILD-unify-gravity_work")
GH = r"SITES"
CLONE = {"lp": os.path.join(GH, "lean-proofs"), "pr": os.path.join(GH, "particle-reconstruction-lean-proofs")}
URL = {"lp": "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/%s/%s",
       "pr": "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/%s/%s"}
REF = {"lp": "gr-site-v2.26.0", "pr": "v1.2.0"}
PAT = r"LEAN\patterns"
GRS = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/"
       "Textbook-Solution-Does-Not-Conserve-Energy/")
GPAGES = {
    "D5": "Document_5_Conservation_Requires_That_Changes_Are_Instantaneous.html",
    "D6": "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html",
    "D10": ("Document_10_One_Causal_Boundary_for_Every_Observer_Holds_Exactly_Where_the_Integral_of_f_dr_"
            "Between_Them_Is_Zero.html"),
    "D11": ("Document_11_As_Time_Along_a_Body_Has_No_Bound_Where_the_Clock_Rate_Is_Zero_and_Runs_the_Other_"
            "Way_Past_It_in_Every_Continued_Account_of_an_Observer_in_Free_Motion.html"),
    "D12": ("Document_12_None_of_Nine_Real_Systems_Meets_the_Two_Requirements_and_with_Every_Rulers_Computed_"
            "Mercury_and_Cassini_Exclude_the_One_Fixed_Number_in_Every_Observers_Law.html"),
    "AX": "AXIOMS_GR_v0.4.html",
    "REQ": "The_Requirements_of_the_Proofs.html",
}

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED": "fixed", "PROVED, REVIEW PENDING": "rp",
        "PROVED, NOT PUBLIC": "np", "PLACED, NOT PUBLIC": "vr",
        "FROZEN": "fz", "PROVED IN SCRATCH": "fz", "TO COME": "tc", "MATHLIB": "ml", "SPECIFIC": "sp"}

LP = "general-relativity/Proofs/"
CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
R10 = "REV-10, its corrections applied"
R11 = "REV-11, its corrections applied"
R14 = ("REV-14: GENERAL, AGREE AFTER CORRECTION; public at tag gr-site-v2.26.0 (the published Document "
       "still reads 'not yet public')")
NOREV = "patterns root, local only; no independent review of the module on file"
RND2 = ("frozen (plan/FROZEN.json), proved, placed in Patterns/Round2/ObjectCollapse.lean of the patterns root "
        "(LEAN-WRITER-2), kernel-checked; its derivation DERIVE-C2 independently checked; held by object-collapse (OC-1)")
OE = "docs/overlap-edge/derive/OverlapEdge.lean"
EC = "docs/cosmo-closure/derive/EdgeClock.lean"
OEC = ("OVERLAP-EDGE's Lean, compiled, the three standard axioms; CHECK-OVERLAP-EDGE (5 December 2026): %s; "
       "corrections held; to be placed by this document's card UG-1")
ECC = ("EDGE-CLOCK's Lean, compiled, the three standard axioms; CHECK-EDGE-CLOCK (5 December 2026): %s; "
       "corrections held; to be placed by this document's card UG-2")

# Every cited declaration: (name, root, file, status word, note, point, in Appendix C)
#   root lp / pr: public, at REF; wc: the index repository (theory_repo), relative to TR; pat: the patterns root.
DECLS = [
    # 3.1 clocks and rulers from conservation
    ("clockStep_from_conservation", "lp", LP + "General/Clock.lean", "PROVED", R10, "3.1", True),
    ("bridge_between_two_places", "lp", LP + "General/Scale.lean", "PROVED", "REV-9, REV-10, its corrections applied", "3.1", True),
    ("carrier_at_place", "lp", LP + "General/Motion.lean", "PROVED", R10, "3.1", True),
    ("same_clock_iff_fdr_integral_zero", "lp", LP + "FieldEquations/SameClock.lean", "PROVED",
     "reviewed (GR_PROMPT.md, section 2)", "3.1", True),
    ("moving_observer_reads", "lp", LP + "General/Motion.lean", "PROVED, REVIEW PENDING",
     "special relativity at a place inside it: IMPORT, reduced", "3.1", True),
    ("conserved_iff_clock_curvature_totals", "lp", LP + "General/FieldEquations.lean", "PROVED", R10, "3.1", True),
    ("law_from_point_amount", "lp", LP + "General/Source.lean", "PROVED", R10 + "; on H-P (HINT)", "3.1", True),
    ("free_path", "lp", LP + "General/FieldEquations.lean", "PROVED", R10 + " (R's label HINT, R10-21)", "3.1", True),
    ("light_path", "lp", LP + "General/FieldEquations.lean", "PROVED", R10 + "; an instance of free_path", "3.1", True),
    ("at_once_from_energy", "lp", LP + "General/AtOnce.lean", "PROVED", R11, "3.1", True),
    ("fixed_amount_conserved_iff_fdr_zero", "lp", LP + "General/Circumstances.lean", "PROVED", "REV-11B", "3.1", True),
    # 3.2 the total overlap
    ("registration_edge_of_every_observer", "lp", LP + "General/CausalBoundary.lean", "PROVED", R10, "3.2", True),
    ("boundary_from_total_overlap", "wc", OE, "PROVED IN SCRATCH",
     OEC % "OE-3, AGREE AFTER CORRECTION (C7, C8, C16); (i), (ii) are conjunct (R) with D0-K substituted", "3.2", True),
    # 3.3 the force as the offset
    ("odds_eq_share_of_physical_volume", "lp", LP + "Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING",
     "on P-AA-SAMPLE as a hypothesis", "3.3", True),
    ("odds_gt_flat_iff", "lp", LP + "Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", "", "3.3", True),
    ("filtered_mean", "pat", CFO + "Momentum.lean", "PROVED, NOT PUBLIC", NOREV, "3.3", True),
    ("held_volume_factor", "lp", LP + "Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", "", "3.3", True),
    ("force_on_every_carrier", "lp", LP + "General/FieldEquations.lean", "PROVED", "REV-13, its corrections applied", "3.3", True),
    ("collapse_changes_overlapped_odds", "pat", "Patterns/Round2/ObjectCollapse.lean", "PLACED, NOT PUBLIC", RND2, "3.3", True),
    # 3.4 the quantum on every clock
    ("spin_whole", "pr", "internal-wave-speed/InternalWaveSpeed/WholeEnergy.lean", "PROVED",
     "public, tag v1.2.0; held by object-granularity (3.6)", "3.4", True),
    # 3.5 the least step and the least tick
    ("least_step_bound", "pat", "minimum-scale/MinimumScale/LeastStep.lean", "PROVED, NOT PUBLIC",
     "built in the minimum-scale Lean of the patterns root, local only; not in the public version v1.2.0; held by object-granularity (3.5)",
     "3.5", True),
    ("pure_time", "pr", "minimum-scale/MinimumScale/Pairing.lean", "PROVED", "public, tag v1.2.0", "3.5", True),
    ("pure_time_band", "wc", "freeze_cores/Round2_TickCore.lean", "FROZEN",
     "the least tick, held by object-granularity; a frozen statement, its proof in the freeze file a placeholder",
     "3.5", True),
    # 3.6 each observer's causal boundary
    ("own_length_surface_of_every_observer", "lp", LP + "General/CausalBoundary.lean", "PROVED", R10, "3.6", True),
    ("own_length_surface_equality", "lp", LP + "General/CausalBoundary.lean", "PROVED", "REV-10 (R10-24)", "3.6", True),
    ("merge_of_own_surfaces", "lp", LP + "General/Merge.lean", "PROVED", R14, "3.6", True),
    ("own_surfaces_one_iff_fdr_zero", "lp", LP + "General/Merge.lean", "PROVED", R14, "3.6", True),
    ("own_surface_at_own_place", "lp", LP + "General/Merge.lean", "PROVED", R14, "3.6", True),
    ("viewer_depth_along_light_path", "wc", OE, "PROVED IN SCRATCH", OEC % "OE-1, AGREE AFTER CORRECTION (C2, C4)", "3.6", True),
    ("moment_updated_share", "wc", OE, "PROVED IN SCRATCH", OEC % "OE-2, AGREE AFTER CORRECTION (C13)", "3.6", True),
    ("own_length_and_registration", "wc", OE, "PROVED IN SCRATCH", OEC % "OE-4, AGREE AFTER CORRECTION (C9)", "3.6", True),
    ("response_overlap_threshold_and_registration", "wc", OE, "PROVED IN SCRATCH", OEC % "OE-5, AGREE", "3.6", True),
    ("beyond_iff", "wc", EC, "PROVED IN SCRATCH", ECC % "AGREE", "3.6", True),
    ("sameEdge_iff", "wc", EC, "PROVED IN SCRATCH", ECC % "AGREE", "3.6", True),
    ("epsOwn_eq_iff", "wc", EC, "PROVED IN SCRATCH", ECC % "AGREE", "3.6", True),
    ("depth_on_own_clock", "wc", EC, "PROVED IN SCRATCH", ECC % "AGREE", "3.6", True),
    ("clock_map", "wc", EC, "PROVED IN SCRATCH", ECC % "AGREE AFTER CORRECTION (its docstring)", "3.6", True),
    ("own_depth_reading", "wc", EC, "PROVED IN SCRATCH", ECC % "AGREE AFTER CORRECTION", "3.6", True),
    ("free_family_edges", "wc", EC, "PROVED IN SCRATCH", ECC % "AGREE AFTER CORRECTION ((J), (Tm))", "3.6", True),
    # 3.7 past the zero
    ("platform_time_rate", "lp", LP + "General/Beyond.lean", "PROVED", R14, "3.7", True),
    ("time_without_bound_before", "lp", LP + "General/Beyond.lean", "PROVED", R14, "3.7", True),
    ("family_description_det", "lp", LP + "General/Beyond.lean", "PROVED", R14, "3.7", True),
    # 3.10 what instruments register
    ("instrument_registers_at_once", "lp", LP + "General/AtOnceCycles.lean", "PROVED", R14, "3.10", True),
    ("delayed_law_breaks_energy", "lp", LP + "General/AtOnce.lean", "PROVED", R11 + "; on H1 (HYPOTHESIS)", "3.10", True),
]

# This document's own Lean statements, still to come: name -> (card, what it waits on and the plan)
TO_COME = {
    "boundary_by_both_routes": ("UG-1", "a placement and a call chain of OVERLAP-EDGE's checked Lean, no new proof; "
                                "after the held corrections C2, C4, C7, C8, C9, C13, C16, at the batch after every "
                                "document is built"),
    "observers_quantum_floors": ("UG-2", "a placement of EDGE-CLOCK's seven checked theorems, no new proof; after "
                                 "CHECK-EDGE-CLOCK's corrections, at the same batch"),
    "standing_states_on_curvature": ("UG-4", "a stub: waits on A4 (the wave between collapses) and DT-16 (offset to "
                                     "acceleration); written after both"),
    "matter_waves_set_curvature": ("UG-5", "a stub: written here only if the author's answer to B13 (b) places it "
                                   "here; otherwise law (T) keeps H-P at its label"),
}

POINT_TITLES = {
    "3.1": "Clocks and rulers from conservation", "3.2": "The clock deficit is the total overlap",
    "3.3": "The force is the offset of the Collapse's odds", "3.4": "The quantum on every clock",
    "3.5": "The least step and the least tick", "3.6": "Each observer's causal boundary, by both routes",
    "3.7": "Past the zero of the clock rate", "3.8": "Bodies together", "3.9": "Quantum states in gravity",
    "3.10": "What instruments register", "3.11": "The matter's waves set the curvature",
}
POINTS = ["3.1", "3.2", "3.3", "3.4", "3.5", "3.6", "3.7", "3.8", "3.9", "3.10", "3.11"]

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[]|$)")
LOG = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.append(s)


_cache = {}


def file_text(root, rel):
    key = (root, rel)
    if key in _cache:
        return _cache[key]
    if root in ("lp", "pr"):
        r = subprocess.run(["git", "-C", CLONE[root], "show", "%s:%s" % (REF[root], rel)], capture_output=True)
        if r.returncode != 0:
            raise SystemExit("git show failed: %s %s:%s" % (root, REF[root], rel))
        t = r.stdout.decode("utf-8")
    else:
        base = {"wc": TR, "pat": PAT}[root]
        path = os.path.join(base, rel.replace("/", os.sep))
        if not os.path.isfile(path):
            raise SystemExit("no file: " + path)
        with open(path, encoding="utf-8") as fh:
            t = fh.read()
    _cache[key] = t.replace("\r", "")
    return _cache[key]


def statement_of(lines, i, kind):
    out = []
    if kind in ("theorem", "lemma"):
        depth = 0
        for ln in lines[i:]:
            cut = None
            j = 0
            while j < len(ln):
                ch = ln[j]
                if ch in "([{⟨":
                    depth += 1
                elif ch in ")]}⟩":
                    depth -= 1
                elif ln.startswith(":=", j) and depth == 0 and not re.match(r"\s*let\b", ln):
                    cut = j
                    break
                j += 1
            if cut is not None:
                out.append(ln[:cut].rstrip())
                break
            out.append(ln.rstrip())
        return "\n".join(out).rstrip()
    for k, ln in enumerate(lines[i:]):
        if k > 0 and (not ln.strip() or ln.lstrip().startswith("/--") or ln.lstrip().startswith("/-!")):
            break
        out.append(ln.rstrip())
    return "\n".join(out).rstrip()


def load_decls():
    cards = {}
    for name, root, rel, word, note, point, appx in DECLS:
        if name in cards:
            raise SystemExit("listed twice: " + name)
        if word not in PILL:
            raise SystemExit("unknown status word: " + word)
        d = {"name": name, "root": root, "file": rel, "word": word, "note": note, "point": point, "appx": appx}
        lines = file_text(root, rel).split("\n")
        pat = re.compile(DECL_RE % re.escape(name))
        hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
        if len(hits) != 1:
            raise SystemExit("not one declaration of %s in %s: %d" % (name, rel, len(hits)))
        k = hits[0]
        kind = pat.match(lines[k]).group(1)
        d["line"] = k + 1
        d["kind"] = kind
        d["statement"] = statement_of(lines, k, kind)
        if re.search(r"msg_\d", d["statement"]):
            raise SystemExit("a message number in the statement of " + name)
        if root in ("lp", "pr"):
            d["url"] = URL[root] % (REF[root], rel) + "#L%d" % (k + 1)
        elif root == "wc":
            d["url"] = "../../" + rel
        cards[name] = d
    return cards


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    n = E(d["name"])
    if d["root"] in ("lp", "pr"):
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "wc":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    return '<code class="np" title="patterns root, local only, not public">%s</code>' % n


def where(d):
    if d["root"] in ("lp", "pr"):
        repo = "lean-proofs" if d["root"] == "lp" else "particle-reconstruction-lean-proofs"
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a> (%s, tag %s)' % (
            E(d["url"]), E(d["file"].split("/")[-1]), d["line"], repo, REF[d["root"]])
    if d["root"] == "wc":
        return '<a class="wc" href="%s"><code>%s</code></a>, line %d (index repository, working copy)' % (
            E(d["url"]), E(d["file"].split("/")[-1]), d["line"])
    return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"].split("/")[-1]), d["line"])


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main():
    os.makedirs(WORK, exist_ok=True)
    cards = load_decls()
    gids = {}
    for k, fn in GPAGES.items():
        p = os.path.join(GR, fn)
        if not os.path.isfile(p):
            raise SystemExit("no local copy of " + fn)
        with open(p, encoding="utf-8") as fh:
            gids[k] = set(re.findall(r'\sid="([^"]+)"', fh.read()))

    text = ""
    for name in ORDER:
        t = read_part(name)
        text += t if t.endswith("\n") else t + "\n"
    for fig in sorted(set(re.findall(r"<!--FIG ([A-Za-z0-9_-]+)-->", text))):
        text = text.replace("<!--FIG %s-->" % fig, read_part("fig_%s.html" % fig))

    used = Counter()
    tc_used = Counter()

    def rep_l(m):
        kind, n = m.group(1), m.group(2).strip()
        if n not in cards:
            raise SystemExit("{{%s:%s}}: not a cited declaration (DECLS)" % (kind, n))
        used[n] += 1
        s = link(cards[n])
        if kind == "LS":
            s += " " + pill(cards[n]["word"])
        return s

    def rep_s(m):
        n = m.group(1).strip()
        if n not in cards:
            raise SystemExit("{{S:%s}}: not a cited declaration" % n)
        return pill(cards[n]["word"])

    def rep_c(m):
        n = m.group(1).strip()
        if n not in cards or not cards[n]["appx"]:
            raise SystemExit("{{C:%s}}: no statement in Appendix C" % n)
        return '<a href="#c-%s">its statement</a>' % E(n.replace(".", "-"))

    def rep_t(m):
        n = m.group(1).strip()
        if n not in TO_COME:
            raise SystemExit("{{T:%s}}: not a card of this document" % n)
        tc_used[n] += 1
        return '<a class="tcl" href="#card-%s"><code>%s</code></a> %s' % (TO_COME[n][0], E(n), pill("TO COME"))

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path = os.path.normpath(os.path.join(ART, rel.split("#")[0].replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        return '<a class="wc" href="%s">%s</a>' % (E(rel), label)

    def rep_g(m):
        key, label = m.group(1).strip(), m.group(2).strip()
        page, _, anchor = key.partition("#")
        if page not in GPAGES:
            raise SystemExit("{{G:%s}}: no such page" % key)
        if anchor and anchor not in gids[page]:
            raise SystemExit("{{G:%s}}: the page has no id %s" % (key, anchor))
        href = GRS + GPAGES[page] + ("#" + anchor if anchor else "")
        return '<a class="gp" href="%s">%s</a>' % (E(href), label)

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{T:([^}|]+)\}\}", rep_t, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    text = re.sub(r"\{\{G:([^}|]+)\|([^}]+)\}\}", rep_g, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    blocks = []
    for point in POINTS:
        ds = [d for d in cards.values() if d["point"] == point and d["appx"]]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""), E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            blocks.append('<div class="card" id="c-%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s%s · %s</p><pre class="src">%s</pre></div>'
                          % (E(d["name"].replace(".", "-")), E(d["name"]), kindw, pill(d["word"]), note,
                             where(d), E(d["statement"])))
    rows = []
    for d in cards.values():
        if d.get("kind") in ("def", "abbrev", "structure"):
            continue
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), where(d), pill(d["word"]), E(d["note"])))
    tc_rows = []
    for n, (cardid, plan) in TO_COME.items():
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s"><code>%s</code></a></td><td>%s</td><td>%s</td></tr>'
                       % (E(cardid), E(cardid), E(n), pill("TO COME"), E(plan)))
    text = text.replace("<!--APPXC-->", "\n".join(blocks)).replace("<!--S5TABLE-->", "\n".join(rows))
    text = text.replace("<!--S5TOCOME-->", "\n".join(tc_rows))
    words = Counter(d["word"] for d in cards.values())
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5TOCOME|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    say("wrote", OUT)
    say("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    say("to come cited:", dict(tc_used))
    if never:
        say("NOTE declared but never cited in the text:", ", ".join(never))
    with open(os.path.join(WORK, "build_log.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
