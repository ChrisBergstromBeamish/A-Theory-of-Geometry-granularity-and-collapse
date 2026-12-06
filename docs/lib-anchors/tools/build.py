# build.py: assemble the working page lib-anchors.html ("The anchors") and its data companion
# lib-anchors_data.json from ..\parts\ and tools\values.py. Written by BUILD-lib-anchors, Sunday
# 6 December 2026, on the pattern of units-distance-velocity's build.py (itself from GR-Dec 3\doc3\tools);
# neither is changed. What it does:
#   1. reads every cited Lean declaration from the local clone of its public repository
#      (particle-reconstruction-lean-proofs at tag v1.2.0, or lean-proofs at tag gr-site-v2.26.0), finds its
#      line, checks that the patterns root's copy of the same file is the same (one known difference,
#      Numerics.lean, whose cited statement is checked to be the same), and copies its statement (from
#      the keyword to the ":=" that opens its proof) character for character into Appendix C;
#   2. writes the table of the anchors from values.ANCHOR_ROWS (the one table), the tally of the objects'
#      constants from library\ANCHORS_candidate2.json, Section 5's table, and the register's picture;
#   3. fills the placeholders: {{V:key}} a value from values.S; {{L:name}} a link to a cited declaration;
#      {{LS:name}} the link and its status; {{S:name}} the status alone; {{R:path|text}} a link to a file of
#      the index repository relative to this page (the file must exist; "#anchor" allowed);
#   4. joins the parts into ..\lib-anchors.html and writes ..\lib-anchors_data.json.
# A name it cannot resolve stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import hashlib
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\lib-anchors
TR = os.path.dirname(os.path.dirname(ART))       # TR
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "lib-anchors.html")
DATA = os.path.join(ART, "lib-anchors_data.json")
CAND2 = os.path.join(TR, "library", "ANCHORS_candidate2.json")
PRL = r"SITES\particle-reconstruction-lean-proofs"
PRL_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
PUB = r"SITES\lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/gr-site-v2.26.0/"
PAT = r"LEAN\patterns"
sys.path.insert(0, HERE)
import values  # noqa: E402

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]
PILL = {"PROVED": "fixed", "PROVED, REVIEWED": "fixed", "TO COME": "tc"}
FUN = "minimum-scale/MinimumScale/Fundamental.lean"
UNI = "minimum-scale/MinimumScale/Units.lean"
CON = "Pilot/P/Constants.lean"
LEA = "Pilot/P/ManualLeaves.lean"
FLA = "Pilot/P/ManualFlavour.lean"
LEM = "Pilot/P/Lemmas.lean"
RAN = "Patterns/Finite/Ranks.lean"
HIS = "Patterns/Finite/Historical.lean"
NUM = "Patterns/Finite/Numerics.lean"
BRA = "internal-wave-speed/InternalWaveSpeed/Branches.lean"
CIR = "general-relativity/Proofs/General/Circumstances.lean"
CAU = "general-relativity/Proofs/General/CausalBoundary.lean"
FUNDN = "FUND-1; public; one independent review, 30 November 2026, before the proof gate; the gate review owed (held by units-distance-velocity)"
MIN1 = "MIN-1; public; one independent review, 30 November 2026, before the proof gate; the gate review owed"
PILOT = "public; no independent review on file"
# (key, display name, root, file, status, note, class, held)
DECLS = [
    ("three_fundamental", "three_fundamental", "PRL", FUN, "PROVED", FUNDN, "GENERAL (every class closed under a change of units)", "called"),
    ("fundamental_of_rescaling", "fundamental_of_rescaling", "PRL", FUN, "PROVED", FUNDN, "GENERAL", "called"),
    ("unique_units", "unique_units", "PRL", FUN, "PROVED", FUNDN, "GENERAL", "called"),
    ("unit_derivation_ends_at_anchor", "unit_derivation_ends_at_anchor", "PRL", FUN, "PROVED", FUNDN, "GENERAL", "called"),
    ("distinguishing_input_is_observation", "distinguishing_input_is_observation", "PRL", FUN, "PROVED", FUNDN, "GENERAL (on SCOPE)", "called"),
    ("dot_add_of_qdot_zero", "Pilot.Lin.dot_add_of_qdot_zero", "PRL", LEM, "PROVED", PILOT, "GENERAL (pure mathematics)", "called"),
    ("coord_fixed_of_combination", "Pilot.Lin.coord_fixed_of_combination", "PRL", LEM, "PROVED", PILOT, "GENERAL (pure mathematics)", "called"),
    ("row_needed", "Pilot.Lin.row_needed", "PRL", LEM, "PROVED", PILOT, "GENERAL (pure mathematics)", "called"),
    ("exists_fit", "Pilot.Lin.exists_fit", "PRL", LEM, "PROVED", PILOT, "GENERAL (pure mathematics)", "called"),
    ("rank_no_rows", "Patterns.Finite.Ranks.rank_no_rows", "PRL", RAN, "PROVED", PILOT, "GENERAL (pure mathematics; no premise of physics)", "here"),
    ("fits_shift", "Pilot.P.Constants.fits_shift", "PRL", CON, "PROVED", PILOT, "INSTANCE of Pilot.Lin at the register's rows; general in every point, value and bound", "here"),
    ("nonempty", "Pilot.P.Constants.nonempty", "PRL", CON, "PROVED", PILOT, "INSTANCE (exists_fit with dual_ok)", "here"),
    ("dual_ok", "Pilot.P.Constants.dual_ok", "PRL", CON, "PROVED", PILOT, "STEP (inside nonempty)", "here"),
    ("constants", "Pilot.Split.P5.constants", "PRL", LEA, "PROVED", PILOT, "INSTANCE (coord_fixed_of_combination at the register's rows)", "here"),
    ("exact_set_kept", "Pilot.P.ManualFlavour.exact_set_kept", "PRL", FLA, "PROVED", PILOT, "INSTANCE (row_needed and fits_shift); its exclusion list the table's three", "here"),
    ("torsion_fixes_G", "Pilot.ForAll.P7.torsion_fixes_G", "PRL", LEA, "PROVED", PILOT, "INSTANCE (the register's G statement); after [C1] history", "here"),
    ("millikan_inverse", "MinimumScale.Units.millikan_inverse", "PRL", UNI, "PROVED", MIN1, "GENERAL in κ, s_Q, Δ, S (the reductions as hypotheses, IMPORT)", "here"),
    ("millikan_training", "MinimumScale.Units.millikan_training", "PRL", UNI, "PROVED", MIN1, "SPECIFIC: a read-back of an observation (data)", "here"),
    ("millikan_action", "MinimumScale.Units.millikan_action", "PRL", UNI, "PROVED", MIN1, "SPECIFIC: a read-back of an observation (data)", "here"),
    ("training_sQ", "Patterns.Finite.Historical.training_sQ", "PRL", HIS, "PROVED", PILOT, "SPECIFIC: arithmetic on printed numbers (data)", "here"),
    ("q_si_values", "Patterns.Finite.Numerics.q_si_values", "PRL", NUM, "PROVED", "public; marked reviewed in plan/PROOFS.json", "SPECIFIC: the SI's values evaluated (data, IMPORT)", "here"),
    ("physical_scale_count", "Patterns.Finite.Ranks.physical_scale_count", "PRL", RAN, "PROVED", PILOT, "SPECIFIC: a read-back of the register's size", "here"),
    ("oil_alone_family", "Patterns.Finite.Ranks.oil_alone_family", "PRL", RAN, "PROVED", PILOT, "GENERAL (any κ, s and t ≠ 0)", "here"),
    ("historical_electric_numerator", "InternalWaveSpeed.historical_electric_numerator", "PRL", BRA, "PROVED", "public; review state as plan/PROOFS.json gives it (proved)", "INSTANCE: a call of the register's s_Q statement; general in every θ, φ and C", "here"),
    ("fixed_amount_conserved_iff_fdr_zero", "fixed_amount_conserved_iff_fdr_zero", "PUB", CIR, "PROVED, REVIEWED", "public; reviewed (REV-11B)", "GENERAL", "called"),
    ("own_length_surface_of_every_observer", "own_length_surface_of_every_observer", "PUB", CAU, "PROVED, REVIEWED", "public; reviewed (REV-9, REV-10)", "GENERAL", "called"),
    ("c1", "c1: the register regenerated", None, None, "TO COME", "held until every wave is built (4.4)", "INSTANCES only", "here"),
]
KNOWN_DIFF = {NUM: "q_si_values"}   # the file differs between the root and v1.2.0; the cited statement must not
DECL_RE = r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*(theorem|lemma|def|abbrev)\s+%s(?=[\s:({\[])"


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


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
                elif ln.startswith(":=", j) and depth == 0 and not re.match(r"\s*let\s", ln[:j]):
                    cut = j      # a ":=" of a "let" inside the statement is not the proof's
                    break
                j += 1
            if cut is not None:
                out.append(ln[:cut].rstrip())
                break
            out.append(ln.rstrip())
        return "\n".join(out).rstrip()
    for k, ln in enumerate(lines[i:]):
        if k > 0 and (not ln.strip() or ln.lstrip().startswith("/--")):
            break
        out.append(ln.rstrip())
    return "\n".join(out).rstrip()


def load():
    info = {}
    for key, disp, root, rel, status, note, cls, held in DECLS:
        d = dict(key=key, disp=disp, root=root, rel=rel, status=status, note=note, cls=cls, held=held)
        if root is None:
            info[key] = d
            continue
        base = PRL if root == "PRL" else PUB
        path = os.path.join(base, rel.replace("/", os.sep))
        lines = read(path).replace("\r", "").split("\n")
        hits = [i for i, ln in enumerate(lines) if re.match(DECL_RE % re.escape(key), ln)]
        if len(hits) != 1:
            sys.exit("STOP: %s found %d times in %s" % (key, len(hits), rel))
        i = hits[0]
        kind = re.match(DECL_RE % re.escape(key), lines[i]).group(1)
        d["line"] = i + 1
        d["stmt"] = statement_of(lines, i, kind)
        d["url"] = (PRL_URL if root == "PRL" else PUB_URL) + rel + "#L%d" % (i + 1)
        if root == "PRL":
            rp = os.path.join(PAT, rel.replace("/", os.sep))
            same = os.path.isfile(rp) and read(rp) == read(path)
            if not same:
                if KNOWN_DIFF.get(rel) != key:
                    sys.exit("STOP: %s differs from the patterns root's copy" % rel)
                rl = read(rp).replace("\r", "").split("\n")
                rh = [j for j, ln in enumerate(rl) if re.match(DECL_RE % re.escape(key), ln)]
                if len(rh) != 1 or statement_of(rl, rh[0], kind) != d["stmt"]:
                    sys.exit("STOP: %s's statement differs between the root and v1.2.0" % key)
                d["note"] += "; its file differs from the patterns root's (the tau's digits), this statement is the same"
            d["root_same"] = same
        info[key] = d
    return info


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], html.escape(word))


def link(d):
    if d["root"] is None:
        return "<code>%s</code>" % html.escape(d["disp"])
    return '<a class="ll" href="%s"><code>%s</code></a>' % (html.escape(d["url"]), html.escape(d["disp"]))


def anchor_table():
    rows = ['<div class="wide"><table class="anch"><tr><th>Id</th><th>What it fixes</th>'
            '<th>Value · uncertainty · unit</th><th>Fixed by · label · source</th>'
            '<th>Tested by, or the reading that would fix it</th><th>State</th></tr>']
    for r in values.ANCHOR_ROWS:
        rows.append('<tr id="row-%s"><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (r["id"], r["id"], r["fixes"], r["value"], r["fixed_by"], r["tested_by"], r["state"]))
    rows.append("</table></div>")
    return "\n".join(rows)


OBS15 = {"GEO:1-c": "AN-2 (κ = 1/C²)", "GEO:Q-d": "AN-7", "GEO:Q-k": "AN-8", "GEO:S-f": "AN-10",
         "GEO:X-h": "AN-1", "GEO:X-j": "AN-4 (a pointer to AN-4 after the 5 December errata)",
         "GRN:K-Q.6": "AN-1", "GRN:K-C.4": "AN-1", "GRN:K-F.4": "AN-1", "GRN:K-I.4": "AN-1",
         "GRN:K-G.3": "AN-1", "GRN:K-E.3": "AN-1", "GRN:K-X.2": "AN-1", "COL:TM-10": "MU",
         "COL:S-1": "AN-1 (the trigger threshold equals s*)"}


def layer3(cand):
    c = cand["constants"]
    objs = ["the Geometry", "Granularity", "the Collapse"]
    sts = ["FIXED", "NOT FIXED", "FREE BY RESULT", "POINTER"]
    tally = {o: {s: 0 for s in sts} for o in objs}
    for r in c:
        tally[r["object"]][r["state"]] += 1
    after = {o: dict(v) for o, v in tally.items()}
    # the Geometry candidate's errata of 5 December 2026: S-b to FREE BY RESULT; X-j to POINTER
    after["the Geometry"]["NOT FIXED"] -= 1
    after["the Geometry"]["FREE BY RESULT"] += 1
    after["the Geometry"]["FIXED"] -= 1
    after["the Geometry"]["POINTER"] += 1
    out = ['<table><tr><th>Object</th><th>Rows</th><th>FIXED</th><th>NOT FIXED</th><th>FREE BY RESULT</th>'
           '<th>POINTER</th></tr>']
    for label, t in (("candidate 2 (with [C1])", tally), ("after the Geometry candidate's errata of 5 December 2026", after)):
        tot = {s: 0 for s in sts}
        for o in objs:
            n = sum(t[o].values())
            out.append("<tr><td>%s · %s</td><td>%d</td>%s</tr>" % (
                html.escape(o), label, n, "".join("<td>%d</td>" % t[o][s] for s in sts)))
            for s in sts:
                tot[s] += t[o][s]
        out.append("<tr><td><b>all three · %s</b></td><td><b>%d</b></td>%s</tr>" % (
            label, sum(tot.values()), "".join("<td><b>%d</b></td>" % tot[s] for s in sts)))
    out.append("</table>")
    out.append('<p>Rows fixed by an observation or carrying an anchor\'s number (%d), each with the anchor here '
               'that holds its number:</p>' % len(OBS15))
    out.append('<table class="filewords"><tr><th>Row</th><th>Constant (its file\'s words)</th><th>State</th>'
               '<th>Its anchor here</th></tr>')
    byid = {r["id"]: r for r in c}
    for rid, an in OBS15.items():
        r = byid[rid]
        out.append("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (
            rid, html.escape(r["symbol_and_name"]), html.escape(r["state"]), html.escape(an)))
    out.append("</table>")
    out.append('<p class="small">The Granularity file\'s K-S.9, the same item as the Geometry\'s S-b, waits on the '
               'holders\' round (objects-framework), and so do the items held in two files (24 places); the '
               'Geometry\'s M3-e and X-k are AN-3 and are tallied once. The version-0.3 candidates of the three '
               'objects hold the same 282 rows as 241 tallied and 41 pointers.</p>')
    return "\n".join(out), tally, after


FIG3 = [("K_Q", [("L_Q", ""), ("v_Q", ""), ("α_Q", ""), ("κ_Q", "AN-7"), ("s_Q", "AN-1")]),
        ("K_C", [("a_C", ""), ("ν_C", ""), ("M_C", "")]),
        ("K_F", [("L_F", ""), ("v_F", ""), ("ℐ_F", "")]),
        ("K_S", [("Ω_S", ""), ("s_S", "AN-1")]),
        ("K_I", [("a_I", ""), ("v_I", ""), ("κ_I", ""), ("C", "AN-2")]),
        ("K_G", [("a_G", ""), ("v_G", ""), ("κ_G", ""), ("λ_G", ""), ("G", "AN-4")]),
        ("K_E", [("R_E", ""), ("c_E", ""), ("κ_E", ""), ("g", ""), ("η", "")])]


def fig3cells():
    def sym(s):
        if "_" in s:
            a, b = s.split("_")
            return '%s<tspan baseline-shift="sub" font-size="10">%s</tspan>' % (a, b)
        return s
    out = []
    for i, (name, cells) in enumerate(FIG3):
        x0 = 14 + i * 100
        out.append('<text class="sv-txt sv-b" x="%d" y="30" text-anchor="middle">%s · %d</text>'
                   % (x0 + 44, sym(name), len(cells)))
        for j, (c, an) in enumerate(cells):
            y = 44 + j * 50
            out.append('<rect class="%s" x="%d" y="%d" width="88" height="42" rx="5"/>'
                       % ("sv-box" if an else "sv-box2 sv-open", x0, y))
            out.append('<text class="sv-txt%s" x="%d" y="%d" text-anchor="middle">%s</text>'
                       % (" sv-b" if an else "", x0 + 44, y + 15, sym(c)))
            out.append('<text class="sv-txt %s" x="%d" y="%d" text-anchor="middle" font-size="11">%s</text>'
                       % ("sv-acc" if an else "sv-mut", x0 + 44, y + 36, an if an else "not yet"))
    return "\n".join(out)


def s5table(info):
    out = ['<table id="s5-table"><tr><th>Statement</th><th>File, line</th><th>Status</th><th>Class; note</th></tr>']
    for key, *_ in DECLS:
        d = info[key]
        where = "%s, line %d" % (d["rel"], d["line"]) if d.get("line") else "to come"
        out.append("<tr><td>%s</td><td><code>%s</code></td><td>%s</td><td>%s; %s; %s</td></tr>" % (
            link(d), html.escape(where), pill(d["status"]), html.escape(d["cls"]),
            "held here" if d["held"] == "here" else "called (held elsewhere)", html.escape(d["note"])))
    out.append("</table>")
    return "\n".join(out)


def appxc(info):
    out = []
    for key, *_ in DECLS:
        d = info[key]
        if not d.get("stmt"):
            continue
        out.append('<div class="card" id="C-%s"><h4>%s</h4><p class="gl">%s, line %d · %s</p>'
                   '<pre class="src">%s</pre></div>' % (key, link(d), html.escape(d["rel"]), d["line"],
                                                       html.escape(d["status"]), html.escape(d["stmt"])))
    return "\n".join(out)


def main():
    info = load()
    cand = json.loads(read(CAND2))
    l3, tally, after = layer3(cand)
    page = "".join(read(os.path.join(PARTS, n)) for n in ORDER)
    for m in re.findall(r"<!--FIG (p\d)-->", page):
        page = page.replace("<!--FIG %s-->" % m, read(os.path.join(PARTS, "fig_%s.html" % m)))
    page = page.replace("<!--FIG3CELLS-->", fig3cells())
    page = page.replace("<!--ANCHORTABLE-->", anchor_table())
    page = page.replace("<!--LAYER3-->", l3)
    page = page.replace("<!--S5TABLE-->", s5table(info))
    page = page.replace("<!--APPXC-->", appxc(info))

    def rep_v(m):
        k = m.group(1)
        if k not in values.S:
            sys.exit("STOP: no value " + k)
        return html.escape(values.S[k], quote=False)

    def need(k):
        if k not in info:
            sys.exit("STOP: no declaration " + k)
        return info[k]

    page = re.sub(r"\{\{V:([^}]+)\}\}", rep_v, page)
    page = re.sub(r"\{\{LS:([^}]+)\}\}", lambda m: link(need(m.group(1))) + " " + pill(need(m.group(1))["status"]), page)
    page = re.sub(r"\{\{L:([^}]+)\}\}", lambda m: link(need(m.group(1))), page)
    page = re.sub(r"\{\{S:([^}]+)\}\}", lambda m: pill(need(m.group(1))["status"]), page)

    # the data companion first, so that a link to it resolves
    comp = values.companion()
    comp["constants_of_the_three_objects"] = {
        "source": "library/ANCHORS_candidate2.json (282 rows; each row's own words are its file's)",
        "tally_candidate2_with_C1": tally,
        "tally_after_5_December_errata": after,
        "rows": [{k: r.get(k) for k in ("id", "object", "space", "row", "symbol_and_name", "kind", "state",
                                        "state_on_file", "file", "line")} for r in cand["constants"]],
    }
    comp["register_27"] = [{"block": b, "constant": c.replace("_", ""), "state": "FIXED" if an else "NOT FIXED",
                            "anchor": an or None} for b, cells in FIG3 for c, an in cells]
    comp["lean_cited"] = [{k: info[key].get(k) for k in ("disp", "rel", "line", "url", "status", "note", "cls", "held")}
                          for key, *_ in DECLS]
    with open(DATA, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(comp, fh, ensure_ascii=False, indent=1)

    def rep_r(m):
        path, text = m.group(1), m.group(2)
        f = os.path.normpath(os.path.join(ART, path.partition("#")[0].replace("/", os.sep)))
        if not os.path.isfile(f):
            sys.exit("STOP: no file " + path)
        frag = path.partition("#")[2]
        if frag and f.endswith(".html") and ('id="%s"' % frag) not in read(f):
            sys.exit("STOP: no id %s in %s" % (frag, path))
        return '<a class="wc" href="%s">%s</a>' % (html.escape(path), text)

    page = re.sub(r"\{\{R:([^|}]+)\|([^}]+)\}\}", rep_r, page)
    left = re.findall(r"\{\{[^}]*\}\}|<!--(?:FIG|ANCHORTABLE|LAYER3|S5TABLE|APPXC)[^>]*-->", page)
    if left:
        sys.exit("STOP: left unfilled: %s" % left[:5])
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    print("wrote", OUT, len(page), "bytes; sha256", hashlib.sha256(page.encode("utf-8")).hexdigest()[:16])
    print("wrote", DATA)
    for key, *_ in DECLS:
        d = info[key]
        print("  %-40s %s" % (d["disp"], ("%s:%d" % (d["rel"], d["line"])) if d.get("line") else "to come"))


if __name__ == "__main__":
    main()
