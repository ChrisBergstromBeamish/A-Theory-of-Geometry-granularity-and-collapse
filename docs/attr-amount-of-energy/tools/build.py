# build.py: assemble the working page attr-amount-of-energy.html ("What the amount of energy of a particle is
# made of: its attributes, with the photon as the example") from ..\parts\. Adapted
# (BUILD-attr-amount-of-energy, 6 December 2026) from space-inertia's copy, itself from collapse-velocity's
# copy of GR-Dec 3\doc3\tools\build.py; none of them is changed. Changes here: the declarations of this
# page; the status FROZEN (a statement frozen and proved in a check's scratch, not placed); no picture is
# drawn by the program (the five pictures are written by hand in ..\parts\fig_p1.html to fig_p5.html).
# What it does:
#   1. reads every cited Lean declaration from its own file and copies its statement (from the keyword
#      to the ":=" that opens the proof; a definition whole) character for character;
#   2. writes Appendix C (the statements, HTML-escaped; docstrings are not printed) and Section 5's
#      table of proofs with their status;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders: {{L:name}}, {{LS:name}}, {{S:name}}, {{C:name}}, {{T:name}},
#      {{D6:anchor|text}}, {{R:path[#anchor]|text}} (as in the model build);
#   5. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import json
import math
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\attr-amount-of-energy
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "attr-amount-of-energy.html")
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
        "PROVED, NOT PUBLIC": "np", "CHECKED DRAFT": "vr", "SCRATCH, CHECKED": "vr",
        "TO COME": "tc", "FROZEN": "fz", "MATHLIB": "ml"}

# Roots: PUB lean-proofs, general-relativity (public, a58d2f8); PRL particle-reconstruction-lean-proofs (public,
# 0de9212); PAT the patterns root (local only); WC the index repository (TR).
# Statuses as on file on 6 December 2026: lean-proofs Proofs/General/README.md (REV-9, REV-10, REV-11B) and
# reviews/REV-13.md (force_on_every_carrier, AGREE AFTER CORRECTION); GR_PROMPT.md (moving_observer_reads:
# proved, review pending); SR-1, the light-inertia module and the particle-reconstruction repository: public,
# no independent review on file (plan/PROOFS.json, review: none); the patterns root's Round2 module:
# plan/FROZEN.json rows of attr-amount-of-energy (frozen, verified, placed 6 December 2026, 04:25 PST); the
# round-3 row c3x_invariant_kept_iff (frozen 06:38 PST, proved in CHECK-FREEZE-ROUND3-A's scratch, not
# placed); C1: docs/general-batch-1's draft, checked AGREE (CHECK-DRAFT-GENERAL-BATCH-1 section 6), not
# frozen; the scratch of DERIVE-ENERGY-C3 and of its two checks: exit 0, standard axioms only.
SRC = "Proofs/General/Source.lean"
MOT = "Proofs/General/Motion.lean"
FE = "Proofs/General/FieldEquations.lean"
CCX = "Proofs/General/CircumstancesCounterexamples.lean"
SR = "Proofs/SR/FromConservation.lean"
LI = "Proofs/SR/LightInertia.lean"
UPI = "quarks/Quarks/Up/Inertia.lean"
INE = "Patterns/Analysis/Inertia.lean"
VAR = "Patterns/Analysis/Variation.lean"
ALG = "Patterns/Finite/Algebra.lean"
GRV = "Patterns/Finite/Gravity.lean"
RE = "internal-wave-speed/InternalWaveSpeed/RestEnergy.lean"
R2 = "Patterns/Round2/AttrAmountOfEnergy.lean"
SCR = "docs/attr-amount-of-energy/derive/scripts/DeriveEnergyC3Scratch.lean"
ICS = "docs/attr-amount-of-energy/derive/scripts/InertiaClauseScratch.lean"
CK1 = "docs/attr-amount-of-energy/reviews/check_energy_c3_scripts/CheckEnergyC3.lean"
CK2 = "docs/attr-amount-of-energy/reviews/check_c3_8f_scripts/CheckC38f.lean"
R3 = "reviews/CHECK-FREEZE-ROUND3-A_work/lean/TestEnergyA.lean"
GB1 = "docs/general-batch-1/codex_draft/GeneralBatch1.lean"
ASW = "docs/attr-standing-waves/codex_draft/AttrStandingWaves.lean"
PRLN = "public; no independent review on file"
CASE = "public, in the up quark's case file (GENERAL in content; to a general module, a5); no independent review on file"
R2N = "frozen, verified and placed in the patterns root (Round2), 6 December 2026; not public; C3"
SCRN = "DERIVE-ENERGY-C3's scratch, exit 0, standard axioms only; its derivation checked twice and fixed; not frozen"
CK1N = "CHECK-DERIVE-ENERGY-C3's scratch, exit 0, standard axioms only; carried into the derivation's cards; not frozen"
CK2N = "CHECK-C3-8F's scratch, exit 0, standard axioms only; carried into the derivation; not frozen"
SRN = "SR-1, %s; public, no independent review on file"
LIN = "%s; public, no independent review on file"
DECLS = [
    # 3.2 the energy held at rest
    ("complete_amount", "PUB", SRC, "PROVED", "E1; REV-9, its corrections applied", "3.2", True),
    ("signed_binding", "PRL", RE, "PROVED, REVIEW PENDING", "E7; " + PRLN, "3.2", True),
    ("budget_iff", "PRL", RE, "PROVED, REVIEW PENDING", "E7; " + PRLN, "3.2", True),
    ("moving_observer_reads", "PUB", MOT, "PROVED, REVIEW PENDING", "E1 (M-4); proved, review pending (GR_PROMPT)", "3.2", True),
    # 3.3 the resistance to a push
    ("own_clock_deriv", "PRL", UPI, "PROVED, REVIEW PENDING", "E3; " + CASE, "3.3", True),
    ("carried_stores_deriv", "PRL", UPI, "PROVED, REVIEW PENDING", "E3; " + CASE, "3.3", True),
    ("carried_centre_momentum", "PRL", UPI, "PROVED, REVIEW PENDING", "E3; " + CASE + "; one direction", "3.3", True),
    ("finite_speed_tensor", "PRL", UPI, "PROVED, REVIEW PENDING", "E3; " + CASE, "3.3", True),
    ("mixed_response", "PRL", UPI, "PROVED, REVIEW PENDING", "E3; an instance of C3-T (d) on one line; " + CASE, "3.3", True),
    ("energy_function", "PUB", SR, "PROVED, REVIEW PENDING", "E2; " + SRN % "SR-L12", "3.3", True),
    ("work_identity", "PUB", SR, "PROVED, REVIEW PENDING", "E2; " + SRN % "SR-L14", "3.3", True),
    ("centre_momentum_every_clock", "WC", SCR, "SCRATCH, CHECKED", "C3 (a); " + SCRN, "3.3", True),
    ("whole_energy", "WC", SCR, "SCRATCH, CHECKED", "C3 (b); " + SCRN, "3.3", True),
    ("pair_iff", "PAT", R2, "PROVED, NOT PUBLIC", "C3 (d); " + R2N, "3.3", True),
    ("two_clock_readings", "WC", SCR, "SCRATCH, CHECKED", "C3-T (a) to (d); " + SCRN, "3.3", True),
    ("inertia_reading_iff", "WC", SCR, "SCRATCH, CHECKED", "C3-T (e); " + SCRN, "3.3", True),
    ("two_clock_positive", "WC", SCR, "SCRATCH, CHECKED", "C3-T (f); " + SCRN, "3.3", True),
    ("ratio_dichotomy", "WC", CK1, "SCRATCH, CHECKED", "C3 (e), the ratio form; " + CK1N, "3.3", True),
    ("positive_first_order", "WC", SCR, "SCRATCH, CHECKED", "C3 (f) on one side; the other side is positive_one_sided' with same_derivative_at_touch'; " + SCRN, "3.3", True),
    ("signed_one_sided", "WC", CK1, "SCRATCH, CHECKED", "C3 (g); " + CK1N, "3.3", True),
    ("invariant_signed_dichotomy", "PAT", R2, "PROVED, NOT PUBLIC", "C3 (h), signed form; " + R2N, "3.3", True),
    ("edge_7c", "WC", CK2, "SCRATCH, CHECKED", "the edge (7c); " + CK2N, "3.3", True),
    ("zero_store_keeps", "WC", CK2, "SCRATCH, CHECKED", "a store of zero energy; " + CK2N, "3.3", True),
    ("both_sides_class", "PAT", R2, "PROVED, NOT PUBLIC", "C3-X (a) to (d); " + R2N, "3.3", True),
    ("nonempty_any_two_nonzero", "PAT", R2, "PROVED, NOT PUBLIC", "C3-X (e); " + R2N, "3.3", True),
    ("identity_8f", "PAT", R2, "PROVED, NOT PUBLIC", "step (8f), on which C3-X (g) and (g') rest; " + R2N, "3.3", True),
    ("carriage_unseen_by_the_whole_g", "PAT", R2, "PROVED, NOT PUBLIC", "C3-X (g); " + R2N, "3.3", True),
    ("c3x_f_sharp", "PAT", R2, "PROVED, NOT PUBLIC", "C3-X (f'); " + R2N, "3.3", True),
    ("c3x_f_fails_below", "PAT", R2, "PROVED, NOT PUBLIC", "C3-X (f''); " + R2N, "3.3", True),
    ("bound_needed", "PAT", R2, "PROVED, NOT PUBLIC", "C3-X (g'); " + R2N, "3.3", True),
    ("c3x_invariant_kept_iff", "WC", R3, "FROZEN", "C3-X (f''), the exact class; frozen 6 December 2026 (round 3), proved in CHECK-FREEZE-ROUND3-A's scratch; not placed", "3.3", True),
    ("merge_balances_without_A3M", "WC", ICS, "SCRATCH, CHECKED", "A3M-X (a); " + SCRN, "3.3", True),
    ("off_part_every_frame", "WC", ICS, "SCRATCH, CHECKED", "A3M-X (b), along a line; " + SCRN, "3.3", True),
    ("inertia_clause_iff", "WC", ICS, "SCRATCH, CHECKED", "A3M-X (c); " + SCRN, "3.3", True),
    # 3.4 the fall and the holding force
    ("force_on_every_carrier", "PUB", FE, "PROVED", "E4; REV-13 (AGREE AFTER CORRECTION)", "3.4", True),
    ("free_amount_constant_from_conservation", "PUB", MOT, "PROVED", "E1, the work step; REV-10, its corrections applied", "3.4", True),
    ("free_path", "PUB", FE, "PROVED", "E4; REV-10, its corrections applied", "3.4", True),
    ("light_path", "PUB", FE, "PROVED", "E4; REV-10, its corrections applied", "3.4", True),
    ("ramsey_residual", "PRL", GRV, "PROVED, REVIEW PENDING", "SPECIFIC: arithmetic on one reduced observation; carries nothing here (E1, part 5); " + PRLN, "3.4", False),
    # 3.5 the source
    ("law_from_point_amount", "PUB", SRC, "PROVED", "E5 (LAW-1); REV-10, its corrections applied", "3.5", True),
    ("conserved_iff_clock_curvature_totals", "PUB", FE, "PROVED", "E5 (LAW-2); REV-10, its corrections applied", "3.5", True),
    # 3.6 the rates at rest
    ("standing_energy", "PRL", INE, "PROVED, REVIEW PENDING", "held by space-inertia; " + PRLN, "3.6", True),
    ("standing_action", "PRL", INE, "PROVED, REVIEW PENDING", "held by space-inertia; " + PRLN, "3.6", True),
    # 3.8 light
    ("photon_momentum", "PUB", LI, "PROVED, REVIEW PENDING", LIN % "E7, LI-1", "3.8", True),
    ("light_box_momentum", "PUB", LI, "PROVED, REVIEW PENDING", LIN % "LI-2; an instance (two equal inputs on one line; docstring 'Instance of' owed, a5)", "3.8", True),
    ("light_box_inertia", "PUB", LI, "PROVED, REVIEW PENDING", LIN % "LI-3; an instance (as LI-2)", "3.8", True),
    ("rest_invariant_superadditive", "WC", GB1, "CHECKED DRAFT", "C1; the draft of general-batch-1, checked AGREE; not frozen", "3.8", True),
    ("photon_empty", "PRL", RE, "PROVED, REVIEW PENDING", "E7; its hypothesis hWM is C1 (ii); " + PRLN, "3.8", True),
    ("photon_excludes_internal_spin", "PRL", RE, "PROVED, REVIEW PENDING", "E7; an instance of C2 (a store of energy Qω); " + PRLN, "3.8", True),
    ("inertia_zero_iff", "PRL", INE, "PROVED, REVIEW PENDING", "E6; " + PRLN, "3.8", True),
    ("zero_of_energy_zero", "PRL", VAR, "PROVED, REVIEW PENDING", "E6; " + PRLN, "3.8", True),
    # 3.9 the decision
    ("existing_readings_carry_iff", "WC", ASW, "CHECKED DRAFT", "E8; attr-standing-waves C5, its draft checked AGREE; not frozen", "3.9", True),
    ("factors_on_fibres", "PRL", ALG, "PROVED, REVIEW PENDING", "E8; held by attr-standing-waves for the series; " + PRLN, "3.9", True),
]

# This document's own Lean statements still to come (SPEC list (c); the derivation's cards).
TO_COME = {"co_moving_stores_empty": "c2", "every_store_on_the_centre_clock": "c3",
           "every_store_on_the_centre_clock_two_clocks": "c3t", "inertia_clause_not_given": "a3mx"}

POINT_TITLES = {
    "3.2": "The energy held at rest", "3.3": "The resistance to a push",
    "3.4": "The fall and the holding force", "3.5": "What a body does to the clocks and rulers of others",
    "3.6": "Two rates at rest", "3.8": "Light", "3.9": "How the decision is made",
}

E = html.escape
DECL_RE = r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])"


def root_path(root, rel):
    base = {"PUB": PUB, "PRL": PRL, "PAT": PAT, "WC": TR}.get(root)
    return os.path.join(base, rel.replace("/", os.sep)) if base else None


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
                elif ln.startswith(":=", j) and depth == 0:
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


def find_decl(lines, name):
    pat = re.compile(DECL_RE % re.escape(name))
    hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
    return pat, hits


def read_lines(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read().replace("\r", "").split("\n")


def load_decls(general):
    cards = {}
    for name, root, rel, word, note, point, card in DECLS:
        if name in cards:
            raise SystemExit("listed twice: " + name)
        d = {"name": name, "root": root, "file": rel, "word": word, "note": note, "point": point, "card": card}
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (name, path))
        lines = read_lines(path)
        pat, hits = find_decl(lines, name)
        if len(hits) != 1:
            raise SystemExit("not one declaration of %s in %s: %d" % (name, rel, len(hits)))
        k = hits[0]
        kind = pat.match(lines[k]).group(1)
        d["line"] = k + 1
        d["kind"] = kind
        d["statement"] = statement_of(lines, k, kind)
        if "msg_" in d["statement"]:
            raise SystemExit("a message number in the statement of " + name)
        if root == "PUB":
            d["url"] = PUB_URL + rel + "#L%d" % (k + 1)
            if name in general:
                g = general[name]
                if g["file"] != rel or g["line"] != k + 1:
                    raise SystemExit("general_links.json and the public clone differ for %s" % name)
        elif root == "PRL":
            d["url"] = PRL_URL + rel + "#L%d" % (k + 1)
            plines = read_lines(os.path.join(PAT, rel.replace("/", os.sep)))
            ppat, phits = find_decl(plines, name)
            if len(phits) != 1:
                raise SystemExit("the patterns root does not declare %s once in %s" % (name, rel))
            if statement_of(plines, phits[0], kind) != d["statement"]:
                raise SystemExit("the public statement and the patterns root's differ for " + name)
            d["same_file"] = plines == lines
        elif root == "WC":
            d["url"] = os.path.relpath(path, ART).replace(os.sep, "/")
        cards[name] = d
    return cards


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
        return '<a class="wc" href="%s"><code>%s</code></a>, line %d (index repository, working copy)' % (
            E(d["url"]), E(d["file"]), d["line"])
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


def main():
    with open(os.path.join(GR, "project", "general_links.json"), encoding="utf-8") as fh:
        general = json.load(fh)
    cards = load_decls(general)
    d6_ids = ids_of(D6_LOCAL)

    text = ""
    for name in ORDER:
        t = read_part(name)
        text += t if t.endswith("\n") else t + "\n"
    drawn = {}
    for fig in sorted(set(re.findall(r"<!--FIG ([A-Za-z0-9_-]+)-->", text))):
        text = text.replace("<!--FIG %s-->" % fig, drawn[fig]() if fig in drawn else read_part("fig_%s.html" % fig))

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
        if n not in cards or not cards[n]["card"]:
            raise SystemExit("{{C:%s}}: no statement in Appendix C" % n)
        return '<a href="#c-%s">its statement</a>' % E(n.replace(".", "-"))

    def rep_t(m):
        n = m.group(1).strip()
        if n not in TO_COME:
            raise SystemExit("{{T:%s}}: not a card of this document" % n)
        tc_used[n] += 1
        return '<a class="tcl" href="#card-%s"><code>%s</code></a> %s' % (TO_COME[n], E(n), pill("TO COME"))

    def rep_d6(m):
        anchor, label = m.group(1).strip(), m.group(2).strip()
        if anchor and anchor not in d6_ids:
            raise SystemExit("{{D6:%s|...}}: Document 6 has no id %s" % (anchor, anchor))
        href = D6_URL + ("#" + anchor if anchor else "")
        return '<a class="d6" href="%s">%s</a>' % (E(href), label)

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path_part, _, anchor = rel.partition("#")
        path = os.path.normpath(os.path.join(ART, path_part.replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        if anchor and anchor not in ids_of(path):
            raise SystemExit("{{R:%s|...}}: the file has no id %s" % (rel, anchor))
        return '<a class="wc" href="%s">%s</a>' % (E(rel), label)

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{T:([^}|]+)\}\}", rep_t, text)
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_d6, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    blocks = []
    for point in sorted(POINT_TITLES, key=lambda p: [int(x) for x in p.split(".")]):
        ds = [d for d in cards.values() if d["point"] == point and d["card"]]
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
    appx = "\n".join(blocks)

    rows = []
    for d in cards.values():
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), where(d), pill(d["word"]), E(d["note"] or "")))
    tc_rows = []
    for n, cardid in TO_COME.items():
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s"><code>%s</code></a></td><td>%s</td></tr>'
                       % (E(cardid), E(cardid), E(n), pill("TO COME")))
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    text = text.replace("<!--S5TOCOME-->", "\n".join(tc_rows))
    words = Counter(d["word"] for d in cards.values())
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5TOCOME|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("public copies that differ from the root's file (statements equal):",
          [d["name"] for d in cards.values() if d["root"] == "PRL" and not d.get("same_file", True)])
    print("to come cited:", dict(tc_used))
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
