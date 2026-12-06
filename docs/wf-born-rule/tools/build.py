# build.py: builds the page of `wf-born-rule`, "The probability as the square of the wave function, from the
# Collapse and M3,1", from ..\parts\. Adapted from GR-Dec 3\doc3\tools\build.py (the relativity series' build):
# the same steps (join the parts, fill the placeholders, write the Lean links and the appendix of Lean
# statements), with the names of this document. Read only, except for the page and ..\reviews\BUILD-wf-born-rule_work\.
#
# Placeholders in the parts:
#   {{TITLE}}            the title (TITLE below), in <title> and in the h1;
#   {{L:name}}           a link to a Lean declaration in a public file or in a working copy of the index
#                        repository: <a class="ll" href="URL#Ln"><code>name</code></a>; the line is read from the
#                        file at the release tag (git show) or from the clone of the index repository, so the
#                        link opens the declaration;
#   {{N:name}}           a Lean name proved in a file that is not yet public: <code class="lo">name</code>;
#   {{D:key}}            a link to a document (DOCS below), class "dl";
#   {{FIG2}}, {{FIG3}}   the drawn parts of figures 2 and 3 (the frame shown before any script runs);
#   {{APPXC}}            Appendix C, the Lean statements, copied from their files character for character.
# Writes ..\wf-born-rule.html and ..\reviews\BUILD-wf-born-rule_work\build_log.txt.
# Run: python -I -B -X utf8 build.py
import html
import math
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
PARTS = os.path.join(DOC, "parts")
OUT = os.path.join(DOC, "wf-born-rule.html")
WORK = os.path.join(DOC, "reviews", "BUILD-wf-born-rule_work")
GH = r"SITES"
CLONE = {"lp": os.path.join(GH, "lean-proofs"),
         "pr": os.path.join(GH, "particle-reconstruction-lean-proofs"),
         "ix": os.path.join(GH, "A-Theory-of-Geometry-granularity-and-collapse"),
         "gr": os.path.join(GH, "general-relativity")}
URL = {"lp": "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/%s/%s",
       "pr": "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/%s/%s",
       "ix": "https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse/blob/%s/%s"}
REF = {"lp": "gr-site-v2.26.0", "pr": "v1.2.0", "ix": "main"}
# the Lean root of the collapse library, for the statements of files not yet public (Appendix C only)
LOCAL_L = r"LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation"

TITLE = ("The Odds of the Collapse Are Each Option's Share of Physical Volume Exactly Where the Action of Each "
         "Part Is Its Physical Volume; Where the Physical Volume a Wave Gives Each Place Depends on Its Size There "
         "Alone and Its Total Does Not Change as It Spreads Freely, That Share Is the Square of the Wave Function; "
         "and It Rises With the Curvature")

CO = "general-relativity/Proofs/Odds/CurvedOdds.lean"
OF = "general-relativity/Proofs/Odds/OddsForm.lean"
BE = "general-relativity/Gemini/B/BornExponent.lean"
SC = "general-relativity/Proofs/General/Scale.lean"
CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
SCR = "docs/wf-born-rule/derive/scripts/lean/OddsGeneralScratch.lean"
PRB = "docs/wf-born-rule/reviews/check_odds_scripts/CheckOddsProbes.lean"
CORE = "freeze_cores/OddsCore.lean"
OPT = "docs/object-granularity/derive/scripts_opt/DeriveOpt.lean"
LEAN = {}
for n in ["odds", "UniformPhysVolSampling", "PhysVolOfOption", "odds_eq_share_of_physical_volume", "iso_on_local_rulers",
          "held_volume_factor", "odds_from_held_geometry", "odds_region", "odds_region_flat", "odds_gt_flat_iff",
          "curved_odds_sub_flat", "curved_odds_gt_flat", "curved_odds_strictMono", "curved_region_odds_gt_flat",
          "centre_eq_odds_mean", "offset_eq", "held_odds_eq_clock_odds", "slower_clock_greater_odds",
          "slower_clock_odds_rise", "held_rulers_favour_slower_clock", "odds_greater_in_curved_space"]:
    LEAN[n] = ("lp", CO)
for n in ["odds_form", "sampling_form", "physVol_form"]:
    LEAN[n] = ("lp", OF)
for n in ["AA_2_2", "AA_2_3", "AA_2_10", "AA_2_11", "AA_2_12", "AA_1_4_i", "AA_1_4_ii", "AA_3_2_i", "AA_4_1"]:
    LEAN[n] = ("lp", BE)
LEAN["bridge_between_two_places"] = ("lp", SC)
for n in ["ChanceMerge", "ChanceNonneg", "ChanceCertain", "PositionSquareLaw", "additive_unit_interval_linear",
          "chance_eq_share", "chances_sum_one"]:
    LEAN[n] = ("pr", CFO + "Chances.lean")
LEAN["ChanceRule_goal"] = ("pr", CFO + "Targets.lean")
LEAN["one_unit_outcome_is_placement"] = ("pr", CFO + "Bridge.lean")
LEAN["action"] = ("pr", CFO + "Basic.lean")
for n in ["share_lt_share_iff", "odds_lt_odds_iff", "flat_instance", "odds_strictMono_general", "vol_split",
          "iso_instance", "odds_from_local_rulers", "SumOneWaves", "sumOne_of_waves", "chanceCertain_of_sumOne",
          "chanceMerge_of_sumOne", "chance_eq_share_of_sumOne", "odds_join_iff_filtered",
          "regionAction_of_actionAtPlace", "actionAtPlace_of_regionAction", "regionAction_of_oneReading",
          "total_near_of_faint", "leading_coeff_eq"]:
    LEAN[n] = ("ix", SCR)
for n in ["sumOneWaves_iff", "oneReading_iff_regionAction", "volumeOdds_const_mul", "total_kept_by_dilation"]:
    LEAN[n] = ("ix", PRB)
for n in ["div_sum_lt_div_sum_iff", "div_sum_sub_div_sum", "mul_div_sum_const_mul", "sqrt_det_eq_sqrt_det_inv_mul_mul",
          "sqrt_det_inv_mul_sq_smul", "div_sum_eq_div_sum_iff", "sumOneOnPartitions_iff", "addUnit_family",
          "addUnit_nonneg_eq_id", "tsum_sq_norm_repr", "integral_comp_near_of_small", "cubic_leading_coeff_eq",
          "linear_of_norm_keeping_spreading", "integral_dilation_mul_periodic_log"]:
    LEAN[n] = ("ix", CORE)
for n in ["action_of_restriction", "regionAction_of_option_regions", "regionAction_of_actionAtPlace_regions",
          "option_regions_iff_volume_half", "regionAction_bins", "bin_of_action", "fin_part_satisfiable"]:
    LEAN[n] = ("ix", OPT)

# proved, in files not yet public (the collapse library's OddsJoin.lean and DefinedOptions.lean; the edit round's
# split cards of 4 December, in the theory repository's history folder)
NOT_PUBLIC = {
    "volumeOdds": "OddsJoin.lean", "RegionAction": "OddsJoin.lean", "share_eq_share_iff": "OddsJoin.lean",
    "volumeOdds_eq_vol_share": "OddsJoin.lean", "c3_odds_eq_f1_odds_iff": "OddsJoin.lean",
    "sampling_of_region_action": "OddsJoin.lean", "own_share_agrees_iff": "OddsJoin.lean",
    "own_share_differs": "OddsJoin.lean", "filtered_odds": "OddsJoin.lean", "filtered_centre": "OddsJoin.lean",
    "region_odds": "OddsJoin.lean", "region_odds_flat": "OddsJoin.lean",
    "filteredBin": "DefinedOptions.lean", "survivingAction": "DefinedOptions.lean",
    "odds_eq_share": "DefinedOptions.lean", "rejected_odds_zero": "DefinedOptions.lean",
    "positive_odds_iff": "DefinedOptions.lean", "surviving_odds_sum_one": "DefinedOptions.lean",
    "volumeOdds_sub": "the edit round's CardsPhysics.lean", "chanceRule_goal_iff": "the edit round's CardsPhysics.lean",
    "sumOneWaves_iff_partitions": "the edit round's CardsPhysics.lean",
    "square_from_dispersion": "card C7 (to come)", "square_from_local_conserved_volume": "card C4 (to come)",
    "schrodinger_norm_disp": "card C7's instance (to come)", "b24_norm_disp": "card C7's instance (to come)",
}

IXB = "https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse/blob/main/"
GRS = "https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-Conserve-Energy/"
DOCS = {
    "SPEC": ("the specification of this document", IXB + "docs/wf-born-rule/SPEC.md"),
    "DERIV": ("the derivation, ODDS_GENERAL", IXB + "docs/wf-born-rule/derive/ODDS_GENERAL.md"),
    "CHECK": ("its independent check, CHECK-ODDS", IXB + "docs/wf-born-rule/reviews/CHECK-ODDS.md"),
    "DERIVE-OPT": ("DERIVE-OPT, what an option is", IXB + "docs/object-granularity/derive/DERIVE-OPT.md"),
    "CHECK-OPT": ("its independent check, CHECK-DERIVE-OPT", IXB + "docs/object-granularity/reviews/CHECK-DERIVE-OPT.md"),
    "SPEC-wf-curvature": ("the specification of wf-curvature", IXB + "docs/wf-curvature/SPEC.md"),
    "SPEC-object-collapse": ("the specification of object-collapse", IXB + "docs/object-collapse/SPEC.md"),
    "SPEC-object-geometry": ("the specification of object-geometry", IXB + "docs/object-geometry/SPEC.md"),
    "SPEC-object-granularity": ("the specification of object-granularity", IXB + "docs/object-granularity/SPEC.md"),
    "SPEC-force-gravity-overlap": ("the specification of force-gravity-overlap", IXB + "docs/force-gravity-overlap/SPEC.md"),
    "SPEC-momentum": ("the specification of momentum", IXB + "docs/momentum/SPEC.md"),
    "SCRATCH": ("OddsGeneralScratch.lean", IXB + SCR),
    "PROBES": ("CheckOddsProbes.lean", IXB + PRB),
    "CORES": ("freeze_cores/OddsCore.lean", IXB + CORE),
    "DERIVEOPT-LEAN": ("DeriveOpt.lean", IXB + OPT),
    "INDEX": ("the index of the documents", "https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse"),
    "DOC6": ("Document 6: The Conservation Laws Give the Field Equations", GRS + "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html"),
    "DOC6-33": ("Document 6, 3.3", GRS + "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html#p3-3"),
    "AXIOMS": ("axioms page", GRS + "AXIOMS_GR_v0.4.html"),
    "AXIOMS-SA4": ("SA-4", GRS + "AXIOMS_GR_v0.4.html#SA-4"),
    "AXIOMS-A32": ("A3.2", GRS + "AXIOMS_GR_v0.4.html#A3-2"),
    "REQS": ("The Requirements of the Proofs", GRS + "The_Requirements_of_the_Proofs.html"),
}

LOG = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.append(s)


def git_show(clone, ref, path):
    r = subprocess.run(["git", "-C", CLONE[clone], "show", "%s:%s" % (ref, path)], capture_output=True)
    if r.returncode != 0:
        raise SystemExit("git show failed: %s %s:%s %s" % (clone, ref, path, r.stderr.decode("utf-8", "replace")))
    return r.stdout.decode("utf-8").replace("\r", "")


_cache = {}


def file_text(clone, path):
    key = (clone, path)
    if key not in _cache:
        if REF[clone] == "main":
            with open(os.path.join(CLONE[clone], path.replace("/", os.sep)), encoding="utf-8") as fh:
                _cache[key] = fh.read().replace("\r", "")
        else:
            _cache[key] = git_show(clone, REF[clone], path)
    return _cache[key]


DECL = r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*(?:theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])"


def decl_line(text, name):
    lines = text.split("\n")
    pat = re.compile(DECL % re.escape(name))
    hits = [k for k, ln in enumerate(lines, 1) if pat.match(ln)]
    if len(hits) != 1:
        raise SystemExit("declaration %s found %d times" % (name, len(hits)))
    return hits[0]


def lean_url(name):
    clone, path = LEAN[name]
    ln = decl_line(file_text(clone, path), name)
    return URL[clone] % (REF[clone], path) + "#L%d" % ln


def lean_link(name):
    return '<a class="ll" href="%s"><code>%s</code></a>' % (html.escape(lean_url(name)), html.escape(name))


def statement(text, name):
    """The statement of a declaration, from its keyword to the first ':=' at bracket depth 0 (for a def or a
    structure: to the end of its first paragraph)."""
    lines = text.split("\n")
    k = decl_line(text, name) - 1
    first = lines[k]
    if re.match(r"^(?:noncomputable\s+)?(?:def|abbrev|structure)\b", first):
        out = []
        for ln in lines[k:]:
            if not ln.strip():
                break
            out.append(ln)
        return "\n".join(out)
    buf = "\n".join(lines[k:k + 60])
    depth = 0
    for i, ch in enumerate(buf):
        if ch in "([{⟨":
            depth += 1
        elif ch in ")]}⟩":
            depth -= 1
        elif ch == ":" and buf[i:i + 2] == ":=" and depth == 0:
            return buf[:i].rstrip()
    raise SystemExit("no ':=' for " + name)


# --- figures -------------------------------------------------------------------------------------
# Figure 2: a Gaussian intensity n(r) = s^-3 exp(-r²/s²) (3 distance coordinates; the width s widens under
# Schrödinger's free motion, LT-P16); the total of n^β over space is a constant times s^(3(1-β)) (β = α/2).
F2_S0 = 1.8
F2_BETAS = [0.5, 0.75, 1.0, 1.25, 1.5]   # the powers α = 1, 1.5, 2, 2.5, 3 of |ψ|; drawn only, never stated


def f2_profile(s):
    pts = []
    for k in range(0, 121):
        r = 5.0 * k / 120
        n = s ** -3 * math.exp(-(r / s) ** 2)
        pts.append((40 + r * 62, 250 - 190 * n))
    return "M" + " L".join("%.2f,%.2f" % p for p in pts)


def f2_curve(beta):
    pts = []
    for k in range(0, 101):
        s = 1 + 2.0 * k / 100
        v = s ** (3 * (1 - beta))
        pts.append((420 + (s - 1) * 150, 150 - 55 * math.log(v)))   # logarithmic scale
    return "M" + " L".join("%.2f,%.2f" % p for p in pts)


def fig2():
    out = ['<path class="c-mut" d="%s"/>' % f2_profile(1.0),
           '<path id="f2-prof" class="c-acc" d="%s"/>' % f2_profile(F2_S0)]
    for b in F2_BETAS:
        cls = "c-fix" if b == 1.0 else ("c-min" if b > 1 else "c-mut")
        out.append('<path class="%s" d="%s"/>' % (cls, f2_curve(b)))
    x = 420 + (F2_S0 - 1) * 150
    out.append('<line id="f2-mark" class="ax" x1="%.2f" y1="40" x2="%.2f" y2="250" stroke-dasharray="3 3"/>' % (x, x))
    return "\n".join(out)


# Figure 3: cells x_i, the wave's own share p_i (outline), the local factor w_i = exp(k i/(N-1)) of one
# arrangement, and the odds p_i w_i / Σ p_j w_j (filled), with the two centres.
F3_N = 15
F3_K0 = 0.9


def f3_data(k):
    p = [math.exp(-((i - 7) / 3.0) ** 2) for i in range(F3_N)]
    sp = sum(p)
    p = [x / sp for x in p]
    w = [math.exp(k * i / (F3_N - 1)) for i in range(F3_N)]
    s = sum(a * b for a, b in zip(p, w))
    o = [a * b / s for a, b in zip(p, w)]
    return p, w, o


def fig3():
    p, w, o = f3_data(F3_K0)
    out = []
    for i in range(F3_N):
        x = 60 + 45 * i
        hp = p[i] * 800
        ho = o[i] * 800
        out.append('<rect class="f-acc-s f3o" x="%.1f" y="%.2f" width="28" height="%.2f"/>' % (x - 14, 290 - ho, ho))
        out.append('<rect class="ol f3p" x="%.1f" y="%.2f" width="28" height="%.2f"/>' % (x - 14, 290 - hp, hp))
    wl = " L".join("%.1f,%.2f" % (60 + 45 * i, 118 - (w[i] - 1) * 30) for i in range(F3_N))
    out.append('<path id="f3-w" class="s-open" d="M%s"/>' % wl)
    xc = 60 + 45 * 7
    xo = sum(o[i] * (60 + 45 * i) for i in range(F3_N))
    out.append('<line class="c-mut" x1="%.1f" y1="128" x2="%.1f" y2="292"/>' % (xc, xc))
    out.append('<line id="f3-oc" class="c-acc" x1="%.2f" y1="128" x2="%.2f" y2="292"/>' % (xo, xo))
    return "\n".join(out)


# --- Appendix C -------------------------------------------------------------------------------------
APPXC = [
    ("C.1 The square (3.1)", ["linear_of_norm_keeping_spreading", "integral_comp_near_of_small", "integral_dilation_mul_periodic_log",
                              "total_kept_by_dilation", "AA_2_2", "AA_2_3", "AA_2_10"]),
    ("C.2 Every curvature enters (3.2)", ["sqrt_det_eq_sqrt_det_inv_mul_mul", "vol_split", "odds_from_local_rulers",
                                          "odds_eq_share_of_physical_volume", "iso_on_local_rulers"]),
    ("C.3 One odds for the Collapse (3.3)", ["div_sum_eq_div_sum_iff", "odds_join_iff_filtered", "c3_odds_eq_f1_odds_iff",
                                             "filtered_odds", "region_odds", "own_share_differs", "regionAction_of_oneReading",
                                             "action_of_restriction", "option_regions_iff_volume_half"]),
    ("C.4 The higher the curvature, the more likely the collapse (3.4)", ["div_sum_lt_div_sum_iff", "share_lt_share_iff",
                                                                         "odds_lt_odds_iff", "odds_strictMono_general",
                                                                         "volumeOdds_const_mul", "odds_gt_flat_iff",
                                                                         "offset_eq"]),
    ("C.5 What the chance rests on (3.5)", ["sumOneOnPartitions_iff", "sumOneWaves_iff", "chance_eq_share_of_sumOne",
                                            "chance_eq_share", "ChanceMerge", "ChanceNonneg", "ChanceCertain"]),
]


def where_text(name):
    if name in LEAN:
        clone, path = LEAN[name]
        return file_text(clone, path), lean_link(name), {"lp": "public, release gr-site-v2.26.0",
                                                         "pr": "public, release v1.2.0",
                                                         "ix": "a working copy in the index repository"}[clone]
    f = NOT_PUBLIC[name]
    with open(os.path.join(LOCAL_L, f), encoding="utf-8") as fh:
        return fh.read().replace("\r", ""), '<code class="lo">%s</code>' % html.escape(name), \
            "proved in <code>%s</code>, a file of the collapse library that is not yet public" % html.escape(f)


def appxc():
    out = []
    for head, names in APPXC:
        out.append("<h3>%s</h3>" % html.escape(head))
        for name in names:
            text, link, where = where_text(name)
            st = statement(text, name)
            out.append('<div class="card" id="c-%s"><h3>%s</h3><p class="note">%s</p><pre class="src"><code>%s</code></pre></div>'
                       % (html.escape(name), link, where, html.escape(st)))
    return "\n".join(out)


def main():
    os.makedirs(WORK, exist_ok=True)
    names = sorted(n for n in os.listdir(PARTS) if n.endswith(".html"))
    page = "".join(open(os.path.join(PARTS, n), encoding="utf-8").read() for n in names)
    say("parts:", ", ".join(names))
    page = page.replace("{{TITLE}}", html.escape(TITLE, quote=False))
    lt = time.localtime()
    tz = "PST" if "Pacific" in time.strftime("%Z", lt) or time.strftime("%Z", lt) == "PST" else time.strftime("%Z", lt)
    built = "%d %s, %s %s" % (lt.tm_mday, time.strftime("%B %Y", lt), time.strftime("%H:%M", lt), tz)
    page = page.replace("{{BUILT}}", built)
    say("built at", built)
    page = page.replace("{{FIG2}}", fig2()).replace("{{FIG3}}", fig3())
    page = page.replace("{{APPXC}}", appxc())
    used = {}

    def L(m):
        used[m.group(1)] = used.get(m.group(1), 0) + 1
        return lean_link(m.group(1))
    page = re.sub(r"\{\{L:([A-Za-z0-9_']+)\}\}", L, page)

    def N(m):
        n = m.group(1)
        if n not in NOT_PUBLIC:
            raise SystemExit("{{N:%s}} is not in NOT_PUBLIC" % n)
        return '<code class="lo" title="proved; %s is not yet public">%s</code>' % (html.escape(NOT_PUBLIC[n]), html.escape(n))
    page = re.sub(r"\{\{N:([A-Za-z0-9_']+)\}\}", N, page)

    def D(m):
        k = m.group(1)
        text, url = DOCS[k]
        return '<a class="dl" href="%s">%s</a>' % (html.escape(url), html.escape(text))
    page = re.sub(r"\{\{D:([A-Za-z0-9_-]+)\}\}", D, page)
    left = re.findall(r"\{\{[^}]*\}\}", page)
    if left:
        raise SystemExit("placeholders left: %s" % left)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    say("Lean links written: %d places, %d names" % (sum(used.values()), len(used)))
    say("wrote", OUT, len(page), "characters")
    with open(os.path.join(WORK, "build_log.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
