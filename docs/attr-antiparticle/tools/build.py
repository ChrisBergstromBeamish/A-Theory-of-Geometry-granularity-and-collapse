# build.py: assemble the working page attr-antiparticle.html ("What tells a particle from its antiparticle:
# baryon number, isospin and signed flavour") from ..\parts\. Adapted (BUILD-attr-antiparticle, 6 December
# 2026) from attr-standing-waves' copy (itself from collapse-velocity's, from force-gravity-overlap's copy of
# GR-Dec 3\doc3\tools\build.py); none of them is changed. Changed here: the list of cited declarations (the
# antiparticle's Lean: the patterns root's particle-patterns and collapse libraries, local only; the public
# lean-proofs and particle-reconstruction-lean-proofs; three working copies in the index repository); a
# namespaced Lean name (Pilot.Closed.E_VAR_phase) is found by its full name; links to Documents 10 and 11
# ({{D10:}}, {{D11:}}), their anchors checked on the local copies; the status SPECIFIC; --dump writes every
# cited statement to a text file for reading; a `let x :=` inside a statement no longer ends it. What it does:
#   1. reads every cited Lean declaration from its own file; finds its line; copies its statement (from the
#      keyword to the ":=" that opens the proof, or a definition whole) character for character;
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's
#      table of the declarations with their status;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders:
#        {{L:key}}     a cited declaration: a public one links to its line in the public repository; an index
#                      working copy links to its file; a patterns-root one is printed as code;
#        {{LS:key}}    the same, followed by its status word;
#        {{S:key}}     the status word alone;
#        {{C:key}}     a link to its statement in Appendix C;
#        {{D6:anchor|text}}, {{D10:anchor|text}}, {{D11:anchor|text}}  a link to Document 6, 10 or 11 (public
#                      pages), the anchor checked on the local copy;
#        {{R:path|text}}  a link to a file of the index repository, relative to this page; it must exist;
#   5. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py        (or: build.py --dump PATH, to write the statements only)
import html
import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\attr-antiparticle
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "attr-antiparticle.html")
PUB = r"SITES\lean-proofs\general-relativity"
PUB_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/"
PRL = r"SITES\particle-reconstruction-lean-proofs"
PRL_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/main/"
PAT = r"LEAN\patterns"
SITE = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
        "Conserve-Energy/")
DOCS = {
    "D6": "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html",
    "D10": ("Document_10_One_Causal_Boundary_for_Every_Observer_Holds_Exactly_Where_the_Integral_of_f_dr_"
            "Between_Them_Is_Zero.html"),
    "D11": ("Document_11_As_Time_Along_a_Body_Has_No_Bound_Where_the_Clock_Rate_Is_Zero_and_Runs_the_Other_"
            "Way_Past_It_in_Every_Continued_Account_of_an_Observer_in_Free_Motion.html"),
}

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED": "fixed", "PROVED, REVIEW PENDING": "rp",
        "PROVED, REVIEWED, NOT PUBLIC": "np", "PROVED, NOT PUBLIC": "np", "PROVED IN SCRATCH": "vr",
        "SPECIFIC": "sp", "TO COME": "tc"}

PP = "particle-patterns/ParticlePatterns/"
REV = PP + "Reversal.lean"
AP = PP + "AntiParity.lean"
APD = PP + "AntiParityDecide.lean"
TPP = PP + "TwoPhotonParity.lean"
CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
GB1F = "docs/general-batch-1/codex_draft/GeneralBatch1.lean"
ASWF = "docs/attr-standing-waves/codex_draft/AttrStandingWaves.lean"
BPOF = "docs/build-particle-overview/codex_draft/BuildParticleOverview.lean"

LOC = "patterns root, local only, not public"
S4N = ("S4 (RECON-S4): kernel audit, standard axioms only; one independent review under the Iron Man protocol "
       "and its disposition (particle-patterns README); " + LOC)
S4A = ("added to Reversal.lean in ANTI-P: standard axioms only; one independent review under the Iron Man "
       "protocol and one round of edits (particle-patterns README); " + LOC)
APN = ("ANTI-P: standard axioms only; one independent review under the Iron Man protocol and one round of edits "
       "(particle-patterns README); " + LOC)
APR = APN + "; added in that round of edits"
AP2N = ("ANTI-P2: standard axioms only; one independent review under the Iron Man protocol, its 16 findings "
        "applied in one round (particle-patterns README); " + LOC)
TPPN = ("TPP-1: lake build and leanchecker exit 0, standard axioms only; no independent review on file; " + LOC)
REVCOL = ("first independent review CHECK-LIB-ROLLS-OCCUR-AT (5 December 2026), its wording corrections applied "
          "(LEAN-ROLLS-AT-WORDING); held by object-collapse; " + LOC)
NOREV = LOC + "; no independent review of the module on file"


def gb1(n, verdict):
    return ("GeneralBatch1, section ANTI, as corrected (fix 4, 5 December 2026): compiled in the patterns root, "
            "exit 0, standard axioms only; CHECK-DRAFT-GENERAL-BATCH-1 declaration %d: %s; not yet frozen or "
            "placed" % (n, verdict))


ASW = ("attr-standing-waves' draft of 4 December 2026, checked (AGREE); not yet frozen or placed; held by "
       "attr-standing-waves (C5)")
BPO = ("build-particle-overview's draft, CHECK-DRAFT-BUILD-OVERVIEW declaration 11: AGREE, GENERAL; not in the "
       "library (its home is the controller's call)")
PRLR = "public, particle-reconstruction-lean-proofs; reviewed (plan/PROOFS.json)"

# (key, Lean name, root, file, status word, note, point, card in Appendix C?)
DECLS = [
    # 3.1 the exact reversal
    ("reverse", "reverse", "PAT", REV, "DEFINITION", "𝒞: D on every electric mode, the colour and flavour actions, "
     "the identity on spin, inertia and the gravitational coupling, −1 on the receiver; " + LOC, "3.1", True),
    ("twice", "twice", "PAT", REV, "PROVED, REVIEWED, NOT PUBLIC", S4N, "3.1", True),
    ("charge_odd", "charge_odd", "PAT", REV, "PROVED, REVIEWED, NOT PUBLIC", S4N, "3.1", True),
    ("stores_even", "stores_even", "PAT", REV, "PROVED, REVIEWED, NOT PUBLIC", S4N, "3.1", True),
    ("rest_even", "rest_even", "PAT", REV, "PROVED, REVIEWED, NOT PUBLIC", S4N, "3.1", True),
    ("rest_with_interaction_even", "rest_with_interaction_even", "PAT", REV, "PROVED, REVIEWED, NOT PUBLIC", S4A,
     "3.1", True),
    ("electric_family_sum", "electric_family_sum", "PAT", REV, "PROVED, REVIEWED, NOT PUBLIC", S4A, "3.1", True),
    ("anti_twice", "anti_twice", "PAT", AP, "PROVED, REVIEWED, NOT PUBLIC", APN, "3.1", True),
    ("anti_charge", "anti_charge", "PAT", AP, "PROVED, REVIEWED, NOT PUBLIC", APN, "3.1", True),
    ("anti_colour", "anti_colour", "PAT", AP, "PROVED, REVIEWED, NOT PUBLIC", APN, "3.1", True),
    ("anti_flavour", "anti_flavour", "PAT", AP, "PROVED, REVIEWED, NOT PUBLIC", APN, "3.1", True),
    ("anti_rest", "anti_rest", "PAT", AP, "PROVED, REVIEWED, NOT PUBLIC", APN, "3.1", True),
    # 3.2 the reversed wave passes the standing-wave test exactly when the original does
    ("conjugate_trip", "conjugate_trip", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.2", True),
    ("one_changed_joint_factor", "one_changed_joint_factor", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N,
     "3.2", True),
    ("domain_tests_general", "domain_tests_general", "WC", ASWF, "PROVED IN SCRATCH",
     ASW.replace("(C5)", "(C3)"), "3.2", True),
    ("conjugate_domains", "conjugate_domains", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC",
     AP2N + "; an INSTANCE (Fin 7) of domain_tests_general", "3.2", True),
    ("extra_turn", "extra_turn", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC",
     AP2N + "; an INSTANCE (Fin 7) of domain_tests_general", "3.2", True),
    ("extra_space_tests", "extra_space_tests", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC",
     AP2N + "; an INSTANCE (Fin 7) of domain_tests_general", "3.2", True),
    # 3.3 G4's continuation
    ("cont", "cont", "WC", GB1F, "DEFINITION", "the continuation x_j ↦ i x_j on a chosen set of coordinates", "3.3",
     True),
    ("form", "form", "WC", GB1F, "DEFINITION", "the real bilinear reading β on complex vectors", "3.3", True),
    ("continued_readings_general", "continued_readings_general", "WC", GB1F, "PROVED IN SCRATCH",
     gb1(11, "AGREE AFTER CORRECTION (D5, a label; applied)") + "; card C1", "3.3", True),
    ("plane_test", "plane_test", "WC", GB1F, "PROVED IN SCRATCH",
     gb1(14, "AGREE") + "; an INSTANCE of continued_readings_general (the plane with ε)", "3.3", True),
    ("diagonal_test", "diagonal_test", "WC", GB1F, "PROVED IN SCRATCH",
     gb1(15, "AGREE") + "; an INSTANCE of continued_readings_general (β = δ)", "3.3", True),
    ("two_squares", "two_squares", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.3", True),
    ("partial_rotation", "partial_rotation", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC",
     AP2N + "; diagonal_test on a subtype (not yet shown)", "3.3", True),
    ("continued_cycle", "continued_cycle", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.3", True),
    ("continued_length_trip", "continued_length_trip", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.3", True),
    ("one_coordinate", "one_coordinate", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC",
     AP2N + "; its circulation clauses an INSTANCE of continued_readings_general (K5b)", "3.3", True),
    ("continued_real_clock", "continued_real_clock", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC",
     AP2N + "; its circulation clause an INSTANCE of continued_readings_general (K5a)", "3.3", True),
    ("hermitian_real_clock", "hermitian_real_clock", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.3", True),
    ("continued_joint_clock", "continued_joint_clock", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.3", True),
    ("added_direction", "added_direction", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.3", True),
    ("spectator_readout", "spectator_readout", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.3", True),
    # 3.4 the six readings
    ("reversal_readings", "reversal_readings", "WC", BPOF, "PROVED IN SCRATCH", BPO, "3.4", True),
    # 3.5 annihilation as the constraint
    ("signed_content", "signed_content", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.5", True),
    ("neither_meets_both", "neither_meets_both", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.5", True),
    # 3.6 a pair's amounts and clocks
    ("creation_and_annihilation", "creation_and_annihilation", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N,
     "3.6", True),
    ("clocks_from_e6", "clocks_from_e6", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.6", True),
    ("joint_rate_real", "joint_rate_real", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.6", True),
    ("equivalent_clocks", "equivalent_clocks", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.6", True),
    ("real_clock_factor", "real_clock_factor", "PAT", AP, "PROVED, REVIEWED, NOT PUBLIC", APR, "3.6", True),
    # 3.7 the run through Granularity and the Collapse
    ("Conservation", "Conservation", "PAT", CFO + "ConservationAxiom.lean", "DEFINITION",
     "A3 item 5 entering as a hypothesis; " + LOC, "3.7", True),
    ("collapse_keeps_of_conservation", "collapse_keeps_of_conservation", "PAT", CFO + "ConservationAxiom.lean",
     "PROVED, REVIEWED, NOT PUBLIC", REVCOL, "3.7", True),
    ("separate_totals_kept", "separate_totals_kept", "PAT", CFO + "TotalsKept.lean", "PROVED, NOT PUBLIC", NOREV,
     "3.7", True),
    ("weightedTotal", "weightedTotal", "PAT", CFO + "TotalsKept.lean", "DEFINITION", LOC, "3.7", True),
    ("kept_totals_allow_absence", "kept_totals_allow_absence", "WC", GB1F, "PROVED IN SCRATCH",
     gb1(12, "AGREE AFTER CORRECTION (D6; applied)") + "; card OC-2, held by object-collapse; register R332",
     "3.7", True),
    ("pair_absence_test", "pair_absence_test", "WC", GB1F, "PROVED IN SCRATCH",
     gb1(16, "AGREE") + "; an INSTANCE of kept_totals_allow_absence, stated as signed_total_allows_pair_absence "
     "(KB3)", "3.7", True),
    ("signed_total_allows_pair_absence", "signed_total_allows_pair_absence", "PAT", CFO + "TotalsKept.lean",
     "SPECIFIC", NOREV + "; two modes: an INSTANCE of kept_totals_allow_absence (KB3), which replaces it "
     "(proof gate 9)", "3.7", True),
    ("empty_output_requires_empty_input", "empty_output_requires_empty_input", "PAT", APD,
     "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.7", True),
    ("light_label_every_frame", "light_label_every_frame", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N,
     "3.7", True),
    ("creation_sum", "creation_sum", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.7", True),
    ("squares_or_amplitudes", "squares_or_amplitudes", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.7",
     True),
    ("odd_partner_sum", "odd_partner_sum", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.7", True),
    ("control_half", "control_half", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC",
     AP2N + "; a counterexample over every n (a non-implication)", "3.7", True),
    # 3.8 the pair's parity
    ("mirror_square", "mirror_square", "PAT", AP, "PROVED, REVIEWED, NOT PUBLIC", APN, "3.8", True),
    ("s4_reversal_on_mturn", "s4_reversal_on_mturn", "PAT", AP, "PROVED, REVIEWED, NOT PUBLIC", APR, "3.8", True),
    ("readings", "readings", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.8", True),
    ("phase_on_wave", "phase_on_wave", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.8", True),
    ("odd_pair_orbital", "odd_pair_orbital", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.8", True),
    ("odd_ground_verdict", "odd_ground_verdict", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC",
     AP2N + "; an INSTANCE (L = 0) of odd_pair_orbital", "3.8", True),
    ("ratio_and_no_preference_give_odd", "ratio_and_no_preference_give_odd", "PAT", TPP, "PROVED, NOT PUBLIC",
     TPPN, "3.8", True),
    # 3.9 a boundary between matter and antimatter
    ("common_base_side", "common_base_side", "PAT", APD, "PROVED, REVIEWED, NOT PUBLIC", AP2N, "3.9", True),
    ("own_length_surface_of_every_observer", "own_length_surface_of_every_observer", "PUB",
     "Proofs/General/CausalBoundary.lean", "PROVED", "Document 10's own Lean; REV-9 and REV-10, their corrections "
     "applied", "3.9", True),
    ("boundary_example", "boundary_example", "PAT", APD, "SPECIFIC",
     AP2N + "; a number from the older relativity pages; replaced by Document 11's general statements", "3.9",
     True),
    # 3.10 room for baryon number, isospin and signed flavour
    ("oscillator_invariants", "oscillator_invariants", "PRL", "Patterns/Analysis/Electric.lean", "PROVED", PRLR,
     "3.10", True),
    ("circular_witness", "circular_witness", "PRL", "Patterns/Finite/Algebra.lean", "PROVED", PRLR, "3.10", True),
    ("E_VAR_phase", "Pilot.Closed.E_VAR_phase", "PRL", "Pilot/R/Charge.lean", "PROVED, REVIEW PENDING",
     "public, particle-reconstruction-lean-proofs; no independent review on file (plan/PROOFS.json); one mode "
     "under the coupling", "3.10", True),
    ("modal_room_general", "modal_room_general", "WC", GB1F, "PROVED IN SCRATCH",
     gb1(13, "AGREE AFTER CORRECTION (D7, the identification AS-P11 named; applied)") + "; card C3", "3.10", True),
    ("roster_room", "roster_room", "WC", GB1F, "PROVED IN SCRATCH",
     gb1(17, "AGREE AFTER CORRECTION (D8, a label; applied)") + "; an INSTANCE of modal_room_general on the 41 "
     "listed rows: a constraint check", "3.10", True),
    # 3.11 how the decision would be made
    ("existing_readings_carry_iff", "existing_readings_carry_iff", "WC", ASWF, "PROVED IN SCRATCH", ASW, "3.11",
     True),
    ("separating_pair_iff", "separating_pair_iff", "WC", ASWF, "PROVED IN SCRATCH", ASW, "3.11", True),
]

POINT_TITLES = {
    "3.1": "Every whole has an exact reversal",
    "3.2": "The reversed wave is a standing wave exactly when the original is",
    "3.3": "One distance made imaginary",
    "3.4": "The six readings of the antiparticle",
    "3.5": "Annihilation as the constraint",
    "3.6": "A pair's amounts of energy and clocks, from conservation",
    "3.7": "The run through Granularity and the Collapse",
    "3.8": "The pair's parity",
    "3.9": "A boundary between matter and antimatter",
    "3.10": "Room for baryon number, isospin and signed flavour",
    "3.11": "How the decision would be made",
}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure|opaque|inductive)\s+%s(?=[\s:({\[]|$)")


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
                    # a `let x := ...` binding inside the statement is not the proof's opening
                    if re.search(r"\blet\s+[^\s:=]+(?:\s*:\s*[^=]+)?\s*$", ln[:j]):
                        j += 2
                        continue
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
            if statement_of(plines, pk, pkind) != d["statement"]:
                raise SystemExit("the public copy and the patterns root differ at %s in %s" % (name, rel))
            if pk != k or plines != lines:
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


def dump(cards, path):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        for d in cards.values():
            fh.write("== %s  [%s]  %s:%d  %s\n%s\n\n" % (d["key"], d["point"], d["file"], d["line"], d["word"],
                                                       d["statement"]))
    print("dumped", len(cards), "statements to", path)


def main():
    with open(os.path.join(GR, "project", "general_links.json"), encoding="utf-8") as fh:
        general = json.load(fh)
    cards, differs = load_decls(general)
    if len(sys.argv) > 2 and sys.argv[1] == "--dump":
        dump(cards, sys.argv[2])
        return
    doc_ids = {k: ids_of(os.path.join(GR, v)) for k, v in DOCS.items()}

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

    def rep_doc(m):
        which, anchor, label = m.group(1), m.group(2).strip(), m.group(3).strip()
        if anchor and anchor not in doc_ids[which]:
            raise SystemExit("{{%s:%s|...}}: the document has no id %s" % (which, anchor, anchor))
        href = SITE + DOCS[which] + ("#" + anchor if anchor else "")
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
    text = re.sub(r"\{\{(D6|D10|D11):([^}|]*)\|([^}]+)\}\}", rep_doc, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # Appendix C: the statements, by point
    blocks = []
    for point in sorted(POINT_TITLES, key=lambda p: [int(x) for x in p.split(".")]):
        ds = [d for d in cards.values() if d["point"] == point and d["card"]]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""),
                                                  E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure", "opaque", "inductive") else "theorem"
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
