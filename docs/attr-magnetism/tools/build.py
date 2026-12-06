# build.py: assemble the working page attr-magnetism.html ("Magnetism: what turns when a spinning charge
# passes moving charges") from ..\parts\. Adapted (BUILD-attr-magnetism, 6 December 2026) from
# attr-standing-waves' copy (itself from collapse-velocity's, from force-gravity-overlap's copy of
# GR-Dec 3\doc3\tools\build.py); none of them is changed. Changed here: the list of cited declarations;
# a statement that holds a `let` is copied to the ":=" that opens its proof (each `let` takes its own
# ":="); a declaration of the public repository particle-reconstruction-lean-proofs is compared with the
# patterns root's by its statement (a different line is reported, not fatal: Numerics.lean has moved
# since the public release). What it does:
#   1. reads every cited Lean declaration from its own file: the local clone of a public repository
#      (lean-proofs, general-relativity; or particle-reconstruction-lean-proofs), the patterns root
#      (local only, not public), or a working copy in the index repository (the draft of 5 December
#      2026, docs\attr-magnetism\codex_draft\AttrMagnetism.lean, and the draft of 4 December 2026,
#      docs\attr-standing-waves\codex_draft\AttrStandingWaves.lean); finds its line; copies its statement
#      (from the keyword to the ":=" that opens the proof, or a definition whole) character for character;
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and
#      Section 5's table of the declarations with their status;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders:
#        {{L:key}}     a cited declaration: a public one links to its line in the public repository;
#                      an index working copy links to its file; a patterns-root one is printed as code;
#        {{LS:key}}    the same, followed by its status word;
#        {{S:key}}     the status word alone;
#        {{C:key}}     a link to its statement in Appendix C;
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
ART = os.path.dirname(HERE)                      # TR\docs\attr-magnetism
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "attr-magnetism.html")
PUB = r"SITES\lean-proofs\general-relativity"
PUB_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/"
PRL = r"SITES\particle-reconstruction-lean-proofs"
PRL_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/main/"
PAT = r"LEAN\patterns"

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED": "fixed", "PROVED, REVIEW PENDING": "rp",
        "PROVED, NOT PUBLIC": "np", "PROVED IN SCRATCH": "vr", "GOAL": "fz", "GAP": "tc", "TO COME": "tc"}

DRAFT = "docs/attr-magnetism/codex_draft/AttrMagnetism.lean"
SWD = "docs/attr-standing-waves/codex_draft/AttrStandingWaves.lean"
SCR = "the draft of 5 December 2026: compiled, checked one by one, its corrections applied; not frozen, placed or public"
SCRI = SCR + "; an instance by substitution"
GAPN = ("a GAP of the draft: the statement is true by the independent check's argument; one step of its "
        "proof is open (Section 5)")
SWS = "the draft of 4 December 2026 (attr-standing-waves): compiled, checked (AGREE); not frozen or placed"
NRV = "public; no independent review on file"
REV11 = "public; reviewed (REV-11), its corrections applied"
SR1 = "public; SR-1, a certified module (no sorry, no axiom); no independent review on file"

# (key, Lean name, root, file, status word, note, point, card in Appendix C?)
DECLS = [
    # 3.2 no centre force through the charge, as built
    ("receiver_centre_fixed_controls", "receiver_centre_fixed_controls", "PRL", "Patterns/Analysis/Receivers.lean",
     "PROVED, REVIEW PENDING", NRV + "; E1, general as mathematics (any normed space)", "3.2", True),
    ("no_centre_force", "no_centre_force", "PAT", "quarks/Quarks/Up/ChargeCoupling.lean", "PROVED, NOT PUBLIC",
     "the up quark's instance of E1 (its goal names the statement)", "3.2", False),
    # 3.3 the path comparison P7
    ("m1Force", "m1Force", "WC", DRAFT, "DEFINITION", "J[−∇Ω − ∂ₜa + V × (∇ × a)]", "3.3", True),
    ("m1LInt", "m1LInt", "WC", DRAFT, "DEFINITION", "the P7 interaction −JΩ + J a·V", "3.3", True),
    ("m1EulerLagrange", "m1EulerLagrange", "WC", DRAFT, "DEFINITION",
     "the centre variation along the path (its reading as a force: IMPORT)", "3.3", True),
    ("path_comparison_centre_force", "path_comparison_centre_force", "WC", DRAFT, "PROVED IN SCRATCH",
     SCR + "; card M1", "3.3", True),
    ("m1_gauge", "m1_gauge", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; card M1, the gauge clause", "3.3", True),
    ("calibrated_momentum_rate", "calibrated_momentum_rate", "WC", DRAFT, "PROVED IN SCRATCH",
     SCR + "; card M1, every speed", "3.3", True),
    ("uniform_drive_impulse", "uniform_drive_impulse", "WC", DRAFT, "PROVED IN SCRATCH",
     SCR + "; card M1, the impulse clause (zero scalar gradient needed)", "3.3", True),
    ("gauge_kinetic_impulse", "gauge_kinetic_impulse", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; card M1", "3.3", True),
    ("path_angle_loop", "path_angle_loop", "WC", DRAFT, "PROVED IN SCRATCH",
     SCR + "; card M1, the loop clause (both temporal integrals kept)", "3.3", True),
    ("m1_spatial_stokes", "m1_spatial_stokes", "WC", DRAFT, "GAP", GAPN + "; card M1, the surface form", "3.3", True),
    ("scalar_comparison_force", "scalar_comparison_force", "WC", DRAFT, "PROVED IN SCRATCH",
     SCRI + " (a = 0): M1's test", "3.3", True),
    ("moving_observer_reads", "moving_observer_reads", "PUB", "Proofs/General/Motion.lean", "PROVED, REVIEW PENDING",
     "public; its independent review is to come", "3.3", True),
    ("moving_clock", "moving_clock", "PUB", "Proofs/SR/FromConservation.lean", "PROVED, REVIEW PENDING",
     SR1 + "; SR-L8, the change of frame along one line of motion", "3.3", True),
    ("coeff_eq_gam", "coeff_eq_gam", "PUB", "Proofs/SR/FromConservation.lean", "PROVED, REVIEW PENDING",
     SR1 + "; the coefficient is γ", "3.3", True),
    ("same_clock_iff_fdr_integral_zero", "same_clock_iff_fdr_integral_zero", "PUB",
     "Proofs/FieldEquations/SameClock.lean", "PROVED", "public; reviewed", "3.3", True),
    ("clockStep_from_conservation", "clockStep_from_conservation", "PUB", "Proofs/General/Clock.lean", "PROVED",
     "public; reviewed (REV-10)", "3.3", True),
    # 3.5 the spin multiplet
    ("vector_reading_is_spin_multiple", "vector_reading_is_spin_multiple", "WC", DRAFT, "GAP",
     GAPN + "; card M4", "3.5", True),
    ("VectorReadingCovariant", "VectorReadingCovariant", "WC", DRAFT, "DEFINITION",
     "covariance under every lift of every proper rotation", "3.5", True),
    ("turnGenerator", "turnGenerator", "WC", DRAFT, "DEFINITION", "the generator i(d/dt)U(gᵢ(t)) at t = 0", "3.5", True),
    ("independently_preparable_joint_readings", "independently_preparable_joint_readings", "WC", DRAFT,
     "PROVED IN SCRATCH", SCR + "; card M4, the dimension bound (wider than the card: p·q)", "3.5", True),
    ("uncoupled_spin_slope", "uncoupled_spin_slope", "WC", DRAFT, "PROVED IN SCRATCH",
     SCR + "; the zero enters with its hypothesis hSplit", "3.5", True),
    ("twelve_real_coefficients_one_scale", "twelve_real_coefficients_one_scale", "WC", DRAFT, "GAP",
     "an instance at n = 1 (a worked example, listed for the author); inherits M4's GAP", "3.5", False),
    ("two_independent_binary_readings_need_four", "two_independent_binary_readings_need_four", "WC", DRAFT,
     "PROVED IN SCRATCH", "an instance at two outcomes each (a worked example, listed for the author)", "3.5", False),
    ("doublet_allocations", "doublet_allocations", "PRL", "Patterns/Finite/Algebra.lean", "PROVED, REVIEW PENDING",
     NRV + "; held by space-spin", "3.5", True),
    ("bloch_identity", "bloch_identity", "PRL", "Patterns/Finite/Algebra.lean", "PROVED, REVIEW PENDING",
     NRV + "; held by space-spin", "3.5", True),
    ("doublet_vector_square", "doublet_vector_square", "PRL", "Patterns/Finite/Algebra.lean", "PROVED, REVIEW PENDING",
     NRV + "; held by space-spin", "3.5", True),
    # 3.6 one whole charge wave read unevenly
    ("signed_cosine_readout", "signed_cosine_readout", "PRL", "Patterns/Analysis/Spectra.lean", "PROVED",
     "public; reviewed; E2", "3.6", True),
    ("sampled_readout_general", "sampled_readout_general", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; card M5", "3.6", True),
    ("sampled_pair_moments", "sampled_pair_moments", "WC", DRAFT, "PROVED IN SCRATCH",
     SCR + "; general over every pair of preparations", "3.6", True),
    ("sampled_readout_two_line", "sampled_readout_two_line", "WC", DRAFT, "PROVED IN SCRATCH",
     "a toy calculation (not load bearing), listed for the author; not shown on this page", "3.6", False),
    ("proton_spectra_closed", "proton_spectra_closed", "PAT", "quarks/Quarks/Up/Electric.lean", "PROVED, NOT PUBLIC",
     "quark-up's; the proton's spectrum on the electric interval", "3.6", False),
    ("ec_two_mode_samples", "ec_two_mode_samples", "PRL", "Patterns/Finite/Algebra.lean", "PROVED, REVIEW PENDING",
     "SPECIFIC (circulations ±1): an instance of E2; becomes a call", "3.6", False),
    ("ec_moment_ratio", "ec_moment_ratio", "PRL", "Patterns/Finite/Algebra.lean", "PROVED, REVIEW PENDING",
     "SPECIFIC (measured values, an amplitude fixed by hand): leaves the documents (proof gate 5, 9)", "3.6", False),
    ("ec_evaluated_ratio", "ec_evaluated_ratio", "PRL", "Patterns/Finite/Numerics.lean", "PROVED, REVIEW PENDING",
     "SPECIFIC (rounded values; one of them has no source on disk): leaves the documents", "3.6", False),
    # 3.8 matter
    ("susceptibility_identity", "susceptibility_identity", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; card M7", "3.8", True),
    ("susceptibility_signs", "susceptibility_signs", "WC", DRAFT, "PROVED IN SCRATCH",
     SCR + "; a class on which each sign occurs", "3.8", True),
    # 3.9 the verdict
    ("curl_has_no_source", "curl_has_no_source", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; card M8", "3.9", True),
    ("existing_readings_carry_iff", "existing_readings_carry_iff", "WC", SWD, "PROVED IN SCRATCH",
     "the draft of 4 December 2026 (attr-standing-waves C5, with its correction: on the realized readings)", "3.9", True),
    ("attribute_by_overlap", "attribute_by_overlap", "WC", SWD, "PROVED IN SCRATCH",
     "the draft of 4 December 2026 (attr-standing-waves C7's criterion)", "3.9", True),
    ("overlap_rows", "overlap_rows", "WC", SWD, "GAP", "attr-standing-waves' GAP-3: the overlap's data", "3.9", False),
    ("combined_rows", "combined_rows", "WC", SWD, "GAP", "attr-standing-waves' GAP-2: the rows' bindings", "3.9", False),
    # the block on established physics
    ("delayed_law_leaves_no_potential_coupling", "delayed_law_leaves_no_potential_coupling", "PUB",
     "Proofs/General/AtOnce.lean", "PROVED", REV11 + "; Theorem B2", "E", True),
    ("at_once_from_energy", "at_once_from_energy", "PUB", "Proofs/General/AtOnce.lean", "PROVED", REV11, "E", True),
]

POINT_TITLES = {
    "3.2": "As built, nothing moves a charged centre through its charge",
    "3.3": "The comparison on paths of M3,1 (P7)",
    "3.5": "On every spin multiplet a vector reading is a multiple of the spin",
    "3.6": "A whole charge wave read through an uneven profile",
    "3.8": "A specimen's response",
    "3.9": "The verdict",
    "E": "The block on established physics",
}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure|opaque|inductive)\s+%s(?=[\s:({\[]|$)")


def root_path(root, rel):
    base = {"PUB": PUB, "PRL": PRL, "PAT": PAT, "WC": TR}.get(root)
    return os.path.join(base, rel.replace("/", os.sep)) if base else None


def statement_of(lines, i, kind):
    """From line i (0-based): a theorem to the ':=' that opens its proof at bracket depth 0 (each `let`
    at depth 0 takes its own ':='); a definition to the first blank line or docstring after it."""
    out = []
    if kind in ("theorem", "lemma"):
        depth = 0
        pending = 0
        for ln in lines[i:]:
            cut = None
            j = 0
            while j < len(ln):
                ch = ln[j]
                if ch in "([{⟨":
                    depth += 1
                elif ch in ")]}⟩":
                    depth -= 1
                elif depth == 0 and re.match(r"let\b", ln[j:]) and (j == 0 or not (ln[j - 1].isalnum() or ln[j - 1] == "_")):
                    pending += 1
                elif ln.startswith(":=", j) and depth == 0:
                    if pending:
                        pending -= 1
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
        s = ln.lstrip()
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
    notes = []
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
                if g["file"] == rel and g["line"] != k + 1:
                    raise SystemExit("general_links.json and the public clone differ for %s" % name)
        elif root == "PRL":
            d["url"] = PRL_URL + rel + "#L%d" % (k + 1)
            with open(os.path.join(PAT, rel.replace("/", os.sep)), encoding="utf-8") as fh:
                plines = fh.read().replace("\r", "").split("\n")
            pk, pkind = find_decl(plines, name, rel)
            if statement_of(plines, pk, pkind) != d["statement"]:
                raise SystemExit("the public copy and the patterns root differ at %s in %s" % (name, rel))
            if pk != k:
                notes.append("%s: public line %d, patterns root line %d (the same statement)" % (name, k + 1, pk + 1))
        elif root == "WC":
            d["url"] = "../../" + rel
        cards[key] = d
    return cards, notes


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


def anchor_of(d):
    return "c-" + d["key"].replace(".", "-")


def main():
    with open(os.path.join(GR, "project", "general_links.json"), encoding="utf-8") as fh:
        general = json.load(fh)
    cards, notes = load_decls(general)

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
        used[n] += 1
        return pill(cards[n]["word"])

    def rep_c(m):
        n = m.group(1).strip()
        if n not in cards or not cards[n]["card"]:
            raise SystemExit("{{C:%s}}: no statement in Appendix C" % n)
        return '<a href="#%s">its statement</a>' % E(anchor_of(cards[n]))

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path = os.path.normpath(os.path.join(ART, rel.partition("#")[0].replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        return '<a class="wc" href="%s">%s</a>' % (E(rel), label)

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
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
    for n in notes:
        print("NOTE", n)
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
