# build.py: builds the page of `collapse-odds-paths` from ..\parts\. Adapted from ..\..\wf-born-rule\tools\build.py
# (itself adapted from GR-Dec 3\doc3\tools\build.py): the same steps (join the parts, fill the placeholders, write
# the Lean links and the appendix of Lean statements), with this document's names, and one more placeholder kind
# for the worked example's numbers, which are computed by worked_example.py at the time of the build.
#
# Placeholders in the parts:
#   {{TITLE}}            the title (TITLE below), in <title> and in the h1;
#   {{BUILT}}            the time of the build;
#   {{L:name}}           a link to a Lean declaration in a public file or in a working copy of the index repository;
#                        the line is read from the file at the release tag (git show) or from the clone of the index
#                        repository, so the link opens the declaration;
#   {{N:name}}           a Lean name proved in a file that is not yet public: <code class="lo">name</code>;
#   {{T:name}}           a Lean statement to come (a card; not written): <code class="lo">name</code>, marked "to come";
#   {{D:key}}            a link to a document (DOCS below), class "dl";
#   {{W:key}}            a number or a statement of the worked example (worked_example.RESULTS);
#   {{FIG3}}             the drawn curves of Figure 3 (the worked example's density along x);
#   {{APPXC}}            Appendix C, the Lean statements cited, copied from their files character for character.
# Writes ..\collapse-odds-paths.html and ..\reviews\BUILD-collapse-odds-paths_work\build_log.txt.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
PARTS = os.path.join(DOC, "parts")
OUT = os.path.join(DOC, "collapse-odds-paths.html")
WORK = os.path.join(DOC, "reviews", "BUILD-collapse-odds-paths_work")
TR = os.path.dirname(os.path.dirname(DOC))
GH = r"SITES"
CLONE = {"lp": os.path.join(GH, "lean-proofs"),
         "pr": os.path.join(GH, "particle-reconstruction-lean-proofs"),
         "ix": os.path.join(GH, "A-Theory-of-Geometry-granularity-and-collapse"),
         "gr": os.path.join(GH, "general-relativity")}
URL = {"lp": "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/%s/%s",
       "pr": "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/%s/%s",
       "ix": "https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse/blob/%s/%s"}
REF = {"lp": "gr-site-v2.26.0", "pr": "v1.2.0", "ix": "main"}
# the Lean roots of the files not yet public (Appendix C only)
LOCAL_L = r"LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation"
LOCAL_R2 = r"LEAN\patterns\Patterns\Round2"

TITLE = ("The Odds of the Collapse Are Each Passing Option's Share: When Granularity Removes Options With Every Path "
         "That Ends There, the Odds of Every Option Left Are Multiplied by One Common Factor, the Inverse of the Share "
         "Left, Whatever Size and Phase Each Path Carries; Where Removing Some Paths Into an Option That Stays Changes "
         "What Is There While Another Option Keeps All Its Paths, No Common Factor Holds; and Where Each Part's Action "
         "Is Its Physical Volume, the Share Is of Physical Volume and Rises With the Curvature")

CO = "general-relativity/Proofs/Odds/CurvedOdds.lean"
SC = "general-relativity/Proofs/General/Scale.lean"
CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
SCR = "docs/wf-born-rule/derive/scripts/lean/OddsGeneralScratch.lean"
PRB = "docs/wf-born-rule/reviews/check_odds_scripts/CheckOddsProbes.lean"
CORE = "freeze_cores/OddsCore.lean"
OPT = "docs/object-granularity/derive/scripts_opt/DeriveOpt.lean"
LEAN = {}
for n in ["odds_eq_share_of_physical_volume", "held_volume_factor", "odds_gt_flat_iff"]:
    LEAN[n] = ("lp", CO)
LEAN["bridge_between_two_places"] = ("lp", SC)
for n in ["ChanceMerge", "ChanceNonneg", "ChanceCertain", "additive_unit_interval_linear", "chance_eq_share"]:
    LEAN[n] = ("pr", CFO + "Chances.lean")
for n in ["tripAvg_of_int", "norm_tripSum_le", "tendsto_tripAvg"]:
    LEAN[n] = ("pr", CFO + "TripsMath.lean")
LEAN["anchor_member_not_onePart"] = ("pr", CFO + "Anchor.lean")
LEAN["one_unit_outcome_is_placement"] = ("pr", CFO + "Bridge.lean")
for n in ["share_lt_share_iff", "vol_split", "chance_eq_share_of_sumOne"]:
    LEAN[n] = ("ix", SCR)
for n in ["sumOneWaves_iff", "volumeOdds_const_mul"]:
    LEAN[n] = ("ix", PRB)
for n in ["div_sum_eq_div_sum_iff", "div_sum_lt_div_sum_iff"]:
    LEAN[n] = ("ix", CORE)
for n in ["region_odds_agree_iff", "bin_of_action"]:
    LEAN[n] = ("ix", OPT)

# proved, in files not yet public
NOT_PUBLIC = {
    "odds": "DefinedOptions.lean", "filteredBin": "DefinedOptions.lean", "survivingAction": "DefinedOptions.lean",
    "odds_eq_share": "DefinedOptions.lean", "zero_odds_of_merge": "DefinedOptions.lean",
    "normalization_of_merge": "DefinedOptions.lean", "positive_odds_iff": "DefinedOptions.lean",
    "rejected_odds_zero": "DefinedOptions.lean", "surviving_odds_sum_one": "DefinedOptions.lean",
    "volumeOdds": "OddsJoin.lean", "odds_of_all": "OddsJoin.lean", "share_eq_share_iff": "OddsJoin.lean",
    "filtered_odds": "OddsJoin.lean",
    "collapse_changes_overlapped_odds": "Round2/ObjectCollapse.lean (placed 6 December 2026)",
    "volumeOdds_sub": "the edit round's CardsPhysics.lean (wf-born-rule)",
}
# statements to come: cards, not written
TO_COME = {
    "rescale_iff_ratio_kept": "PO-1, ONE-LINE", "sum_one_leaves_kept_odds_free": "PO-2, WRITE",
    "subset_sums_const_iff": "PO-3, WRITE", "removal_rescale_iff": "PO-4, ONE-LINE",
    "whole_option_removal_rescale": "PO-5, ONE-LINE", "partial_removal_no_rescale": "PO-6, WRITE",
    "trip_odds_limit": "PO-7, WRITE", "clock_shares_agree_iff": "PO-8, ONE-LINE",
    "filtered_odds_histories": "PO-H, on hold", "odds_from_local_rulers": "wf-born-rule's C2, to come",
}

IXB = "https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse/blob/main/"
GRS = "https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-Conserve-Energy/"
DOCS = {
    "SPEC": ("the specification of this document", IXB + "docs/collapse-odds-paths/SPEC.md"),
    "DPO": ("the derivation DERIVE-PATHS-ODDS", IXB + "docs/wf-born-rule/derive/DERIVE-PATHS-ODDS.md"),
    "CPO": ("its independent check, CHECK-PATHS-ODDS", IXB + "docs/wf-born-rule/reviews/CHECK-PATHS-ODDS.md"),
    "ODDSG": ("ODDS_GENERAL", IXB + "docs/wf-born-rule/derive/ODDS_GENERAL.md"),
    "WFB": ("wf-born-rule", IXB + "docs/wf-born-rule/wf-born-rule.html"),
    "SPEC-wfb": ("the specification of wf-born-rule", IXB + "docs/wf-born-rule/SPEC.md"),
    "OCOL": ("object-collapse", IXB + "docs/object-collapse/object-collapse.html"),
    "SPEC-ocol": ("the specification of object-collapse", IXB + "docs/object-collapse/SPEC.md"),
    "DC2": ("DERIVE-C2", IXB + "docs/object-collapse/derive/DERIVE-C2.md"),
    "DC2F": ("DERIVE-C2-FDR", IXB + "docs/object-collapse/derive/DERIVE-C2-FDR.md"),
    "C2CORE": ("its frozen statement, freeze_cores/Round2_C2Core.lean", IXB + "freeze_cores/Round2_C2Core.lean"),
    "DOPT": ("DERIVE-OPT, what an option is", IXB + "docs/object-granularity/derive/DERIVE-OPT.md"),
    "ROLLS": ("SOURCE-ROLLS-OCCUR, the 1925 experiments read at source", IXB + "docs/object-collapse/sources/SOURCE-ROLLS-OCCUR.md"),
    "CORES": ("freeze_cores/OddsCore.lean", IXB + CORE),
    "INDEX": ("the index of the documents", "https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse"),
    "DOC6": ("Document 6: The Conservation Laws Give the Field Equations", GRS + "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html"),
    "AXIOMS": ("the axioms page", GRS + "AXIOMS_GR_v0.4.html"),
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
    """The statement of a declaration, from its keyword to the first ':=' at bracket depth 0 (for a def: to the end
    of its first paragraph)."""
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


# --- the worked example ------------------------------------------------------------------------------
sys.path.insert(0, HERE)
import worked_example as WE  # noqa: E402  (computes on import; writes its own output file)

R = WE.RESULTS
if not R["ok"]:
    raise SystemExit("the worked example's checks failed: see worked_example_output.txt")
mp = WE.mp
sig, sci = R["sig"], R["sci"]
w2, lo, hi = R["w2"], R["w2_lo"], R["w2_hi"]
half = mp.mpf(1) / 2


def nb(s):
    return s.replace("-", "−")


WVAL = {
    "dps": str(R["w2_dps"]),
    "d_origin": "2e<sup>4</sup>/(π<sup>3/2</sup>(1 + e<sup>4</sup>)) = %s" % WE.sp.N(R["w1_d_origin"], 16),
    "d_later": "√2 e<sup>2 − π²/32</sup> cosh(π/2)/(4π<sup>3/2</sup>(1 + e<sup>4</sup>)) = %s" % WE.sp.N(R["w1_d_later"], 16),
    "d_one_zero": "e<sup>−π²/16</sup>/π<sup>3/2</sup> = %s" % WE.sp.N(R["w1_d_one_zero"], 16),
    "fm1": sci(1 - w2["fm"][0]), "fm2": sci(1 - w2["fm"][1]),
    "fp1": sci(1 - w2["fp"][0]), "fp2": sci(1 - w2["fp"][1]),
    "Pm1": sci(w2["Pm"][0] - half), "Pp1": sci(w2["Pp"][0] - half),
    "Pm2": sci(w2["Pm"][1] - half), "Pp2": sci(w2["Pp"][1] - half),
    "dP": sci(w2["dP"]), "dPlo": sci(lo["dP"]), "dPhi": sci(hi["dP"]),
    "cross": sci(w2["cross"]),
    "del1": sci(w2["delta"][0]), "del2": sci(w2["delta"][1]),
    "dPdiff": nb(mp.nstr(abs(w2["dP"] - w2["dP_formula"]), 3)),
}


def fig3():
    """The density along x (y = z = 0), at t = 0 and t = 1, over its value at the centre at t = 0."""
    out = []
    for tv, cls in ((0, "c-acc"), (1, "c-min")):
        pts = R["w1_profiles"][tv]
        d = " L".join("%.2f,%.2f" % (60 + (xv + 3) * 110, 250 - 190 * v) for xv, v in pts)
        out.append('<path class="%s" d="M%s"/>' % (cls, d))
    import math
    for n in (-2, -1, 0, 1):
        xz = (n + 0.5) * math.pi / float(R["w1_k"])
        if -3 <= xz <= 3:
            X = 60 + (xz + 3) * 110
            out.append('<circle class="xmark" cx="%.2f" cy="250" r="4"/>' % X)
    return "\n".join(out)


# --- Appendix C ---------------------------------------------------------------------------------------
APPXC = [
    ("C.1 The odds add to one among what Granularity passes (3.1)", ["filteredBin", "odds", "zero_odds_of_merge",
                                                                    "normalization_of_merge", "positive_odds_iff"]),
    ("C.2 One common factor (3.2)", ["odds_eq_share", "odds_of_all", "filtered_odds", "div_sum_eq_div_sum_iff"]),
    ("C.3 The paths (3.4)", ["anchor_member_not_onePart", "tripAvg_of_int", "norm_tripSum_le", "tendsto_tripAvg"]),
    ("C.4 Curved space (3.6)", ["vol_split", "odds_eq_share_of_physical_volume", "share_lt_share_iff",
                                "odds_gt_flat_iff", "volumeOdds_const_mul"]),
    ("C.5 What the chance rests on (3.7)", ["sumOneWaves_iff", "chance_eq_share_of_sumOne", "chance_eq_share",
                                            "ChanceMerge", "ChanceNonneg", "ChanceCertain"]),
    ("C.6 One collapse and every overlapping wave (3.8)", ["volumeOdds", "collapse_changes_overlapped_odds",
                                                           "held_volume_factor", "bridge_between_two_places"]),
]


def where_text(name):
    if name in LEAN:
        clone, path = LEAN[name]
        return file_text(clone, path), lean_link(name), {"lp": "public, release gr-site-v2.26.0",
                                                         "pr": "public, release v1.2.0",
                                                         "ix": "a working copy in the index repository"}[clone]
    f = NOT_PUBLIC[name]
    if name == "collapse_changes_overlapped_odds":
        p = os.path.join(LOCAL_R2, "ObjectCollapse.lean")
    else:
        p = os.path.join(LOCAL_L, f)
    with open(p, encoding="utf-8") as fh:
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
    page = page.replace("{{FIG3}}", fig3())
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

    def T(m):
        n = m.group(1)
        if n not in TO_COME:
            raise SystemExit("{{T:%s}} is not in TO_COME" % n)
        return '<code class="lo" title="to come: %s">%s</code>' % (html.escape(TO_COME[n]), html.escape(n))
    page = re.sub(r"\{\{T:([A-Za-z0-9_']+)\}\}", T, page)

    def D(m):
        k = m.group(1)
        text, url = DOCS[k]
        shown = html.escape(text)
        if re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)+", text):   # a document id: shown as code, as the index writes it
            shown = "<code>%s</code>" % shown
        return '<a class="dl" href="%s">%s</a>' % (html.escape(url), shown)
    page = re.sub(r"\{\{D:([A-Za-z0-9_-]+)\}\}", D, page)

    def W(m):
        k = m.group(1)
        if k not in WVAL:
            raise SystemExit("{{W:%s}} is not computed" % k)
        return WVAL[k]
    page = re.sub(r"\{\{W:([A-Za-z0-9_]+)\}\}", W, page)
    left = re.findall(r"\{\{[^}]*\}\}", page)
    if left:
        raise SystemExit("placeholders left: %s" % left)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    say("Lean links written: %d places, %d names" % (sum(used.values()), len(used)))
    say("worked example: every check True; arithmetic at %s digits" % WVAL["dps"])
    say("wrote", OUT, len(page), "characters")
    with open(os.path.join(WORK, "build_log.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
