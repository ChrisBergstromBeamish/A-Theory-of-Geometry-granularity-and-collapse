# build.py: assemble the working page particle-z.html ("The Z boson") from ..\parts\.
# Adapted from TR\docs\particle-electron\tools\build.py (itself from quark-up's, quark-attributes',
# force-gravity-overlap's and GR-Dec 3\doc3's) by BUILD-particle-z, 6 December 2026; the sources are not changed.
# Changes: the page's name; the declarations of the Z (its eight census certificates, its 31 mode certificates,
# its read-backs, the reversal statements, HAND-1's Z statements, the decay draft's D-1, D-6, D-8 and 3.7);
# a status word for statements proved and reviewed but not public; the eight points of this page. What it does:
#   1. reads every cited Lean declaration from its own file, in one of three roots: the local clone of the public
#      repository particle-reconstruction-lean-proofs (its HEAD is v1.2.0), the patterns root
#      LEAN\patterns (local only, not public), or a working copy in the index repository (a checked
#      draft of another document, proved in scratch, not frozen); finds its line; copies its statement (from the
#      keyword to the ":=" that opens the proof, or a definition whole) character for character; a public
#      declaration is compared with its copy in the patterns root (drift is reported);
#   2. checks that the eight census certificates of edition 3 stand, statement for statement, in editions 1 and 2;
#   3. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's
#      table of the proofs with their status and their class;
#   4. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   5. fills the placeholders of the hand-written parts:
#        {{L:key}}   a cited declaration: a public one links to its line in the public repository at v1.2.0;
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
ART = os.path.dirname(HERE)                      # TR\docs\particle-z
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "particle-z.html")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
PAT = r"LEAN\patterns"
D6_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
          "Conserve-Energy/Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PP, NP, NPR, DF = "PROVED, PUBLIC", "PROVED, NOT PUBLIC", "PROVED, REVIEWED, NOT PUBLIC", "DEFINITION"
SC, GAP = "PROVED IN SCRATCH, CHECKED", "TO COME (DRAFTED WITH GAPS)"
PILL = {DF: "df", PP: "fixed", NP: "np", NPR: "np", "TO COME": "tc", SC: "sc", GAP: "tc"}

PP_DIR = "particle-patterns/ParticlePatterns/"
ED3 = PP_DIR + "CensusEd3/Batch01.lean"
EDS_OTHER = [PP_DIR + "Census/Batch01.lean", PP_DIR + "CensusEd2/Batch01.lean"]
MODES = PP_DIR + "CompositionEd3/Modes01.lean"
TWT = "collapse/collapse-from-observation/CollapseFromObservation/TripsWholeTurn.lean"
CAX = "collapse/collapse-from-observation/CollapseFromObservation/ConservationAxiom.lean"
RE = "internal-wave-speed/InternalWaveSpeed/RestEnergy.lean"
BPO = "../build-particle-overview/codex_draft/BuildParticleOverview.lean"
DEC = "../collapse-decay/codex_draft/CollapseDecay.lean"


def X(key, name, root, rel, word, note, point, cls, goal=None):
    return (key, name, root, rel, word, note, point, cls, goal)


def CERT(row, space):
    name = "%s_%s" % (row, space)
    return X("ed3:" + name, name, "PAT", ED3, NP,
             "edition 3; the same statement at the same line in editions 1 and 2 (checked by this build)", "3.1", "K")


def mode_names():
    """The Z's mode certificates of CompositionEd3, in the order of their file."""
    with open(os.path.join(PAT, MODES.replace("/", os.sep)), encoding="utf-8") as fh:
        return re.findall(r"^theorem (mode_S044_\d+)\b", fh.read(), flags=re.M)


ADMITTED_MODES = {"mode_S044_1": "e⁺e⁻", "mode_S044_2": "μ⁺μ⁻", "mode_S044_8": "τ⁺τ⁻",
                  "mode_S044_92": "μ⁺μ⁻μ⁺μ⁻"}


def MODE(name):
    if name in ADMITTED_MODES:
        note = ("charge and baryon balance admitted: every daughter of %s read (a constraint check of D-6)"
                % ADMITTED_MODES[name])
    else:
        note = "charge and baryon balance NO-READING (a daughter unread or the list incomplete); no alarm"
    return X("mode:" + name, name, "PAT", MODES, NP, note, "3.5", "K")


# key, name, root, file, status, note, point, class, goal (file in the public clone, goal name) or None
#   class: G general; S specific; K an instance by observation (a census certificate: a constraint at its labels);
#   D a definition; call: held elsewhere, called here; GAP a general statement drafted with named gaps.
DECLS = [
    # 3.1 the observed whole and its census row
    X("Certifies", "Certifies", "PAT", PP_DIR + "Reconciliation.lean", DF,
      "a passing cell needs a reading; an empty list has its own certificate", "3.1", "D"),
    X("admitted_every_value", "admitted_every_value", "PAT", PP_DIR + "Reconciliation.lean", NP,
      "every row, every space; held for the series at pattern-overview 3.2", "3.1", "call"),
    X("admitted_every_observed", "admitted_every_observed", "PAT", PP_DIR + "Reconciliation.lean", NP,
      "every row, every space; held at pattern-overview 3.2", "3.1", "call"),
    X("alarm_iff", "alarm_iff", "PAT", PP_DIR + "Reconciliation.lean", NP,
      "every row, every space; held at pattern-overview 3.2", "3.1", "call"),
] + [CERT("r0006", s) for s in ("electric", "spin", "colour", "flavour", "inertia", "gravity", "receiver",
                                "sector")] + [
    X("build_particle", "build_particle", "WC", BPO, GAP,
      "the one general construction (build-particle-overview c1); its joint, inventory and bindings gaps", "3.1", "GAP"),
    X("spin:r0006", "r0006", "PAT", PP_DIR + "SpinCompositionEd3/Rows01.lean", NP,
      "a read-back of the row; it carries the edition-3 label of J (OBSERVED, source-measured), which edition 5 "
      "relabels", "3.1", "S"),
    X("row0006", "row0006", "PAT", PP_DIR + "CompositionEd3/Rows01.lean", NP,
      "a read-back of the row's operand and labels", "3.1", "S"),
    # 3.2 charge
    X("lattice_iff", "lattice_iff", "PAT", PP_DIR + "Images.lean", NP, "every rational q", "3.2", "G"),
    X("electric_return", "electric_return", "PAT", PP_DIR + "Images.lean", NP,
      "every rational q: admitted exactly when the electric return multiplier is 1", "3.2", "G"),
    X("wave_exists_iff_wholeTurn", "wave_exists_iff_wholeTurn", "PUB", TWT, PP,
      "a wave on the trips exists exactly when the whole-turn test passes", "3.2", "call"),
    X("electric_energy_bound", "electric_energy_bound", "PUB", "Patterns/Analysis/Electric.lean", PP,
      "every finite-energy modal state: E_Q ≥ ω₁|J_Q|", "3.2", "G"),
    # 3.3 spin
    X("spin_projection", "spin_projection", "PAT", PP_DIR + "Images.lean", NP,
      "every rational j: admitted exactly when 2j is a natural number on a winding", "3.3", "G"),
    # 3.4 rest energy, width, survival
    X("signed_binding", "signed_binding", "PUB", RE, PP, "every D and every store energies: one binding b", "3.4", "G"),
    X("zero_mixed_derivative", "zero_mixed_derivative", "PUB", "Patterns/Analysis/Receivers.lean", PP,
      "every reading that factors through its own coordinate; held by object-geometry (GEO-X-9), applied at "
      "particle-higgs 3.7", "3.4", "call"),
    X("survival_product", "survival_product", "WC", DEC, SC,
      "collapse-decay D-1: every survival sequence with the loss relation (AGREE)", "3.4", "call"),
    X("rate_anchor", "rate_anchor", "WC", DEC, SC,
      "the Poisson instance of D-1: a lifetime fixes r p only (AGREE)", "3.4", "call"),
    # 3.5 decays
    X("collapse_keeps_of_conservation", "collapse_keeps_of_conservation", "PAT", CAX, NP,
      "A3 with ROLLS-OCCUR at the input that collapses (reviewed, CHECK-LIB-ROLLS-OCCUR-AT)", "3.5", "call"),
    X("decay_totals_of_conservation", "decay_totals_of_conservation", "WC", DEC, SC,
      "collapse-decay D-6: every grouping, every conserved reading, every roll from the parent's own wave "
      "(AGREE AFTER CORRECTION C1, applied)", "3.5", "call"),
    X("energy_closed", "energy_closed", "WC", DEC, SC,
      "collapse-decay 3.7: a passing option whose daughters' summed conserved reading exceeds the parent's is "
      "unoccupied (AGREE AFTER CORRECTION C1, C8, applied)", "3.5", "call"),
] + [MODE(n) for n in mode_names()] + [
    # 3.6 the invisible share
    X("channel_shares", "channel_shares", "WC", DEC, SC,
      "collapse-decay D-8: every survival sequence, every finite set of channels with q ≥ 0 partitioning p ≤ 1 "
      "(AGREE)", "3.6", "call"),
    X("constant_channels", "constant_channels", "WC", DEC, SC,
      "the instance of D-8 with constant channel shares: each eventual share q_f/p (AGREE, recomputed)", "3.6",
      "call"),
    # 3.7 the reversal
    X("reverse", "reverse", "PAT", PP_DIR + "Reversal.lean", DF,
      "AS-E02's product on the seven Forms (attr-antiparticle C1)", "3.7", "D"),
    X("charge_odd", "charge_odd", "PAT", PP_DIR + "Reversal.lean", NPR,
      "every whole, every colour and flavour action: Q(𝒞w) = −Q(w); held by attr-antiparticle C1", "3.7", "call"),
    X("stores_even", "stores_even", "PAT", PP_DIR + "Reversal.lean", NPR,
      "every whole, every space: each store's energy kept; held by attr-antiparticle C1", "3.7", "call"),
    X("rest_even", "rest_even", "PAT", PP_DIR + "Reversal.lean", NPR,
      "every single-entry inventory whose remainder the reversal keeps; held by attr-antiparticle C1", "3.7", "call"),
    X("pair_0006_0006", "pair_0006_0006", "PAT", PP_DIR + "PairsEd3.lean", NP,
      "a read-back of the row compared with itself: kind self, overall admitted (labels as printed)", "3.7", "S"),
    # 3.8 carrier, no new space, fall, the hand
    X("constants_procedure", "constants_procedure", "WC", BPO, SC,
      "every allowed set with an agreeing point, every constant, every finite eligible set", "3.8", "call"),
    X("zTau", "zTau", "PAT", PP_DIR + "Handedness.lean", DF,
      "HAND-1: the profile of Z → τ⁻τ⁺ (S044.8), its polarization a mirror preference", "3.8", "D"),
    X("zTau_tags", "zTau_tags", "PAT", PP_DIR + "Handedness.lean", NP,
      "HAND-1: the four daughter tags of Z → τ⁻τ⁺ (a census of observations)", "3.8", "S"),
    X("zTau_same_tags_as_pair", "zTau_same_tags_as_pair", "PAT", PP_DIR + "Handedness.lean", NP,
      "HAND-1: the same four tags as the mirror-neutral pair conversion, a different mirror reading", "3.8", "S"),
    X("no_tag_gate", "no_tag_gate", "PAT", PP_DIR + "Handedness.lean", NP,
      "HAND-1: no gate on the four tags separates the two (one mode against one control)", "3.8", "S"),
]

TO_COME = {
    "c1": ("THE INSTANCE", "z_instance"),
    "c2": ("THE REST ENERGIES OF THE W AND THE Z, held by particle-w", "wz_rest_energies"),
    "c3": ("HELD ELSEWHERE: collapse-decay's D-1, D-5, D-6, D-8, 3.7; attr-antiparticle's E1; pattern-flavour's "
           "species line; pattern-colour's Z-peak ratio", None),
}

POINT_TITLES = {
    "3.1": "The observed whole and its census row",
    "3.2": "Charge",
    "3.3": "Spin",
    "3.4": "Rest energy, width and survival",
    "3.5": "Decays",
    "3.6": "The invisible share",
    "3.7": "The reversal",
    "3.8": "Carrier, no new space, fall, and the hand set aside",
}
GATE_WORD = {"G": "GENERAL", "S": "SPECIFIC", "K": "INSTANCE (a census certificate: a constraint at its labels)",
             "D": "DEFINITION", "call": "called (held elsewhere)",
             "GAP": "GENERAL, drafted with named gaps (held elsewhere)"}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])")


def root_path(root, rel):
    if root == "WC":
        return os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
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
        cards[key] = d
    return cards, drift


def census_same(cards):
    """The eight certificates of edition 3 against editions 1 and 2: same statement, same line."""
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
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(d["file"]), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a>' % (E(d["url"]), E(d["file"]), d["line"])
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
        lab = ("<code>%s</code>" % E(lean)) if lean else "the holders' cards"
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

    # The 31 mode certificates, as one list of links, where the parts ask for it.
    mode_keys = [k for k in cards if k.startswith("mode:")]
    text = text.replace("<!--MODELIST-->", ", ".join("{{L:%s}}" % k for k in mode_keys))
    text = text.replace("<!--NMODES-->", str(len(mode_keys)))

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
        lab = ("<code>%s</code>" % E(lean)) if lean else "the holders' cards"
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s">%s</a></td><td>%s</td><td>%s</td></tr>'
                       % (E(n), E(n), lab, E(short), pill("TO COME")))
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    text = text.replace("<!--S5TOCOME-->", "\n".join(tc_rows))
    words = Counter(d["word"] for d in cards.values())
    classes = Counter(d["cls"] for d in cards.values())
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5TOCOME|N[A-Z]+|MODELIST)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("classes", dict(classes))
    print("mode certificates:", len(mode_keys), "of which balance admitted:",
          sum(1 for k in mode_keys if k[5:] in ADMITTED_MODES))
    print("census certificates: edition 3's eight stand unchanged in editions 1 and 2")
    print("cards to come cited:", dict(tc_used))
    print("statements or goals that differ between the public clone and the patterns root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
