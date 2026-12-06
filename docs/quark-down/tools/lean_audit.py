# lean_audit.py: the short audit of the down's own Lean (BUILD_COMMON_v2, addition 1), by reading; no build.
# Written by BUILD-quark-down, 6 December 2026. It lists every theorem declared in the patterns root's
# quarks/Quarks/Down/*.lean (the step modules, not Targets), checks that each has exactly one verdict below and that
# no verdict names a theorem not on file, and writes ..\reviews\BUILD-quark-down_work\lean_audit.txt (a table and
# the totals). Verdicts: ON CHAIN (a claim of the page needs it), STEP (used only inside one proof: could be
# private), DUPLICATE (another theorem carries it at the same or greater strength: named), SPECIFIC (a use case
# with a proof of its own: the general form named), UNUSED (no claim of the page needs it).
# Run: python -I -B -X utf8 lean_audit.py
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
OUT = os.path.join(ART, "reviews", "BUILD-quark-down_work", "lean_audit.txt")
DOWN = r"LEAN\patterns\quarks\Quarks\Down"
FILES = ["Electric", "Wholes", "Export", "Anti", "Colour", "Flavour", "Spin", "Inertia", "GravCoupling",
         "ChargeCoupling", "Constants"]

OC, ST, DU, SP, UN = "ON CHAIN", "STEP", "DUPLICATE", "SPECIFIC", "UNUSED"
V = {
    # Electric
    "family_law": (OC, "C2, route B at every position (the series' holder: charge_at_position)"),
    "four_positions": (SP, "the Δ rows; instance of family_law at N = 3 (worked example W2)"),
    "family_realized": (SP, "the Δ rows; instance of H-ADD and DN_exhaust at N = 3 (W2)"),
    "incomplete_family": (SP, "arithmetic toward DN-COVER; general form: c2's counterexample"),
    "five_member_upper": (SP, "a witness of DN-COVER; general form: c2's counterexample"),
    "five_member_lower": (SP, "a witness of DN-COVER; general form: c2's counterexample"),
    "five_member_keeps_rows": (SP, "both witnesses keep the four rows; general form: c2's counterexample"),
    "conjugate_multiplier": (SP, "j = 1/3 of a statement true for every j (c1 widens)"),
    "circle": (OC, "C1: a circle of mode n reads J, energy n|J|"),
    "modal_bound": (DU, "the up's least-energy bound (least_energy_whole_closed and its lemmas), proved again"),
    "sector_bound": (DU, "the up's least-energy bound, proved again"),
    "finite_energy_bound": (DU, "the up's least-energy bound, proved again"),
    "all_down_energy": (SP, "instance of circle at the all-down Δ⁻ (W3)"),
    "turn_form": (ST, "inside integral_turn"),
    "integral_turn": (DU, "wholeTurn_iff (every s ≠ 0, public) at s = 1, on returnMultiplier"),
    "net_turn": (OC, "C3; to call net_count_integrality (quark-attributes c2)"),
    "signed_turns": (SP, "instance of integral_turn at 2/3, −1/3, 1/3 (W4)"),
    "persistence": (DU, "Quarks.Up.Electric.Closed.modal_persistence_closed (public), word for word"),
    "delta_inverse": (SP, "DN-4 at four members; general form: c2 (beside it Composition.real_delta_inverse)"),
    # Wholes
    "whole_charges": (SP, "DN-T3, a constraint check on the Δ-inverse shares"),
    "two_and_one": (OC, "C2, route A for every p, n, u, d"),
    "nucleon_inverse": (DU, "Patterns.Finite.Algebra.nucleon_inverse (public, ℚ) and Composition.real_nucleon_inverse; an instance of two_and_one"),
    "controls_from_spacing": (OC, "3.8: the pion and antiproton controls for every u = d + 1"),
    "whole_charges_nucleon": (SP, "DN-T3 on the nucleon route, a constraint check"),
    "extensions_against_nucleon": (SP, "the proton excludes the two witnesses; general form: c2's derivation"),
    "classified": (DU, "Patterns.Finite.Roster.classified_residual (public), the one holder of the residual's check"),
    "common_history": (UN, "a definitional identity; no claim needs it (registry entry 2.3 stops the action at all times)"),
    "regroup": (UN, "a definitional identity; no claim needs it"),
    "joint_control": (UN, "a numerical control of DECAY-C's reading; not cited"),
    "signed_option_control": (UN, "a numerical control of DECAY-C's reading; not cited"),
    "exclusive_slot": (ST, "inside carried_balance (the EXCL branch; the NOLOSS branch is the up's one_slot)"),
    "carried_balance": (OC, "3.8: the signed reading on every live branch, on its premises"),
    "all_down_channel": (SP, "the Δ⁻ → nπ⁻ endpoint rows, a constraint check"),
    # Export
    "project_component": (ST, "sine_coeff at {1, 2, 3}, inside share_projection and neutron_discriminator"),
    "circle_reading": (ST, "circle in the four-entry encoding, inside the readings"),
    "reflected_reading": (ST, "inside the reversal's instances"),
    "neutron_discriminator": (SP, "three chosen spectra at mode two; general form: sine_coeff with circle (W1)"),
    "same_whole_charge": (SP, "three chosen spectra; general form: circle (W1)"),
    "share_projection": (ST, "inside share_reading and down"),
    "conjugate_projection": (ST, "inside conjugate_share"),
    "decoder_reading": (ST, "inside share_reading"),
    "reflected_decoder": (DU, "signed_pair's first part at θ = 0 (and the up's reflection_closed)"),
    "conjugate_share": (ST, "inside antidown_reading_S4"),
    "share_reading": (ST, "inside down and antidown"),
    "antidown_reading_S4": (SP, "DN-V2-READ: reading_S4 at the share's data (W6)"),
    "antidown_reading_real_clock": (SP, "reading_real_clock at the share's data (W6)"),
    "antidown_reading_joint": (SP, "reading_joint_clock at the share's data (W6)"),
    "third_is_family_share": (SP, "the Δ inverse's lower share is −1/3 (W2)"),
    "down": (SP, "DN-V1, the verdict; general form: build_particle (c6)"),
    "antidown": (SP, "DN-V2, the verdict; general form: build_particle (c6)"),
    # Anti
    "mirror_twice": (ST, "inside column_twice"),
    "column_twice": (ST, "inside both_columns"),
    "both_columns": (OC, "C5, DN-REV: the reversal of all seven columns returns, every θ and colour flag"),
    "norm_mirror": (ST, "inside signed_pair"),
    "paired_circles": (OC, "C5, DN-8"),
    "signed_pair": (OC, "C5, DN-REV-Q: every θ (wider than the up's θ = 0)"),
    "commutes": (OC, "3.10: the reversal commutes with real free evolution"),
    "continuations": (DU, "real_clock and joint_clock (the closed frozen statements) on the bilinear forms"),
    "hermitian": (DU, "hermitian_clock's energy part"),
    "extra_direction": (OC, "3.10, reading (5): the projection onto the old state"),
    "real_clock": (OC, "C5, DN-REV-RC"),
    "joint_clock": (OC, "C5, DN-REV-JC"),
    "hermitian_clock": (OC, "C5, DN-REV-H"),
    "reading_S4": (OC, "3.10, DN-REV-READ: (κ, η) = (−1, 1), every θ"),
    "reading_real_clock": (OC, "3.10: (−1, −1)"),
    "reading_joint_clock": (OC, "3.10: (i, 1)"),
    "reading_hermitian": (OC, "3.10: (−1, 1)"),
    "imaginary_twice": (ST, "the reason the return is by the inverse map (inverse_return)"),
    "inverse_return": (OC, "3.10, DN-REV-INV"),
    # Colour
    "reflected_index": (ST, "inside reflection and column_twice"),
    "reflected_band": (ST, "inside reflection"),
    "marked_line": (SP, "the marked line m = 3/2 (W4)"),
    "reflection": (DU, "Quarks.Up.Colour.Closed.reflection_closed (public), word for word"),
    # Flavour
    "pure_energy": (DU, "Quarks.Up.Flavour.Closed.pure_mode_closed (public), word for word"),
    "neutron_fractions": (OC, "3.5: the flavour shares for every d, u, unit > 0"),
    # Spin
    "whole_turn": (DU, "Quarks.Up.Spin.Closed.turn_closed (public), word for word"),
    "coherent_thirds": (DU, "Quarks.Up.Spin.Lemma.coherent_thirds (public), which also carries the readings"),
    "degree_three": (SP, "degree three of the spin sector (W4)"),
    # Inertia
    "energy_range": (DU, "Quarks.Up.Inertia.Closed.standing_wave_closed (public), word for word"),
    "allocation": (OC, "3.6 and E3: a centre reading leaves the allocation free"),
    # GravCoupling
    "tide": (DU, "Quarks.Up.GravCoupling.Closed.tidal_reading_closed (local), word for word"),
    # ChargeCoupling
    "receiver_signs": (DU, "Quarks.Up.ChargeCoupling.Closed.signs (local), word for word"),
    "unit_step": (OC, "C4, DN-7"),
    "three_wholes": (SP, "instance of the force at K = √3/8 (W5)"),
    # Constants
    "edition_one": (DU, "a call of Quarks.Up.Constants (its one holder: lib-anchors c1)"),
    "identified": (DU, "a call of the up's baseline (lib-anchors c1)"),
    "freedom": (DU, "a call of the up's baseline (lib-anchors c1)"),
    "necessary_row": (DU, "a call of the up's omission (lib-anchors c1)"),
}

DECL = re.compile(r"^theorem\s+([^\s:({\[]+)")


def main():
    found = []
    for f in FILES:
        with open(os.path.join(DOWN, f + ".lean"), encoding="utf-8") as fh:
            for i, ln in enumerate(fh.read().replace("\r", "").split("\n"), 1):
                m = DECL.match(ln)
                if m:
                    found.append((f, i, m.group(1)))
    names = [n for _f, _i, n in found]
    dup = sorted({n for n in names if names.count(n) > 1})
    missing = [n for n in names if n not in V]
    extra = [n for n in V if n not in names]
    lines = ["The down's own Lean, by reading (quarks/Quarks/Down/*.lean, step modules): %d theorems" % len(found),
             "", "| File | Line | Theorem | Verdict | Why |", "|---|---|---|---|---|"]
    for f, i, n in found:
        v, why = V.get(n, ("?", "no verdict"))
        lines.append("| %s | %d | `%s` | %s | %s |" % (f, i, n, v, why))
    c = Counter(V[n][0] for n in names if n in V)
    lines += ["", "Totals: " + ", ".join("%s %d" % (k, c[k]) for k in (OC, ST, DU, SP, UN)),
              "Names declared twice: %s; without a verdict: %s; verdicts for no theorem: %s" % (dup or "none",
                                                                                         missing or "none",
                                                                                         extra or "none")]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines[-2:]))
    print("theorems", len(found))


if __name__ == "__main__":
    main()
