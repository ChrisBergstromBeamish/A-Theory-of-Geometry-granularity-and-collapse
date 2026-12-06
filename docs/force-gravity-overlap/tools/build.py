# build.py: assemble the working page force-gravity-overlap.html ("How Gravity Flows Naturally From the
# Overlap") from ..\parts\. Adapted from GR-Dec 3\doc3\tools\build.py (BUILD-force-gravity-overlap,
# 6 December 2026); doc3 is not changed. What it does:
#   1. reads every cited Lean declaration from its own file: the local clone of the public repository
#      (lean-proofs, general-relativity), the patterns root (local only, not public), or a working copy
#      in the index repository (theory_repo\freeze_cores\); finds its line; copies its statement (from
#      the keyword to the ":=" that opens the proof, or a definition whole) character for character;
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed: they are
#      the library's narrative and carry nothing) and Section 5's table of proofs with their status;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders of the hand-written parts:
#        {{L:name}}    a cited declaration: a public one links to its line in the public repository
#                      (the address general_links.json gives where it has the name, and the line must
#                      agree); an index working copy links to its file in the index repository; a
#                      declaration of the patterns root is printed as code with "not public";
#                      a Mathlib theorem is printed as code;
#        {{LS:name}}   the same, followed by its status word;
#        {{S:name}}    the status word alone;
#        {{C:name}}    a link to its statement in Appendix C;
#        {{T:name}}    a Lean statement of this document still to come (its card in Section 4);
#        {{D6:anchor|text}}  a link to Document 6 (public page), the anchor checked on the local copy;
#        {{D5:text}}   a link to Document 5 (public page);
#        {{R:path|text}}  a link to a file of the index repository, relative to this page; the file
#                      must exist;
#   5. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\force-gravity-overlap
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "force-gravity-overlap.html")
PUB = r"SITES\lean-proofs\general-relativity"
PUB_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/"
PAT = r"LEAN\patterns"
D6_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
          "Conserve-Energy/Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D5_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
          "Conserve-Energy/Document_5_Conservation_Requires_That_Changes_Are_Instantaneous.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

# The status words, each with its pill class.
PILL = {"DEFINITION": "df", "PROVED": "fixed", "PROVED, REVIEW PENDING": "rp",
        "PROVED, NOT PUBLIC": "np", "VERIFIED, NOT REVIEWED": "vr", "FROZEN": "fz",
        "TO COME": "tc", "MATHLIB": "ml"}

R10 = "REV-10, its corrections applied"
# Every cited declaration: name -> (root, file, status word, review or note, point, card?)
#   root PUB: the public repository's general-relativity folder; PAT: the patterns root (local only);
#   WC: the index repository (TR); ML: Mathlib (no file here).
# Statuses: Document 6's general Lean as its page and GR_PROMPT.md give them (the reviews named there);
# CurvedOdds.lean: proved, no independent review (the SPEC's Section 5 line; PROOFS.json review: none);
# the patterns root: proved, local only (PROOFS.json: "not public (local only)"); the index working copies
# as plan\FROZEN.json gives their state.
DECLS = [
    # 3.1 the odds
    ("odds", "PUB", "Proofs/Odds/CurvedOdds.lean", "DEFINITION", "", "3.1", True),
    ("odds_eq_share_of_physical_volume", "PUB", "Proofs/Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", "", "3.1", True),
    ("odds_gt_flat_iff", "PUB", "Proofs/Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", "", "3.1", True),
    ("div_sum_lt_div_sum_iff", "WC", "freeze_cores/proved/OddsCore_codex.lean", "VERIFIED, NOT REVIEWED",
     "the core of DERIVE-ODDS's C1-G; plan/FROZEN.json: verified 4 December 2026, 18:03 PST", "3.1", True),
    ("sqrt_det_eq_sqrt_det_inv_mul_mul", "WC", "freeze_cores/proved/OddsCore_codex.lean", "VERIFIED, NOT REVIEWED",
     "the core of DERIVE-ODDS's VOL-SPLIT; plan/FROZEN.json: verified 4 December 2026, 18:03 PST", "3.1", True),
    # 3.2 the offset
    ("centre", "PUB", "Proofs/Odds/CurvedOdds.lean", "DEFINITION", "", "3.2", True),
    ("centre_eq_odds_mean", "PUB", "Proofs/Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", "", "3.2", True),
    ("offset_eq", "PUB", "Proofs/Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", "", "3.2", True),
    ("mean", "PAT", "collapse/collapse-from-observation/CollapseFromObservation/Momentum.lean", "DEFINITION",
     "patterns root, local only", "3.2", True),
    ("cov", "PAT", "collapse/collapse-from-observation/CollapseFromObservation/Momentum.lean", "DEFINITION",
     "patterns root, local only", "3.2", True),
    ("filtered_mean", "PAT", "collapse/collapse-from-observation/CollapseFromObservation/Momentum.lean",
     "PROVED, NOT PUBLIC", "patterns root, certified module; no independent review", "3.2", True),
    ("offset_zero_on_region_iff_factor_const", "WC", "freeze_cores/Round3_LocalFactorCore.lean", "FROZEN",
     "force-electrostatic-overlap's LF-2; its derivation checked and fixed; Lean proof to come", "3.2", True),
    ("no_curvature_no_offset", "PUB", "Proofs/Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING",
     "an instance (a mirror-symmetric wave)", "3.2", True),
    ("favours_higher_factor", "PUB", "Proofs/Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING",
     "an instance (a mirror-symmetric wave)", "3.2", True),
    ("Finset.centerMass_mem_convexHull", "ML", "", "MATHLIB", "Mathlib.Analysis.Convex.Combination", "3.2", False),
    # 3.3 the local factor
    ("bridge_between_two_places", "PUB", "Proofs/General/Scale.lean", "PROVED", "REV-9, REV-10, its corrections applied", "3.3", True),
    ("carrier_at_place", "PUB", "Proofs/General/Motion.lean", "PROVED", R10, "3.3", True),
    ("joinedRods", "PUB", "Proofs/General/Scale.lean", "DEFINITION", "", "3.3", True),
    ("joined_rods_from_bridge", "PUB", "Proofs/General/Scale.lean", "PROVED", R10, "3.3", True),
    ("heldMetric", "PUB", "Proofs/FieldEquations/CurvatureForm.lean", "DEFINITION", "", "3.3", True),
    ("held_volume_factor", "PUB", "Proofs/Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", "", "3.3", True),
    ("held_odds_eq_clock_odds", "PUB", "Proofs/Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING",
     "an instance (w = 1/f place by place)", "3.3", True),
    # 3.4 the target and the stop
    ("clockStep_from_conservation", "PUB", "Proofs/General/Clock.lean", "PROVED", R10, "3.4", True),
    ("force_on_every_carrier", "PUB", "Proofs/General/FieldEquations.lean", "PROVED",
     "REV-13, its corrections applied", "3.4", True),
    ("free_path", "PUB", "Proofs/General/FieldEquations.lean", "PROVED", R10, "3.4", True),
    ("acc_of_candidates", "PUB", "Proofs/Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", "", "3.4", True),
    ("acceleration_candidate_grid", "PUB", "Proofs/Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", "", "3.4", True),
    ("acceleration_candidate_held", "PUB", "Proofs/Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", "", "3.4", True),
    ("hold_of_clock_step", "PUB", "Proofs/Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", "", "3.4", True),
    ("acceleration_candidate_held_eq_hold", "PUB", "Proofs/Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", "", "3.4", True),
    # 3.5 the inverse square
    ("law_from_point_amount", "PUB", "Proofs/General/Source.lean", "PROVED", R10, "3.5", True),
    ("conserved_iff_clock_curvature_totals", "PUB", "Proofs/General/FieldEquations.lean", "PROVED", R10, "3.5", True),
    ("point_amount_integral_identity", "PUB", "Proofs/General/Clock.lean", "PROVED",
     "REV-13, its corrections applied", "3.5", True),
    # 3.6 defined everywhere
    ("IsLocalMin.fderiv_eq_zero", "ML", "", "MATHLIB", "Mathlib.Analysis.Calculus.LocalExtr.Basic", "3.6", False),
    ("bounded_overlap_excludes_inverse", "PAT", "forces/Forces/Projection.lean", "PROVED, NOT PUBLIC",
     "patterns root; no independent review", "3.6", True),
]

# This document's own Lean statements, still to come (SPEC Part T, function cards; list (c)).
TO_COME = {
    "odds_centre_offset_every_wave": "F-2",
    "local_factor_is_inverse_clock": "C2",
    "acceleration_zero_where_clock_least": "F-5",
    "acceleration_from_offset": "F-4",
    "overlap_gives_clock_rate": "F-6",
}

POINT_TITLES = {
    "3.1": "One odds on curved space",
    "3.2": "The offset, for every wave",
    "3.3": "Gravity's local factor is 1/f",
    "3.4": "From the offset to an acceleration: the target and the stop",
    "3.5": "The inverse square on every surface of equal clock rate",
    "3.6": "Defined everywhere; zero where the clock is slowest",
}

E = html.escape
DECL_RE = r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])"


def root_path(root, rel):
    if root == "PUB":
        return os.path.join(PUB, rel.replace("/", os.sep))
    if root == "PAT":
        return os.path.join(PAT, rel.replace("/", os.sep))
    if root == "WC":
        return os.path.join(TR, rel.replace("/", os.sep))
    return None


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
    for k, ln in enumerate(lines[i:]):
        if k > 0 and (not ln.strip() or ln.lstrip().startswith("/--") or ln.lstrip().startswith("/-!")):
            break
        out.append(ln.rstrip())
    return "\n".join(out).rstrip()


def load_decls(general):
    cards = {}
    for name, root, rel, word, note, point, card in DECLS:
        if name in cards:
            raise SystemExit("listed twice: " + name)
        d = {"name": name, "root": root, "file": rel, "word": word, "note": note, "point": point, "card": card}
        if root != "ML":
            path = root_path(root, rel)
            if not os.path.isfile(path):
                raise SystemExit("no file for %s: %s" % (name, path))
            with open(path, encoding="utf-8") as fh:
                lines = fh.read().replace("\r", "").split("\n")
            pat = re.compile(DECL_RE % re.escape(name))
            hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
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
                        raise SystemExit("general_links.json and the public clone differ for %s: %s:%s, %s:%s"
                                         % (name, g["file"], g["line"], rel, k + 1))
            elif root == "WC":
                d["url"] = "../../" + rel
        cards[name] = d
    return cards


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    n = E(d["name"])
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "PAT":
        return '<code class="np">%s</code>' % n
    return '<code class="ml">%s</code>' % n


def where(d):
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a>' % (E(d["url"]), E(d["file"]), d["line"])
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>, line %d (index repository, working copy)' % (
            E(d["url"]), E(d["file"]), d["line"])
    if d["root"] == "PAT":
        return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"]), d["line"])
    return "Mathlib, <code>%s</code>" % E(d["note"])


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main():
    with open(os.path.join(GR, "project", "general_links.json"), encoding="utf-8") as fh:
        general = json.load(fh)
    cards = load_decls(general)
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

    def rep_d5(m):
        return '<a class="d6" href="%s">%s</a>' % (E(D5_URL), m.group(1).strip())

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path = os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        return '<a class="wc" href="%s">%s</a>' % (E(rel), label)

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{T:([^}|]+)\}\}", rep_t, text)
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_d6, text)
    text = re.sub(r"\{\{D5:([^}|]+)\}\}", rep_d5, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # Appendix C: the statements, by point
    blocks = []
    for point in ["3.1", "3.2", "3.3", "3.4", "3.5", "3.6"]:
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

    # Section 5's table: every cited theorem, then this document's statements to come
    rows = []
    for d in cards.values():
        if d.get("kind") in ("def", "abbrev", "structure"):
            continue
        note = E(d["note"]) if d["note"] else ""
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), where(d) if d["root"] != "ML" else "Mathlib", pill(d["word"]), note))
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
    print("to come cited:", dict(tc_used))
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
