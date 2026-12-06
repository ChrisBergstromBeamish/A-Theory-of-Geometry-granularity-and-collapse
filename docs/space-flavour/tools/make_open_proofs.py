# make_open_proofs.py: writes ..\OPEN_PROOFS.json (the Lean statements and owed derivations the page
# space-flavour waits on; BUILD_WAVE_1_MESSAGE.md, "The open-proofs list") and ..\OBJECT_PROPERTIES.json
# (what the page needs of each of the three objects; BUILD_COMMON_v2.md, addition 3). The Lean text of
# a drafted or stated statement is copied character for character from its file, to the ':=' that
# opens its proof (for a definition, its whole body).
# Run: python -I -B -X utf8 make_open_proofs.py
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(ART))
sys.path.insert(0, HERE)
from build import statement  # noqa: E402

GB4 = os.path.join(TR, "docs", "general-batch-4", "codex_draft", "GeneralBatch4.lean")
PRL = r"SITES\particle-reconstruction-lean-proofs"


def gb4(line):
    with open(GB4, encoding="utf-8") as fh:
        return statement(fh.read(), line) + "\n  -- (docs/general-batch-4/codex_draft/GeneralBatch4.lean, line %d)" % line


def prl(path, line):
    src = subprocess.run(["git", "-C", PRL, "show", "v1.2.0:%s" % path], capture_output=True).stdout.decode("utf-8")
    return statement(src, line) + "\n  -- (particle-reconstruction-lean-proofs v1.2.0, %s, line %d)" % (path, line)


G = "Geometry (K_F's Form)"
ROWS = [
    dict(ref="3.5; 4.5; Appendix C (c2)", lean_name="phase_safe_reading",
         statement="c2: for every finite-energy state (q_n, r_n), every omega_n > 0 and I > 0, with E_n = (I/2)(r_n^2 + omega_n^2 q_n^2): (i) pure at n iff (q_m, r_m) = 0 for every m != n and E_n > 0; (ii) at q_n = 0 an occupied pure mode has |r_n| = omega_n A_n > 0; (iii) E_F = 0 iff every quadrature is zero.",
         state="to come", claim_served="2.5 (the reading at every phase); 3.4's reading",
         missing="T1 and Codex's draft from the card; nothing on file states (i) or (iii) (the claims page's F.WAVE.reading is BLOCKED).",
         objects=G, kind="DERIVABLE (pure mathematics on the Form: a sum of squares)", general="yes"),
    dict(ref="3.11 (iii); 4.11; Appendix C (c4)", lean_name="carried_action_substitution",
         statement="c4: for every g > 0, continuously differentiable in V, every smooth solution with both ends held and dtau_F = g dt, the flavour action written in laboratory time is (I/2) integral of (u_t^2/g - g v^2 u_xi^2) dmu dt; at g = 1 it is S_F.",
         state="to come", claim_served="2.11 (the carried branch); 3.11 (iii) rests on CarriedAction.lagrangian, today a definition",
         missing="The change of variables proved; today F.CLOCK.lagrangian is a definition in the Lean.",
         objects=G + "; M1 (the laboratory clock)", kind="DERIVABLE (a change of variables)", general="yes"),
    dict(ref="3.7; 4.7; Appendix C (f1)", lean_name="tag_share_general",
         statement="f1: for every finite set S of positive lines and every rows s, b: |A_bs(tau)|^2 = sum over m, n in S of conj(b_m) s_m b_n conj(s_n) e^{-i(m-n) Omega_F tau}; it is constant exactly when, for every gap k >= 1, the sum over n - m = k of conj(b_m) s_m b_n conj(s_n) is zero (both directions). So a changing reading needs two shared lines, and every rate is a whole multiple of Omega_F.",
         state="to come", claim_served="2.7; FL2a's general form (3.4)",
         missing="T1 and Codex's draft; on file only one line (single_line_constant, GENERAL) and lines 1 and 1 + d (two_line_fringe, SPECIFIC); the claims page's F.PORT.cross and F.PORT.pair are BLOCKED.",
         objects=G + "; observations: FL2 (the meson rates, through pattern-flavour)", kind="DERIVABLE (a finite trigonometric sum)", general="yes"),
    dict(ref="3.8; 4.8; Appendix C (f2)", lean_name="flavour_timing_invariant",
         statement="f2: for every m, n >= 1, T_mn = z_m^n conj(z_n)^m is constant under free evolution; a sign family z_n -> eps_n z_n multiplies it by eps_m^n eps_n^m, the reflection xi -> L_F - xi (eps_n = (-1)^(n+1)) by (-1)^(m+n); reversing every rate conjugates it; it is zero unless m and n are both occupied.",
         state="to come", claim_served="2.8 (the alarm on FL3, stated at full strength)",
         missing="T1 and Codex's draft; on file only modes 1 and 2 (phase_witness_constant, the witness part of F_PORT_reflect: SPECIFIC).",
         objects=G + "; observations: FL3 (the tag correlations, CPLEAR, BABAR, CDF)", kind="DERIVABLE", general="yes"),
    dict(ref="3.10; 4.10; Appendix C (f3)", lean_name="profile_matrix_general",
         statement="f3: for every integrable source profile p on [0, L_F]: C_mn[p] = <phi_m, p phi_n> = p^_{|m-n|} - p^_{m+n}, p^_k = (1/L_F) integral of p cos(k pi xi/L_F) dxi; with H_int = I eps x^T C x/2 for w = sum x_n phi_n, d/dtau (E_F + H_int) = I (d eps/dtau) x^T C x/2.",
         state="to come", claim_served="2.10 (a prescribed drive changes modes through its profile's matrix)",
         missing="T1 and Codex's draft; on file only the profiles cos(pi xi/L_F) and 1 (flavour_multiplication_matrix, neighbour_overlap, constant_source, drive_projection, interaction_energy_integral, drive_force: SPECIFIC).",
         objects=G, kind="DERIVABLE (product-to-sum inside the integral)", general="yes"),
    dict(ref="3.11; 4.11; Appendix C (c5)", lean_name="flavour_phase_read_by_observer",
         statement="c5: for every path with clock rate f > 0 and |u| < C, on the carried branch of 3.11 (iii) with MX-P05 and MX-P06 as named hypotheses: Delta Phi_d(t) = d omega_1 tau(t), tau(t) = integral from 0 to t of f/gamma dt'; at f = 1 and constant u it is flight_phase.",
         state="to come", claim_served="2.11; the neutrino documents' phase (moved here by queue NE2)",
         missing="DERIVE-NU-CLOCK's verdict (if it is a substitution of moving_observer_reads and flight_phase, no new proof, G2); MX-P05 and MX-P06 stay hypotheses.",
         objects="Geometry (the clock along a path in M3,1; K_F's phase); Collapse (not needed)",
         kind="DERIVABLE (possibly ONE-LINE)", general="yes"),
    dict(ref="3.3; 4.2; Appendix C (c1 (iii))", lean_name=None,
         statement="c1 (iii), the bridge (F.PORT.expand): for every smooth solution with both ends held, the quadratures z_n of the solution evolve as z_n(tau) = z_n(0) e^{-i n omega_1 tau}, so flavour_period_iff applies to every solution.",
         state="owed derivation", claim_served="2.3 (every blend returns after 2 pi/(g omega_1)); the title's 'Returns'",
         missing="The modal-evolution lemma stated in Lean from F_WAVE_modalE's modal equations (q' = r, r' = -omega^2 q) as calls of object-geometry c4 and c1 (queue S1); the claims page's F.WAVE.return is BLOCKED at the state level.",
         objects=G, kind="DERIVABLE", general="yes"),
    dict(ref="3.2; 4.2; Appendix C (c1 (iv))", lean_name="full_energy_transform_goal",
         lean_text=prl("Patterns/Finite/Targets.lean", 31),
         statement="c1 (iv) = object-geometry c4 (iii): every finite-energy datum on the line held at both ends is the energy-norm limit of its modal truncations (the modes are complete on the energy domain), so E_F = sum E_n for every finite-energy state.",
         state="owed derivation (a stated goal, not proved)", claim_served="2.2 at full finite energy; n8",
         missing="Part (a), the modes as a Hilbert basis of the square-integrable profiles, is pure mathematics (Codex); part (b), the energy domain, waits on T1; Mathlib has no H1_0 on an interval at this version.",
         objects=G, kind="DERIVABLE", general="yes", register_id="R271"),
    dict(ref="3.2, 3.6; 4.2", lean_name="fixed_end_interval_spectrum; fixed_end_interval_fields; interval_least_energy",
         lean_text=gb4(338) + "\n\n" + gb4(478),
         statement="object-geometry c4 (i), (ii) at V = R (this page's c1 (i), (ii), (v)): the spectrum (n pi)^2 for every value space, the modes and their pairing, omega_n = n pi v/L, and w_1 Q <= E with equality exactly when all action is in degree one.",
         state="proved in scratch (Codex's draft, checked: CHECK-DRAFT-GENERAL-BATCH-4); not frozen", claim_served="2.2, 2.6 in the general family form (the page's instance is carried by the public Lean on file)",
         missing="Freeze, prover, placement and review at object-geometry (its a7).", objects=G, kind="DERIVABLE", general="yes", register_id="R215"),
    dict(ref="3.3, 3.11 (i); 4.11", lean_name="modal_totals_kept; clock_change_canonical",
         lean_text=gb4(67) + "\n\n" + gb4(105),
         statement="object-geometry c1: every total sum q_j |b_j|^2 is kept when |b'_j| = |b_j| (free evolution) and multiplied by c with every q (the clock change E' = fE; every action-type reading unchanged).",
         state="proved in scratch (Codex's draft, checked); not frozen", claim_served="2.3 (every family of modes), 2.11 (i) (every family; clock_registration is its one-mode instance)",
         missing="Freeze and placement at object-geometry.", objects=G + "; M1 (a clock of rate f)", kind="DERIVABLE", general="yes", register_id="R221"),
    dict(ref="3.2; 4.2", lean_name="modal_energy_sum", lean_text=gb4(252),
         statement="object-geometry c3: for every complete family of modes, each an eigenmode of a symmetric nonnegative form lower semicontinuous on its domain, E = sum E_j, and where every omega_j > 0, E = sum omega_j |b_j|^2.",
         state="proved in scratch (Codex's draft, checked); its statement on the quadratic class owed (Codex)", claim_served="2.2's energy sum for every finite-energy state",
         missing="The statement on the quadratic class; freeze and placement at object-geometry.", objects=G, kind="DERIVABLE", general="yes", register_id="R220"),
    dict(ref="3.11 (iii); 7.6", lean_name=None,
         statement="The converse of carried_flavour_clock: for every carried action with E_F != 0 on |V| < C, g(V) = sqrt(1 - V^2/C^2) on |V| < C implies H_F = gamma E_F there and p_F(0) = 0.",
         state="owed derivation", claim_served="3.11 (iii) as the SPEC states it (both directions); 2.11",
         missing="No Lean statement on file; the step is the substitution of g into momentum_hamiltonian's two formulas (to the minimum-chain audit first: likely ONE-LINE).",
         objects="Geometry (K_F's Form on a moving whole); observations: none", kind="DERIVABLE", general="yes"),
    dict(ref="3.11 (iii); 3.13 (iii); 7.6", lean_name=None,
         statement="F.CLOCK.timelike: on the own-clock branch, a whole whose flavour reading changes in flight has positive elapsed own time over the flight, hence |V| < C and a positive rest energy E_* > 0; at V -> C the own time goes to zero.",
         state="owed derivation", claim_served="2.11 (a reading that changes in flight needs positive rest energy); 2.13 (iii)",
         missing="No Lean statement (the claims page's F.CLOCK.timelike is BLOCKED); the older Attributes section 3.18 derives it (HINT until rebuilt).",
         objects="Geometry (the whole's own clock); observations: FL2b (Super-Kamiokande, KamLAND)", kind="DERIVABLE", general="yes"),
    dict(ref="3.11 (ii); 7.6 (a3)", lean_name=None,
         statement="a3 (DT-5 on K_F): the clock tau_F the flavour wave keeps is, at every place, the clock of the observer on a platform at the wave's place, d tau_F/dT = f(P(T)); for a whole in motion, f/gamma.",
         state="owed derivation", claim_served="2.11 (ii); 2.13 (ii)",
         missing="The identification of the internal clock with the observer's clock at the wave's place (UNTRACED today); the moving case from a2.",
         objects="Geometry (M3,1's clocks; K_F's clock); Collapse (the whole's parts at one place: the author's hint of 30 November 2026)",
         kind="DERIVABLE", general="yes", register_id="R097"),
    dict(ref="3.11 (iii); 3.12 (v); 7.6 (a2)", lean_name=None,
         statement="a2, the joint check: MX-P05's clock half is an instance of moving_observer_reads (f_O = f/gamma); and whether anything on file carries H = gamma E_* for an energy carried by the moving whole (MX-P06).",
         state="owed derivation", claim_served="2.11 (iii); 2.12's meson bound; FL2b",
         missing="The check itself (Claude; Part I); one run for pattern-flavour a6, attr-mixing a2 and quark-up c4.",
         objects="Geometry (M3,1, observers in motion); observations: the meson rates at different momenta", kind="DERIVABLE (MX-P05's clock half); IMPORT today", general="yes"),
    dict(ref="3.1; 4.1; Appendix C (c3)", lean_name="select_form_flavour",
         statement="c3: the flavour instance of build-particle-overview c2 select_form(a), on the selectors file's flavour inputs: the Form of K_F from the three objects and the observations, or the list of Forms they leave.",
         state="to come (to state after build-particle-overview c2)", claim_served="2.1 ('selected'); n2",
         missing="The general selector card's derivation; today P1 to P3 are UNTRACED and no selector exists for K_F.",
         objects="Geometry, Granularity (the whole-turn test among the constraints), Collapse; observations: independently indexed frequencies, end readings",
         kind="OBSERVATION decides between the Forms on file; DERIVABLE as far as the constraints go", general="yes", register_id="R102"),
    dict(ref="3.9; 7.3 (n1)", lean_name="Leaf.flavour_closing",
         lean_text=prl("quarks/Quarks/Up/Flavour.lean", 1359),
         statement="n1: which cycle the standing-wave axiom compares on K_F (K-F.1), hence the admission G_F of complete flavour packets (K-F.3): the K_F instance of object-granularity c6.",
         state="owed derivation", claim_served="2.9 (which whole units hold on K_F); the title's 'Comparison Cycle Not Yet Identified'",
         missing="The trip domain of Granularity (which waves and cycles make trips) and the general admission; the free wave decides neither cycle (every amplitude returns).",
         objects="Granularity; observations: a calibrated action step on independently prepared wholes under continuous amplitude variation (none on file)",
         kind="DERIVABLE (Granularity's trip domain) or OBSERVATION decides", general="yes", register_id="R045"),
]

PROPS = [
    ("Geometry", "K_F's Form", "K_F is the interval [0, L_F] with both ends held, one real value at each point, the measure dxi/L_F and the positive quadratic action S_F = (I_F/2) integral of (w_tau^2 - v_F^2 w_xi^2).",
     "NOT YET UNDERSTOOD: selected (P1 to P3 UNTRACED); no selector (c3, n2); other Forms on file that observations could tell apart", "every claim", "R102"),
    ("Geometry", "modes and spectrum", "Both ends held give the spectrum (n pi/L_F)^2 for every n >= 1, orthonormal profiles sqrt2 sin(n pi xi/L_F) and omega_n = n omega_1.",
     "DERIVED (dirichlet_spectrum_interval_goal_closed, flavour_modes_orthonormal; generally object-geometry c4)", "2.2, 2.6, 2.9", "R215"),
    ("Geometry", "free evolution keeps each modal energy", "On every smooth solution with both ends held each E_n is constant and a pure mode stays pure.",
     "DERIVED (Pilot.Closed.F_WAVE_modalE, repair round, re-audit pending; GEO-X-20)", "2.3, 2.10", None),
    ("Geometry", "every index at every energy and action", "For every n >= 1, every energy U > 0 and every action c >= 0 have a pure wave at index n; scaling leaves no least positive action.",
     "DERIVED (every_index_every_reading, amplitude_scaling, no_least_action)", "2.6, 2.9, 2.13", None),
    ("Geometry", "completeness on the energy domain", "Every finite-energy state is the energy-norm limit of its modal sums.",
     "NOT YET UNDERSTOOD (GAP: c1 (iv) = object-geometry c4 (iii))", "2.2, n8", "R271"),
    ("Geometry", "the clock the wave keeps", "tau_F is the clock of the observer on a platform at the wave's place; in a moving whole, the whole's own clock (f/gamma).",
     "NOT YET UNDERSTOOD (a3, DT-5; MX-P06 UNTRACED with the author's hint)", "2.11, 2.13", "R097"),
    ("Geometry", "the angle and pairing between K_F and other spaces", "Whether K_F meets another space or M3,1 at an angle (a tilt), through a pairing between spaces.",
     "NOT YET UNDERSTOOD (GEO-X-17 not yet defined; the author, 6 December 2026: possibilities exist unless shown not to)", "2.14", "R107"),
    ("Geometry", "the constants L_F, v_F, I_F", "Three constants of K_F, none fixed by any observation on file; c_F,len, c_F,mode, c_F,energy together fix them.",
     "DERIVED that they are not fixed (Pilot.Unfixed.Constants); their values NOT YET UNDERSTOOD (no anchor reads K_F)", "2.12", None),
    ("Granularity", "the standing-wave axiom and its unit", "One trip of a comparison cycle multiplies the wave by e^{2 pi i A/s} = 1, so A is a whole multiple of s = hbar.",
     "JUST IS candidate: an AXIOM on the author's yes (2 December 2026), with his hint that the Geometry proves it (central insight 5); s = hbar OBSERVED, used as the anchor (registry 3.1)", "2.9, 2.12", None),
    ("Granularity", "which cycle is compared on K_F", "The comparison cycle of the axiom on K_F: the common turn (A = Q_F) or the free time 2 pi/omega_1 (A = E_F/omega_1), or another.",
     "NOT YET UNDERSTOOD (K-F.1 NOT FIXED; the free wave decides neither)", "2.9", "R053"),
    ("Granularity", "the admission of complete flavour packets", "G_F: which waves on K_F are complete packets (the K_F instance of object-granularity c6).",
     "NOT YET UNDERSTOOD (K-F.3 NOT FIXED)", "2.9, n1", "R045"),
    ("Granularity", "a top frequency on K_F", "An energy cap or top frequency limiting the occupied indices (GRN-U).",
     "NOT YET UNDERSTOOD", "n8", "R064"),
    ("Collapse", "keeps the amount of energy", "In every collapse the complete amount of energy is kept (A3.1); the flavour energy is one entry of it.",
     "JUST IS: the Collapse obeys conservation (registry 2.1); its workings out of scope", "2.3, 2.13", None),
    ("Collapse", "the flavour reading a collapse keeps", "Which flavour reading (index, shares, signed witness) the Collapse keeps or changes, parent to daughters (COL F-1).",
     "NOT YET UNDERSTOOD (COL F-1 NOT FIXED); FL4 OBSERVED: flavour changes in weak decays; the weak mechanism set aside", "2.3, n5, n6", None),
    ("Collapse", "spectator identity on K_F", "A collapse acting on other spaces carries a spectator's flavour unchanged (A_F = 1; the free map keeps each E_n).",
     "JUST IS candidate: the Collapse acts on each internal space on its own (registry 2.2; the author's premise of 28 November 2026); COL F-2 FIXED in the Collapse file", "2.10", None),
    ("Collapse", "an intrinsic flavour event", "The admission, daughter map and recipients of a collapse that starts on K_F (COL F-4); what is needed of it: that it keeps the totals.",
     "NOT YET UNDERSTOOD (COL F-4 NOT FIXED); how the Collapse works is out of scope", "2.10, n5", None),
    ("Collapse", "the cutoff of an admitted flavour class", "The spectral cutoff omega_max of an admitted flavour class (COL F-5); on the unrestricted family there is no common time floor.",
     "NOT YET UNDERSTOOD (COL F-5 NOT FIXED)", "n5", None),
    ("Collapse", "neutral tag conversion", "What turns a neutral meson tag into its antimeson tag at fixed total charge (FL3): the Geometry of the space carrying the neutral sign, or the Collapse on it.",
     "NOT YET UNDERSTOOD (alarm 1: the witness does not oscillate on K_F as built)", "2.8, n6", None),
    ("Collapse", "event numbers from the squared comparison", "That registered event numbers follow the squared comparison |A_bs|^2 (MX-P03, MX-P04).",
     "JUST IS candidate or DERIVABLE through the Collapse's odds (wf-born-rule C1, C2); UNTRACED today", "2.7 (event numbers only)", None),
]


def main():
    rows = []
    for r in ROWS:
        row = {"doc": "space-flavour"}
        row.update({k: r.get(k) for k in ("ref", "statement", "lean_name")})
        if r.get("lean_text"):
            row["lean_text"] = r["lean_text"]
        row.update({k: r.get(k) for k in ("state", "claim_served", "missing", "objects", "kind", "general")})
        row["register_id"] = r.get("register_id")
        rows.append(row)
    out = {"_about": ("The Lean statements and owed derivations the page space-flavour waits on "
                      "(BUILD_WAVE_1_MESSAGE.md, 'The open-proofs list'). Written 6 December 2026 by BUILD-space-flavour "
                      "with tools/make_open_proofs.py; Lean text, where a statement is drafted or stated, character for "
                      "character from its file. register_id: the row of plan/OPEN_PROOFS_REGISTER.md where one exists."),
           "rows": rows}
    with open(os.path.join(ART, "OPEN_PROOFS.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    props = [{"object": o, "property": p, "statement": s, "status": st, "serves": sv, "register_id": rid}
             for o, p, s, st, sv, rid in PROPS]
    out2 = {"_about": ("What the page space-flavour needs of each of the three objects (BUILD_COMMON_v2.md, addition 3). "
                       "Written 6 December 2026 by BUILD-space-flavour. The Collapse's workings are out of scope: what is "
                       "recorded is what is needed of it."),
            "rows": props}
    with open(os.path.join(ART, "OBJECT_PROPERTIES.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out2, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print("OPEN_PROOFS rows:", len(rows), "; OBJECT_PROPERTIES rows:", len(props))


if __name__ == "__main__":
    main()
