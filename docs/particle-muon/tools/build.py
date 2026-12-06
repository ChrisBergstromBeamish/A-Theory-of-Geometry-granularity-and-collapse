# build.py: assemble the working page particle-muon.html ("The muon") from ..\parts\.
# Adapted from TR\docs\particle-electron\tools\build.py (itself from quark-up's, quark-attributes',
# force-gravity-overlap's and GR-Dec 3\doc3's) by BUILD-particle-muon, 6 December 2026; the source is not changed.
# Changes: the page's name; the declarations of the muon (its census rows r0011, r0012, its row results, the pair
# alarm on the census's self flag, HAND-1's two named transitions, the decay draft's survival statements, the
# numerics on the three leptons); a second public root, the general-relativity repository lean-proofs at its
# release tag gr-site-v2.26.0, for moving_observer_reads (class "lg"); twelve points; the muon's cards.
# What it does:
#   1. reads every cited Lean declaration from its own file, in one of four roots: the local clone of the public
#      repository particle-reconstruction-lean-proofs (its HEAD is v1.2.0), the local clone of the public
#      repository lean-proofs (its HEAD is gr-site-v2.26.0), the patterns root LEAN\patterns
#      (local only, not public), or a working copy in the index repository (a checked draft of another document,
#      proved in scratch, not frozen); finds its line; copies its statement (from the keyword to the ":=" that
#      opens the proof, or a definition whole) character for character; for a frozen target it also copies the
#      goal it closes; a public declaration of the particle repository is compared with its copy in the patterns
#      root (drift is reported);
#   2. checks that the sixteen census certificates of edition 3 stand, statement for statement, in editions 1 and 2;
#   3. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's
#      table of the proofs with their status and their class;
#   4. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   5. fills the placeholders of the hand-written parts:
#        {{L:key}}   a cited declaration: a public one links to its line in its public repository at its tag;
#                    one of the patterns root is printed as code with a dashed frame; one of a working copy links
#                    to that copy in the index repository;
#        {{LS:key}}  the same, followed by its status word;   {{S:key}} the status word alone;
#        {{C:key}}   a link to its statement in Appendix C;
#        {{T:cN}}    a card of this document still to come (its card in Section 4);
#        {{R:path|text}}  a link to a file of the index repository, relative to this page (must exist);
#        {{D6:anchor|text}}  a link to Document 6 (public page), the anchor checked on the local copy;
#   6. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\particle-muon
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "particle-muon.html")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
GRPUB = r"SITES\lean-proofs"
GRPUB_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/gr-site-v2.26.0/"
PAT = r"LEAN\patterns"
D6_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
          "Conserve-Energy/Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PP, NP, DF = "PROVED, PUBLIC", "PROVED, NOT PUBLIC", "DEFINITION"
SC, GAP = "PROVED IN SCRATCH, CHECKED", "TO COME (DRAFTED WITH GAPS)"
PR = "PROVED, PUBLIC, REVIEWED"
PILL = {DF: "df", PP: "fixed", NP: "np", "TO COME": "tc", SC: "sc", GAP: "tc", PR: "fixed"}

PP_DIR = "particle-patterns/ParticlePatterns/"
ED3 = PP_DIR + "CensusEd3/Batch01.lean"
EDS_OTHER = [PP_DIR + "Census/Batch01.lean", PP_DIR + "CensusEd2/Batch01.lean"]
TWT = "collapse/collapse-from-observation/CollapseFromObservation/TripsWholeTurn.lean"
CAX = "collapse/collapse-from-observation/CollapseFromObservation/ConservationAxiom.lean"
RE = "internal-wave-speed/InternalWaveSpeed/RestEnergy.lean"
BPO = "../build-particle-overview/codex_draft/BuildParticleOverview.lean"
DEC = "../collapse-decay/codex_draft/CollapseDecay.lean"
MOT = "general-relativity/Proofs/General/Motion.lean"
NUM = "Patterns/Finite/Numerics.lean"


def X(key, name, root, rel, word, note, point, cls, goal=None):
    return (key, name, root, rel, word, note, point, cls, goal)


def CERT(row, space):
    name = "%s_%s" % (row, space)
    return X("ed3:" + name, name, "PAT", ED3, NP,
             "edition 3; the same statement at the same line in editions 1 and 2 (checked by this build)", "3.1", "K")


# key, name, root, file, status, note, point, class, goal (file in the public clone, goal name) or None
#   class: G general; S specific; K an instance by observation (a census certificate or row result: a constraint
#   at its labels); I an instance of a general statement held elsewhere (by substitution); A arithmetic on source
#   numbers (the relation IMPORT); D a definition; call: held elsewhere, called here; GAP a general statement
#   drafted with named gaps.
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
] + [CERT(r, s) for r in ("r0011", "r0012")
     for s in ("electric", "spin", "colour", "flavour", "inertia", "gravity", "receiver", "sector")] + [
    X("sc3:r0011", "r0011", "PAT", PP_DIR + "SpinCompositionEd3/Rows01.lean", NP,
      "the row result of CEN-0011 (its spin label IMPORT, an assignment); held by quark-attributes (pattern-spin S5)",
      "3.1", "K"),
    X("sc3:r0012", "r0012", "PAT", PP_DIR + "SpinCompositionEd3/Rows01.lean", NP,
      "the row result of CEN-0012 (its spin label IMPORT, an assignment); held by quark-attributes (pattern-spin S5)",
      "3.1", "K"),
    X("pair_0011_0011", "pair_0011_0011", "PAT", PP_DIR + "PairsEd3.lean", NP,
      "ALARM on the listing's self flag on a charged row (a database oddity); held by pattern-charge 3.7, resolved by "
      "the explicit rows; nothing rests on it", "3.1", "S"),
    X("row_counts", "row_counts", "PUB", "Patterns/Finite/Census.lean", PP,
      "a read-back of the listed rows (the frozen list's rows 3, 4 and the wider list's rows 11, 12 among them)",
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
    # 3.3 spin
    X("spin_projection", "spin_projection", "PAT", PP_DIR + "Images.lean", NP,
      "every rational j: admitted exactly when 2j is a natural number on a winding", "3.3", "G"),
    # 3.4 rest energy
    X("signed_binding", "signed_binding", "PUB", RE, PP, "every D and every store energies: one binding b", "3.4", "G"),
    X("cap_iff_remainder", "cap_iff_remainder", "PUB", RE, PP, "every D, E, remainder; CAP UNTRACED", "3.4", "G"),
    X("unit_charge_size", "unit_charge_size", "PUB", RE, PP,
      "every modal state with |J_Q| = s and E_Q ≤ D, on SPEED-C (HINT) and CAP (UNTRACED)", "3.4", "G"),
    X("doublet_rest_size", "doublet_rest_size", "PUB", RE, PP,
      "every occupied closed spin doublet, every n ≥ 1, on CAP (UNTRACED) and SPEED-C (HINT)", "3.4", "G"),
    # 3.7 handedness
    X("hand:spin_projection", "spin_projection", "PAT", PP_DIR + "Handedness.lean", NP,
      "HAND-1 T1: the signs of the longitudinal projection; audited at attr-handedness", "3.7", "call"),
    X("pair_and_muon", "pair_and_muon", "PAT", PP_DIR + "Handedness.lean", NP,
      "two named transitions (γ → e⁻e⁺ and μ⁻ → e⁻ν̄_eν_μ), by decide; audited at attr-handedness and unify-weak",
      "3.7", "S"),
    X("no_new_anti_separator", "no_new_anti_separator", "PAT", PP_DIR + "Handedness.lean", NP,
      "the same two named transitions; audited at attr-handedness and unify-weak", "3.7", "S"),
    # 3.8 survival
    X("survival_product", "survival_product", "WC", DEC, SC,
      "collapse-decay D-1: every sequence of shares; checked, AGREE (recomputed)", "3.8", "call"),
    X("poisson_epochs", "poisson_epochs", "WC", DEC, SC,
      "instance of survival_product: one share at every collapse and a Poisson number of collapses (both UNTRACED)",
      "3.8", "I"),
    X("rate_anchor", "rate_anchor", "WC", DEC, SC,
      "TM-10: the Poisson instance (checked, AGREE AFTER CORRECTION C3); the own-clock mean 1/(rp) fixes only rp",
      "3.8", "I"),
    X("decay_totals_of_conservation", "decay_totals_of_conservation", "WC", DEC, SC,
      "collapse-decay D-6: every grouping, every conserved reading, every roll; on A3 with ROLLS-OCCUR at the "
      "parent's wave (AGREE AFTER CORRECTION C1, C4)", "3.8", "call"),
    X("collapse_keeps_of_conservation", "collapse_keeps_of_conservation", "PAT", CAX, NP,
      "A3 with ROLLS-OCCUR at the input that collapses (reviewed, CHECK-LIB-ROLLS-OCCUR-AT)", "3.8", "call"),
    X("channel_shares", "channel_shares", "WC", DEC, SC,
      "collapse-decay D-8: every survival sequence and every finite set of channels; checked, AGREE", "3.8", "call"),
    X("constant_channels", "constant_channels", "WC", DEC, SC,
      "instance of channel_shares: constant channel shares give p_f/p", "3.8", "I"),
    # 3.9 survival in motion
    X("moving_observer_reads", "moving_observer_reads", "GRPUB", MOT, PR,
      "Part I (general relativity): every velocity below C, every clock rate and amount at the place; f/γ", "3.9",
      "call"),
    # 3.10 mu+ and mu-
    X("reversal_readings", "reversal_readings", "WC", BPO, SC,
      "the six readings (readings 1 to 5; the sixth stopped at its readout); held by attr-antiparticle", "3.10",
      "call"),
    X("clocks_from_e6", "clocks_from_e6", "PAT", PP_DIR + "AntiParityDecide.lean", NP,
      "every J > 0, e, a: e + a = 2e gives a = e and one clock product", "3.10", "G"),
    # 3.11 constants
    X("constants_procedure", "constants_procedure", "WC", BPO, SC,
      "every allowed set with an agreeing point, every constant, every finite eligible set", "3.11", "call"),
    # 3.12 the family
    X("lepton_ratio", "lepton_ratio", "PUB", NUM, PP,
      "arithmetic on three listed rest energies; the relation it evaluates is IMPORT; nothing rests on it", "3.12",
      "A"),
    X("held_out_roots", "held_out_roots", "PUB", NUM, PP,
      "every u, b with 3b ≤ 6u², both signs: the algebra of the same relation (IMPORT); nothing rests on it", "3.12",
      "G"),
    X("held_out_values", "held_out_values", "PUB", NUM, PP,
      "the two roots on the listed D_e, D_μ (arithmetic; the relation IMPORT); nothing rests on it", "3.12", "A"),
    X("pion_reconstruction", "pion_reconstruction", "PUB", NUM, PP,
      "arithmetic on DAUM 2019's own inputs (D_μ = 105.6583745, not the listing's); the pion's, nothing rests on it "
      "here", "3.12", "A"),
]

TO_COME = {
    "c1": ("THE INSTANCE", "muon_instance"),
    "c2": ("THE SPIN COEFFICIENT", "muon_spin_coefficient"),
    "c3": ("THE CHARGED FAMILY (held by pattern-flavour)", "charged_family"),
    "c4": ("SURVIVAL READ BY EVERY OBSERVER (held by collapse-decay, D-5)", "survival_read_by_observer"),
}

POINT_TITLES = {
    "3.1": "The observed whole and its census rows",
    "3.2": "Charge",
    "3.3": "Spin",
    "3.4": "Rest energy",
    "3.7": "Handedness",
    "3.8": "Survival",
    "3.9": "Survival read by every observer",
    "3.10": "μ⁺ and μ⁻",
    "3.11": "The constants",
    "3.12": "The family",
}
GATE_WORD = {"G": "GENERAL", "S": "SPECIFIC", "K": "INSTANCE (by observation: a constraint at its labels)",
             "I": "INSTANCE (of a general statement on file, by substitution)",
             "A": "ARITHMETIC on source numbers (its relation IMPORT)", "D": "DEFINITION",
             "call": "called (held elsewhere)", "GAP": "GENERAL, drafted with named gaps (held elsewhere)"}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])")


def root_path(root, rel):
    if root == "WC":
        return os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
    base = {"PUB": PUB, "GRPUB": GRPUB}.get(root, PAT)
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


def find_decl(path, name):
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().replace("\r", "").split("\n")
    pat = re.compile(DECL_RE % re.escape(name))
    hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
    if len(hits) != 1:
        raise SystemExit("not one declaration of %s in %s: %d" % (name, path, len(hits)))
    k = hits[0]
    kind = pat.match(lines[k]).group(1)
    return k + 1, kind, statement_of(lines, k, kind)


def load_decls():
    cards, drift = {}, []
    for key, name, root, rel, word, note, point, cls, goal in DECLS:
        if key in cards:
            raise SystemExit("listed twice: " + key)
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
        if root == "GRPUB":
            d["url"] = GRPUB_URL + rel + "#L%d" % line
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


def lines_code(st):
    """Each line of a Lean statement in its own code element, so that every line reads as code."""
    return "\n".join("<code>%s</code>" % E(ln) for ln in st.split("\n"))


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    n = E(d["name"])
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "GRPUB":
        return '<a class="lg" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(d["file"]), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a>' % (E(d["url"]), E(d["file"]), d["line"])
    if d["root"] == "GRPUB":
        return ('<a class="lg" href="%s"><code>%s</code>, line %d</a> (lean-proofs, tag gr-site-v2.26.0)'
                % (E(d["url"]), E(d["file"]), d["line"]))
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
        short, lean = TO_COME[n]
        lab = ("<code>%s</code>" % E(lean)) if lean else E(short)
        return '<a class="tcl" href="#card-%s">%s (%s)</a> %s' % (n, lab, n, pill("TO COME"))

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

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{T:([^}|]+)\}\}", rep_t, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_d6, text)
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
    for n, (short, lean) in TO_COME.items():
        lab = ("<code>%s</code>" % E(lean)) if lean else E(short)
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s">%s</a></td><td>%s</td><td>%s</td></tr>'
                       % (E(n), E(n), lab, E(short), pill("TO COME")))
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
    print("census certificates: edition 3's sixteen stand unchanged in editions 1 and 2")
    print("cards to come cited:", dict(tc_used))
    print("statements or goals that differ between the public clone and the patterns root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
