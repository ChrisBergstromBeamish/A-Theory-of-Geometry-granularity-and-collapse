# build.py: assemble the working page attr-standing-waves.html ("How attributes can be explained by
# standing waves") from ..\parts\. Adapted (BUILD-attr-standing-waves, 6 December 2026) from
# collapse-velocity's copy, itself from force-gravity-overlap's copy of GR-Dec 3\doc3\tools\build.py;
# none of them is changed. Changed here: the list of cited declarations; a declaration has a key and a
# Lean name (two files declare `turning_const_of_whole`); a declaration of the public repository
# particle-reconstruction-lean-proofs is compared with the patterns root's by its statement and its line
# (TripsWholeTurn.lean differs only in docstrings since the relabelling of 2 December 2026), and the
# difference of the whole file is reported; the statuses GOAL, GAP and PROVED IN SCRATCH. What it does:
#   1. reads every cited Lean declaration from its own file: the local clone of a public repository
#      (lean-proofs, general-relativity; or particle-reconstruction-lean-proofs), the patterns root
#      (local only, not public), or a working copy in the index repository (the draft of 4 December
#      2026, docs\attr-standing-waves\codex_draft\AttrStandingWaves.lean); finds its line; copies its
#      statement (from the keyword to the ":=" that opens the proof, or a definition whole) character
#      for character;
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and
#      Section 5's table of the declarations with their status;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders:
#        {{L:key}}     a cited declaration: a public one links to its line in the public repository;
#                      an index working copy links to its file; a patterns-root one is printed as code;
#        {{LS:key}}    the same, followed by its status word;
#        {{S:key}}     the status word alone;
#        {{C:key}}     a link to its statement in Appendix C;
#        {{D6:anchor|text}}  a link to Document 6 (public page), the anchor checked on the local copy;
#        {{R:path|text}}  a link to a file of the index repository, relative to this page; it must exist;
#   5. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import json
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\attr-standing-waves
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "attr-standing-waves.html")
PUB = r"SITES\lean-proofs\general-relativity"
PUB_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/"
PRL = r"SITES\particle-reconstruction-lean-proofs"
PRL_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/main/"
PAT = r"LEAN\patterns"
SITE = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
        "Conserve-Energy/")
D6_URL = SITE + "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html"
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED": "fixed", "PROVED, REVIEW PENDING": "rp",
        "PROVED, NOT PUBLIC": "np", "PROVED IN SCRATCH": "vr", "GOAL": "fz", "GAP": "tc", "TO COME": "tc"}

CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
TWT = CFO + "TripsWholeTurn.lean"
ADM = CFO + "Admission.lean"
DOM = CFO + "DomainReadings.lean"
TGT = CFO + "TripsTargets.lean"
DRAFT = "docs/attr-standing-waves/codex_draft/AttrStandingWaves.lean"
T1 = "TRIP-1: kernel replay, one independent review, one round of edits"
T1D = T1 + "; public copy: earlier docstrings, the same statement (5.1)"
E2N = "public; its own review not read here (the SPEC)"
SCR = "the draft of 4 December 2026, checked (AGREE); not frozen or placed"
GL = "a goal statement on file, not proved"
GP = "a GAP of the draft: not proved"
NRV = "public; no independent review on file"
R10 = "REV-10, its corrections applied"

# (key, Lean name, root, file, status word, note, point, card in Appendix C?)
DECLS = [
    # 3.1 the axiom on every turn
    ("TripRoutes", "TripRoutes", "PRL", TWT, "DEFINITION", "ROUTE-TURN with ANCHOR-EXT; " + T1D, "3.1", True),
    ("TripPhase", "TripPhase", "PRL", TWT, "DEFINITION", "TRIP-PHASE, the axiom; " + T1D, "3.1", True),
    ("TripPhaseReturn", "TripPhaseReturn", "PRL", TWT, "DEFINITION", "TRIP-PHASE with the return; TRIP-SIGN for a return other than 1", "3.1", True),
    ("WaveExists", "WaveExists", "PRL", TWT, "DEFINITION", "EXIST-READING, the axiom; ADMISSIBLE", "3.1", True),
    ("WholeTurn", "WholeTurn", "PRL", ADM, "DEFINITION", "the whole-turn test", "3.1", True),
    ("waveExists_iff", "waveExists_iff", "PRL", TWT, "PROVED", T1D, "3.1", True),
    ("partialSum_bounded_iff", "partialSum_bounded_iff", "PRL", TWT, "PROVED", T1D, "3.1", True),
    ("abel_of_eachTrip", "abel_of_eachTrip", "PRL", TWT, "PROVED", T1D, "3.1", True),
    ("wave_exists_iff_wholeTurn", "wave_exists_iff_wholeTurn", "PRL", TWT, "PROVED", T1D, "3.1", True),
    ("wave_exists_iff_int", "wave_exists_iff_int", "PRL", TWT, "PROVED", T1D, "3.1", True),
    ("unbounded_iff_wholeTurn", "unbounded_iff_wholeTurn", "PRL", TWT, "PROVED", T1D, "3.1", True),
    ("wave_exists_iff_return", "wave_exists_iff_return", "PRL", TWT, "PROVED", T1D, "3.1", True),
    ("no_wave_of_lossy", "no_wave_of_lossy", "PRL", TWT, "PROVED", T1D, "3.1", True),
    ("wholeTurn_iff", "wholeTurn_iff", "PRL", ADM, "PROVED, REVIEW PENDING", E2N, "3.1", True),
    ("wholeTurn_iff_nat", "wholeTurn_iff_nat", "PRL", ADM, "PROVED, REVIEW PENDING", E2N, "3.1", True),
    ("wholeTurn_pos_ge", "wholeTurn_pos_ge", "PRL", ADM, "PROVED, REVIEW PENDING", E2N, "3.1", True),
    ("transition_circuit", "transition_circuit", "PRL", ADM, "PROVED, REVIEW PENDING", E2N, "3.1", True),
    ("sphere_period", "sphere_period", "PRL", ADM, "PROVED, REVIEW PENDING", E2N, "3.1", True),
    ("standing_wave_test", "standing_wave_test", "WC", DRAFT, "PROVED IN SCRATCH", SCR, "3.1", True),
    ("signed_and_lossy", "signed_and_lossy", "WC", DRAFT, "PROVED IN SCRATCH", SCR, "3.1", True),
    ("shared_action_unit", "shared_action_unit", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; correction K2 (its label) not yet applied", "3.1", True),
    ("TripPhase_goal", "TripPhase_goal", "PRL", TGT, "GOAL", GL + " (C6)", "3.1", True),
    ("phase_character", "phase_character", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; C6 step 4", "3.1", True),
    ("phase_from_geometry", "phase_from_geometry", "WC", DRAFT, "GAP", GP + " (C6; GAP-1, the derivation task DT-2)", "3.1", True),
    ("local_on_complete", "local_on_complete", "PRL", "Pilot/P/ManualLeaves.lean", "PROVED, REVIEW PENDING",
     "held by object-geometry G-i; built in the Pilot, review state not read here", "3.1", True),
    ("verdict", "verdict", "PRL", "Pilot/P/ManualLeaves.lean", "PROVED, REVIEW PENDING",
     "Pilot.Unfixed.ClosingP1.verdict; held by object-geometry G-i; review state not read here", "3.1", True),
    # 3.2 the phase is load bearing
    ("tripPhase_not_implied_general", "tripPhase_not_implied_general", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; C2", "3.2", True),
    ("returnRoutes", "returnRoutes", "PRL", TWT, "DEFINITION", "the routes whose trips add only what the turn returns", "3.2", True),
    ("electric_turn_returns", "electric_turn_returns", "PRL", TWT, "PROVED", T1D, "3.2", True),
    ("without_tripPhase_every_circulation", "without_tripPhase_every_circulation", "PRL", TWT, "PROVED", T1D, "3.2", True),
    # 3.3 one trip's action
    ("turn_action_general", "turn_action_general", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; C1", "3.3", True),
    ("wave_on_isometric_turn", "wave_on_isometric_turn", "WC", DRAFT, "PROVED IN SCRATCH", SCR, "3.3", True),
    ("electric_turn_action", "electric_turn_action", "PRL", TWT, "PROVED", T1D, "3.3", True),
    ("electric_whole_turn", "electric_whole_turn", "PRL", TWT, "PROVED", T1D, "3.3", True),
    ("orbit_generator", "orbit_generator", "WC", DRAFT, "PROVED IN SCRATCH", SCR, "3.3", True),
    ("spin_generator", "spin_generator", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; an instance of orbit_generator", "3.3", True),
    ("ColourTurn_goal", "ColourTurn_goal", "PRL", TGT, "GOAL", GL, "3.3", True),
    ("CircleTurn_goal", "CircleTurn_goal", "PRL", TGT, "GOAL", GL, "3.3", True),
    # 3.4 what an attribute is
    ("AttributeCard", "AttributeCard", "WC", DRAFT, "DEFINITION", "the draft of 4 December 2026", "3.4", True),
    ("attribute_by_characteristics", "attribute_by_characteristics", "WC", DRAFT, "PROVED IN SCRATCH",
     SCR + "; it restates its hypothesis (no claim beyond DEF Part 3)", "3.4", True),
    # 3.5 the table, and the fall
    ("edition_inventory", "edition_inventory", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; a check of dated data (EXPLANATION)", "3.5", False),
    ("clockStep_from_conservation", "clockStep_from_conservation", "PUB", "Proofs/General/Clock.lean", "PROVED", R10, "3.5", True),
    ("force_on_every_carrier", "force_on_every_carrier", "PUB", "Proofs/General/FieldEquations.lean", "PROVED", R10, "3.5", True),
    ("free_path", "free_path", "PUB", "Proofs/General/FieldEquations.lean", "PROVED", R10, "3.5", True),
    ("gc_orientation_ratios", "gc_orientation_ratios", "PRL", "Patterns/Finite/Algebra.lean", "PROVED, REVIEW PENDING",
     NRV + "; held by space-gravitational-coupling", "3.5", True),
    ("ramsey_residual", "ramsey_residual", "PRL", "Patterns/Finite/Gravity.lean", "PROVED, REVIEW PENDING",
     NRV + "; arithmetic on a reduced observation", "3.5", True),
    # 3.6 between collapses
    ("turning_const_of_whole", "turning_const_of_whole", "PAT", "Patterns/Spaces/Common.lean", "PROVED, NOT PUBLIC",
     "space-charge c4; placed (LEAN-P1): lake build and leanchecker exit 0; no independent review on file", "3.6", True),
    ("eq_of_isPreconnected_of_mem_zmultiples", "eq_of_isPreconnected_of_mem_zmultiples", "PAT",
     "Patterns/Math/SpaceChargeMath.lean", "PROVED, NOT PUBLIC",
     "frozen and placed (plan/FROZEN.json); lake build and leanchecker exit 0; no independent review on file", "3.6", True),
    ("draft.turning_const_of_whole", "turning_const_of_whole", "WC", DRAFT, "PROVED IN SCRATCH",
     SCR + "; the stronger form (a common integer; no 0 < s); one home for C4 is the controller's (K5)", "3.6", True),
    ("change_requires_collapse", "change_requires_collapse", "WC", DRAFT, "PROVED IN SCRATCH", SCR, "3.6", True),
    # 3.7 the two domains
    ("domain_tests_general", "domain_tests_general", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; C3", "3.7", True),
    ("opposite_phase", "opposite_phase", "WC", DRAFT, "PROVED IN SCRATCH", SCR, "3.7", True),
    ("DJoint", "DJoint", "PRL", DOM, "DEFINITION", "D-JOINT: the whole wave's return is 1", "3.7", True),
    ("turnFactor_add", "turnFactor_add", "PRL", DOM, "PROVED, REVIEW PENDING", NRV, "3.7", True),
    ("product_turnFactors", "product_turnFactors", "PRL", DOM, "PROVED", "TRIP-1's library; any finite index (the SPEC)", "3.7", True),
    # 3.8 where the rows live
    ("factors_on_fibres", "factors_on_fibres", "PRL", "Patterns/Finite/Algebra.lean", "PROVED, REVIEW PENDING",
     NRV + "; held here for the series (C5)", "3.8", True),
    ("existing_readings_carry_iff", "existing_readings_carry_iff", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; the exact form of C5", "3.8", True),
    ("separating_pair_iff", "separating_pair_iff", "WC", DRAFT, "PROVED IN SCRATCH", SCR, "3.8", True),
    ("overlap", "overlap", "WC", DRAFT, "DEFINITION", "the type of GEO-X-10, any pairing of two fibres", "3.8", True),
    ("attribute_by_overlap", "attribute_by_overlap", "WC", DRAFT, "PROVED IN SCRATCH",
     SCR + "; correction K3 (drop the unused hypothesis) not yet applied; C7's criterion", "3.8", True),
    ("combined_rows", "combined_rows", "WC", DRAFT, "GAP", GP + " (GAP-2)", "3.8", True),
    ("overlap_rows", "overlap_rows", "WC", DRAFT, "GAP", GP + " (GAP-3; C7)", "3.8", True),
    # the block on established physics
    ("electric_energy_bound", "electric_energy_bound", "PRL", "Patterns/Analysis/Electric.lean", "PROVED",
     "public; reviewed (plan/PROOFS.json)", "E", True),
    ("single_mode_realizable", "single_mode_realizable", "PRL", "Patterns/Finite/Algebra.lean", "PROVED",
     "public; reviewed (plan/PROOFS.json)", "E", True),
]

POINT_TITLES = {
    "3.1": "Only standing waves exist",
    "3.2": "The trip's phase is load bearing",
    "3.3": "One trip's action is 2π times the reading",
    "3.4": "What an attribute is",
    "3.5": "The seven spaces and their attributes",
    "3.6": "Between collapses the reading does not change",
    "3.7": "Whole units space by space, or of the whole wave",
    "3.8": "Where the other rows live, and the test for a new space",
    "E": "The block on established physics",
}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure|opaque)\s+%s(?=[\s:({\[]|$)")


def root_path(root, rel):
    base = {"PUB": PUB, "PRL": PRL, "PAT": PAT, "WC": TR}.get(root)
    return os.path.join(base, rel.replace("/", os.sep)) if base else None


def statement_of(lines, i, kind):
    """From line i (0-based): a theorem to the ':=' that opens its proof at bracket depth 0; a definition
    or structure to the first blank line or docstring after it."""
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
                elif ln.startswith(":=", j) and depth == 0:
                    cut = j
                    break
                j += 1
            if cut is not None:
                out.append(ln[:cut].rstrip())
                break
            out.append(ln.rstrip())
        return "\n".join(out).rstrip()
    in_doc = False
    for k, ln in enumerate(lines[i:]):
        s = ln.lstrip()
        if kind == "structure" and k > 0 and ln[:1] in (" ", "\t"):
            # a field's docstring inside a structure is left out; the fields are kept
            if in_doc or s.startswith("/--"):
                in_doc = not s.rstrip().endswith("-/")
                continue
        if k > 0 and (not ln.strip() or s.startswith("/--") or s.startswith("/-!") or s.startswith("--")):
            break
        out.append(ln.rstrip())
    return "\n".join(out).rstrip()


def find_decl(lines, name, rel):
    pat = re.compile(DECL_RE % re.escape(name))
    hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
    if len(hits) != 1:
        raise SystemExit("not one declaration of %s in %s: %d" % (name, rel, len(hits)))
    k = hits[0]
    return k, pat.match(lines[k]).group(1)


def load_decls(general):
    cards = {}
    differs = set()
    for key, name, root, rel, word, note, point, card in DECLS:
        if key in cards:
            raise SystemExit("listed twice: " + key)
        if word not in PILL:
            raise SystemExit("no pill for the status " + word)
        d = {"key": key, "name": name, "root": root, "file": rel, "word": word, "note": note, "point": point,
             "card": card}
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (key, path))
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().replace("\r", "").split("\n")
        k, kind = find_decl(lines, name, rel)
        d["line"] = k + 1
        d["kind"] = kind
        d["statement"] = statement_of(lines, k, kind)
        if "msg_" in d["statement"]:
            raise SystemExit("a message number in the statement of " + key)
        if root == "PUB":
            d["url"] = PUB_URL + rel + "#L%d" % (k + 1)
            if name in general:
                g = general[name]
                if g["file"] != rel or g["line"] != k + 1:
                    raise SystemExit("general_links.json and the public clone differ for %s" % name)
        elif root == "PRL":
            d["url"] = PRL_URL + rel + "#L%d" % (k + 1)
            with open(os.path.join(PAT, rel.replace("/", os.sep)), encoding="utf-8") as fh:
                plines = fh.read().replace("\r", "").split("\n")
            pk, pkind = find_decl(plines, name, rel)
            if pk != k or statement_of(plines, pk, pkind) != d["statement"]:
                raise SystemExit("the public copy and the patterns root differ at %s in %s" % (name, rel))
            if plines != lines:
                differs.add(rel)
        elif root == "WC":
            d["url"] = "../../" + rel
        cards[key] = d
    return cards, differs


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    n = E(d["name"])
    if d["root"] in ("PUB", "PRL"):
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] in ("PUB", "PRL"):
        repo = "lean-proofs" if d["root"] == "PUB" else "particle-reconstruction-lean-proofs"
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a> (%s)' % (E(d["url"]), E(d["file"]),
                                                                            d["line"], repo)
    if d["root"] == "WC":
        return ('<a class="wc" href="%s"><code>%s</code></a>, line %d (index repository, working copy)'
                % (E(d["url"]), E(d["file"]), d["line"]))
    return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"]), d["line"])


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def ids_of(path):
    with open(path, encoding="utf-8") as fh:
        return set(re.findall(r'\sid="([^"]+)"', fh.read()))


def anchor_of(d):
    return "c-" + d["key"].replace(".", "-")


def main():
    with open(os.path.join(GR, "project", "general_links.json"), encoding="utf-8") as fh:
        general = json.load(fh)
    cards, differs = load_decls(general)
    d6_ids = ids_of(D6_LOCAL)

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
        if n not in cards or not cards[n]["card"]:
            raise SystemExit("{{C:%s}}: no statement in Appendix C" % n)
        return '<a href="#%s">its statement</a>' % E(anchor_of(cards[n]))

    def rep_d6(m):
        anchor, label = m.group(1).strip(), m.group(2).strip()
        if anchor and anchor not in d6_ids:
            raise SystemExit("{{D6:%s|...}}: Document 6 has no id %s" % (anchor, anchor))
        href = D6_URL + ("#" + anchor if anchor else "")
        return '<a class="d6" href="%s">%s</a>' % (E(href), label)

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path = os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        return '<a class="wc" href="%s">%s</a>' % (E(rel), label)

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_d6, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # Appendix C: the statements, by point
    blocks = []
    for point in sorted(POINT_TITLES, key=lambda p: (p == "E", p)):
        ds = [d for d in cards.values() if d["point"] == point and d["card"]]
        if not ds:
            continue
        head = ("Point %s · %s" % (point, POINT_TITLES[point])) if point != "E" else POINT_TITLES[point]
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""), E(head)))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure", "opaque") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            blocks.append('<div class="card" id="%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s%s · %s</p><pre class="src">%s</pre></div>'
                          % (E(anchor_of(d)), E(d["name"]), kindw, pill(d["word"]), note,
                             where(d), E(d["statement"])))
    appx = "\n".join(blocks)

    # Section 5's table
    rows = []
    for d in cards.values():
        note = E(d["note"]) if d["note"] else ""
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), where(d), pill(d["word"]), note))
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    words = Counter(d["word"] for d in cards.values())
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    summary = ", ".join("%d %s" % (v, k) for k, v in sorted(words.items(), key=lambda kv: -kv[1]))
    text = text.replace("<!--NWORDS-->", E(summary))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    if differs:
        print("NOTE public copy differs from the patterns root outside the cited statements:", ", ".join(sorted(differs)))
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
