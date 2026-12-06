# write_lists.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json for quark-top (the brief's open-proofs
# list and BUILD_COMMON_v2's object properties). Written by BUILD-quark-top, 6 December 2026, in the form of the
# quark-bottom file. Rows are data kept here so that the JSON is valid by construction.
# Run: python -I -B -X utf8 write_lists.py
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
DOC = "quark-top"


def row(ref, register_id, statement, lean_name, state, claim_served, missing, objects, kind, general):
    return {"doc": DOC, "ref": ref, "register_id": register_id, "statement": statement, "lean_name": lean_name,
            "state": state, "claim_served": claim_served, "missing": missing, "objects": objects, "kind": kind,
            "general": general}


OPEN = [
    row("Section 4 card c1; 3.2, 3.5 to 3.7, 3.9, 3.10", None,
        "GENERAL-MOVE: the top's files call the general statements: the nine re-proofs (persistence, circle, "
        "reflection, reflected_index, reflected_band, pure_mode, standing_wave, tidal, signs) call the general files the "
        "up's c1 makes; the eight calls of the up's and the down's case files (edition_one, identified, freedom, "
        "necessary_row, inverse_return, real_clock, joint_clock, hermitian_clock) cite the general statements; the "
        "theta = 0 statements (column_twice, both_columns, signed_pair, reading_S4, extra_projection) call the down's "
        "every-theta statements; share_S4, share_real, share_joint are proved once for the five flavours; marks, "
        "continued_overlap and the eight detector and kinematic lemmas move to files of mathematics; and a check of "
        "whether each of the up's other 3.5 statements covers the top share.",
        None, "to come",
        "C1 to C6: every particular statement of the page is an instance of a general one (the proof gate); "
        "Quarks/Top/* imports only general files and Mathlib",
        "The up's c1 (the general per-space files) is not yet written; the top's re-pointing waits on it.",
        "Geometry (the seven Forms' general statements); no observation",
        "DERIVABLE (re-pointing and moving statements already proved; no new statement)", "yes"),
    row("Section 4 card c2; 3.4", None,
        "RELABEL: the whole-turn clause of CU-P11 and C-LIFT to AXIOM in the top's docstrings and in a new edition of "
        "claims.json; III-33's 'conditional on CU-P11' kept with the label AXIOM; e = kappa_Q s_* stays UNTRACED.",
        "Quarks.Top.Electric.Lemma.bare", "proved in scratch",
        "C3: the label of the axiom under the lone share's failure",
        "Nothing mathematical: docstring edits and a claims edition, held with every proof until all waves are built.",
        "Granularity (the standing-wave axiom)", "DERIVABLE (labels only)", "yes"),
    row("Section 4 card c3", None,
        "KERNEL: replay in the kernel checker what Quarks.Top imports (Quarks.Up.Constants, Quarks.Up.Electric, "
        "Quarks.Down.Anti), then Quarks.Top again after c1 and c2 (it passed on 1 December 2026, 0 rejected).",
        None, "to come", "C1 to C6: the top's statements and their imports replayed in the kernel",
        "No replay log of the three imported modules under quarks\\reports\\; c1 and c2 first.", "none",
        "DERIVABLE (a check)", "yes"),
    row("Section 4 card c4 (the up's c5); 3.9", None,
        "ANCHORS: rerun the top's four calls of the up's constants on the new edition (G as CODATA 2022 prints it, "
        "'6.674 30(15) x 10-11 m3 kg-1 s-2'; s_Q as the library holds it; the joint register from lib-anchors c1); "
        "'species_number_fixed': false stays until a conversion from fixture energies to a rest energy is derived.",
        "Quarks.Top.Constants.Lemma.identified", "to come",
        "3.9: the top calls the up's constants; no top constant is fixed",
        "Waits on the up's c5 and lib-anchors c1.", "Geometry (the constants); observations: the anchors",
        "DERIVABLE (a rerun; held by the up)", "yes"),
    row("Section 4 card c5 (i); 3.8", "R655",
        "WIDEN T-ZERO: for every classified whole of the census, read the topness column topness_T from the census "
        "(in place of the definition topness := 0) and show residual + a * T = residual for every a; and the same "
        "over the reals (real_coefficient). The coefficient t of topness in 2(Q - I3) = a + bB + sS + cC + dB' + tT "
        "stays unread while no classified whole has T != 0.",
        "Quarks.Top.Wholes.Closed.zero_column", "to come",
        "C4: the classified wholes cannot read topness, as a check over the observed column",
        "The census's topness column is not yet read into Lean; T-ZERO reads a definition set to 0.",
        "observations: the census's classified wholes and their topness column (IMPORT classifications)",
        "OBSERVATION decides (a constraint check; no classified whole on file has T != 0)",
        "yes (over every classified whole of the census)"),
    row("Section 4 card c5 (ii); 3.8", None,
        "WIDEN the sign inversion: for every finite set of true signed rates and bins, every response matrix K, "
        "background and exposure, III-27's N_{d eps B} = b + L_d sum_l int dsigma_l int_B A_d K_d is inverted exactly "
        "when det K != 0, and at det K = 0 two different true rates give the same readings; signed_inverse, "
        "unresolved_signs and unsigned_total follow at 2 x 2.",
        "Quarks.Top.Wholes.Lemma.signed_inverse", "to come",
        "C5: the signs recovered exactly when the response is invertible, in every bin structure",
        "Stated only for one bin with migration of the sign only; the general statement is not stated or frozen.",
        "none (linear algebra); observations: the calibrated responses (not on file)",
        "DERIVABLE (linear algebra; possibly ONE-LINE from Mathlib's matrix inverse)",
        "SPECIFIC today (2 x 2), the general form owed"),
    row("Section 4 card c6; 3.8; E10", None,
        "T-ENDS RESTATED: signed_intervals and interval_filled with RP premise 2 (E^2 = D^2 + p^2 C^2) and the closed "
        "momentum balance as named hypotheses with their labels (IMPORT; OP-G2; the momentum per A3-M), in place of "
        "their sitting inside restFrameEnergy and leptonEnergy.",
        "Quarks.Top.Wholes.Lemma.signed_intervals", "to come",
        "C5: the lepton-energy endpoints at the strength of their premises, named",
        "The premises are inside definitions; the momentum of a moving energy is not yet traced to the Collapse and "
        "Granularity (A3-M, R022).",
        "the Collapse and Granularity (momentum, A3-M); observations: separately calibrated signed lepton-energy "
        "endpoints at independently supplied rest energies (not yet made)",
        "IMPORT (RP premise 2) with a DERIVABLE restatement", "yes (every pair of chains)"),
    row("Section 4 card c7; 7.1", "R441",
        "THE INSTANCE: Quarks.Top.Export restated as the top's substitution into build_particle "
        "(build-particle-overview c1): the wholes W (the complete CDF and D0 production events, the integral electric "
        "embeddings of charge 0 or +-1), the electric share +2/3 in band 1 of a two-band whole of every integer "
        "charge, the reversal readings with two colour operations; every docstring 'Instance of'.",
        None, "to come",
        "C1 and C6: T-V1 and T-V2 as instances of the general construction (the proof gate)",
        "build_particle (build-particle-overview c1) is not on file; its joint GAP is X-g.",
        "Geometry, Granularity, the Collapse (the general construction uses all three); observations: the wholes",
        "DERIVABLE (ONE-LINE once build_particle stands)", "yes"),
    row("Section 4 card c8 (the up's c8); 3.9", "R461",
        "Quarks.All.Table: the top's row of the table of six flavours by seven spaces, as an instance of build_particle.",
        "Quarks.All.Table", "to come",
        "the top's row (the page's export)",
        "Waits on c1 to c5 of all six flavours and on A7 (lengths kept as ratios until then).",
        "Geometry (the seven Forms' constants); observations: the anchors",
        "DERIVABLE (held by quark-up, card c8; SPECIFIC in the register's verdict)",
        "SPECIFIC with the general form owed (one row per flavour as instances of build_particle)"),
    row("3.3; 7.3; list (a) a4 and a8", "R462",
        "The top's +2/3: it rests on q_t = q_u (TYPE-EXTENSION, IMPORT; QMC-1 M7), tested only through the top's "
        "charge window (OC-7, through templates); its holders: the census's OBSERVED (MEASURED) '0.64+-0.08', the "
        "manifest's IMPORT, DO 2014's fraction OBSERVED through the template model. The observation that could fix "
        "it: charge-separated CDF and D0 samples with exposure and response, read without the chain t -> bW.",
        None, "owed derivation",
        "C1 and C2: the value 2/3 of the share (a preparation datum today)",
        "No classified whole holds a top (T-ZERO); no route of SA-8 reaches the top; the primary event-level inputs "
        "of both experiments are not on file.",
        "Geometry (the electric share's value); observations: charge-separated CDF and D0 samples with exposure and "
        "response (not on file)",
        "IMPORT today; OBSERVATION decides", "yes"),
    row("Section 4 card c9 (the up's c9); 3.3; 7.3", "R453",
        "THIRDS: the size of the top's share from the joint closing, with m (the number of least electric returns in "
        "the proton's charge) from the Geometry, together with a selection of the flavour sector; a derivation (T1) "
        "first.",
        None, "owed derivation",
        "C1: the 2/3 derived instead of assigned",
        "The joint closing across the seven spaces and the electric space's least return are not derived; nothing "
        "selects a top flavour index.",
        "Geometry (the electric and flavour Forms); Granularity (the joint closing)", "DERIVABLE", "yes"),
    row("3.4; 7.6 item 6", "R454",
        "Which m: e = m kappa_Q s_*; the top's lone share closes on its own space exactly when 2m/3 is whole, that is "
        "when 3 divides m (a substitution into wholeTurn_iff), so C3 is the case m = 1.",
        None, "owed derivation", "C3 beyond m = 1",
        "The electric space's least return is not derived from its Form; Q-READ (m = 1) is UNTRACED.",
        "Geometry (the electric Form's least return); Granularity (the whole-turn unit); observations: the charge step",
        "DERIVABLE", "yes"),
    row("3.5; 3.3; 7.6 item 1", None,
        "What selects the top's flavour sector: the flavour equations select no index ('None of this calculation "
        "singles out a top flavour.', III-09); only the flavour index tells the top's preparation from the up's.",
        None, "owed derivation",
        "C1 as a statement about a top (not about an up-valued share); 3.5",
        "No selection of a flavour index from the flavour Form, Granularity or the Collapse is on file "
        "(beside: R487 KEPT-READING on the flavour space).",
        "Geometry (the flavour Form); Granularity (admission on the flavour space); the Collapse (which flavour reading "
        "a collapse keeps); observations: flavour-tagged production",
        "DERIVABLE, or OBSERVATION decides", "yes"),
    row("3.1; 3.9; 7.6 item 3", "R436",
        "X-g at the top's wholes: the restrictions rho_a(P(T)) = s_a(tau_a(T)), D rho_a(P) Pdot = tau_a' d s_a/d tau_a "
        "on one independently tagged common preparation P, its clocks and its ownership map: that the seven readings "
        "belong to one physical top, and the conversion of fixture energies (III-09's 127/24) to a rest energy.",
        None, "owed derivation",
        "C1 and C6 as physical identifications; 3.9 (no constant of the top fixed)",
        "No tagged whole-preparation map is on file for either sign (III-09, Appendix D 'Tagged whole').",
        "Geometry (the restriction rho_a); the Collapse (the history set H_W); Granularity (values on every dimension); "
        "observations: an independently tagged event sample or a second registered response",
        "DERIVABLE or OBSERVATION decides (held by particle-standing-waves)", "yes"),
    row("7.6 item 4", None,
        "R-PROBE: how an outside probe registers an internal mode of a whole ('How an outside probe registers an "
        "internal mode is not yet understood.', the QS-17 gaps), so whether a band-resolved reading of a tagged whole "
        "exists at all.",
        None, "owed derivation",
        "C2: the band-resolved reading that would tell a share inside a whole of charge 0 from the whole's total",
        "No physical registration of an external probe to an internal mode is on file; a tagged modal reading is not "
        "an anchor (correction 11).",
        "the Collapse (what a tagging registers of a share; entry C29); Geometry (the electric Form)",
        "JUST IS candidate or DERIVABLE (a property of the Collapse's registration; not audited yet)", "yes"),
    row("3.4; 7.6 item 5", "R053",
        "TRIP-DOMAIN: whether the whole-turn test applies to the electric space's wave on its own (D-SPACE) or only "
        "to a whole's joint wave across the seven spaces (D-JOINT); on D-JOINT, whether another space supplies the "
        "missing phase of a lone +-2/3 share.",
        None, "owed derivation", "C3: the lone share's failure is stated on D-SPACE",
        "Which domain holds is not derived; EP-12 would decide.",
        "Granularity (the domain of the whole-turn test); the Collapse (whether it acts on each space separately, "
        "registry 2.2); observation EP-12",
        "JUST IS candidate, or OBSERVATION decides", "yes"),
    row("3.8; 7.6 item 7", None,
        "The production measure and the parent's history: the map producing dsigma_l for each sign (the first missing "
        "physical input of III-27), the parent history law, the supported split labels, the daughters' supports and a "
        "sign-resolved time response; with them the top's survival, lifetime and branch fractions.",
        None, "owed derivation",
        "C5 as physical predictions (accepted lepton, jet and recoil distributions for each sign); E4",
        "The odds are, in form, the shares of the separated options (chance_eq_share, three UNTRACED premises); the "
        "shares and the production event's odds are not on file (held by collapse-decay; beside: R255 SURVIVAL's form, "
        "R557 DAUGHTERS).",
        "the Collapse (the odds and the outcome; its workings out of scope); Granularity (the options it passes); "
        "Geometry (the daughters' supports); observations: the frozen CDF and D0 inputs",
        "DERIVABLE in form; the workings of the Collapse out of scope; OBSERVATION for the numbers", "yes"),
    row("3.10; 7.4; 7.6 item 8", "R460",
        "Which reading of the reversal is the physical anti-top ((1) S4, (2) x -> ix with the real clock, (3) the "
        "jointly continued clock, (4) a Hermitian energy, (5) one extra negative direction, (6) an extra direction "
        "with its own data), which decoder reads it and where the imaginary unit sits, and which colour operation "
        "(the marked reflection or the identity) the anti-top carries.",
        None, "owed derivation", "C6: T-V2 as the physical anti-top",
        "No relation from the Geometry to the measured signed response and energy of each prepared conjugate is on "
        "file (the decoders: R615); reading (6) also needs an occupation and a readout; a signed and spatially "
        "registered probe would decide the colour operation.",
        "Geometry (the reversal of the Forms; the decoders on continued coordinates); observations: sign-resolved "
        "reductions; an internal-interval reading on a tagged antiparticle beside a matter reference (not yet made)",
        "OBSERVATION decides", "yes"),
    row("3.3; 7.6 item 9", "R456",
        "SHARES and AS-P11: the physical identification of a tagged part with a coherent share of one whole wave, and "
        "of the reversal with the physical antiparticle.",
        None, "owed derivation", "C1, C2 and C6 as statements about a top (not only about a band)",
        "Not derived from the three objects; no function of the whole reads the share coefficients.",
        "the Collapse (what a tagging registers); Granularity (which shares a whole admits); Geometry",
        "JUST IS candidate (held by quark-attributes and pattern-spin)", "yes"),
    row("3.3; card c1", "R463",
        "The general form of embedded: for every finite set of electric modes, every signed reading list and every "
        "energy at or above the floor sum omega_n |J_n|, a wave with those readings exists (space-charge c6, "
        "modal_spectrum_realizable); embedded is its instance at the floor on the bands {1, 2} with J1 = +-2/3, "
        "J2 = m -+ 2/3.",
        None, "to come", "C2 as an instance of a general statement",
        "space-charge's c6 is not yet written.", "Geometry (the electric Form); Granularity (the floor)",
        "DERIVABLE (held by space-charge)", "yes"),
    row("3.5; card c1", None,
        "Whether each of the up's other 3.5 statements (colour m in Z + 1/2, the directional bound, the flavour "
        "transition and port transfer, the spin packet statements) covers the top share.",
        None, "to come", "3.5: the top's colour, flavour and spin readings beyond the statements restated",
        "Not checked statement by statement; c1's check.",
        "Geometry (the colour, flavour and spin Forms)", "DERIVABLE (a check by substitution)", "yes"),
    row("3.6, 3.7, 3.8; 7.6 item 11", "R022",
        "The receiver's F_z and III-10's torque rederived through the offset of the centre of the density (F1; EP-15), "
        "and the momentum P = E0 V/(C^2 k) (IP3) and T-ENDS's momentum balance traced to the Collapse and Granularity "
        "(A3-M).",
        None, "owed derivation",
        "3.6 to 3.8 at their carriers' strength without the IMPORT of a force as a gradient of an energy or of a "
        "momentum law",
        "F1's route for an internal receiver and A3-M (gap D-2) are not on file.",
        "the Collapse and Granularity (momentum and the offset of the odds' centre); Geometry",
        "DERIVABLE (held by the forces documents and space-inertia)", "yes"),
]

PROPS = [
    {"object": "Geometry", "property": "the electric Form and its bands",
     "statement": "K_Q is an interval held at both ends with real two-component values; its bands are sine profiles "
                  "with omega_n = n pi v_Q / L_Q, signed circulations J_n = det(X_n, P_n) that add and persist between "
                  "collapses, energies E_n, and a sine transform that returns each band's coefficient.",
     "status": "DERIVED on electric P1 to P6 (UNTRACED; sufficient, not unique): the up's 3.2 (signed_cosine_readout, "
               "modal_additivity_closed, modal_persistence_closed, sine_coeff, circle_readings)",
     "serves": "C1, C2; 3.1, 3.2", "register_id": None},
    {"object": "Geometry", "property": "the value of the top share (2/3)",
     "statement": "The circulation the top share carries in band 1, +2/3 of s_e, is a preparation datum: it rests on "
                  "q_t = q_u (TYPE-EXTENSION, IMPORT); no classified whole fixes it and no route of SA-8 reaches it.",
     "status": "NOT YET UNDERSTOOD from the Geometry (IMPORT today; the joint closing and a flavour selection would "
               "derive it; charge-separated samples could fix it)",
     "serves": "C1, C2; 3.3, 7.3", "register_id": "R462"},
    {"object": "Geometry", "property": "the electric space's least return m",
     "statement": "The number m of least electric returns in the proton's charge; a lone +-2/3 share closes on its "
                  "own space exactly when 3 divides m.",
     "status": "NOT YET UNDERSTOOD (Q-READ takes m = 1, UNTRACED)", "serves": "C3; 3.4", "register_id": "R454"},
    {"object": "Geometry", "property": "the flavour Form's selection of a top index",
     "statement": "Which flavour index marks the top: the flavour equations select none, and only the index tells the "
                  "top's preparation from the up's.",
     "status": "NOT YET UNDERSTOOD (III-09, III-27; the index is a preparation choice)",
     "serves": "C1 as a statement about a top; 3.5", "register_id": None},
    {"object": "Geometry", "property": "the marked colour profiles",
     "statement": "For every delta the two marked colour profiles overlap by cos delta at norm 1, and the bilinear "
                  "cross-overlap with the conjugate profile continued is i cos delta.",
     "status": "DERIVED on CC-P01 to P04 (UNTRACED): marks, continued_overlap", "serves": "C6; 3.5, 3.10",
     "register_id": None},
    {"object": "Geometry", "property": "the reversing involutions and the two colour operations",
     "statement": "For every theta the reversal (D_theta on the electric plane, the colour loop reflected or left, the "
                  "receiver negated) reverses every modal circulation, keeps every modal energy and returns the data on "
                  "a second application; both colour operations keep the energies.",
     "status": "DERIVED (the down's column_twice, both_columns, signed_pair, reading_S4, every theta); which colour "
               "operation and which reading is physical NOT YET UNDERSTOOD",
     "serves": "C6; 3.10", "register_id": "R460"},
    {"object": "Geometry", "property": "the decoders on continued coordinates",
     "statement": "Which readings of the electric and colour spaces are bilinear and which are sizes when coordinates "
                  "are continued: this decides readings (2) and (3) of the anti-top.",
     "status": "NOT YET UNDERSTOOD (SIGNED-ATTRIBUTES, QUADRATIC-READOUT UNTRACED; central insight 21)",
     "serves": "C6; 3.10", "register_id": "R615"},
    {"object": "Geometry", "property": "every internal wave keeps the whole's clock",
     "statement": "No Form holds a clock: each internal wave of a whole keeps the clock of the whole that carries it.",
     "status": "DERIVED as a definition (central insight 11; FREEZE-GEO-DEFS correction C3)", "serves": "3.1",
     "register_id": None},
    {"object": "Geometry", "property": "the restrictions and ownership map of a tagged whole",
     "statement": "The restriction rho_a of an independently tagged common preparation to each internal space, its "
                  "clocks and its ownership map: what makes the seven readings one physical top and converts fixture "
                  "energies to a rest energy.",
     "status": "NOT YET UNDERSTOOD (X-g; III-09's stop)", "serves": "C1, C6 as identifications; 3.1, 3.9",
     "register_id": "R436"},
    {"object": "Granularity", "property": "whole turns on the electric space",
     "statement": "A wave exists exactly when one trip round its turn multiplies it by e^(2 pi i J/s) = 1, J = n s; a "
                  "separated share of either sign, J = +-(2/3) s_*, fails (e^(+-4 pi i/3) != 1) on m = 1, and a whole "
                  "of every integer charge m holding the share passes.",
     "status": "DERIVED on the standing-wave axiom (AXIOM, the author's yes of 2 December 2026): wholeTurn_iff, "
               "wave_exists_iff_wholeTurn, bare, separated_return_closed",
     "serves": "C2, C3; 3.3, 3.4", "register_id": None},
    {"object": "Granularity", "property": "the domain of the whole-turn test (TRIP-DOMAIN)",
     "statement": "Whether the test applies to the electric space's wave alone (D-SPACE) or only to the whole's joint "
                  "wave across the seven spaces (D-JOINT).",
     "status": "JUST IS candidate, or an observation decides (EP-12)", "serves": "C3; 3.4", "register_id": "R053"},
    {"object": "Granularity", "property": "the energy floor of the electric readings",
     "statement": "On K_Q the readings set only a floor for the electric energy, and every energy above it occurs with "
                  "the same readings; the energies of the share (2/3) and of the two-band wholes (|+-2/3| + 2|m -+ 2/3|) "
                  "are floors of the circular preparation, not values.",
     "status": "DERIVED on K_Q (central insight 12); the statement over every finite set of modes to write "
               "(space-charge c6)",
     "serves": "C1, C2; 3.2, 3.3", "register_id": "R463"},
    {"object": "Collapse", "property": "keeps charge and the signed baryon number",
     "statement": "Every collapse keeps the electric charge and the signed baryon number (A3 item 5); so the totals on "
                  "both branches of a decay line are kept whatever outcome is chosen.",
     "status": "DERIVED form on file (collapse_keeps_of_conservation from the conservation axiom; registry 2.1)",
     "serves": "3.8, 7.1, 7.10", "register_id": None},
    {"object": "Collapse", "property": "what a tagging registers of a share (R-PROBE)",
     "statement": "How an outside probe registers an internal mode of a whole: whether any instrument can read the "
                  "first band's circulation of a tagged whole, and so tell a share inside a whole of charge 0 from the "
                  "whole's total.",
     "status": "NOT YET UNDERSTOOD (entry C29; a tagged internal-mode reading is not an anchor by correction 11)",
     "serves": "C2; 7.3, 7.6", "register_id": None},
    {"object": "Collapse", "property": "acts on each internal space separately",
     "statement": "The Collapse acts no finer than an internal space and on each internal space separately; with "
                  "Granularity this decides whether a share is tested on its own space (D-SPACE).",
     "status": "JUST IS candidate (registry 2.2, its second clause; the author, 28 November 2026)",
     "serves": "C3; 3.4", "register_id": "R053"},
    {"object": "Collapse", "property": "changes at once",
     "statement": "Every change of a collapse acts at one common time (I03-TIME's update), with no speed given to it.",
     "status": "AXIOM (A3.4) and DERIVED on H1 (Document 5's Theorem B, General/AtOnce.lean)",
     "serves": "E8", "register_id": None},
    {"object": "Collapse", "property": "the odds of a production event and of a parent's daughters",
     "statement": "The odds of each outcome of a collider event (the measure dsigma_l for each sign) and of a tagged "
                  "parent's daughters: in form the shares of the separated options; the values are not on file.",
     "status": "NOT YET UNDERSTOOD as values; the form DERIVED on three UNTRACED premises (chance_eq_share), read "
               "against odds_eq_share_of_physical_volume; how the Collapse chooses is out of scope (registry 2.1)",
     "serves": "C5 as predictions; 3.8", "register_id": None},
    {"object": "Collapse", "property": "the parent's history: survival and branch fractions",
     "statement": "For a tagged top or antitop: the opportunities on its own clock, the supported split labels, the "
                  "daughters' supports and a sign-resolved time response, giving its survival, lifetime and branch "
                  "fractions.",
     "status": "NOT YET UNDERSTOOD; the workings are out of scope (the author, 1 December 2026); held by collapse-decay",
     "serves": "E4, E6; 3.8", "register_id": None},
]


def main():
    with open(os.path.join(ART, "OPEN_PROOFS.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(OPEN, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    with open(os.path.join(ART, "OBJECT_PROPERTIES.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(PROPS, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print("OPEN_PROOFS rows", len(OPEN), "OBJECT_PROPERTIES rows", len(PROPS))
    print(Counter(p["object"] for p in PROPS))
    print("register ids", sorted({r["register_id"] for r in OPEN if r["register_id"]}))


if __name__ == "__main__":
    main()
