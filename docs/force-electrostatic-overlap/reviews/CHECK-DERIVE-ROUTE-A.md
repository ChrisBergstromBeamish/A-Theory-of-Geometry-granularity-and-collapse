# CHECK-DERIVE-ROUTE-A · the independent check of `derive\DERIVE-ROUTE-A.md` (force-electrostatic-overlap, E-3, route (a) under P-WAVE-KEPT)

**State: DONE.** Sunday 6 December 2026, started 04:26 PST, written 04:48 to 04:51 PST (by `date`). THEORY_COMMON read; GR_PROMPT.md read (the derivation uses A3.1, A3.2, A3.4, the clock step, the bridge and law (T)). PHYSICS_RULES 7 to 14, PROOF_GATE and GR_PROMPT read whole; T2 of `specs\THEORY_STEP_BRIEFS.md` with T1 of `GR-Dec 3\specs\SERIES_STAGE_BRIEFS_2026-12-04.md` (its eight points, in order); the standing additions of both files (no sub-agents: none spawned). **Verdicts (16 statements): AGREE 6, AGREE AFTER CORRECTION 9, DOES NOT AGREE 1** (the product-only clause for every number of charged wholes, computation X4; its corrected statement is correction 3). **Corrections: 15** (37 text replacements), each old text found exactly once in the derivation as it stands (SHA-256 `02da8de74b177ee737ed7914a01e98297ee4d5b32444ca03e203b0bdfe5e07e6`) and applicable in order (`CHECK-DERIVE-ROUTE-A_work\verify_corrections.py`, problems 0). **The definition finding:** the derivation calls two different quantities "force": the offset (the force, msg_925) and the clock-rate gradient a_f = −C²∇ln f; a_f is DERIVED in this description (the clock step, A3.1 and A3.2), not a textbook or general-relativity import (correction 7). Lean: the copy compiles, 14 statements on `propext`, `Classical.choice`, `Quot.sound`; no hypothesis set is empty. My script: 51 checks, FAILS 0. No file changed but this report and `CHECK-DERIVE-ROUTE-A_work\`; nothing written in `patterns`, `patterns_codex` or `gemini`; no `lake build`. NEXT: the fix round (the controller), then the freeze of RA-1 to RA-4.

**Read** (about 500 KB, large files by headings and the parts named): the derivation whole; the SPEC at 3.1 to 3.8, E-3, E-4, F-2 and its lists; `derive\DERIVE-LOCAL-FACTOR.md` (fixed) sections 0 to 16; `object-collapse\derive\DERIVE-C2.md` (fixed) sections 8, 9 and its premise rows; `object-granularity\derive\DERIVE-OPT.md` (fixed) sections 0, 2.6, 3, 8 by its D-6 and landing-form lines; `space-charge-coupling\SPEC.md` at its notation and 3.1 to 3.9; `space-charge\SPEC.md` at c3; the SPECs that mention a pair energy or q_a q_b (19 files, by line); `units-distance-velocity\derive\DERIVE-UNITS-A2.md` at GR3; `LEAN\gemini\Proofs\General\Clock.lean` at `clockStep_from_conservation`; the archive files of msg_925 and msg_926 whole.

**Work folder** `reviews\CHECK-DERIVE-ROUTE-A_work\`: `check_route_a.py` and `check_route_a_output.txt` (my recomputation, 51 checks: exact fractions and sympy, mpmath at 60 significant digits); `deriver_route_a_checks_copy.py` and `deriver_copy_run.txt` (a copy of the deriver's script, run only to compare: its 16 of 16 reproduced, output identical to `route_a_checks_output.txt`); `CheckRouteA.lean` (the deriver's scratch unchanged, SHA-256 `5cb50b82…6d299892`, with my additions appended; SHA-256 `4944c7ba008a3819becad2cea7537d861c12ca0b24a31ef1a4de27c1fdd32e05`), `compile_copy.log`, `compile_check.log`; `corrections.json` and `verify_corrections.py` with its output. Scratch: `LEAN\patterns_codex2\check_route_a\`.

---

## 0. The setup in the author's words, and the class

- The author (30 November 2026, msg_925, read whole in the archive): a force is the offset of the centre of the density from the own centre; energy is never released or stored. msg_926 (the same day): "We showed that the two charges cancel, and it's incredibly elegant how they cancel." Both quotations in the derivation's section 0 are exact against their files (the header lines are the controller's, as the derivation says).
- The class the derivation claims: N charged wholes, every pair, every assignment of the other signs and sizes, every arrangement, every finite option set and filter, every observer on a platform with its own clock. The check holds every result to that class (PROOF_GATE G3).

---

## 1. The premise table audit (T1 point 1, before any recomputation)

| Row of the derivation | Label given | Audit |
|---|---|---|
| A3.1, A3.2, A3.4 | AXIOM | as GR_PROMPT section 4; each use says which (section 6, "Conservation used"). A3.3 not used directly: so stated. |
| Registry 2.1; F-2; the odds' form; P-WAVE-KEPT | REGISTRY; mathematics; UNTRACED; UNTRACED, A4 decides | as DERIVE-C2 (its premise row, line 243) and the SPEC 3.1. Every route-(a) statement is at the moment of the receiver's collapse and says so. |
| Card C2; BRIDGE E7 with CARRIER-VOL | call chain on DERIVED Lean; DERIVED with UNTRACED | as DERIVE-LOCAL-FACTOR rows 77, 78. |
| Law (T) | DERIVED (Document 6, D0-K) | the label drops its hypotheses (L1 HINT, L5 OBSERVED), which DERIVE-LOCAL-FACTOR's row carries: correction 14. |
| The bridge; the clock step | DERIVED | as GR_PROMPT section 4. The clock step's "Where used" calls its integrand "the force the clock rates read": correction 7 (section 2 below). In `Clock.lean` its w is "the work per unit rest amount `w` that the observer at the place reads for a step of the grid", labelled DEFINITION there. |
| MONO | mathematics for given rods; readings only | the comparison principle for ∂_i(K_ij∂_j ·) with K positive definite holds for given rods; no result rests on it (sections 6, 9, 12 use it in readings only). AGREE. |
| OC-1; ONE-RATE; each make's clock step | mathematics; UNTRACED under examination; DERIVED | as DERIVE-LOCAL-FACTOR. GR3's wording in section 12 item 5 is not the one on file: correction 11. |
| READ-ONE, SELF-EXCL; the family, EQP4; STAT; FIXED-KE; REFL; CIRC, the Form, ONE-MODE, FACTOR; JOINT-PLACE | UNTRACED | labels right. The second member of the family on file (`space-charge-coupling` 3.1: ½ sin(2ηz) in place of sin(ηz)) is not named: correction 6. |
| LF-6's premises; M-2; OPT-JOINT; PHASE-UNIFORM; COL-13 | "not on file (OPT-JOINT)" | DERIVE-OPT (checked and fixed, on file from 03:00 PST) holds OPT-JOINT's two readings: D-6 tests every whole an outcome leaves, each on its own; the landing form adds the pieces at one site into one wave and tests it (FIBRE-ASSEMBLY, UNTRACED). Not cited: correction 9. |
| d1; OVERLAP-ENERGY | SET ASIDE; not on file | as the SPEC list (d) and DERIVE-LOCAL-FACTOR. |
| E-4 (i); E-4 (ii) | OBSERVED; the SPEC's two readings | E-4 (i) is observed for a pair on which no other charged whole acts; the derivation applies it to "every assignment of the other signs" with N wholes: correction 3 (X4, X10). |
| NEUTRAL-BESIDE; the textbook's placement; msg_925, msg_926; mathematics | OBSERVED as reported, not on file; IMPORT; HINT; mathematics | labels right; the textbook's placement is used in one reading only (section 12 item 1 (b)), and says so. |
| (missing) PAIR-ONLY | none | the product-only clause of RA-2 (iii) holds only where no whole other than a and b has a charge-dependent entry with a or b. It is a condition the derivation uses without naming: correction 3i. |

**What comes in silently** (the list of T1 point 1): one number for the amount of energy carried between observers: none. Zero divergence used as conservation: none. General relativity's own description of a region: none. Straightest paths as a postulate: none. A delay in our own description: none (every row is fixed at the moment of the receiver's collapse, A3.4). A place singled out: none (one mention of L, beside the no-difference sentence). An older document as a source: none (the first paper is not used; DERIVE-LOCAL-FACTOR, DERIVE-C2 and DERIVE-UNITS-A2 are checked derivations of this project, cited as such). One condition used without its name: PAIR-ONLY (above).

**Law list.** Coulomb's law, EP-15, superposition, the retarded form and the textbook's placement are IMPORT with nothing resting on them: checked line by line; none is used as a step. AGREE.

---

## 2. Test 1, the definition first

**The author's definition** (msg_925): the force is the offset of the centre of the density. The derivation keeps it: "the offset F-2 (the force)" (section 8), "*Ours:* the force is the offset of the odds (F-2), which holds no energy" (section 12 item 1).

**The second quantity.** RA-4's reading speaks of "the force across the receiver". Its definition in the derivation, word for word:
- Section 10, item 4: "Where the force read in the f · dr integral is one vector F across the receiver's places (W(c→x) = F·(x − c))".
- Section 6: "By the clock step (A3.1, A3.2), W(c→x) = −C²(ln f(x) − ln f(c)) is the work, per unit, of the force the clock rates read."

So F = −C²∇ln f across the receiver's places: the clock-rate gradient, which I write a_f. By the clock step (`clockStep_from_conservation`, A3.1 with A3.2, reviewed), C²∇ln f = w_hold, the holding work per unit rest amount and unit length that the observer on a platform reads; so a_f = −w_hold.

**Is it an import?** No. a_f is defined from M3,1's clock rate f (law (T), DERIVED) through the clock step (DERIVED from A3.1 and A3.2; its w a DEFINITION in `Clock.lean`). No textbook force and no force of general relativity enters it.

**Is "force" used for two things?** Yes. The derivation calls both the offset and a_f "force" (sections 1, 2, 6, 10, 12, 14, 15, 17, 22; listed in correction 7). They are different quantities: a_f is what holds an observer on a platform, and the offset is what the author calls the force. That is a correction (correction 7: a_f is named the clock-rate gradient everywhere, and "force" is kept for the offset).

**What RA-4 then shows.** It compares two quantities of this description, not the description with an import. Where a_f is one vector across the receiver's places, the offset per collapse (the force) is Φ_p(|a_f|): strictly increasing, bounded, fixed by the receiver's own share, and affine in |a_f| on no interval. So an inverse square of |a_f| is an inverse square of the offset on no range of separations. The reverse holds too: |a_f| = Φ_p⁻¹(c/d²) gives the offset c/d² exactly (X7f).

It says nothing about Coulomb's force (IMPORT). The observed inverse square (E-4 (iii), OC-34) is an acceleration, and the step from the offset to an acceleration is F-4. Without the hypothesis "one vector across the receiver's places", RA-4 does not apply. X7g, a member with W quadratic across three options, has a mean a_f of k/d² and the offset k/(2d²) exactly. R5 for the author drops that hypothesis (correction 8).

**Widened (told, physics instruction 9).** RA-4 uses no electric premise. Its reading holds on gravity's route F-2 with C2 too: there the holding acceleration falls with separation, and the offset per collapse is affine in it on no interval. That bears on F-4 in `force-gravity-overlap`, and on general relativity's premise that a free probe's acceleration is the holding acceleration for every probe (correction 12, a new item 6 of section 12).

---

## 3. What I recomputed (T1 point 2; both directions of every equivalence, point 8)

All in `check_route_a.py` (51 checks, FAILS 0). Exact fractions or sympy unless marked; mpmath at 60 significant digits for X6, X7, with 6 digits shown.

| Check | What | Result |
|---|---|---|
| X1a to X1h | RA-1 (i) symbolic; (ii) both directions on 30 000 exact members (11 224 meet E-4 (i)); (iii) necessary and sufficient on 20 000; the necessary condition is not sufficient (X1e: O = (7/10, −9/10, 9/10, 9/10), each part below −O_oo = 1/2, E-4 (i) fails); the sufficient condition is not necessary (X1f); (iv) symbolic; one size with O_oo > 0 gives like together, opposite apart (X1h) | the Lean statements stand; two wordings go past them (corrections 1, 2) |
| X2a to X2d | RA-2 (i): S(1/(g ± e)) = S(g/D) ∓ S(e/D) exact; the equivalence both directions on 8 000 members (3 581 reverse, 4 419 do not); my own members on each side | AGREE |
| X3a to X3h | RA-2 (ii): e = X_a + s_b Y; e reverses with the source exactly when X_a = 0; the source's reversal gives f the receiver's values at every setting exactly when X_a = X_b = 0; the doubly odd part of 1/f in both forms; X_a = 0 with no reversal of the offset (X3f), X_a ≠ 0 with a reversal (X3g); the source's reversal of the offset exactly when RA-2 (i) holds for the parts even and odd in s_b (X3h, 4 000 members, both directions) | the algebra stands; section 8's answer on the offset does not follow from it (correction 4) |
| X4a to X4d | three charged wholes a, b, c, every pair entry product only in its own pair, f linear in the read density with a positive kernel (a member of law (T)'s class for given rods): with s_c held, O_oe = −2.909939 × 10⁻⁴ and O_eo = 6.639864 × 10⁻⁴ (exact values stored; 7 digits shown), the two reversals give different offsets; with c neutral, O_oe = O_eo = 0 exactly | the product-only clause holds on PAIR-ONLY only (correction 3) |
| X5a to X5e | K_Q's cross energy on circular states: like 2ab cos φ·E(m), opposite 0, parts E_ee = E_oo = ab cos φ·E(m), E_oe = E_eo = 0; any state with REFL is product only; H_Q even; U at a fixed K_E state, on EQP4 and on the second member, purely doubly odd | AGREE, and the second member widens section 7 (correction 6) |
| X6a to X6c | EQP4 and the second member: the stationary point unique on I (sign of B on one half, F′ > 0 on the other), z*(−B) = −z*(B), U*(−B) = U*(B) < 0, residual 1.22 × 10⁻⁶³; the second member on the wider \|ηz\| < π/2 has two stationary points (X6b) | AGREE; STAT's branch and I are load bearing |
| X7a to X7h | RA-4: strictly increasing, T′ = the tilted variance (to 10⁻⁴⁰), bounded, T′ not constant; uniform \|a_f\| = 3/d²: offset·d² = 0.905148, 1.43343, 1.48626, 1.4982 at d = 1, 2, 3, 5; the reverse (X7f); the hypothesis "one vector" is needed (X7g, exact) | AGREE on the mathematics; the reading needs corrections 7, 8 |
| X8a to X8f | M-2 symbolic; LF-C1's parts; E-4 (i) and one size both directions on 20 000 members; R held fixed with the size growing through Φ_L, Φ_O (X8d); the like joint whole on a finite set of cos φ for every n_a, n_b ≤ 30; the opposite joint whole at every phase | AGREE, with correction 10 |
| X9a | RA-2 (iii): like < 0 < opposite ⟺ S(Y/(f_L f_O)) > \|S(G/(f_L f_O))\|, both directions | AGREE |
| X10a, X10b | with other charged wholes acting: "reversing b moves a toward b exactly when the pair turns from like to opposite", for both signs of a ⟺ −O_oo > \|O_eo\|, both directions (4 872 members meet it); a member where it holds and the four-sign form fails | the pair's content of E-4 (i) for N wholes (correction 3d) |
| X11a | d/dd (centre of the odds) = Cov_odds(x, ∂_d ln w_d), symbolic | AGREE (section 10 item 2) |

**Lean** (T1 point 2; the brief's Lean items). `LEAN\patterns_codex2\check_route_a\DeriveRouteA_copy.lean`, byte for byte the deriver's (SHA-256 `5cb50b826c42b4c882ade7f48f64e6649b33526b5706587ec017e6ae6d299892`, as the state line gives), compiled with `lake -d LEAN\patterns env lean DeriveRouteA_copy.lean`: exit 0, no error, no warning, no `sorry`; `#print axioms` gives `propext`, `Classical.choice`, `Quot.sound` for each of the 14 statements (`compile_copy.log`). `CheckRouteA.lean` (the copy with my additions): exit 0, the same three axioms for all 16 printed statements (`compile_check.log`). **No hypothesis set is empty:**
- RA-1: two `example`s (one on each side);
- RA-2: `route_a_reversal_iff` applied to the three-option member, with every hypothesis discharged (my addition);
- RA-3: `stationary_interaction_even` applied to Ω(z) = z, I every real number, zs J = −J (which meets `hzs` and `huniq` for every J);
- RA-4: `tilted_mean_mono` applied to two options.

My two statements, both GENERAL in their class:
- `source_as_receiver_iff`: the source's reversal gives f the receiver's values at (+,+) and (+,−) exactly when X_a = X_b = 0;
- `lfc1_signs_one_size_iff`: E-4 (i)'s signs with one size hold exactly when 0 < Φ_O, Φ_L < R and Φ_L + Φ_O = R.

Each is applied to a member. A further `example` shows that RA-1's necessary condition is not sufficient.

---

## 4. Verdicts, one per statement

| # | Statement (the derivation's) | Verdict | Carried by / computation |
|---|---|---|---|
| V1 | **RA-1 (i) to (iv)**, the sign table of every route | AGREE AFTER CORRECTION | The Lean (5 statements) and X1 carry every clause. Two wordings go past them. (a) Section 1 and section 5 (iv): "the observed signs with one size exactly when O_ee = O_oe = O_eo = 0" also needs O_oo < 0; `equal_sizes_iff_parity` carries the one size only (X1h; correction 1). (b) R1: "exactly the statement that [the doubly odd part] is larger than every other part" is the necessary condition, not the exact one (X1e; correction 2). |
| V2 | **RA-2 (i)**, the receiver's reversal: opposite signs ⟺ \|S(e/(g² − e²))\| > \|S(g/(g² − e²))\|; both outcomes occur | AGREE (wording, correction 15) | `route_a_reversal_iff` (applied to a member, no empty hypothesis), X2 both directions. The witnesses are members of RA-2's mathematical class (the deriver's P2c, P2d and Lean `example`; my X2c, X2d; 3 581 and 4 419 random members). No arrangement of law (T) is computed for either side; section 8 should say so (correction 15). |
| V3 | **RA-2 (ii)**, the source's reversal: e reverses with the source's charge exactly when X_a = 0; the doubly odd part of 1/f | AGREE AFTER CORRECTION | The algebra stands (X3a to X3e). Section 8's answer, "Does it [the offset] reverse with the source's charge? Exactly when f has no part odd in the receiver's sign and even in the source's", does not follow. X_a = 0 neither gives nor is needed for the offset's reversal (X3f, X3g). The exact condition is RA-2 (i) read with the parts of f even and odd in s_b (X3h). The two reversals act alike on f exactly when X_a = X_b = 0 (X3c, `source_as_receiver_iff`). Correction 4; the convention "e = s_a(X_a + s_b Y)" is made consistent with RA-2 (i) (correction 5). |
| V4 | **RA-2 (iii) applied for every N**: "On every charge-dependent entry on file f depends on the two signs only through their product, so either reversal exchanges like and opposite, O_oe = O_eo = 0" (class: every N) | **DOES NOT AGREE** as stated | The computation X4: with a third charged whole c, each pair entry product only in its own pair, the (a, c) entries are odd in s_a alone and the (b, c) entries odd in s_b alone (s_c held). So X_a, X_b ≠ 0, O_oe and O_eo are not zero (−2.909939 × 10⁻⁴ and 6.639864 × 10⁻⁴ on the member), and the two reversals differ. The statement holds on PAIR-ONLY, with any number of wholes that carry no charge-dependent entry with a or b (X4c: O_oe = O_eo = 0 exactly). Corrected statement: correction 3. With other charged wholes acting, the pair's content of E-4 (i) is −O_oo > \|O_eo\| (X10). |
| V5 | **Section 7**, the parity of every charge-dependent entry on file | AGREE AFTER CORRECTION | Checked against every entry on file (the list in section 5 below); each derived or selected entry is product only in its own pair (X5). Not named: the second member of the family (product only; RA-3 applies on I = (−π/(4η), π/(4η)): X5e, X6a); Ω₀(d; q_s), whose dependence on q_s nothing on file fixes; the comparisons on file, product only with a sign their form fixes. Correction 6. |
| V6 | **RA-3**, the stationary point: odd in J; U* changes by −2JΩ(0); EQP4: unique on \|ηz\| < π/2 for every B₁λ, U* < 0, even in q and q_s | AGREE | `stationary_odd`, `stationary_interaction_even`, `source_reversal_same_equation` (non-empty: the member Ω(z) = z); the EQP4 prose recomputed (sign on one half, F′ = k − B₁λη² sin(ηz) > 0 on the other, F(−sπ/(2η)) = −s kπ/(2η)); X6a at 60 digits. STAT's branch and I are load bearing (X6b), as the class states. |
| V7 | **RA-3's reading** in K_Q's interference: the relative phase sets the sign | AGREE | X5a, X5b: like 2ab cos φ·E(m), opposite 0; E_ee = E_oo = ab cos φ·E(m), E_oe = E_eo = 0. |
| V8 | **RA-4**, the tilted mean: nondecreasing (Lean), strictly increasing, T′ the tilted variance, bounded, affine on no interval | AGREE | `tilted_mean_mono` (the nondecreasing form); X7a to X7d; the analyticity step recomputed: T′(0) = Var_p(u) > 0 and T′(t) → 0, so T′ is not constant. |
| V9 | **RA-4's reading** (section 1 RA-4 and SEP rows; section 10 item 4; section 15; R5; objection 6): "an inverse-square force never gives an inverse-square offset" | AGREE AFTER CORRECTION | The quantity is the clock-rate gradient a_f, DERIVED, not an import; "force" names two things (correction 7). R5 drops the hypothesis that a_f is one vector across the receiver (X7g; correction 8). |
| V10 | **LF-C1 widened**: R = (ρ/(1 − ρ))·n·(m − x̄); like = −R + Φ_L, opposite = Φ_O; E-4 (i) ⟺ 0 < n·Φ_O and n·Φ_L < R; one size ⟺ n·Φ_L + n·Φ_O = R; LF-C1 the instance Φ_L = Φ_O = A | AGREE AFTER CORRECTION | X8a to X8c; `lfc1_signs_one_size_iff`. M-2 recomputed. OPT-JOINT's two readings are on file in DERIVE-OPT, and under the per-whole reading R = 0 (correction 9). |
| V11 | **R and the sizes**: at fixed ρ and m, R does not change with \|q_a\| or \|q_b\|; "So the dependence on the sizes, if the filter carries the force, must come through ρ and m" (and R4) | AGREE AFTER CORRECTION | The independence stands on LF-6's premises with PHASE-UNIFORM (X8e, X8f: the like joint whole on a finite set of cos φ for every n_a, n_b; the opposite joint whole at every phase). "Must come through ρ and m" holds in LF-C1's instance (A = R/2). In the widened form the growth can come through Φ_L and Φ_O at fixed R (X8d). Correction 10. |
| V12 | **0 < A < R is not derived** | AGREE | Listed in section 9 ("Whether 0 < A < R is derived: no.") and section 15. |
| V13 | **Where it stops** (section 11): no entry on file whose doubly odd part has its sign fixed by the charges | AGREE AFTER CORRECTION | True of every derived or selected entry (X5, X6). The comparisons on file (the textbook's pair energy, IMPORT; U = q_A q_B K(d), UNTRACED path, IMPORT form) carry such a sign by their form and are not entries; Ω₀ is not fixed (correction 6c). The stop's condition S(Y/(f_L f_O)) > \|S(G/(f_L f_O))\| is the PAIR-ONLY form; in general it is RA-1 (ii) on the four values (correction 3). |
| V14 | **Physics instruction 8** (section 12): four premises, ONE-RATE (GR3), deciders | AGREE AFTER CORRECTION | Items 1 to 4 name the premises as the textbook and general relativity hold them, with no straw figure (section 5, test 7). Item 5 glosses GR3 as "every probe at a place falls alike". On file, GR3 is "every clock at one place runs at one rate, whatever it is made of" (DERIVE-UNITS-A2, from SA-4): correction 11. RA-4 touches a further premise of general relativity, not named: correction 12. |
| V15 | **The observation** (sections 0, 11, 15) | AGREE AFTER CORRECTION | Like charges repel and opposite charges attract is OBSERVED, and is never in conflict with what is not yet understood: the wording holds this at every place. Section 15 names only "what gives the attraction". On route (a), the like row is not given either (correction 13). |
| V16 | **The Lean (14 statements), the gate (G1 to G10), the author's words** | AGREE | Compiled, three axioms, no empty hypothesis set (section 3). Each of RA-1 to RA-4 is GENERAL in its class: the numbers it uses are produced by the mathematics or are labels. RA-2's product clause takes the PAIR-ONLY class (V4). G8: N = 4, S = W = T = 0 stands; my additions are tests and two general statements of the check, not results of the derivation. The quotations of msg_925 and msg_926 are exact. |

Totals: AGREE 6 (V2, V6, V7, V8, V12, V16), AGREE AFTER CORRECTION 9 (V1, V3, V5, V9, V10, V11, V13, V14, V15), DOES NOT AGREE 1 (V4).

---

## 5. The brief's tests, in order

**1. The definition first.** Section 2 above. The second quantity is a_f = −C²∇ln f, defined by the clock step (DERIVED). It is not an import. "Force" is used for two things: correction 7.

**2. RA-1.** Recomputed: X1a to X1h, both directions. The equivalence (ii) holds with four combinations, the four with an even number of minus signs. "Larger than every other part" is only necessary (X1e). "Larger than every combination of the other three" is the sufficient condition (X1d) and is not necessary (X1f).

**3. RA-2.** The reversal condition is recomputed (X2, both directions). Witnesses for both outcomes exist in RA-2's class (V2). The product-only claim, checked against every charge-dependent entry on file (I read each at its line):

| Entry | File and line | Parity in its own pair's signs |
|---|---|---|
| The electric wave's own energy H_Q | `space-charge\SPEC.md` line 58 (c3 `mirror_modal`: E_Q(Mx) = E_Q(x)) | even (X5d) |
| A whole's rest amount | `derive\DERIVE-LOCAL-FACTOR.md` line 162 | does not depend on the signs |
| The charge-coupling receiver's energy H_E | `space-charge-coupling\SPEC.md` line 42 (3.2), line 48 (3.8, V(z, λ)) | at a fixed K_E state untouched; at STAT even (z* odd) |
| U = J_QΩ_E on EQP4, B = g q q_s λ C | `space-charge-coupling\SPEC.md` line 37 (notation), line 43 (3.3), line 48 (3.8) | fixed state: doubly odd only (X5e); STAT: even, U* < 0 (X6a) |
| U on the second member, ½ sin(2ηz) | `space-charge-coupling\SPEC.md` line 41 (3.1), line 31 (Figure A) | the same as EQP4, with I = (−π/(4η), π/(4η)) (X5e, X6a); **not named by the derivation** |
| U on any member of the family U = J_QΩ(z, λ) | `space-charge-coupling\SPEC.md` line 37 | Ω may have a part even in q_s: an X-type entry (the derivation names this, section 7 item 3) |
| K_Q's interference energy | `derive\DERIVE-LOCAL-FACTOR.md` lines 195 to 198 (LF-4 (i), (ii), (iv)) | circular: E_ee = E_oo = ab cos φ·E(m), E_oe = E_eo = 0 (X5b); any state with REFL: product only (X5c) |
| The supplied separation dependence Ω₀(d; q_s) | `space-charge-coupling\SPEC.md` line 49 (3.9); this SPEC line 70 (3.8 (v)) | not fixed by anything on file (`SeparationP8.force`); **not named by the derivation** |
| U = q_A q_B K(d) (comparison) | `pattern-charge-coupling\SPEC.md` line 90; this SPEC line 66 (3.6 (i)); `geometry-where-when-what\SPEC.md` line 62 | product only by form; premise K UNTRACED, IMPORT form; a comparison |
| U_R = −εb†𝓔(X_R)b (comparison) | `force-carrying-excitation\SPEC.md` line 39 | IMPORT, a comparison; not an entry |
| −J_Q∇Ω, the static term | `attr-magnetism\SPEC.md` line 38 | IMPORT, the gradient of a pair energy; not an entry |
| The textbook's pair energy | the derivation's premise table (line 79); this SPEC line 125 (E2) | IMPORT, comparison side |
| The pair entries beyond these | OVERLAP-ENERGY | not on file |

So each derived or selected entry is product only in its own pair. That gives RA-2 (iii)'s hypothesis on PAIR-ONLY only (V4, X4).

**4. RA-3.** Recomputed (V6, X6a): the stationary point is odd, U* < 0 and even in q and in q_s on EQP4 and on the second member, both pairs alike.

**5. LF-C1.** R is recomputed from M-2 (X8a), and it does not depend on the sizes at fixed ρ and m on LF-6's premises with PHASE-UNIFORM (X8e, X8f). OPT-JOINT's role: DERIVE-OPT's D-6 against the landing form decides whether R is zero or M-1's push (correction 9). 0 < A < R is listed as not derived (V12).

**6. The observation.** The wording holds at every place: what gives the sign table is not yet understood, and that is never a conflict with the observation. Correction 13 widens section 15's "attraction" to the table.

**7. Physics instruction 8.**
- *The four premises, with no straw figure:*
  - Item 1: the textbook's cross energy of like charges is negative inside the ball on the segment a to b and positive outside it. Recomputed from (x − A)·(x − B) < 0 inside that ball; its total has the sign of q_a q_b; Einstein–Maxwell's source is as stated.
  - Item 2: the retarded form and GR4 are as each holds them; Theorem B is cited with its hypothesis.
  - Item 3: point sources, as stated.
  - Item 4: the product, as stated.
- *ONE-RATE's link to GR3* is not stated exactly (correction 11). Under ONE-RATE every make reads one holding work per unit rest amount (w_k = w, DERIVE-UNITS-A2 item 3). In this description a probe's fall is the offset carried to an acceleration (F-4), so "every probe falls alike" is not GR3's content here.
- *The deciders are performable:* Kreuzer 1968 (performed); clocked onsets at separated sites; scattering at the highest energies; DO-11; Coulomb's halving; ion clocks at different electric potentials.
- *Agreement is never a result:* stated at section 12's head and kept.
- *A further premise (correction 12):* RA-4 touches general relativity's premise that a free probe's acceleration is the holding acceleration for every probe. On P-TICK2 the acceleration per collapse, Φ_p(|a_f|)/τ², depends on the probe's share. F-4 is the computation to do, and comparisons of free fall across makes and spreads could decide.

**8. Both directions.** Every equivalence was tested both ways on exact members: X1b, X2b, X3h, X8c, X9a, X10a. The trained habit was checked both ways:
- *Toward the textbook.* Section 12 item 1 (b) reads the textbook's placement on route (a) and stops short of calling it the electric force; it is weaker than a first draft and says so (section 16 of the derivation). It is not drawn toward the textbook.
- *Against the new.* The "cannot"-type statements were listed with their premises:
  - RA-4's "on no range": the premise "one vector across the receiver", restored by correction 8;
  - "the entries on file do not give route (a) the table": EQP4, STAT or FIXED-KE, CIRC, REFL, all UNTRACED and named;
  - the NEUTRAL-BESIDE narrowing: conditional on a7, and says so.

  None rests on general relativity's own description taken in silently. No sentence claims that a word of the author's is shown.

---

## 6. Objections, each with the place that answers it

The derivation's own sixteen (its section 22) were read against their places: each place answers its objection. Objection 6 is reworded by correction 7j. New ones from this check:

17. *"RA-4 shows the electric force cannot be an inverse square."* Answered by the derivation's section 10 item 4 as corrected (7e) and by section 2 here. RA-4 compares the offset with a_f, both of this description. The observed inverse square is of an acceleration (E-4 (iii)), and that step is F-4.
18. *"a_f is general relativity's field of gravity, so RA-4 imports general relativity."* a_f = −C²∇ln f is defined by the clock step from A3.1 and A3.2 (`clockStep_from_conservation`; its w a DEFINITION). No mathematics of general relativity enters it.
19. *"With three charges RA-2 (iii) fails, so route (a) cannot give the sign table."* Corrections 3a and 3d. RA-1 holds for every function of the signs. With other charged wholes acting, the pair's content of E-4 (i) is −O_oo > |O_eo| (X10), and the third wholes' parts are free there.
20. *"The parity table for N charges needs forces to add."* RA-1 is exact for every function on {±1}^N with the others held (section 4 of the derivation). X4 adds no forces: it is a member of law (T)'s class for given rods.
21. *"OPT-JOINT is open, so R is zero and the filter gives nothing."* Correction 9a: R is zero on the per-whole reading of D-6 only. On the landing form's reading (FIBRE-ASSEMBLY, UNTRACED) the like joint is removed at every phase but a null set. Which holds is not yet understood.
22. *"At another stationary point U* is not negative, so RA-3 says nothing."* RA-3 is stated on a set I with uniqueness, and STAT names the branch (correction 6a; X6b). The interval is part of the result, not a hidden choice.
23. *"R's independence of the sizes excludes LF-C1."* Correction 10a: in the widened form, the growth with |q_a q_b| can come through Φ_L and Φ_O at fixed R (X8d).

---

## 7. Corrections (id, place, old words, new words, why)

Each old text is found exactly once in the derivation as it stands, and the corrections apply in order (`verify_corrections.py`, problems 0). The full new texts are in `CHECK-DERIVE-ROUTE-A_work\corrections.json`; the shortest form of each is below.

1. **C1a, C1b (section 1 RA-1 row; section 5 (iv)).** Old: "The four values have the observed signs with one size exactly when O_ee = O_oe = O_eo = 0 along n." and "4. (iv) The four values have the observed signs with one size, O(+,+) = O(−,−) = −O(+,−) = −O(−,+), exactly when O_ee = O_oe = O_eo = 0 (`equal_sizes_iff_parity`)." New: "…have one size in the pattern O(+,+) = O(−,−) = −O(+,−) = −O(−,+) exactly when O_ee = O_oe = O_eo = 0…; they have, besides, the observed signs exactly when also O_oo < 0." *Why:* the Lean statement carries the one size only; X1h is one size with like together.
2. **C2 (R1).** Old: "…is larger than every other part; equal sizes for like and opposite pairs means that part is all there is (RA-1)." New: "…is larger than each of four sums of the other three parts (the four sums with an even number of minus signs); being larger than each other part alone is needed but not enough… Equal sizes for like and opposite pairs, with those signs, means that part is all there is (RA-1)." *Why:* X1e; `e4i_parity_necessary` is one direction only.
3. **C3a to C3i (PAIR-ONLY; sections 1, 2, 5, 6, 7, 15, 17).** The product-only clause is stated on PAIR-ONLY (no whole other than a and b has a charge-dependent entry with a or b; any number of other wholes). The third-whole case is added: f has parts odd in one sign alone, O_oe and O_eo are not zero in general, and RA-1 (ii) on the four values is the condition. E-4 (i)'s pair content with other charged wholes acting is −O_oo > |O_eo| (X10). PAIR-ONLY gets a row in the premise table. R2's "as it should" becomes "and no third charged whole acting on the two". *Why:* V4, computation X4.
4. **C4 (section 8, answer 2).** The answer on the offset's reversal with the source's charge is replaced by the exact condition: RA-2 (i) for the parts of f even and odd in s_b (X3h). It adds that X_a = 0 alone neither gives nor is needed for it (X3f, X3g), and that the reversals act alike on f exactly when X_a = X_b = 0 (X3c). *Why:* V3.
5. **C5 (section 6, RA-2 (ii)).** Old: "Then e = s_a(X_a + s_b Y): e reverses". New: "Then, with RA-2 (i)'s convention (f = g + e at s_a = +1 and g − e at s_a = −1), g = G + s_b X_b and e = X_a + s_b Y: e reverses". *Why:* one convention for e throughout (X3a).
6. **C6a to C6c (section 7 items 3 and 5; section 11).** The second member of the family is named: product only, and RA-3 applies with I = (−π/(4η), π/(4η)), U* < 0 and even (X5e, X6a); on the wider interval it has more than one stationary point (X6b). Two items are added: Ω₀(d; q_s), whose q_s dependence is not fixed, and the comparisons on file (product only, with a sign their form fixes; not entries). Section 11's "none of the charge-dependent entries" becomes "none of the charge-dependent entries that are derived or selected". *Why:* V5, V13; the table of section 5 here.
7. **C7a to C7j (the word "force"; sections 1, 2, 6, 10, 12, 14, 15, 22).** The clock-step quantity is named the clock-rate gradient a_f := −C²∇ln f (by the clock step, minus the holding work per unit rest amount and unit length that the observers on platforms read). "Force" is kept for the offset alone (msg_925). Section 10 item 4 gets RA-4's reverse direction (X7f), the hypothesis it needs (X7g), and the sentence "The comparison is between two quantities of this description, the offset and a_f; no textbook force and no force of general relativity enters it." Section 12 item 5's "wherever an electric force acts on it" becomes "as the electric arrangement changes". *Why:* test 1; section 2 here.
8. **C8 (R5).** Old: "- R5. **Separation.** The offset per collapse is a fixed, rising, bounded function of the force across the charge, straight on no stretch; an inverse-square force does not give an inverse-square offset per collapse." New: "Where the clock-rate gradient (what an observer on a platform holds against) is one vector across the charge, the offset per collapse, which is the force, is a fixed, rising, bounded function of that gradient's size, straight on no stretch; an inverse-square gradient then does not give an inverse-square offset per collapse. Where the gradient is not one vector across the charge, this function is not defined and the statement says nothing." *Why:* a hypothesis dropped (X7g); the word "force" (correction 7).
9. **C9a, C9b (section 9; premise table).** OPT-JOINT's two readings on file in DERIVE-OPT are added: D-6 per whole (each passes; R = 0; E-4 (i) then needs 0 < n·Φ_O and n·Φ_L < 0 from the factor alone), or D-6 at the landing form's assembled wave (FIBRE-ASSEMBLY, UNTRACED; M-1's reading). Which holds is not yet understood. *Why:* V10; DERIVE-OPT section 0 item 2, section 3 (`occupants_passes_iff`), section 8 ("D-6 tests each whole on its own… in the landing form two pieces at one site are one whole (their sum is tested)").
10. **C10a, C10b (section 9; R4).** Old: "So the dependence on the sizes, if the filter carries the force, must come through ρ and m, that is, through OPT-JOINT." New: in LF-C1's instance (A = R/2) the growth must come through ρ and m; in the widened form it can come through Φ_L and Φ_O at fixed ρ and m (X8d, `lfc1_signs_one_size_iff`). R4 is reworded to match. *Why:* V11.
11. **C11 (section 12 item 5, its heading).** Old: "**5. Touched on the way: ONE-RATE (general relativity's GR3; every probe at a place falls alike, whatever it is made of).**" New: GR3 as on file, "every clock at one place runs at one rate, whatever it is made of" (DERIVE-UNITS-A2, from SA-4). Under ONE-RATE every make reads one holding work per unit rest amount at a place (w_k = w); whether every probe then falls alike is F-4's. *Why:* V14.
12. **C12 (section 12, a new item 6).** Free fall (RA-4) is added: general relativity's premise that a free probe's acceleration is the holding acceleration, the same for every probe. On P-TICK2 the acceleration per collapse, Φ_p(|a_f|)/τ², depends on the probe's share and equals |a_f| on no interval. F-4 is the computation to do, and free-fall comparisons across makes and spreads are the deciding observation, for a7. *Why:* physics instruction 8, for every result; RA-4 had no premise of general relativity named.
13. **C13 (section 15, the observation).** Old: "That what gives the attraction is not yet derived here…". New: "That what gives the observed sign table (opposite charges together and like charges apart; the filter of LF-6 gives only the difference between the two rows) is not yet derived here…". *Why:* V15; on route (a) neither row is given.
14. **C14 (premise table, law (T)).** "DERIVED (Document 6, D0-K)" becomes "DERIVED (Document 6, D0-K), on its hypotheses (L1 HINT, L5 OBSERVED)". *Why:* a label carries its hypotheses, as DERIVE-LOCAL-FACTOR's row does.
15. **C15 (section 8, answer 1).** Old: "both sides of that condition occur, and which holds is set by the other wholes' places through g." New: "both sides of that condition occur in RA-2's class (members P2c, P2d; …X2b to X2d), and which holds is set by g and e across the receiver's places, that is, by where the other wholes and the entries odd in the receiver's sign sit; no arrangement of law (T) is computed for either side (it would be a worked example)." *Why:* the class of the witnesses, named (PROOF_GATE G3, 5).

---

## 8. Narrowed and widened (physics instruction 9, in so many words)

**Narrowed:**
- (a) RA-2 (iii)'s product clause, from "every N" to PAIR-ONLY, with the general statement for other charged wholes given (correction 3; X4).
- (b) R1, from "exactly … larger than every other part" to the exact condition (correction 2; X1e).
- (c) Section 8's answer on the source's reversal of the offset, replaced by its exact condition (correction 4; X3f to X3h).
- (d) "Must come through ρ and m", now said of LF-C1's instance only (correction 10; X8d).
- (e) R5 and RA-4's reading: the hypothesis "one vector across the receiver" restored (correction 8; X7g).
- (f) RA-1 (iv)'s wording: O_oo < 0 added (correction 1; X1h).

Each narrowing is to what the mathematics carries. None assumes a premise of general relativity; each rests on the computation named.

**Widened:**
- the second member of the family (correction 6a);
- the pair's content of E-4 (i) with other charged wholes acting (correction 3d; X10);
- RA-4's reverse direction (X7f);
- RA-4's reading on gravity's route too, and the premise of free fall (correction 12);
- OPT-JOINT's two readings on file (correction 9).

**Nothing derived is called open.**

---

## 9. What is not yet understood (exact statements)

1. An entry of law (T)'s read density, with its amount as a function of the arrangement and the place of its rest-energy equivalent, whose part odd in both charges' signs has a sign fixed by the charges. On PAIR-ONLY it must meet S(Y/(f_L f_O)) > |S(G/(f_L f_O))| across the receiver's places. With other charged wholes acting, it must meet RA-1 (ii) on the four values, or the change form −O_oo > |O_eo|. Where the electric entries sit is d1, set aside by the author's word.
2. OPT-JOINT: at an option where two wholes' waves overlap, whether the outcome leaves two wholes (D-6 per whole) or one assembled wave (the landing form, FIBRE-ASSEMBLY); with it, ρ and m.
3. Which K_E state a whole holds, STAT or FIXED-KE ("the K_E reading kept: NOT FIXED").
4. F-4, the step from an offset per collapse to an acceleration. With it: what RA-4 gives the free fall on gravity's route and on route (a).

---

## 10. For the author (told; nothing asked)

- **The word "force".** The derivation called two things "force": the offset, which you define as the force, and the gradient of the clock rate, which is what holds an observer on a platform. The second is derived here from conservation, not borrowed from the textbook or from general relativity. "Force" now stays with the offset. The separation result says that the offset is a rising, bounded function of that clock-rate gradient, straight on no stretch, wherever the gradient is the same across the charge. So an inverse-square gradient never gives an inverse-square offset.
- **With other charged wholes acting on the pair**, flipping the receiver and flipping the source are no longer the same operation, even when every pair's entry depends on its own pair's product. What the pair's observation then asks of the offset is: when b's charge is reversed, a moves toward b exactly when the pair turns from like to opposite.
- **The filter (OPT-JOINT)** now has its two readings on file in the options derivation. Either the overlap leaves two wholes, each tested on its own (then the filter gives nothing that depends on the signs), or it leaves one assembled wave (then like pairs are filtered). Which one holds is not yet understood.
