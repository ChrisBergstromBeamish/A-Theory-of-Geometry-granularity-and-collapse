# build.py: assemble the working page object-collapse.html ("The Complete Collapse") from ..\parts\.
# Adapted from GR-Dec 3\doc3\tools\build.py by way of the two adaptations of wave 1
# (docs\force-gravity-overlap\tools\build.py and docs\wf-born-rule\tools\build.py), BUILD-object-collapse,
# Sunday 6 December 2026; none of those is changed. What it does:
#   1. reads every cited Lean declaration from its own file: the public repositories at their release tags
#      (lean-proofs at gr-site-v2.26.0, particle-reconstruction-lean-proofs at v1.2.0, read with git show),
#      a working copy in the index repository (theory_repo, read from disk), or the patterns root (local only,
#      not public); finds its line; copies its statement (from the keyword to the ":=" that opens the proof at
#      bracket depth 0, or a definition to its first blank line) character for character; where a statement
#      takes section variables, the variable block named in CTX is printed above it;
#   2. writes Appendix C (the statements, HTML-escaped only; docstrings are not printed: they are the
#      library's narrative and carry nothing) and Section 5's table of the Lean with its status;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders of the hand-written parts:
#        {{L:name}}    a cited declaration: public -> its line at the release tag; working copy -> its file in
#                      the index repository, relative to this page; patterns root -> code, "not public";
#                      Mathlib -> code;
#        {{LS:name}}   the same, followed by its status word;
#        {{S:name}}    the status word alone;
#        {{C:name}}    a link to its statement in Appendix C;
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
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\object-collapse
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "object-collapse.html")
WORK = os.path.join(ART, "reviews", "BUILD-object-collapse_work")
GH = r"SITES"
CLONE = {"lp": os.path.join(GH, "lean-proofs"), "pr": os.path.join(GH, "particle-reconstruction-lean-proofs")}
CX2 = r"LEAN\patterns_codex2"   # scratch folders, read only here; local, not public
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
    "AX": "AXIOMS_GR_v0.4.html",
    "REQ": "The_Requirements_of_the_Proofs.html",
}

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p05b_s3.html", "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED": "fixed", "PROVED, REVIEW PENDING": "rp",
        "PROVED, REVIEWED, NOT PUBLIC": "np", "PROVED, NOT PUBLIC": "np", "PLACED, NOT PUBLIC": "vr",
        "FROZEN": "fz", "PROVED IN SCRATCH": "fz", "DRAFTED, CHECKED": "fz", "TO COME": "tc",
        "MATHLIB": "ml", "SPECIFIC": "sp"}

LP = "general-relativity/Proofs/"
CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
R10 = "REV-10, its corrections applied"
REVCOL = ("first independent review CHECK-LIB-ROLLS-OCCUR-AT (5 December 2026), its wording corrections "
          "applied (LEAN-ROLLS-AT-WORDING)")
NOREV = "patterns root, local only; no independent review of the module on file"
RND2 = ("frozen (plan/FROZEN.json), proved, placed in Patterns/Round2/ObjectCollapse.lean of the patterns root "
        "(LEAN-WRITER-2), kernel-checked; its derivation DERIVE-C2 independently checked")
RND3 = ("frozen in round 3 (plan/FROZEN.json, 6 December 2026, 06:38 PST); proved in scratch; its derivation "
        "DERIVE-C2-FDR independently checked and fixed; not yet placed")
FDRW = "fix_c2_fdr/DeriveC2Fdr.lean"   # in CX2: the scratch of DERIVE-C2-FDR as fixed

# Every cited declaration: (name, root, file, status word, note, point, in Appendix C)
#   root lp / pr: public, at REF; wc: the index repository (theory_repo), relative to TR; pat: the patterns root;
#   ml: Mathlib (no file here).
DECLS = [
    # 3.1 the object
    ("shiftHistory", "pat", CFO + "DefinedOptions.lean", "DEFINITION", "patterns root, local only", "3.1", True),
    ("centreShift", "pr", CFO + "AlwaysCollapse.lean", "DEFINITION", "", "3.1", True),
    ("phaseMap", "pr", CFO + "AlwaysCollapse.lean", "DEFINITION", "", "3.1", True),
    # 3.2 occurs, among what Granularity passes
    ("ChanceMerge", "pr", CFO + "Chances.lean", "DEFINITION", "", "3.2", True),
    ("ChanceNonneg", "pr", CFO + "Chances.lean", "DEFINITION", "", "3.2", True),
    ("ChanceCertain", "pr", CFO + "Chances.lean", "DEFINITION", "", "3.2", True),
    ("odds", "pat", CFO + "DefinedOptions.lean", "DEFINITION", "patterns root, local only", "3.2", True),
    ("Choice", "pat", CFO + "DefinedOptions.lean", "DEFINITION", "patterns root, local only", "3.2", True),
    ("surviving_odds_sum_one", "pat", CFO + "DefinedOptions.lean", "PROVED, NOT PUBLIC", NOREV, "3.2", True),
    ("exists_positive_choice", "pat", CFO + "DefinedOptions.lean", "PROVED, NOT PUBLIC", NOREV, "3.2", True),
    ("positive_odds_iff", "pat", CFO + "DefinedOptions.lean", "PROVED, NOT PUBLIC", NOREV, "3.2", True),
    ("rejected_odds_zero", "pat", CFO + "DefinedOptions.lean", "PROVED, NOT PUBLIC", NOREV, "3.2", True),
    ("zero_odds_of_merge", "pat", CFO + "DefinedOptions.lean", "PROVED, NOT PUBLIC", NOREV, "3.2", True),
    ("normalization_of_merge", "pat", CFO + "DefinedOptions.lean", "PROVED, NOT PUBLIC", NOREV, "3.2", True),
    ("chance_eq_share", "pr", CFO + "Chances.lean", "PROVED, REVIEW PENDING", "public, tag v1.2.0", "3.2", True),
    # 3.3 the odds
    ("c3_odds_eq_f1_odds_iff", "pat", CFO + "OddsJoin.lean", "PROVED, NOT PUBLIC", NOREV, "3.3", True),
    ("sampling_of_region_action", "pat", CFO + "OddsJoin.lean", "PROVED, NOT PUBLIC", NOREV, "3.3", True),
    ("filtered_odds", "pat", CFO + "OddsJoin.lean", "PROVED, NOT PUBLIC", NOREV, "3.3", True),
    ("odds_eq_share_of_physical_volume", "lp", LP + "Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", "", "3.3", True),
    ("odds_gt_flat_iff", "lp", LP + "Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", "", "3.3", True),
    ("curved_odds_strictMono", "lp", LP + "Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", "", "3.3", True),
    ("odds_greater_in_curved_space", "lp", LP + "Odds/CurvedOdds.lean", "SPECIFIC",
     "bundles a one-body part and a part for places outside L; cited only through its general parts (there is no difference between inside and outside L)", "3.3", False),
    ("odds_strictMono_general", "wc", "docs/wf-born-rule/derive/scripts/lean/OddsGeneralScratch.lean",
     "PROVED IN SCRATCH", "card C1 of the document of the one odds, its derivation checked", "3.3", True),
    ("odds_from_local_rulers", "wc", "docs/wf-born-rule/derive/scripts/lean/OddsGeneralScratch.lean",
     "PROVED IN SCRATCH", "card C2 of the document of the one odds, its derivation checked", "3.3", True),
    # 3.4 keeping
    ("wtotal", "pat", CFO + "CollapseAxiom.lean", "DEFINITION", "patterns root, local only", "3.4", True),
    ("Roll", "pat", CFO + "CollapseAxiom.lean", "DEFINITION", "patterns root, local only", "3.4", True),
    ("Conservation", "pat", CFO + "ConservationAxiom.lean", "DEFINITION", "patterns root, local only", "3.4", True),
    ("RollsOccurAt", "pat", CFO + "ConservationAxiom.lean", "DEFINITION", "patterns root, local only", "3.4", True),
    ("face_condition_of_conservation", "pat", CFO + "ConservationAxiom.lean", "PROVED, REVIEWED, NOT PUBLIC", REVCOL, "3.4", True),
    ("collapse_keeps_of_conservation", "pat", CFO + "ConservationAxiom.lean", "PROVED, REVIEWED, NOT PUBLIC", REVCOL, "3.4", True),
    ("faces_agree_of_conservation", "pat", CFO + "ConservationAxiom.lean", "PROVED, REVIEWED, NOT PUBLIC", REVCOL, "3.4", True),
    ("conservation_axiom_needed_and_sufficient", "pat", CFO + "ConservationAxiom.lean", "PROVED, REVIEWED, NOT PUBLIC",
     REVCOL + "; GENERAL in its first conjunct, its second on two faces (the general form is 3.4 (iii))", "3.4", True),
    ("rollsOccurAt_of_rollsOccur", "pat", CFO + "ConservationAxiom.lean", "PROVED, REVIEWED, NOT PUBLIC", REVCOL, "3.4", True),
    ("rollsOccur_degenerate", "pat", CFO + "ConservationAxiom.lean", "PROVED, REVIEWED, NOT PUBLIC", REVCOL, "3.4", True),
    ("rollsOccurAt_nonvacuous", "pat", CFO + "ConservationAxiom.lean", "PROVED, REVIEWED, NOT PUBLIC",
     REVCOL + "; a member of the class, no claim", "3.4", True),
    ("keeps_on_every_roll_iff", "pat", CFO + "CollapseAxiom.lean", "PROVED, NOT PUBLIC", NOREV, "3.4", True),
    ("dice_keeps_on_whole", "pat", CFO + "CollapseAxiom.lean", "PROVED, NOT PUBLIC", NOREV, "3.4", True),
    ("single_is_roll", "pat", CFO + "CollapseAxiom.lean", "PROVED, NOT PUBLIC", NOREV, "3.4", True),
    ("mixed_every_whole_outcome_changes", "pat", CFO + "CollapseAxiom.lean", "PROVED, NOT PUBLIC", NOREV, "3.4", True),
    ("dice_does_not_imply_keeps", "pat", CFO + "CollapseAxiom.lean", "SPECIFIC",
     "two faces; its general form is 3.4 (iii) (single_is_roll with mixed_every_whole_outcome_changes)", "3.4", True),
    ("history_total_kept", "wc", "docs/general-batch-2/codex_draft/GeneralBatch2.lean", "DRAFTED, CHECKED",
     "geometry-baryon-constraints' card C1; CHECK-DRAFT-GENERAL-BATCH-2: AGREE AFTER CORRECTION (D5, D9)", "3.4", True),
    # 3.5 separately
    ("SeparateMap", "pr", CFO + "AlwaysCollapse.lean", "DEFINITION", "", "3.5", True),
    ("shift_uses_own_space", "pat", CFO + "DefinedOptions.lean", "PROVED, NOT PUBLIC", NOREV, "3.5", True),
    ("dimension_replace_only", "pat", CFO + "Ownership.lean", "PROVED, NOT PUBLIC", NOREV, "3.5", True),
    ("Candidate", "pat", CFO + "Decay.lean", "DEFINITION",
     "patterns root, local only; described in Section 6, its statement not copied (it names a Lean field whose word the page does not use)",
     "3.5", False),
    ("some_map_iff_candidate", "pat", CFO + "Decay.lean", "PROVED, NOT PUBLIC", NOREV, "3.5", True),
    ("some_block_map_iff_candidate", "pat", CFO + "Decay.lean", "PROVED, NOT PUBLIC", NOREV, "3.5", True),
    ("separate_maps_obstruction", "pat", CFO + "Ownership.lean", "SPECIFIC",
     "one pair event; its general form is SEPARATE itself with shift_uses_own_space; its gate audit is list (a) a2",
     "3.5", True),
    # 3.6 at once
    ("at_once_from_energy", "lp", LP + "General/AtOnce.lean", "PROVED", "REV-11, its corrections applied", "3.6", True),
    ("delayed_law_breaks_energy", "lp", LP + "General/AtOnce.lean", "PROVED", "REV-11, its corrections applied", "3.6", True),
    ("delayed_law_breaks_momentum", "lp", LP + "General/AtOnce.lean", "PROVED", "REV-11, its corrections applied", "3.6", True),
    ("gr_test_passes_every_metric", "lp", LP + "BianchiGeneral.lean", "PROVED", "Document 1's own Lean", "3.6", False),
    # 3.7 the domain
    ("own_length_surface_of_every_observer", "lp", LP + "General/CausalBoundary.lean", "PROVED",
     "Document 10's own Lean", "3.7", True),
    # 3.8 dependence
    ("joint", "pr", CFO + "Joint.lean", "DEFINITION", "", "3.8", True),
    ("occ_joint", "pr", CFO + "Joint.lean", "PROVED, REVIEW PENDING", "public, tag v1.2.0", "3.8", True),
    ("cross_term_eq_zero_iff", "pr", CFO + "Joint.lean", "PROVED, REVIEW PENDING", "public, tag v1.2.0", "3.8", True),
    ("volumeOdds", "pat", CFO + "OddsJoin.lean", "DEFINITION", "patterns root, local only", "3.8", True),
    ("share_eq_share_iff", "pat", CFO + "OddsJoin.lean", "PROVED, NOT PUBLIC", NOREV, "3.8", True),
    ("collapse_changes_overlapped_odds", "pat", "Patterns/Round2/ObjectCollapse.lean", "PLACED, NOT PUBLIC", RND2 + " (V32 AGREE)", "3.8", True),
    ("joint_data_kept_by_pairing_map", "pat", "Patterns/Round2/ObjectCollapse.lean", "PLACED, NOT PUBLIC", RND2 + " (V33 AGREE)", "3.8", True),
    ("density_identity_of_ratio_on_open", "pat", "Patterns/Round2/ObjectCollapse.lean", "PLACED, NOT PUBLIC", RND2, "3.8", True),
    ("ratio_on_open_forces_one", "pat", "Patterns/Round2/ObjectCollapse.lean", "PLACED, NOT PUBLIC", RND2, "3.8", True),
    ("reach_reciprocity", "wc", "freeze_cores/Round3_C2FdrCore.lean", "FROZEN", RND3 + " (V31 AGREE)", "3.8", True),
    ("reach_levelset_continuation", "wc", "reviews/CHECK-FREEZE-ROUND3-A_work/lean/Replacements_A_C2Fdr.lean", "FROZEN",
     RND3 + "; the frozen text asks no closedness of Z (the stronger, proved form of CHECK-FREEZE-ROUND3-A 3.2)", "3.8", True),
    ("reach_levelset_no_interior", "wc", "freeze_cores/Round3_C2FdrCore.lean", "FROZEN", RND3 + " (V32 AGREE AFTER CORRECTION 18)", "3.8", True),
    ("reach_no_interior_of_change", "cx2", FDRW, "PROVED IN SCRATCH",
     "the corollary of OC-1d (ii), as corrected; the fixed scratch of DERIVE-C2-FDR; not in the round-3 freeze", "3.8", True),
    ("reach_levelset_no_interior_placewise", "cx2", FDRW, "PROVED IN SCRATCH",
     "the place-by-place companion of OC-1d, as corrected (one constant K); the fixed scratch; not in the round-3 freeze",
     "3.8", True),
    ("odds_unchanged_iff_reach_const", "cx2", FDRW, "PROVED IN SCRATCH",
     "an instance of collapse_changes_overlapped_odds (w = 1/f before and after); no new proof", "3.8", True),
    ("bridge_between_two_places", "lp", LP + "General/Scale.lean", "PROVED", "REV-9, REV-10, its corrections applied", "3.8", True),
    ("clock_eq_exp_neg_fdr_integral_path", "lp", LP + "AnyClock.lean", "PROVED", "", "3.8", True),
    ("clock_response_symmetric", "lp", LP + "General/Clock.lean", "PROVED", "", "3.8", True),
    ("joined_rods_scale_free", "lp", LP + "General/Scale.lean", "PROVED", "", "3.8", True),
    ("held_volume_factor", "lp", LP + "Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", "CS-P15's form of the rulers", "3.8", True),
    ("AnalyticOnNhd.eqOn_of_preconnected_of_eventuallyEq", "ml", "", "MATHLIB", "the identity theorem", "3.8", False),
    # 3.9 carried into the other documents
    ("filtered_centre", "pat", CFO + "OddsJoin.lean", "PROVED, NOT PUBLIC", NOREV, "3.9", True),
    ("filtered_mean", "pat", CFO + "Momentum.lean", "PROVED, NOT PUBLIC", NOREV, "3.9", True),
    ("one_unit_outcome_is_placement", "pr", CFO + "Bridge.lean", "PROVED, REVIEW PENDING",
     "public, tag v1.2.0; one unit (two or more units: d2)", "3.9", True),
    # OC-2
    ("weightedTotal", "pat", CFO + "TotalsKept.lean", "DEFINITION", "patterns root, local only", "3.4", True),
    ("kept_totals_allow_absence", "wc", "docs/general-batch-1/codex_draft/GeneralBatch1.lean", "DRAFTED, CHECKED",
     "card OC-2, held here; CHECK-DRAFT-GENERAL-BATCH-1 declaration 12: AGREE AFTER CORRECTION (D6); not yet frozen", "3.4", True),
    ("signed_total_allows_pair_absence", "pat", CFO + "TotalsKept.lean", "PROVED, NOT PUBLIC",
     NOREV + "; an INSTANCE of OC-2 (two modes)", "3.4", True),
]

# Section variables printed above a statement (the line that opens the block; the block runs to its "include").
CTX = {n: "variable {k n : ℕ} {passes : Fin k → Prop} {b : Fin k → Fin n → ℂ} {h : ℝ → ℝ}"
       for n in ["surviving_odds_sum_one", "exists_positive_choice", "positive_odds_iff", "rejected_odds_zero"]}

POINT_TITLES = {
    "3.1": "The object", "3.2": "It occurs, and draws among what Granularity passes", "3.3": "Its odds",
    "3.4": "It keeps every conserved total", "3.5": "Separately, on every space", "3.6": "At once, at all times",
    "3.7": "Its domain", "3.8": "It makes everything dependent", "3.9": "What it carries into the other documents",
}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])")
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
        base = {"wc": TR, "pat": PAT, "cx2": CX2}[root]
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


def context_of(lines, name):
    if name not in CTX:
        return ""
    start = [k for k, ln in enumerate(lines) if ln.startswith(CTX[name])]
    if len(start) != 1:
        raise SystemExit("context of %s found %d times" % (name, len(start)))
    out = []
    for ln in lines[start[0]:]:
        out.append(ln.rstrip())
        if ln.startswith("include"):
            break
    return "\n".join(out)


def load_decls():
    cards = {}
    for name, root, rel, word, note, point, appx in DECLS:
        if name in cards:
            raise SystemExit("listed twice: " + name)
        if word not in PILL:
            raise SystemExit("unknown status word: " + word)
        d = {"name": name, "root": root, "file": rel, "word": word, "note": note, "point": point, "appx": appx}
        if root != "ml":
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
            d["context"] = context_of(lines, name)
            if re.search(r"msg_\d", d["statement"] + d["context"]):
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
    if d["root"] == "pat":
        return '<code class="np" title="patterns root, local only, not public">%s</code>' % n
    if d["root"] == "cx2":
        return '<code class="np" title="scratch, local only, not public">%s</code>' % n
    return '<code class="ml">%s</code>' % n


def where(d):
    if d["root"] in ("lp", "pr"):
        repo = "lean-proofs" if d["root"] == "lp" else "particle-reconstruction-lean-proofs"
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a> (%s, tag %s)' % (
            E(d["url"]), E(d["file"].split("/")[-1]), d["line"], repo, REF[d["root"]])
    if d["root"] == "wc":
        return '<a class="wc" href="%s"><code>%s</code></a>, line %d (index repository, working copy)' % (
            E(d["url"]), E(d["file"].split("/")[-1]), d["line"])
    if d["root"] == "pat":
        return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"].split("/")[-1]), d["line"])
    if d["root"] == "cx2":
        return '<code>%s</code>, line %d (scratch, local only, not public)' % (E(d["file"]), d["line"])
    return "Mathlib, " + E(d["note"])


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
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    text = re.sub(r"\{\{G:([^}|]+)\|([^}]+)\}\}", rep_g, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    blocks = []
    for point in ["3.1", "3.2", "3.3", "3.4", "3.5", "3.6", "3.7", "3.8", "3.9"]:
        ds = [d for d in cards.values() if d["point"] == point and d["appx"]]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""), E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            src = (d["context"] + "\n\n" if d["context"] else "") + d["statement"]
            blocks.append('<div class="card" id="c-%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s%s · %s</p><pre class="src">%s</pre></div>'
                          % (E(d["name"].replace(".", "-")), E(d["name"]), kindw, pill(d["word"]), note,
                             where(d), E(src)))
    rows = []
    for d in cards.values():
        if d.get("kind") in ("def", "abbrev", "structure"):
            continue
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), where(d) if d["root"] != "ml" else "Mathlib", pill(d["word"]),
                       E(d["note"])))
    text = text.replace("<!--APPXC-->", "\n".join(blocks)).replace("<!--S5TABLE-->", "\n".join(rows))
    words = Counter(d["word"] for d in cards.values())
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    say("wrote", OUT)
    say("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    if never:
        say("NOTE declared but never cited in the text:", ", ".join(never))
    with open(os.path.join(WORK, "build_log.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
