# build.py: joins ..\parts\ into ..\space-charge-coupling.html.
# Adapted on 6 December 2026 (BUILD of space-charge-coupling, wave 3) from
# theory_repo\docs\force-electrostatic-overlap\tools\build.py, itself from GR-Dec 3\doc3\tools\build.py;
# neither is changed. This document has no frozen statements, so the frozen-statement appendix of that build is
# replaced by Appendix D: the Lean statements the page cites, copied by program from their files.
# Placeholders filled:
#   {{SVG:figN}}  the figure drawn by make_figs.py (..\parts\svg_figN.html);
#   {{PR:key}}    a statement in the patterns root (LEAN\patterns), given as file:line, not linked;
#   {{WC:key}}    a statement in a working copy of this index repository, linked (class "lw").
# Every line number is found here by reading the file, never typed by hand.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)                      # theory_repo\docs\space-charge-coupling
TR = os.path.dirname(os.path.dirname(DOC))       # theory_repo
DOC_ID = "space-charge-coupling"
PAGE = os.path.join(DOC, DOC_ID + ".html")
ROOT = r"LEAN\patterns"
PARTS = ["p00_head.html", "p01_open.html", "p02_against.html", "p03_s1.html", "p04_s2.html",
         "p05_s3.html", "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html",
         "@APPXD", "p12_tail.html"]

RCV = "Patterns/Analysis/Receivers.lean"
SPC = "Patterns/Analysis/Spectra.lean"
VAR = "Patterns/Analysis/Variation.lean"
INR = "Patterns/Analysis/Inertia.lean"
ALG = "Patterns/Finite/Algebra.lean"
RNK = "Patterns/Finite/Ranks.lean"
IVP = "Patterns/Analysis/IVP.lean"
UP = "quarks/Quarks/Up/ChargeCoupling.lean"
CON = "Pilot/P/Constants.lean"
HIS = "Pilot/P/HistTest.lean"

# key -> (file in the patterns root, declaration name as written in the file)
PR = {
    "ecReceiverAction": (VAR, "ecReceiverAction"), "ec_receiver_euler": (VAR, "ec_receiver_euler"),
    "euler_periodic": (VAR, "euler_periodic"),
    "periodic_spectrum": (SPC, "periodic_spectrum"), "profile_overlap": (SPC, "profile_overlap"),
    "profile_normalization": (SPC, "profile_normalization"), "profiles_orthogonal": (SPC, "profiles_orthogonal"),
    "standing_energy": (INR, "standing_energy"), "standing_action": (INR, "standing_action"),
    "ec_force_derivative": (ALG, "ec_force_derivative"), "ec_joint_unit_circle": (ALG, "ec_joint_unit_circle"),
    "ec_zero_coupling": (ALG, "ec_zero_coupling"), "ec_three_phases": (ALG, "ec_three_phases"),
    "ec_regraduation": (ALG, "ec_regraduation"), "factors_on_fibres": (ALG, "factors_on_fibres"),
    "ecDesign": (RNK, "ecDesign"), "ec_design_det": (RNK, "ec_design_det"), "ec_design_rank": (RNK, "ec_design_rank"),
    "receiver_power": (RCV, "receiver_power"), "receiver_force_image": (RCV, "receiver_force_image"),
    "receiver_centre_fixed_controls": (RCV, "receiver_centre_fixed_controls"),
    "stationary_receiver": (RCV, "stationary_receiver"), "neutral_controller_zero": (RCV, "neutral_controller_zero"),
    "zero_mixed_derivative": (RCV, "zero_mixed_derivative"), "ec_pulse_work_identity": (RCV, "ec_pulse_work_identity"),
    "ec_pulse_exists": (IVP, "ec_pulse_exists"), "ec_pulse_unique": (IVP, "ec_pulse_unique"),
    "ec_pulse_work": (IVP, "ec_pulse_work"),
    "canonical_mode_rate": (UP, "canonical_mode_rate"), "share_persistence": (UP, "share_persistence"),
    "charge_derivative": (UP, "charge_derivative"), "phase_gradient": (UP, "phase_gradient"),
    "force_per_unit": (UP, "force_per_unit"), "force_split": (UP, "force_split"), "signs": (UP, "signs"),
    "neutral": (UP, "neutral"), "neutral_impulse": (UP, "neutral_impulse"), "no_centre_force": (UP, "no_centre_force"),
    "centre_state_free": (UP, "centre_state_free"), "anti_share_force": (UP, "anti_share_force"),
    "impulse_per_unit": (UP, "impulse_per_unit"), "impulse_split": (UP, "impulse_split"),
    "separate_ledgers": (UP, "separate_ledgers"), "separation_reciprocal": (UP, "separation_reciprocal"),
    "E_VAR_phase": ("Pilot/R/Charge.lean", "Pilot.Closed.E_VAR_phase"),
    "E_VAR_power": ("Pilot/R/Charge.lean", "Pilot.Closed.E_VAR_power"),
    "E_VAR_modeeq": ("Pilot/R/ModeEq.lean", "Pilot.Closed.E_VAR_modeeq"),
    "E_EXT_witness": ("Pilot/R/Receiver.lean", "Pilot.Closed.E_EXT_witness"),
    "E_IMAGE_energies": ("Pilot/R/Receiver.lean", "Pilot.Closed.E_IMAGE_energies"),
    "inertia_modal_identification_goal_closed": ("Pilot/MA/Closures.lean", "inertia_modal_identification_goal_closed"),
    "local_on_complete": ("Pilot/P/ManualLeaves.lean", "local_on_complete"),
    "chart_connection_forms": ("Patterns/Analysis/Spin.lean", "chart_connection_forms"),
    "chart_curvature_integral": ("Patterns/Analysis/Spin.lean", "chart_curvature_integral"),
    "chart_return_iff": ("Patterns/Analysis/Colour.lean", "chart_return_iff"),
    "fits_shift": (CON, "fits_shift"),
}
for c in ("RE", "cE", "κE", "g", "η"):
    PR["Unfixed." + c] = (CON, c)
    PR["Fixes.%s_by_candidates" % c] = (CON, c + "_by_candidates")
    PR["HistTest." + c] = (HIS, c)
for r in ("len", "mode", "energy", "cycle", "force"):
    PR["Needed.cE_" + r] = (CON, "cE_" + r)

DRAFT = os.path.join(TR, "docs", "general-batch-4", "codex_draft", "GeneralBatch4.lean")
RA = os.path.join(TR, "freeze_cores", "Round3_RouteACore.lean")
WC = {k: DRAFT for k in ("uniform_turning_receiver", "uniform_turning_receiver_rates",
                         "uniform_turning_receiver_readings", "eqp4_member", "two_members_test",
                         "receiver_power_instance", "receiver_power_full", "joint_reversal_family_iff",
                         "joint_reversal_fails_in_family", "joint_reversal_toy")}
WC.update({k: RA for k in ("stationary_odd", "stationary_interaction_even", "source_reversal_same_equation")})

# Appendix D: the statements copied, in this order
APPXD = [("Patterns root", ["ecReceiverAction", "ec_receiver_euler", "periodic_spectrum", "profile_overlap",
                            "profile_normalization", "profiles_orthogonal", "standing_energy", "standing_action",
                            "ec_force_derivative", "canonical_mode_rate", "share_persistence", "receiver_power",
                            "receiver_force_image", "stationary_receiver", "neutral_controller_zero",
                            "receiver_centre_fixed_controls", "separation_reciprocal", "separate_ledgers",
                            "zero_mixed_derivative", "ec_regraduation", "ecDesign", "ec_design_det",
                            "ec_design_rank", "Unfixed.RE", "Fixes.RE_by_candidates", "Needed.cE_len",
                            "chart_return_iff", "local_on_complete", "factors_on_fibres"]),
         ("Working copies in this repository (e1's checked draft; RA-3, frozen at force-electrostatic-overlap)",
          ["uniform_turning_receiver", "uniform_turning_receiver_rates", "uniform_turning_receiver_readings",
           "joint_reversal_family_iff", "joint_reversal_fails_in_family", "two_members_test",
           "stationary_odd", "stationary_interaction_even"])]

DECL_KINDS = r"(?:theorem|lemma|def|abbrev|structure)"


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def decl_line(path, name):
    pat = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*%s\s+%s(?=[\s:({\[]|$)"
                     % (DECL_KINDS, re.escape(name)))
    hits = [i for i, ln in enumerate(read(path).split("\n"), 1) if pat.match(ln)]
    if len(hits) != 1:
        raise SystemExit("%s: %d declarations of %s" % (path, len(hits), name))
    return hits[0]


def statement(path, name):
    """The declaration's statement: from its line to the line before the proof (cut at ':='); for a def or
    abbrev, its first line and its indented continuation lines."""
    lines = read(path).split("\n")
    i = decl_line(path, name) - 1
    first = lines[i]
    if re.match(r"^(?:noncomputable\s+)?(?:def|abbrev)\b", first.strip()):
        out = [first]
        j = i + 1
        while j < len(lines) and lines[j].strip() and lines[j][:1] in (" ", "\t"):
            out.append(lines[j])
            j += 1
        return "\n".join(out).rstrip()
    out = []
    j = i
    while j < len(lines):
        ln = lines[j]
        if ":=" in ln:
            out.append(ln[:ln.index(":=")].rstrip())
            break
        out.append(ln)
        j += 1
    return "\n".join(out).rstrip()


def pr_span(key):
    rel, name = PR[key]
    n = decl_line(os.path.join(ROOT, *rel.split("/")), name)
    return '<span class="pr" data-name="%s" data-file="%s" data-line="%d">%s:%d</span>' % (
        html.escape(name), rel, n, os.path.basename(rel), n)


def wc_link(key):
    p = WC[key]
    n = decl_line(p, key)
    href = os.path.relpath(p, DOC).replace(os.sep, "/")
    return '<a class="lw" href="%s" data-name="%s">%s, line %d</a>' % (html.escape(href), key, os.path.basename(p), n)


def appendix_d():
    out = ['<h2 class="art-h" id="appxD"><span class="sn">D</span>The Lean statements cited, copied from their files</h2>',
           '<p class="art-lb">Copied by program, character for character, from each declaration\'s line to the start of '
           'its proof; the page\'s check copies them again and compares. Patterns-root files are not linked.</p>']
    for title, keys in APPXD:
        out.append('<h3>%s</h3>' % html.escape(title))
        for k in keys:
            if k in PR:
                rel, name = PR[k]
                path = os.path.join(ROOT, *rel.split("/"))
                where = pr_span(k)
            else:
                path, name = WC[k], k
                where = wc_link(k)
            out.append('<div class="card" id="ld-%s">' % re.sub(r"[^A-Za-z0-9_.-]", "_", k))
            out.append('<h3><code>%s</code></h3>' % html.escape(name))
            out.append('<pre class="src" data-lean="%s">%s</pre>' % (html.escape(k), html.escape(statement(path, name))))
            out.append('<p class="cp">%s</p>' % where)
            out.append('</div>')
    return "\n".join(out) + "\n"


def main():
    chunks = []
    for p in PARTS:
        chunks.append(appendix_d() if p == "@APPXD" else read(os.path.join(DOC, "parts", p)))
    page = "".join(chunks)

    def fill(m):
        kind, key = m.group(1), m.group(2)
        if kind == "SVG":
            return read(os.path.join(DOC, "parts", "svg_%s.html" % key)).rstrip("\n")
        if kind == "PR":
            if key not in PR:
                raise SystemExit("unknown PR key " + key)
            return pr_span(key)
        if kind == "WC":
            if key not in WC:
                raise SystemExit("unknown WC key " + key)
            return wc_link(key)
        raise SystemExit("unknown placeholder " + m.group(0))

    page = re.sub(r"\{\{(SVG|PR|WC):([^}]+)\}\}", fill, page)
    left = re.findall(r"\{\{[^}]*\}\}", page)
    with open(PAGE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    print("wrote", PAGE, len(page), "characters")
    print("placeholders left:", len(left), left[:5])
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main())
