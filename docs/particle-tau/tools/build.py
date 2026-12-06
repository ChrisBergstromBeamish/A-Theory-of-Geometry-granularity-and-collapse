# build.py: assemble the working page particle-tau.html ("The tau") from ..\parts\.
# Adapted from TR\docs\particle-electron\tools\build.py (itself from quark-up's, quark-attributes', force-gravity-
# overlap's and GR-Dec 3\doc3's) by BUILD-particle-tau, 6 December 2026; the sources are not changed. What it does:
#   1. reads every cited Lean declaration from its own file, in one of four roots: the local clone of the public
#      repository particle-reconstruction-lean-proofs (its HEAD is v1.2.0), the public repository lean-proofs at its
#      release tag gr-site-v2.26.0 (read with git show at the tag), the patterns root LEAN\patterns
#      (local only, not public), or a working copy in the index repository (a checked draft of another document,
#      proved in scratch, not frozen); finds its line; copies its statement (from the keyword to the ":=" that opens
#      the proof, or a definition whole) character for character; for a frozen target it also copies the goal it
#      closes; a public declaration of the first root is compared with its copy in the patterns root (drift is
#      reported);
#   2. checks that the sixteen census certificates of the tau's rows in edition 3 stand, statement for statement and
#      line for line, in editions 1 and 2;
#   3. tallies, by script, the 144 certificates CompositionEd3.mode_S035_* (the listed modes of the tau): the charge
#      and baryon verdicts across each mode's boundaries, and the strange transfer at each boundary; the tallies go
#      into the page through {{MT:key}};
#   4. checks in exact fractions that the Lean band of the tau's rest energy is the database value less and plus its
#      two errors, and two quadrature sums the page prints;
#   5. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's
#      table of the proofs with their status and their class;
#   6. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   7. fills the placeholders of the hand-written parts:
#        {{L:key}}   a cited declaration: a public one links to its line at its release; one of the patterns root is
#                    printed as code with a dashed frame; one of a working copy links to that copy in the index
#                    repository;
#        {{LS:key}}  the same, followed by its status word;   {{S:key}} the status word alone;
#        {{C:key}}   a link to its statement in Appendix C;
#        {{T:cN}}    a card of this document (its card in Section 4);
#        {{R:path|text}}  a link to a file of the index repository, relative to this page (must exist);
#        {{D6:anchor|text}}  a link to Document 6 (public page), the anchor checked on the local copy;
#        {{MT:key}}  a tally of the mode certificates (step 3);
#   8. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
import subprocess
from collections import Counter
from fractions import Fraction
from decimal import Decimal, getcontext

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\particle-tau
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "particle-tau.html")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
GRP = r"SITES\lean-proofs"
GRP_TAG = "gr-site-v2.26.0"
GRP_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/%s/" % GRP_TAG
PAT = r"LEAN\patterns"
D6_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
          "Conserve-Energy/Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PP, NP, DF = "PROVED, PUBLIC", "PROVED, NOT PUBLIC", "DEFINITION"
GP = "PROVED, PUBLIC, REVIEW PENDING"
SC, GAP = "PROVED IN SCRATCH, CHECKED", "TO COME (DRAFTED WITH GAPS)"
PILL = {DF: "df", PP: "fixed", NP: "np", "TO COME": "tc", SC: "sc", GAP: "tc", GP: "gp"}

PP_DIR = "particle-patterns/ParticlePatterns/"
ED3 = PP_DIR + "CensusEd3/Batch01.lean"
EDS_OTHER = [PP_DIR + "Census/Batch01.lean", PP_DIR + "CensusEd2/Batch01.lean"]
MODES = PP_DIR + "CompositionEd3/Modes01.lean"
TWT = "collapse/collapse-from-observation/CollapseFromObservation/TripsWholeTurn.lean"
CAX = "collapse/collapse-from-observation/CollapseFromObservation/ConservationAxiom.lean"
RE = "internal-wave-speed/InternalWaveSpeed/RestEnergy.lean"
BPO = "../build-particle-overview/codex_draft/BuildParticleOverview.lean"
DEC = "../collapse-decay/codex_draft/CollapseDecay.lean"
GB2 = "../general-batch-2/codex_draft/GeneralBatch2.lean"
MOT = "general-relativity/Proofs/General/Motion.lean"


def X(key, name, root, rel, word, note, point, cls, goal=None):
    return (key, name, root, rel, word, note, point, cls, goal)


def CERT(row, space):
    name = "%s_%s" % (row, space)
    return X("ed3:" + name, name, "PAT", ED3, NP,
             "edition 3; the same statement at the same line in editions 1 and 2 (checked by this build)", "3.1", "K")


def MODE(num, what):
    name = "mode_S035_%d" % num
    return X("mode:" + name, name, "PAT", MODES, NP, what + "; one of the 144 (tallied by this build)", "3.10", "M")


# key, name, root, file, status, note, point, class, goal (file in the public clone, goal name) or None
#   class: G general; I an instance of a general statement (SPECIFIC in form); S specific (a read-back of listed
#   data); K an instance by observation (a census certificate: a constraint at its labels); M a read-back of one
#   listed mode (a constraint check); A arithmetic on source numbers (the relation IMPORT); D a definition;
#   call: held elsewhere, called here; GAP a general statement drafted with named gaps.
DECLS = [
    # 3.1 the observed whole and its census rows
    X("Certifies", "Certifies", "PAT", PP_DIR + "Reconciliation.lean", DF,
      "a passing cell needs a reading; an empty list has its own certificate", "3.1", "D"),
    X("admitted_every_value", "admitted_every_value", "PAT", PP_DIR + "Reconciliation.lean", NP,
      "every row, every space; held for the series at pattern-overview 3.2", "3.1", "call"),
    X("admitted_every_observed", "admitted_every_observed", "PAT", PP_DIR + "Reconciliation.lean", NP,
      "every row, every space; held at pattern-overview 3.2", "3.1", "call"),
    X("alarm_iff", "alarm_iff", "PAT", PP_DIR + "Reconciliation.lean", NP,
      "every row, every space; held at pattern-overview 3.2", "3.1", "call"),
] + [CERT(r, s) for r in ("r0013", "r0014")
     for s in ("electric", "spin", "colour", "flavour", "inertia", "gravity", "receiver", "sector")] + [
    X("spin:r0013", "r0013", "PAT", PP_DIR + "SpinCompositionEd3/Rows01.lean", NP,
      "SpinCompositionEd3: the row result of the tau's row (holder quark-attributes; pattern-spin S5)", "3.1", "K"),
    X("spin:r0014", "r0014", "PAT", PP_DIR + "SpinCompositionEd3/Rows01.lean", NP,
      "SpinCompositionEd3: the row result of the antitau's row (holder quark-attributes; pattern-spin S5)", "3.1",
      "K"),
    X("comp:row0013", "row0013", "PAT", PP_DIR + "CompositionEd3/Rows01.lean", NP,
      "CompositionEd3: no quark content on a lepton code (IMPORT); every composition test NO-READING", "3.1", "K"),
    X("comp:row0014", "row0014", "PAT", PP_DIR + "CompositionEd3/Rows01.lean", NP,
      "CompositionEd3: the same for the antitau's row", "3.1", "K"),
    X("pair_0013_0014", "pair_0013_0014", "PAT", PP_DIR + "PairsEd3.lean", NP,
      "a read-back of the pair check on the two rows; the check is pattern-charge 3.7's", "3.1", "S"),
    X("pair_0013_0013", "pair_0013_0013", "PAT", PP_DIR + "PairsEd3.lean", NP,
      "ALARM on the database's self flag on a charged row; held by pattern-charge 3.7; nothing rests on it", "3.1",
      "S"),
    X("row_counts", "row_counts", "PUB", "Patterns/Finite/Census.lean", PP,
      "a read-back of the listed rows (the frozen list's rows 5, 6 and the wider list's rows 13, 14 among them)",
      "3.1", "S"),
    X("build_particle", "build_particle", "WC", BPO, GAP,
      "the one general construction (build-particle-overview c1); its joint, inventory and bindings gaps", "3.1", "GAP"),
    # 3.2 charge
    X("lattice_iff", "lattice_iff", "PAT", PP_DIR + "Images.lean", NP, "every rational q", "3.2", "G"),
    X("electric_return", "electric_return", "PAT", PP_DIR + "Images.lean", NP,
      "every rational q: admitted exactly when the electric return multiplier is 1", "3.2", "G"),
    X("wave_exists_iff_wholeTurn", "wave_exists_iff_wholeTurn", "PUB", TWT, PP,
      "a wave on the trips exists exactly when the whole-turn test passes", "3.2", "call"),
    X("wave_exists_iff_int", "wave_exists_iff_int", "PUB", TWT, PP, "for s ≠ 0: exactly when J/s is an integer",
      "3.2", "call"),
    X("electric_energy_bound", "electric_energy_bound", "PUB", "Patterns/Analysis/Electric.lean", PP,
      "every finite-energy modal state: E_Q ≥ ω₁|J_Q|", "3.2", "G"),
    X("least_energy_whole_closed", "least_energy_whole_closed", "PUB", "quarks/Quarks/Up/Electric.lean", PP,
      "every share list with a nonzero integer total; a general statement held in the up's case file (moved by quark-up c1)",
      "3.2", "G", ("quarks/Quarks/Up/Targets/Electric.lean", "least_energy_whole_goal")),
    X("collapse_keeps_of_conservation", "collapse_keeps_of_conservation", "PAT", CAX, NP,
      "A3 with ROLLS-OCCUR at the input that collapses (reviewed, CHECK-LIB-ROLLS-OCCUR-AT): every conserved total kept",
      "3.2", "call"),
    # 3.3 spin
    X("spin_projection", "spin_projection", "PAT", PP_DIR + "Images.lean", NP,
      "every rational j: admitted exactly when 2j is a natural number on a winding", "3.3", "G"),
    # 3.4 rest energy
    X("signed_binding", "signed_binding", "PUB", RE, PP, "every D and every store energies: one binding b", "3.4", "G"),
    X("cap_iff_remainder", "cap_iff_remainder", "PUB", RE, PP, "every D, E, remainder; CAP UNTRACED", "3.4", "G"),
    X("unit_charge_size", "unit_charge_size", "PUB", RE, PP,
      "every modal state with |J_Q| = s and E_Q ≤ D, on SPEED-C (HINT) and CAP (UNTRACED)", "3.4", "G"),
    # 3.7 handedness
    X("hand:spin_projection", "spin_projection", "PAT", PP_DIR + "Handedness.lean", NP,
      "HAND-1 T1: the signs of the longitudinal projection; audited at attr-handedness", "3.7", "call"),
    X("no_tag_gate", "no_tag_gate", "PAT", PP_DIR + "Handedness.lean", NP,
      "HAND-1: the Z → τ⁺τ⁻ gate against pair conversion; SPECIFIC; audited by unify-weak", "3.7", "S"),
    # 3.8 survival and channels
    X("survival_product", "survival_product", "WC", DEC, SC,
      "collapse-decay D-1: every sequence of shares p_k; survival 1 at every n exactly when every share is zero",
      "3.8", "call"),
    X("channel_shares", "channel_shares", "WC", DEC, SC,
      "collapse-decay D-8: every finite set of channels partitioning the split share", "3.8", "call"),
    X("poisson_epochs", "poisson_epochs", "WC", DEC, SC,
      "an instance of survival_product: one share at every collapse and a Poisson number of collapses (both UNTRACED)",
      "3.8", "I"),
    X("rate_anchor", "rate_anchor", "WC", DEC, SC,
      "an instance of poisson_epochs: the own-clock mean 1/(r p) fixes only the product r p", "3.8", "I"),
    # 3.9 the options the amount of energy closes
    X("energy_closed", "energy_closed", "WC", DEC, SC,
      "collapse-decay 3.4/3.7: every passing option whose daughters' summed reading of a conserved total exceeds the "
      "parent's is unoccupied; on ROLLS-OCCUR at the parent's own wave", "3.9", "call"),
    # 3.10 totals in every channel
    X("decay_totals_of_conservation", "decay_totals_of_conservation", "WC", DEC, SC,
      "collapse-decay D-6: every grouping into daughters, every conserved reading, every roll from the parent's wave",
      "3.10", "call"),
    X("history_total_kept", "history_total_kept", "WC", GB2, SC,
      "geometry-baryon-constraints C1: every finite history of free steps and occurring collapses", "3.10", "call"),
    X("classified_residual", "classified_residual", "PUB", "Patterns/Finite/Roster.lean", PP,
      "the hadron identity on the 41 classified names (a read-back; the classifications IMPORT); held by "
      "geometry-baryon-constraints 3.2", "3.10", "S"),
    MODE(2, "τ⁻ → e⁻ ν̄_e ν_τ"),
    MODE(1, "τ⁻ → μ⁻ ν̄_μ ν_τ"),
    MODE(12, "τ⁻ → π⁻ ν_τ"),
    MODE(16, "τ⁻ → π⁻ π⁰ ν_τ"),
    MODE(7, "τ⁻ → K⁻ ν_τ: the strange transfer −1"),
    # 3.11 survival in flight
    X("moving_observer_reads", "moving_observer_reads", "GRP", MOT, GP,
      "an observer in motion has the clock rate f/γ and reads every amount at γ times the reading of the observer on "
      "the platform at its place (derived from A3)", "3.11", "call"),
    # 3.12 tau-plus and tau-minus
    X("reversal_readings", "reversal_readings", "WC", BPO, SC,
      "the six readings (readings 1 to 5; the sixth stopped at its readout); held by attr-antiparticle", "3.12",
      "call"),
    # 3.13 constants
    X("constants_procedure", "constants_procedure", "WC", BPO, SC,
      "every allowed set with an agreeing point, every constant, every finite eligible set", "3.13", "call"),
    # 3.14 the family
    X("lepton_ratio", "lepton_ratio", "PUB", "Patterns/Finite/Numerics.lean", PP,
      "arithmetic on three listed rest energies; the relation it evaluates is IMPORT; nothing rests on it", "3.14",
      "A"),
    X("held_out_roots", "held_out_roots", "PUB", "Patterns/Finite/Numerics.lean", PP,
      "every u, b with 3b ≤ 6u²: the roots of the relation 3(b + x²) = 2(u + x)² (the relation IMPORT)", "3.14", "G"),
    X("held_out_values", "held_out_values", "PUB", "Patterns/Finite/Numerics.lean", PP,
      "arithmetic: the held-out root on the printed values (a worked example; the relation IMPORT)", "3.14", "A"),
]

TO_COME = {
    "c1": ("THE INSTANCE", "tau_instance", "TO COME"),
    "c2": ("THE CHARGED FAMILY (held by pattern-flavour)", "charged_family", "TO COME"),
    "c3": ("SURVIVAL READ BY EVERY OBSERVER (held by collapse-decay, D-5)", "survival_read_by_observer", "TO COME"),
    "c4": ("THE TOTALS OF EVERY OPTION (held by collapse-decay D-6 and geometry-baryon-constraints C1)",
           "decay_totals_of_conservation", SC),
}

POINT_TITLES = {
    "3.1": "The observed whole and its census rows",
    "3.2": "Charge",
    "3.3": "Spin",
    "3.4": "Rest energy",
    "3.7": "Handedness",
    "3.8": "Survival and channels",
    "3.9": "The options the amount of energy closes",
    "3.10": "The totals of every option",
    "3.11": "Survival in flight",
    "3.12": "τ⁺ and τ⁻",
    "3.13": "The constants",
    "3.14": "The family",
}
GATE_WORD = {"G": "GENERAL", "I": "INSTANCE of a general statement (SPECIFIC in form)",
             "S": "SPECIFIC (a read-back of listed data)",
             "K": "INSTANCE (a census certificate: a constraint at its labels)",
             "M": "SPECIFIC (a read-back of one listed mode: a constraint check of D-6 and C-4)",
             "A": "ARITHMETIC on source numbers (its relation IMPORT)", "D": "DEFINITION",
             "call": "called (held elsewhere)", "GAP": "GENERAL, drafted with named gaps (held elsewhere)"}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])")


def grp_text(rel):
    r = subprocess.run(["git", "-C", GRP, "show", "%s:%s" % (GRP_TAG, rel)], capture_output=True)
    if r.returncode != 0:
        raise SystemExit("git show failed for %s at %s" % (rel, GRP_TAG))
    return r.stdout.decode("utf-8")


def root_path(root, rel):
    if root == "WC":
        return os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
    if root == "GRP":
        return os.path.join(GRP, rel.replace("/", os.sep))
    base = PUB if root == "PUB" else PAT
    return os.path.join(base, rel.replace("/", os.sep))


def statement_of(lines, i, kind):
    """From line i (0-based): a theorem to the ':=' that opens its proof at bracket depth 0; a definition
    to the first blank line or docstring after it."""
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
                    if re.match(r"\s*let\s", ln) and ":=" not in ln[:j]:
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
    for k, ln in enumerate(lines[i:]):
        if k > 0 and (not ln.strip() or ln.lstrip().startswith("/--") or ln.lstrip().startswith("/-!")
                      or ln.startswith("instance") or ln.startswith("theorem")):
            break
        out.append(ln.rstrip())
    return "\n".join(out).rstrip()


def find_decl_text(text, name, where):
    lines = text.replace("\r", "").split("\n")
    pat = re.compile(DECL_RE % re.escape(name))
    hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
    if len(hits) != 1:
        raise SystemExit("not one declaration of %s in %s: %d" % (name, where, len(hits)))
    k = hits[0]
    kind = pat.match(lines[k]).group(1)
    return k + 1, kind, statement_of(lines, k, kind)


def find_decl(path, name):
    with open(path, encoding="utf-8") as fh:
        return find_decl_text(fh.read(), name, path)


def mode_statement(path, name):
    """A mode certificate's statement: the let-lines are part of the statement (statement_of keeps them)."""
    return find_decl(path, name)


def load_decls():
    cards, drift = {}, []
    for key, name, root, rel, word, note, point, cls, goal in DECLS:
        if key in cards:
            raise SystemExit("listed twice: " + key)
        if root == "GRP":
            line, kind, st = find_decl_text(grp_text(rel), name, GRP_TAG + ":" + rel)
            local = os.path.join(GRP, rel.replace("/", os.sep))
            if os.path.isfile(local) and find_decl(local, name)[2] != st:
                drift.append(key + " (the lean-proofs clone's working tree differs from the tag)")
        else:
            path = root_path(root, rel)
            if not os.path.isfile(path):
                raise SystemExit("no file for %s: %s" % (key, path))
            line, kind, st = find_decl(path, name)
        if "msg_" in st:
            raise SystemExit("a message number in the statement of " + key)
        d = {"key": key, "name": name, "root": root, "file": rel, "word": word, "note": note, "point": point,
             "cls": cls, "line": line, "kind": kind, "statement": st, "goal": None}
        if root == "PUB":
            d["url"] = PUB_URL + rel + "#L%d" % line
            local = os.path.join(PAT, rel.replace("/", os.sep))
            if os.path.isfile(local) and find_decl(local, name)[2] != st:
                drift.append(key)
        if root == "GRP":
            d["url"] = GRP_URL + rel + "#L%d" % line
        if goal:
            grel, gname = goal
            gline, gkind, gst = find_decl(os.path.join(PUB, grel.replace("/", os.sep)), gname)
            local = os.path.join(PAT, grel.replace("/", os.sep))
            if os.path.isfile(local) and find_decl(local, gname)[2] != gst:
                drift.append(gname)
            d["goal"] = {"name": gname, "file": grel, "line": gline, "statement": gst,
                         "url": PUB_URL + grel + "#L%d" % gline}
        cards[key] = d
    return cards, drift


def census_same(cards):
    """The sixteen certificates of edition 3 against editions 1 and 2: same statement, same line."""
    bad = []
    for d in cards.values():
        if d["cls"] != "K" or not d["key"].startswith("ed3:"):
            continue
        for rel in EDS_OTHER:
            line, _k, st = find_decl(os.path.join(PAT, rel.replace("/", os.sep)), d["name"])
            if st != d["statement"] or line != d["line"]:
                bad.append("%s in %s" % (d["name"], rel))
    return bad


def mode_tally():
    """The 144 certificates of the tau's listed modes: charge and baryon verdicts across each mode's boundaries,
    and the strange transfer at each boundary. Also checks that no other Modes file holds a mode of S035."""
    folder = os.path.join(PAT, (PP_DIR + "CompositionEd3").replace("/", os.sep))
    others = 0
    for fn in os.listdir(folder):
        if fn.startswith("Modes") and fn != "Modes01.lean":
            with open(os.path.join(folder, fn), encoding="utf-8") as fh:
                others += len(re.findall(r"^theorem mode_S035_", fh.read(), flags=re.M))
    if others:
        raise SystemExit("mode certificates of S035 outside Modes01.lean: %d" % others)
    with open(os.path.join(PAT, MODES.replace("/", os.sep)), encoding="utf-8") as fh:
        text = fh.read()
    blocks = re.findall(r"^theorem (mode_S035_\d+) :(.*?)(?=^theorem |\Z)", text, flags=re.S | re.M)
    t = Counter()
    t["modes"] = len(blocks)
    for _name, body in blocks:
        ch = re.search(r"across \[[^\]]*charge[^\]]*\] = \.(\w+)", body).group(1)
        ba = re.search(r"across \[[^\]]*baryon[^\]]*\] = \.(\w+)", body).group(1)
        t["charge_" + ch] += 1
        t["baryon_" + ba] += 1
        if ch == "alarm" or ba == "alarm":
            t["alarm"] += 1
        bnds = re.findall(r"let dst\d+ ", body)
        t["boundaries"] += len(bnds)
        if len(bnds) > 1:
            t["multi"] += 1
        vals = re.findall(r"transfer true \.strange inc dst\d+ = (\(some \(?-?\d+\)?\)|none)", body)
        t["strange_stated"] += len(vals)
        if not vals:
            t["no_strange_clause"] += 1
        for v in vals:
            if v == "none":
                t["strange_none"] += 1
            else:
                t["strange_" + re.sub(r"[^\d-]", "", v)] += 1
    t["alarm"] += 0
    return t


def exact_checks():
    """The Lean band of S035M against the database value and its two errors; two quadrature sums."""
    getcontext().prec = 60
    v = Fraction("1776.93246513409")
    lo, hi = Fraction(88842244247117794297, 50000000000000000), Fraction(35540347601760064611, 20000000000000000)
    ok_band = (v - Fraction("0.08758019173411406") == lo) and (v + Fraction("0.08491495391323055") == hi)
    q1 = Decimal(53).sqrt() / 5            # ALAM 96: sqrt(1.4^2 + 0.4^2) = sqrt(53)/5 (units 1e-5)
    q2 = (Decimal("0.13") ** 2 + Decimal("0.04") ** 2).sqrt()   # BARATE 97D: sqrt(0.13^2 + 0.04^2)
    ok_q1 = str(q1).startswith("1.456021977856103")   # the database prints 1.456021977856104
    ok_q2 = str(q2).startswith("0.136014705087354")   # the database prints 0.1360147050873544
    return {"band": ok_band, "lo": str(Decimal(lo.numerator) / Decimal(lo.denominator)),
            "hi": str(Decimal(hi.numerator) / Decimal(hi.denominator)), "alam": ok_q1, "alam_value": str(q1),
            "barate": ok_q2, "barate_value": str(q2)}


def lines_code(st):
    """Each line of a Lean statement in its own code element, so that every line reads as code."""
    return "\n".join("<code>%s</code>" % E(ln) for ln in st.split("\n"))


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    n = E(d["name"])
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "GRP":
        return '<a class="lg" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(d["file"]), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a>' % (E(d["url"]), E(d["file"]), d["line"])
    if d["root"] == "GRP":
        return ('<a class="lg" href="%s"><code>%s</code>, line %d</a> (the public repository lean-proofs at %s)'
                % (E(d["url"]), E(d["file"]), d["line"], GRP_TAG))
    if d["root"] == "WC":
        return ('<a class="wc" href="%s"><code>%s</code></a>, line %d (a checked draft in the index repository, '
                'proved in scratch, not frozen)' % (E(d["file"]), E(d["file"][3:]), d["line"]))
    return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"]), d["line"])


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main():
    cards, drift = load_decls()
    csame = census_same(cards)
    if csame:
        raise SystemExit("census certificates differ between editions: " + ", ".join(csame))
    tally = mode_tally()
    ex = exact_checks()
    if not (ex["band"] and ex["alam"] and ex["barate"]):
        raise SystemExit("an exact check failed: %s" % ex)
    with open(D6_LOCAL, encoding="utf-8") as fh:
        d6_ids = set(re.findall(r'\sid="([^"]+)"', fh.read()))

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
        if n not in cards:
            raise SystemExit("{{C:%s}}: no statement in Appendix C" % n)
        used[n] += 1
        return '<a href="#c-%s">its statement</a>' % E(n.replace(":", "-"))

    def rep_t(m):
        n = m.group(1).strip()
        if n not in TO_COME:
            raise SystemExit("{{T:%s}}: not a card of this document" % n)
        tc_used[n] += 1
        short, lean, word = TO_COME[n]
        lab = ("<code>%s</code>" % E(lean)) if lean else E(short)
        return '<a class="tcl" href="#card-%s">%s (%s)</a> %s' % (n, lab, n, pill(word))

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path = os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        return '<a class="wc" href="%s">%s</a>' % (E(rel), label)

    def rep_d6(m):
        anchor, label = m.group(1).strip(), m.group(2).strip()
        if anchor and anchor not in d6_ids:
            raise SystemExit("{{D6:%s|...}}: Document 6 has no id %s" % (anchor, anchor))
        return '<a class="d6" href="%s">%s</a>' % (E(D6_URL + ("#" + anchor if anchor else "")), label)

    def rep_mt(m):
        k = m.group(1).strip()
        if k not in tally:
            raise SystemExit("{{MT:%s}}: no such tally (%s)" % (k, ", ".join(sorted(tally))))
        return str(tally[k])

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{T:([^}|]+)\}\}", rep_t, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_d6, text)
    text = re.sub(r"\{\{MT:([^}|]+)\}\}", rep_mt, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # Appendix C: the statements, by point
    blocks = []
    for point in sorted(POINT_TITLES, key=lambda p: int(p.split(".")[1])):
        ds = [d for d in cards.values() if d["point"] == point]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""), E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            body = '<pre class="src">%s</pre>' % lines_code(d["statement"])
            if d["goal"]:
                g = d["goal"]
                body += ('<p class="gl">The goal it closes, frozen: <a class="ll" href="%s"><code>%s</code>, line %d</a>'
                         '</p><pre class="src">%s</pre>' % (E(g["url"]), E(g["file"]), g["line"], lines_code(g["statement"])))
            blocks.append('<div class="card" id="c-%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s · class: %s%s · %s</p>%s</div>'
                          % (E(d["key"].replace(":", "-")), E(d["name"]), kindw, pill(d["word"]),
                             E(GATE_WORD[d["cls"]]), note, where(d), body))
    appx = "\n".join(blocks)

    rows = []
    for d in cards.values():
        if d["kind"] in ("def", "abbrev", "structure"):
            continue
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), where(d), pill(d["word"]), E(GATE_WORD[d["cls"]]),
                       E(d["note"]) if d["note"] else ""))
    tc_rows = []
    for n, (short, lean, word) in TO_COME.items():
        lab = ("<code>%s</code>" % E(lean)) if lean else E(short)
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s">%s</a></td><td>%s</td><td>%s</td></tr>'
                       % (E(n), E(n), lab, E(short), pill(word)))
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    text = text.replace("<!--S5TOCOME-->", "\n".join(tc_rows))
    words = Counter(d["word"] for d in cards.values())
    classes = Counter(d["cls"] for d in cards.values())
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5TOCOME|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("classes", dict(classes))
    print("census certificates: edition 3's sixteen for the tau stand unchanged in editions 1 and 2")
    print("mode certificates of S035:", dict(sorted(tally.items())))
    print("exact checks:", ex)
    print("cards cited:", dict(tc_used))
    print("statements or goals that differ between the public clone and the patterns root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
