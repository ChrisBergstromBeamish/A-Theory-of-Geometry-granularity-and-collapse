"""CHECK-COLOUR-C6: every 'old' text of the corrections occurs exactly once in the derivation.

Run:  python -I -B -X utf8 check_old_strings.py
"""
import sys

PATH = r"TR\docs\space-colour\derive\DERIVE-COLOUR-C6.md"

OLD = {
    "K1": r"A Form is 𝔉 = (K, μ, V, 𝒜, 𝔮, (e_j, λ_j), 𝖪, d, r, k_τ, 𝒥) as `object-geometry` c2 defines it (FREEZE-GEO-DEFS 1.1): carrier K with measure μ; V a finite-dimensional real inner-product space of values; 𝒜 the admitted C¹ profiles with their end or return conditions; 𝔮 the gradient form; modes e_j with λ_j ≥ 0 and ω_j = d√λ_j/r; the action S = (𝖪/2)∫dτ[‖u̇‖² − (d/r)²𝔮(u, u)].",
    "K2": r"| c2's class (QUAD: kinetic ∫‖u̇‖²dμ minus a nonnegative quadratic form) | the class of Forms | the schema DEFINITION (GEO-X-4), UNTRACED as physics (FREEZE-GEO-DEFS 1.4) |",
    "K3": r"TR: `docs\object-geometry\derive\FREEZE-GEO-DEFS.md` whole (its check, `docs\object-geometry\reviews\CHECK-FREEZE-GEO-DEFS.md`, does not exist yet: not finished);",
    "K4": r"6. The check of FREEZE-GEO-DEFS (`CHECK-FREEZE-GEO-DEFS.md`) is not on file; nothing here waits on it.",
    "K5": r"| **READ-TURN**: \"a closed turn of its Geometry\" is a closed flow of maps (φ_t, R_t) of the Form's carrier (keeping its measure and gradient form) and values (keeping their inner product),".replace('\\"', '"'),
    "K6": r"the mathematics gives, for every Form:",
    "K7": r"To state over `FreezeGeoDefs.InternalForm` once `object-geometry` a2 has shown the constructors members: a structure field for the maps of the Geometry is not in c2, so the statement takes the flow as an argument (φ_t, R_t) with its two keeping hypotheses.",
    "O1": r"For every o ∈ 𝒪, either Π_o takes no argument from K_C, or no Π_o is on file. Hence for every two colour Forms 𝔉, 𝔉′ of the class, and every o with a forward map on file, Π_o(…, 𝔉, …) = Π_o(…, 𝔉′, …).",
    "O2": r"So for every two Forms of c2's class, every prediction on file agrees (Step 1).",
    "O3": r"No observation on file reads a colour wave through any equation of ours, so the mathematics allows every Form of the class, and the twisted loop is one of them.",
    "T1": r"(vi) **The axiom's closing on a turn** (AXIOM; on READ-TURN for *turn*): the wave exists ⟺ e^{iT′J_g/s} = 1 on the least closed trip T′ (T′ = T when σ = 1, T′ = 2T when σ = −1); on TRIP-SIGN in addition ⟺ σe^{iTJ_g/s} = 1.",
    "T2": r"- On the axiom (AXW) and READ-TURN: the closed trip is the double circuit, and the wave exists ⟺ e^{2πi·2J_C/ħ} = 1 ⟺ **2J_C ∈ ħℤ** (`colour_closings`, second line). Every point of (ħ/2)ℤ, zero included.",
    "T3": r"| e^{2πiJ_C/s} (III-14) | the circuit through 2π, read with return +1 | not a closing of any closed turn in the one unit s | the circuit returns −1 (`colour_circuit_returns_neg`); in the unit 2s it is the double circuit (`same_lattice_up_to_unit`), and s = ħ is one unit for every space |",
    "T4": r"| e^{2πi·2J_C/s} | the double circuit through 4π | holds | Step 3 (iii), (iv) |",
    "T5": r"Of the five disjuncts of `ColourTurn_goal`, the third (the return through 4π) holds on READ-TURN, the second (the circuit with its sign) refines it on TRIP-SIGN, and the other three are not turns of the Geometry: the common phase and the temporal return by Lemma P, and III-14's J_C ∈ ħℤ because the 2π circuit returns −1, so in one unit that lattice is the closing of no closed turn.",
    "T6": r"Its closing on the standing-wave axiom in the one unit s = ħ: **2J_C ∈ ħℤ**, so J_C ∈ (ħ/2)ℤ.",
    "T7": r"| TRIP-SIGN | UNTRACED | J_C ∈ ħ(ℤ + ½); the exclusion of J_C = 0 | to the author's review (already on file as UNTRACED) |",
    "T8": r"- **w2. Whether the circuit with its return −1 is itself a trip (TRIP-SIGN).** With it: J_C ∈ ħ(ℤ + ½), no colour wave with J_C = 0 stands alone on D-SPACE. Without it: J_C ∈ (ħ/2)ℤ, zero included.",
    "T9": r"6. *III-14's J_C ∈ ħℤ is the colour closing.* Step 3 (v): the 2π circuit returns −1; in one unit it is the closing of no closed turn.",
    "R1": r"So READ-TURN passes the one test on file. This is a test of a reading against an observation of this theory, not agreement with a comparison theory.",
    "R2": r"5. *The common phase (or the temporal return) is the natural colour cycle.* Steps 2 (ii) and 4 (i): it is not a map of the Geometry (`rotation_point_form`); on the electric space the observation excluded it.",
    "E1": r"For every Form of c2's class the action is ∫(‖u̇‖² − (d/r)²⟨∇u, ∇u⟩), so every map of V keeping its inner product keeps the action;",
    "E2": r"So among the three natural value groups, eight is SU(3) on ℂ³. On values ℂ³ the quadratic action of c2's class keeps O(6), of dimension 15; with a kept turn of the values, U(3), 9; eight needs, in addition, a kept complex volume form on V, which is not a structure of c2's class (FREEZE-GEO-DEFS 1.3 (8): \"A selector that returned a Form outside the class would need c2 widened\").".replace('\\"', '"'),
    "E3": r"**On C0:** X-value = 0 (V = ℝ; `continuous_unit_sign_const`);",
    "E4": r"**So: on C0 the number of independent colour exchanges is not eight, under every definition written here.**",
    "E5": r"Even with values ℂ³, the quadratic action of c2's class keeps a 15-dimensional group of value maps, 9-dimensional with a kept turn: eight needs a kept complex volume form on the values as well, a structure c2's class does not hold.",
    "E6": r"triality and the exclusion of a lone third come from the electric space for every colour Form (Step 6); eight requires values ℂ³ with two further kept structures that c2's class does not hold.",
    "E7": r"5. c2 holds no kept volume form on V; a selector returning SU(3)-type values would need c2 widened (Step 7).",
    "E8": r"- **R3. Not eight.** On the twisted loop the number of independent colour exchanges is 0, 3 or 1 (three definitions); eight needs three complex values with two kept structures that the textbook brings.",
    "E9": r"| turns on READ-TURN | one (the circuit) | one (the translation) | the translation and the flows of SO(6): more than one, so more than one lattice |",
    "D1": r"4. *Triality is a property of colour.* Step 6: `net_count_integrality` and `electric_thirds` take no colour argument.",
    "W1": r"(iii) **Curvature.** Every metric on a carrier of dimension one has zero intrinsic curvature (the curvature tensor of a one-dimensional manifold has no nonzero component), so C0's carrier has none, and a carrier with curvature needs dimension two or more. Read as a constraint, msg_697's \"(curvature in the internal dimensions)\" would exclude every one-dimensional colour carrier, C0 and C+ among them.".replace('\\"', '"'),
    "W2": r"Not an alarm: the author's own later words lead, and the mathematics agrees with them on C0.",
    "W3": r"- **R4. Your 27 November words on curvature in the internal dimensions and your later words on curvature on M3,1**: the one-dimensional loop has none; your later words lead and need none. No alarm.",
    "W4": r"8. *A one-dimensional colour space cannot carry the strong force.* Step 8 (iii): the author's later words put curvature on M3,1; the strong force on file uses Granularity's options and the offset of the odds' centre.",
    "W5": r"- **R2. One reading of your axiom's words picks colour's turn.**",
    "L1": r"(iii) two loops are one Form exactly when their half-shifts differ by a whole number. So C0 is sufficient and not unique",
}

text = open(PATH, encoding="utf-8").read()
bad = 0
for k, s in OLD.items():
    n = text.count(s)
    print(f"{k}: {n}")
    if n != 1:
        bad += 1
print("ALL EXACTLY ONCE" if bad == 0 else f"{bad} NOT EXACTLY ONCE")
sys.exit(0 if bad == 0 else 1)
