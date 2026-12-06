# build.py: assemble the working page attr-exclusion.html ("Exclusion and the complete state of two
# electrons", rebuilt in the new form) from ..\parts\. Adapted (BUILD-attr-exclusion, 6 December 2026) from
# attr-standing-waves's copy, itself from collapse-velocity's and force-gravity-overlap's copies of
# GR-Dec 3\doc3\tools\build.py; none of them is changed. Changed here: the list of cited declarations
# (the draft of 5 December 2026, as corrected, in ..\codex_draft\AttrExclusion.lean; the draft of
# attr-standing-waves for E5; the public clones; the patterns root for pair_exchange and
# excl_iff_same_site); the status "PROVED IN SCRATCH, ONE GAP"; a definition's statement also ends where
# the next declaration begins (two abbreviations stand on adjacent lines in the draft). What it does:
#   1. reads every cited Lean declaration from its own file: the local clone of a public repository
#      (lean-proofs, general-relativity; or particle-reconstruction-lean-proofs), the patterns root
#      (local only, not public), or a working copy in the index repository; finds its line; copies its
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
ART = os.path.dirname(HERE)                      # TR\docs\attr-exclusion
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "attr-exclusion.html")
PUB = r"SITES\lean-proofs\general-relativity"
PUB_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/"
PRL = r"SITES\particle-reconstruction-lean-proofs"
PRL_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/main/"
PAT = r"LEAN\patterns"

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED": "fixed", "PROVED, REVIEW PENDING": "rp",
        "PROVED, NOT PUBLIC": "np", "PROVED IN SCRATCH": "vr", "PROVED IN SCRATCH, ONE GAP": "tc",
        "GOAL": "fz", "GAP": "tc", "TO COME": "tc"}

CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
ADM = CFO + "Admission.lean"
SPIN = "Patterns/Analysis/Spin.lean"
DRAFT = "docs/attr-exclusion/codex_draft/AttrExclusion.lean"
ASW = "docs/attr-standing-waves/codex_draft/AttrStandingWaves.lean"
SCR = "the draft of 5 December 2026 as corrected (D1 to D13 applied); checked by CHECK-DRAFT-ATTR-EXCLUSION; not frozen or placed"
NRV = "public; no independent review on file"
E2N = "public; its own review not read here (the SPEC)"

# (key, Lean name, root, file, status word, note, point, card in Appendix C?)
DECLS = [
    # 3.1 the attribute on copies of the arguments; the test for a new space (E5)
    ("existing_readings_carry_iff", "existing_readings_carry_iff", "WC", ASW, "PROVED IN SCRATCH",
     "E5; held by attr-standing-waves (its C5, row ASW04); the draft of 4 December 2026, checked AGREE; not frozen or placed", "3.1", True),
    ("factors_on_fibres", "factors_on_fibres", "PRL", "Patterns/Finite/Algebra.lean", "PROVED, REVIEW PENDING",
     NRV + "; the total-map part of E5", "3.1", True),
    # 3.2 every one-pattern test passes both signs
    ("slot_symmetric_commutes", "slot_symmetric_commutes", "WC", DRAFT, "PROVED IN SCRATCH",
     SCR + "; C1: its last conjunct is E1 with E1's hypothesis (D1); the first draft's unrestricted form is false (K1)", "3.2", True),
    ("slotSum", "slotSum", "WC", DRAFT, "DEFINITION", "A⊗I + I⊗A", "3.2", True),
    ("class_volumes_add", "class_volumes_add", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; C2, AGREE", "3.2", True),
    ("pair_exchange", "pair_exchange", "PAT", "forces/Forces/Projection.lean", "PROVED, NOT PUBLIC",
     "E1; the Forces library (patterns root), reviewed in its review FORCES-1 (forces/reports/review.json); not public", "3.2", True),
    ("pairAverage", "pairAverage", "PAT", "forces/Forces/Projection.lean", "DEFINITION",
     "the M3,1 pairing of two intensities with a kernel; not public", "3.2", True),
    ("WholeTurn", "WholeTurn", "PRL", ADM, "DEFINITION", "E2: the whole-turn test", "3.2", True),
    ("wholeTurn_iff", "wholeTurn_iff", "PRL", ADM, "PROVED, REVIEW PENDING", "E2; " + E2N, "3.2", True),
    # 3.3 the direction-free pair
    ("invariant_pair_sign", "invariant_pair_sign", "WC", DRAFT, "PROVED IN SCRATCH",
     SCR + "; C3, with the representation data as hypotheses (met by SU(2), recomputed); the third-centre boundary class is not drafted (D8)", "3.3", True),
    ("Weights", "Weights", "WC", DRAFT, "DEFINITION", "the magnetic indices 0..p of V_j, p = 2j", "3.3", True),
    ("PairCoeffs", "PairCoeffs", "WC", DRAFT, "DEFINITION", "the coefficient matrices on V_j ⊗ V_j", "3.3", True),
    ("DirectionFree", "DirectionFree", "WC", DRAFT, "DEFINITION",
     "a pair wave unchanged by every common rotation, written on the direction sphere", "3.3", True),
    ("doublet_fringe", "doublet_fringe", "PRL", SPIN, "PROVED, REVIEW PENDING", "E3; " + NRV + "; GEO-S-5's Lean", "3.3", True),
    ("spin_highest_norm", "spin_highest_norm", "PRL", SPIN, "PROVED, REVIEW PENDING", "E3; " + NRV + "; GEO-S-5's Lean", "3.3", True),
    # 3.4 the sign of a kind; bound wholes
    ("kind_character", "kind_character", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; C4 (correction D4 applied)", "3.4", True),
    ("block_exchange_sign", "block_exchange_sign", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; C5, AGREE", "3.4", True),
    # 3.5 exclusion and repeated occupation
    ("antisymmetric_repeated_zero", "antisymmetric_repeated_zero", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; C6, AGREE", "3.5", True),
    ("antisymmetricProjection", "antisymmetricProjection", "WC", DRAFT, "DEFINITION",
     "the signed sum over all slot permutations divided by N!", "3.5", True),
    ("antisymmetricPair", "antisymmetricPair", "WC", DRAFT, "DEFINITION", "(I − T)/2 on the tensor square", "3.5", True),
    ("repeated_state_lift", "repeated_state_lift", "WC", DRAFT, "PROVED IN SCRATCH",
     SCR + "; C7 (correction D9 applied: the one-body determinant identity is not proved in the file)", "3.5", True),
    ("productBra", "productBra", "WC", DRAFT, "DEFINITION", "the bra of a pure product", "3.5", True),
    ("occupation", "occupation", "WC", DRAFT, "DEFINITION", "Σ_i v_i v_i† on a probe", "3.5", True),
    ("transition", "transition", "PRL", ADM, "DEFINITION", "E2: the chart transition e^{i(Q/s)φ}", "3.5", True),
    ("transition_circuit", "transition_circuit", "PRL", ADM, "PROVED, REVIEW PENDING", "E2; " + E2N, "3.5", True),
    ("wholeTurn_pos_ge", "wholeTurn_pos_ge", "PRL", ADM, "PROVED, REVIEW PENDING", "E2; " + E2N, "3.5", True),
    ("sphere_period", "sphere_period", "PRL", ADM, "PROVED, REVIEW PENDING", "E2; " + E2N, "3.5", True),
    ("complete_action_return", "complete_action_return", "PRL", SPIN, "PROVED, REVIEW PENDING",
     "E2; " + NRV + "; the proof register's gate: INSTANCE", "3.5", True),
    ("additive_unit_interval_linear", "additive_unit_interval_linear", "PRL", CFO + "Chances.lean",
     "PROVED, REVIEW PENDING", "E4; " + NRV + "; its home is the wave-function document of Part II on the odds", "3.5", True),
    # 3.6 the winding k
    ("Mode.factor", "Mode.factor", "PRL", "internal-wave-speed/InternalWaveSpeed/Dispersion.lean", "DEFINITION",
     "GRN-40's Lean: the factor √(l(l + 2)) is defined for every degree; the spectrum is not derived in Lean", "3.6", True),
    ("round_character_spectrum_goal", "round_character_spectrum_goal", "PRL", "Patterns/Finite/Targets.lean", "GOAL",
     "space-spin S1 (ii); frozen as a definition (public v1.2.0); not proved (register R275)", "3.6", True),
    ("round_character_multiplicity_goal", "round_character_multiplicity_goal", "PRL", "Patterns/Finite/Targets.lean", "GOAL",
     "space-spin S1 (iii); frozen as a definition (public v1.2.0); not proved (register R275)", "3.6", True),
    # 3.7 the filled family; the channel
    ("filled_family", "filled_family", "WC", DRAFT, "PROVED IN SCRATCH",
     SCR + "; C9, on the SU(2) character fact carried as a hypothesis (pure mathematics, true; D3)", "3.7", True),
    ("pairExchangeSector", "pairExchangeSector", "WC", DRAFT, "DEFINITION", "the eigenspace of the swap with value s", "3.7", True),
    ("channel_filling", "channel_filling", "WC", DRAFT, "PROVED IN SCRATCH",
     SCR + "; C10: the filling lemma for every nondecreasing spectrum; the channel with one distance coordinate (SPECIFIC, S3)", "3.7", True),
    ("ChannelMode", "ChannelMode", "WC", DRAFT, "DEFINITION", "a mode (n, spin index) of the channel", "3.7", True),
    ("channelSlot", "channelSlot", "WC", DRAFT, "DEFINITION", "the modes enumerated by nondecreasing |n|", "3.7", True),
    ("channelFrequency", "channelFrequency", "WC", DRAFT, "DEFINITION", "√(ω₀² + C²(2πn/L)²)", "3.7", True),
    # 3.8 where the route through one source stops
    ("release_route_stops", "release_route_stops", "WC", DRAFT, "PROVED IN SCRATCH, ONE GAP",
     SCR + "; C8: (i), (iii) and the zero-mean waves of (ii) proved; the total-J clause of (ii) rests on the inner lemma coupling, true as written (recomputed), not proved", "3.8", True),
    ("SpinWeights", "SpinWeights", "WC", DRAFT, "DEFINITION", "V_j as ℂ^(d+1), d = 2j", "3.8", True),
    ("raiseEntry", "raiseEntry", "WC", DRAFT, "DEFINITION", "the entries √((d − k)(k + 1)) of the raising matrix", "3.8", True),
    ("spinMatrix", "spinMatrix", "WC", DRAFT, "DEFINITION", "the spin-j matrices", "3.8", True),
    ("spinGenerator", "spinGenerator", "WC", DRAFT, "DEFINITION", "the spin-j generators as maps", "3.8", True),
    ("coupledSpinOccurs", "coupledSpinOccurs", "WC", DRAFT, "DEFINITION",
     "a nonzero joint eigenvector of the full exchange and the total Casimir", "3.8", True),
    ("rotationDerivative", "rotationDerivative", "WC", DRAFT, "DEFINITION", "the derivative along a left rotation path", "3.8", True),
    # 3.9 the two-port reading
    ("two_port_share", "two_port_share", "WC", DRAFT, "PROVED IN SCRATCH", SCR + "; C11 (correction D7 applied)", "3.9", True),
    # named, not carriers here
    ("literal_separation", "literal_separation", "PRL", "minimum-scale/MinimumScale/Geometric.lean", "PROVED, REVIEW PENDING",
     NRV + "; not a carrier here: it bounds the displacement of one profile from its own copy (GRN-21); its home is collapse-minimum-step", "N", True),
    ("excl_iff_same_site", "excl_iff_same_site", "PAT", CFO + "DecayIsolated.lean", "PROVED, NOT PUBLIC",
     "exclusion in the decay's sense (one daughter per parent identity); named only, not a carrier here", "N", True),
    # the block on established physics
    ("bridge_between_two_places", "bridge_between_two_places", "PUB", "Proofs/General/Scale.lean", "PROVED",
     "public (lean-proofs); reviewed (CENTRAL_INSIGHTS S2)", "E", True),
]

POINT_TITLES = {
    "3.1": "Exclusion on copies of the arguments a pattern already has",
    "3.2": "Every one-pattern test passes both signs",
    "3.3": "On a pair with no direction, exchange is a turn through 2π",
    "3.4": "The sign of every kind, and of bound wholes",
    "3.5": "Exclusion, and repeated occupation",
    "3.6": "The winding of a pattern and its spin",
    "3.7": "A filled rotation family, and the channel",
    "3.8": "Where the route through one source stops",
    "3.9": "The two-port reading",
    "N": "Named, not carriers here",
    "E": "The block on established physics",
}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure|opaque)\s+%s(?=[\s:({\[]|$)")
NEXT_DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
                       r"(?:theorem|lemma|def|abbrev|structure|opaque|inductive|instance|class)\s")


def root_path(root, rel):
    base = {"PUB": PUB, "PRL": PRL, "PAT": PAT, "WC": TR}.get(root)
    return os.path.join(base, rel.replace("/", os.sep)) if base else None


def statement_of(lines, i, kind):
    """From line i (0-based): a theorem to the ':=' that opens its proof at bracket depth 0; a definition
    or structure to the first blank line, docstring or next declaration after it."""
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
            if in_doc or s.startswith("/--"):
                in_doc = not s.rstrip().endswith("-/")
                continue
        if k > 0 and (not ln.strip() or s.startswith("/--") or s.startswith("/-!") or s.startswith("--")
                      or NEXT_DECL.match(ln)):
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


def anchor_of(d):
    return "c-" + d["key"].replace(".", "-")


def main():
    with open(os.path.join(GR, "project", "general_links.json"), encoding="utf-8") as fh:
        general = json.load(fh)
    cards, differs = load_decls(general)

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

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path = os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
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
    order = ["3.%d" % k for k in range(1, 10)] + ["N", "E"]
    for point in order:
        ds = [d for d in cards.values() if d["point"] == point and d["card"]]
        if not ds:
            continue
        head = ("Point %s · %s" % (point, POINT_TITLES[point])) if point.startswith("3.") else POINT_TITLES[point]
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
