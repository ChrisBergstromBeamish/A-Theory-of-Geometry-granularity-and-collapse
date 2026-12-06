STATE (Sat 5 Dec 2026, 07:44 PST): PART A DONE, written in full. Found: the 17 October solution (sections 2 to 4), the msg_864 derivations (section 6), the paths anchor's share (section 7), the toy calculation run (section 8, in its box). Checks run (section 11). Next: hand-back; part B waits for the project manager's message.

# COSMO-CLOSURE, part A: the 17 October solution, recovered and labelled, and the toy calculation

Written by the part A deriver (a Claude agent), 5 December 2026, on the brief `TR\specs\COSMO-CLOSURE_MESSAGE.md`, the project manager's addition on msg_864, and the author's msg_1399. Nothing here is derived new. Every step is recovered from a source, quoted or written in its mathematics, and labelled. The sample calculation is a TOY in its box (section 8), not load bearing. The file named COSMO-CLOSURE_PART_B was not opened. No Downloads folder was opened or listed. No git command beyond two read-only `git grep --no-index` searches at the start, before the brief's "No git command" was read in full; every later search used other tools.

A word kept out of our own sentences: the sources' word "record" (the author, msg_1370: "I don't want to make up words like "record" to give a name to something we don't understand."). It appears below only inside quotations of the sources and in the sources' own names of their quantities, always marked as theirs.

---

## 1. The answer in short

**Where the solution is.** The author's "cosmology section" of 17 October 2026 (W-0042, typed 16 October 17:41 PDT, 00:41 UTC on 17 October) is a set of three documents written in ChatGPT in August 2026, which the author sent as a zip on 16 October (W-0043: "I'm attaching some info from a few chatGPT discussions"). The session of that evening extracted it, unchanged, to

`HOME\projects\geometric-reconstruction\inputs\2026-10-16_cosmology_notes\`

The core is **"The Observable Record Horizon — Record Cosmology Derivation"** (file `observable_record_horizon_complete_derivation_v2.html`, "revised 10 August 2026", SHA-256 `1fdb8360be9291e7f4aaa6b46752401f5615400742d289427c5b1535c89ba1af`; called ORH below). It is the one text in which all the pieces of msg_1381 and msg_1382 stand together, as its six numbered "clues": maximum differentiation at the present (CLUE 1), the wave spreading forward and backward in time (CLUE 2), all possible histories (CLUE 3), a 4D distance budget that makes a ball (CLUE 4), heat as what can still be seen (CLUE 5), and granularity (CLUE 6).

**How it worked, in a few sentences (the source's own order and labels in section 3).**
1. The spreading of the wave (CLUE 2) was tried first and did not give an edge: under the free evolution the full distinguishability of two states never decays (ORH §08, §25).
2. The source then took, as a hypothesis in its own word, a positive-definite distance budget D² = r_R² + (cL)² (§10). With T_H = D/c and u = T_H − L this is a ball: r_R(u) = c√(2T_H u − u²), zero at the edge, largest at the present, growing faster than c near the edge (§11, §12).
3. An uncertainty bridge E_rec ~ αħc/ℓ_rec, with ℓ_rec = η r_R and η left open (§15), and one quantum per correlation volume, ρ_rec = χħc/ℓ_rec⁴, equated to a thermal energy density (§16 to §18), gave k_B T_obs ∝ g_*e^(−1/4) u^(−1/2) (§19).
4. One constant K was fixed on a 29-row benchmark table (§26 to §31); the source calls the agreement "a consistency result, not independent evidence".
5. On 17 October, a dimensional reading added to this (ChatGPT's round 13r2 and the session's question 3): with only E, ħ and c the one length is ħc/E, so the ball of radius cT_H is the ball of the smallest energy, ħ/T_H. The author accepted it (W-0051).

**What the source does not state.** It does not state how its clues lead to the norm D² = r_R² + (cL)². It does not state why the localization length is proportional to r_R, or what fixes η. It does not state why the selected energies are thermal, why the recoverability rises with energy, or where T_H's value comes from. It does not state the future half of the ball. It does not state whether u is a time or only an order label: the August documents disagree on this. Section 5 gives each one with both ends quoted.

**The msg_864 derivation (section 6).** The derivation of a minimum distance from the wave's non-overlap with itself in the past and future is **"Minimum Collapse Separation in M^{3,1}"** (28 November 2026, unpublished; it sits only in the author's Downloads; recovered here through the MIN-1 run's report and its Lean, `MinimumScale/Geometric.lean`). It is a FLOOR for each profile: an excluded neighbourhood of zero displacement, the same in the past and in the future. It is a common floor only on an UNTRACED class bound (P6). It carries no action and states no frequency. The published **Minimum Collapse Step** (28 November) is a floor r + C|Δt| ≥ (1 − η_max)ħC/E_cap on premises A1 to A7, with the energy cap a premise (A6). It bounds only the mean frequency. In its own words: "It is not a maximum frequency for each component."

---

## 2. Sources read, and how much

| Source | Who wrote it | SHA-256 (first 16) | Read |
|---|---|---|---|
| Brief; COMMON_RULES; PROOF_GATE; PREMISE_RULE; THINGS_THAT_JUST_ARE; THEORY_COMMON 1 to 2a | project | | in full |
| msg_1368, msg_1370, msg_1381, msg_1382, msg_1383, msg_1243, msg_149, msg_864, msg_715, msg_867, msg_868, msg_996, msg_1247 (CW archive) | the author (HINT) | | in full |
| IDEA_HINTS_v0.1.md, section M (lines 695 to 893), section N (timing), the handoff section (lines 1953 to 1994) | compiler (quotations exact) | | those sections |
| CHRIS_WORDS_v0.3.md, W-0034 to W-0056 | the author | | those entries |
| Session transcript 09e0e697 (the 16 to 17 October session), window 2026-10-16T22:00Z to 2026-10-17T13:30Z, extracted by script | the session (management) and the author | | the window, main thread |
| **ORH** `observable_record_horizon_complete_derivation_v2.html` | ChatGPT, August 2026 | 1fdb8360be9291e7 | in full (equations from their LaTeX labels) |
| `02_Cosmology_Observability_First_and_Standard_Replay.html` (22 August) | ChatGPT | c699a76106036304 | in full |
| `EARLY_UNIVERSE_FROM_PROCESS_FULL_THEORETICAL_DOSSIER_V1_...html` (13 August) | ChatGPT | 98675c5619d11dd4 | sections 1 to 58 and 188 to 190 |
| `readme.txt` of the archive | ChatGPT | 512c892ea9e2993f | in full |
| `ledger\cosmology_records_summary.md`; `ledger\calc_2026-10-16_ball_vs_lightcone.md` (geometric-reconstruction) | management, 16 October | 6ccff42df54be52c; 19731fca0fd99e60 | in full |
| `inputs\2026-10-17_prompt13r2_return\ball_calibration_report.md` | ChatGPT, 17 October | 1b4afafd4cbe1991 | in full |
| `charter\01_PROGRAM_STATE.md`, rows D10 to D26 and H-C6, H-C7 | management | | those rows |
| 5 November handoff `RECORDS_BASED_COSMOLOGY_DETAILED_HANDOFF_2026-11-05.md` | an assistant ("not gospel", W-0813) | 83ea205aa3aeecd4 (IDEA_HINTS) | sections 1 to 5.9 and 9.2 to 12 in full; the rest searched |
| S11 `CLOCK_TICKS_DETAILED_SUMMARY_2026-10-28.txt` | ChatGPT | | searched |
| `wp17_paths\AP1_RESULT_FOR_CHRIS_v0.1.md`; AP1 return, searched | management; Codex | | result in full; return searched |
| MIN-1 `README.md` and `reports\sources_found.md` (`LEAN\patterns\reports\quarks\codex_out\MIN-1\minimum-scale\`) | Codex, 30 November | 237a717204035943 | in full |
| `MinimumScale\Geometric.lean` lines 205 to 291 | Codex (Lean) | | those lines |
| Published `Bridge\Minimum-Collapse-Step\Minimum-Collapse-Step.md` (release v2.8.0) | the author's manuscript | 3006f619cdc52041 (matches MIN-1) | lines 1 to 434 |
| `PHYSICS_TICK_SYNC_v0.1\sources\Duration_Floor_Proof.md` and `DURATION_FLOOR_REVIEW_v0.1.md` | ChatGPT; management | 0491165c0a27535e | in full |
| DECISIONS.md rows RL-619 to RL-622, RL-628, RL-636, RL-640 | management | | those rows |
| `doc6\derive\BOUNDARY_DERIVATION.html`, STOP 2 passages | the project | | those passages |
| CODATA 2022, `RevModPhys.97.025002.pdf`, Tables XXXII and XXXIII (pages 025002-44 and -45) | CODATA | b60ec7272ba990a2 | those rows |

---

## 3. Searches ("Searched:" and "Catalog:" for each)

1. Searched: CW (CHRIS_WORDS_v0.3.md) around W-0042 and W-0043, entries W-0034 to W-0056, read in full; found W-0041 "The reply is in the downloads folder" (a ChatGPT reply) and W-0043's zip of ChatGPT discussions. Catalog: searched "records based cosmology observable universe ball granularity infinite at the big bang"; nearest: MSG:137, MSG:151, MEM:big-bang-mirror-cosmology (none holds the August archive).
2. Searched: the session transcript 09e0e697, the 16 to 17 October window, for "cosmolog|differentiat|interdepend|Reading B|big bang"; found the zip `records_based_early_universe_original_documents.zip` (SHA-256 EAAF2ECB…9824C6) and its extraction path, the session's summary, its calculation, and the round 13r2 return. Catalog: searched "the wave function spreads into the past and the future"; nearest: MEM:collapse-affects-everything, AX:PRINCIPLES:C1, OBJ:GRANULARITY:30.
3. Searched: the 5 November handoff's sources S01 to S12 by file name (Glob in `HOME\projects` and `HOME\Desktop`); found only S11 (`physics_port\sources\CLOCK_TICKS_DETAILED_SUMMARY_2026-10-28.*`); S01 to S10 and S12 are ChatGPT library links, not on disk. The handoff itself, searched for "T_H|sqrt|ball|differentiat|spread|wavepacket|record-distance|interdependen": no match except the phrase "geodesic-ball construction"; it does not carry the ball, the spreading or the differentiation. S11 searched: clock ticks only. Catalog: searched "maximum differentiation at the present no differentiation at the edge of the observable universe"; nearest: MEM:big-bang-mirror-cosmology, MSG:318, MSG:133.
4. Searched: October 2026 folders by name (records, cosmology, observable, granular, differentiation, big bang) in `design-engine-round-loop`, `geometric-reconstruction`, `physics-coordination`; found the archive folder, the 13r2 return, later round inputs that only carry the session's summary, and `ledger\granularity_object_2026-10-17.md` (D13 row only). The project's state file `PROJECT_STATE.md` shows no later cosmology round after 17 October. Catalog: searched "record distance D squared equals r squared plus c L squared the observable universe as a ball"; nearest: SETTLED:the-odds-of-the-collapse-follow, MSG:318, MEM:big-bang-mirror-cosmology (the norm is not in the catalog).
5. Searched: the vetting files `plan\QVET_1.md`, `plan\QVET_2.md` for "cosmolog|observable universe|differentiat|spreads|T_H|big bang|records based"; two lines in QVET_1 (FX-5 on the Collapse's domain; an index line), neither about the solution. Catalog: searched "observable universe radius c T_H smallest transition energy hbar over T_H"; nearest: MSG:317, REP GRANULARITY_DEFINITION §3 (quotes W-0051), MEM:observable-universe-by-temperature.
6. Catalog: searched "rapid apparent expansion and cooling of the observable universe from granularity"; nearest: MSG:151, MSG:318, MSG:137.
7. (msg_864) Searched: CW for "interfer", "minimum", "self-interfer", "least action", "smallest distance"; no derivation in the words of 14 October to 7 November; W-0571 (28 October, "In previous discussions we required a minimum clock tick"). Searched the archive for msg_715, msg_864 to msg_868, msg_996, msg_1247; found msg_715 (the minimum-step file, 28 November), msg_867 ("It's in downloads"), msg_868 (the paste of "Minimum Collapse Separation in M^{3,1}"). Catalog: searched "minimum positive action derived from the wave function interfering with itself in the past and future"; nearest: OBJ:GRANULARITY:30, MSG:864, QVET1:SC-b2, and REP MIN-1 README.
8. (msg_864) Catalog: searched "minimum distance in space and time so that the internal spaces of the particle do not interfere with themselves"; nearest: MSG:864, DER:doc6/BOUNDARY_DERIVATION (STOP 2), OBJ:GRANULARITY:30.
9. (msg_864) Catalog: searched "minimum collapse separation in M3,1"; nearest: MSG:72, MSG:868, DER:doc6/BOUNDARY_DERIVATION STOP 2, ROOT-L `MinimumScale.Geometric.literal_separation`.
10. (msg_864) Catalog: searched "the minimum distance bounds the wavelength of every quantum largest energy of a quantum"; nearest: MSG:864, DER:doc6 STOP 2, MSG:318; also MSG:1247.
11. (msg_864) Catalog: searched "least step of the collapse floor (1 - eta) hbar c over E_cap"; nearest: QVET1:FX-2, AX:PRINCIPLES (least passing step), MSG:715. Searched: disk copies of `PHYSICS_Minimum_Collapse_Step_Full_Proof.md` (find in `LEAN`, `projects`, `Desktop`, the session scratchpads): none outside the Downloads folder, which was not opened; the minimum-step manuscript has a copy in the session scratchpad `minstep\dl\` (SHA-256 d116e7e1…, as msg_715 records) and the published copy.
12. (msg_864) Searched: DECISIONS.md rows RL-619 to RL-640 and `PHYSICS_TICK_SYNC_v0.1\`; found the duration-floor proof (8 November) and the π/ω_max route.

---

## 4. Step 2: how the solution worked, step by step, in the source's order

Labels: **HINT** (the author's own words, quoted); **IMPORT** (standard physics, named); **UNTRACED** (an assistant wrote it; here ChatGPT or the session); **DERIVED in the source** (the source derives it by mathematics from its own premises; re-run here); **mathematics** (an identity or arithmetic, re-run here). The sources' "c" is the speed of light (our C). Every equation below is the source's, from its LaTeX labels. Every re-run is in `scripts\source_checks.py`; its output is in Appendix A.

### 4.1 ORH, the August derivation (sections 00 to 53)

**The six clues (§00), as the source states them.** UNTRACED: an assistant's text. The source names no author for them. The author on 17 October (W-0043, HINT): "It was all my idea and I'm amazed how well it worked."
- "CLUE 1 Maximum differentiation at the completed record. The present record sharply partitions alternatives for its selected variable."
- "CLUE 2 Backward loss of simple recoverability. Localized wavepackets spread; information migrates into momentum, phase, internal modes and harder measurements."
- "CLUE 3 All possible histories. Many mathematical paths can map to fewer finite record-equivalence classes backward."
- "CLUE 4 4D record-distance tradeoff. If the temporal share reaches the maximum record distance, no spatial record radius remains."
- "CLUE 5 Heat as visibility selection. Near the boundary, only progressively higher-energy/shorter-wavelength distinctions may remain observable."
- "CLUE 6 Granularity. A mathematical difference counts physically only when a frozen finite record map places it in a different record cell."

| # | ORH § | The step, in the source's words and mathematics | Quantities as the source defines them | Label | From the previous step |
|---|---|---|---|---|---|
| 1 | 02 | 𝓘_sel(A:B∣a) = sup_{T∈𝒯_B} D_TV[p_T(·∣a), p_T(·)]; A ⇝_rec B ∣ a ⟺ Q_B(ω_{B∣a}) ≠ Q_B(ω_B). "This is not a signaling claim." | "a completed record at A" with "selected outcome a"; "B a lawful past subsystem or regional algebra"; T "an admitted record test" | UNTRACED (the source: "draft changes, not ratified authority") | first step |
| 2 | 04 | q_t: R_t → C_t, "a deterministic canonical record-cell map ... frozen"; Q(i) = (I_exact(i), {q_t(R_i(t))}_{t∈𝒯}); i ≡_{𝒯,Δ} j ⟺ Q(i) = Q(j). "This is the mechanism by which a mathematically nonzero conditional difference can cease to count as a distinct physical record. The article therefore never requires the wavefunction itself to become literally identical or vanish." | I_exact exact invariants; R_t a test's outcome space; C_t its cells | UNTRACED (the source's "BB-GRN-4.0") | stated |
| 3 | 05 (CLUE 1) | "A present record says that one outcome was obtained rather than alternatives in the admitted record family. That makes the present slice special as a boundary condition for the selected record variable, not necessarily as a state of minimum uncertainty in every quantum observable." J_rec^(ℛ)(L,E) "can decline toward a boundary only if the lost distinction becomes inaccessible to every lawful test within the frozen finite resource budget or is mapped into the same Granularity record cell." | J_rec^(ℛ)(L,E) "a finite-resource record information" (no formula given) | UNTRACED; the HINT it matches is W-0042: "We have maximum differentiation at the present, and no differentiation at the edge of the observable universe." | no formula given for J_rec |
| 4 | 06 (CLUE 2) | σ(τ) = σ₀√(1 + (τ/t_d)²), t_d = 2mσ₀²/ħ. "The same spreading occurs forward and backward in this time-reversal-symmetric toy model. ... It does not prove total information loss. The missing position information can move into momentum, phase or interference correlations." | σ₀ "present probability width" of "a free minimum-uncertainty Gaussian"; τ time from the present; m the rest energy over c² | IMPORT (a free Gaussian under the Schrödinger equation; the source's own words: "toy model") | stated |
| 5 | 07 | 𝓘_x(τ) = Φ(d / (2σ₀√(1+(τ/t_d)²))) − 1/2; T_x = t_d √((d/(2σ₀Φ⁻¹(1/2+ε)))² − 1); with "m = 1 GeV/c², σ₀ = 1 fm, d = 10 fm, ε = 0.01, the position-channel horizon is about 6.743 × 10⁻²¹ s. This is a narrow operational success." | R = (x > 0) a binary test; d the separation of two branches; ε the frozen toy cell | mathematics on step 4's IMPORT, with ε UNTRACED. Re-run: T_x = 6.74298117276 × 10⁻²¹ s (12 digits shown), agrees | stated |
| 6 | 08 | 𝓘_q = ½√(1 − exp[−d²/(4σ₀²)]), "invariant" under the same free evolution; "For d/σ₀ = 10, this is essentially 1/2 at every lookback. The position channel forgot the distinction; the parent quantum state did not." So "a universal operational horizon requires test-family exhaustion and a migration audit". | as above | IMPORT (unitary evolution keeps the overlap of two states) plus mathematics. Re-run: 0.49999999999652801403 | stated: the spreading alone does not give an edge |
| 7 | 09 (CLUE 3) | K(B,A) = ∫𝒟q e^{iS[q]/ħ}; γ_i ∼_ℛ γ_j ⟺ Q_ℛ(γ_i) = Q_ℛ(γ_j). "Farther backward, the number of mathematical histories compatible with the present can increase while the number of record-distinguishable history classes decreases. At the limiting boundary, "one point" should therefore be read first as "one surviving operational event class," not as a claim that only one ontic trajectory existed." | S[q] the action of a history; Q_ℛ a history's signature | IMPORT (the path integral, with action and measure) plus UNTRACED (the equivalence, and the sentence "can increase ... decreases") | **NOT STATED** why the number of classes decreases backward (section 5, item 1) |
| 8 | 10 (CLUE 4) | **D² = r_R² + (cL)²** (boxed). "Here L is lookback time in the record reconstruction and r_R is the spatial radius that remains distinguishable through the frozen finite record map. This is deliberately not declared to be the parent spacetime metric and it is not the Lorentzian Minkowski interval." "Derivation burden. Shape + Observer + Granularity must eventually derive this norm ... At present it is a hypothesis selected because it captures the distance clue and yields a falsifiable coupled program." | L lookback; r_R distinguishable spatial radius; D the "maximum record distance" | UNTRACED (the source's own word: "hypothesis"). The HINT it matches: W-0043 "Think of the distance calculation ... Think of the cross sectional area of a ball as you go from x=-r to + r and r is the radius." | **NOT STATED** how steps 3 to 7 lead to this norm (section 5, item 2) |
| 9 | 11 | T_H = D/c; u = T_H − L; **r_R(u) = c√(2T_H u − u²)**; "r_R(0) = 0 at the boundary and r_R(T_H) = cT_H = D at the present reference slice." | T_H "the maximum lookback"; u "the time measured forward from the first-record boundary" | DERIVED in the source (algebra on step 8). Re-run (sympy): r_R² − c²(T_H² − L²) = 0 at L = T_H − u | stated |
| 10 | 12 | r_R = c√(2T_H u)[1 − u/(4T_H) + O((u/T_H)²)]; dr_R/du = c(T_H − u)/√(2T_H u − u²), diverging as u^(−1/2); the source: "Solving dr_R/du > c gives, within the normalized interval, u/T_H < 1 − 1/√2 ≈ 0.2929." "This is a change in which spatial alternatives are distinguishable, not a local velocity." | | DERIVED in the source (mathematics), re-run: the root in [0, 1] is 1 − √2/2. The reading after it: UNTRACED | stated |
| 11 | 13 | A_R = 4πr_R² = 4πc²(2T_H u − u²) ≃ 8πc²T_H u. "If finite record capacity is boundary-area-like, the geometry supplies that linear factor instead of inserting an independent tick rate. The area-to-record-capacity identification remains a hypothesis." | A_R the area of the sphere of radius r_R | mathematics (re-run) plus UNTRACED (the capacity identification) | stated |
| 12 | 14 (CLUE 5) | P_rec(E,u); "Near the boundary the proposed sign is ∂P_rec/∂E > 0." f_obs(E,u) = f_prior(E,u)P_rec(E,u) / ∫dE′ f_prior(E′,u)P_rec(E′,u). "As u decreases, low-energy distinctions can merge into the same finite record class sooner than high-energy distinctions. The reconstructed past can consequently look progressively hotter even if the parent universe did not literally cool". | P_rec "the probability that a past distinction of characteristic energy E survives the complete finite-resource record test"; f_prior "whatever parent/prior distribution is actually present" | UNTRACED (the sign is "proposed"); the normalization is mathematics | **NOT STATED** why the sign is positive (section 5, item 3) |
| 13 | 15 | "If the physical record correlation/localization scale is ℓ_rec, the uncertainty principle implies a characteristic momentum uncertainty of order ħ/ℓ_rec. In the ultrarelativistic limit this gives E_rec ~ αħc/ℓ_rec." Then "the Scale-owned map **ℓ_rec = η r_R**." "η is not derived in this article. It is one of the quantities absorbed into the fitted normalization." | ℓ_rec localization scale; α a convention; η "Scale-owned map" | IMPORT (the uncertainty relation, and E = pc in the ultrarelativistic limit) plus UNTRACED (ℓ_rec = η r_R) | **NOT STATED** why a localization length is proportional to r_R, nor η (section 5, item 4) |
| 14 | 16 | "A minimally structured energy-density ansatz takes one characteristic record quantum, E ~ ħc/ℓ_rec, per correlation volume of order ℓ_rec³: **ρ_rec = χħc/ℓ_rec⁴**." "BB-GRN-4.0 does not itself derive this energy density; it is a candidate bridge". | χ "absorbs packing, occupation, record-cell threshold, geometry and order-one conventions" | UNTRACED (the source: "ansatz") | stated as an ansatz |
| 15 | 17 | ρ_th = (π²/30) g_*e(T)(k_BT)⁴/(ħ³c³). | g_*e "the effective energy degrees of freedom" | IMPORT (the energy density of relativistic thermal radiation) | — |
| 16 | 18 | "Equating the candidate record density and the selected relativistic thermal density": χħc/ℓ_rec⁴ = (π²/30)g_*e(k_BT_obs)⁴/(ħ³c³), so k_BT_obs = (30χ/(π²g_*e))^(1/4) ħc/ℓ_rec, and **k_BT_obs(u) = 𝒜 g_*e^(−1/4) ħ/√(2T_H u − u²)**, 𝒜 = (30χ/π²)^(1/4)/η. | T_obs "initially an observable/effective thermal scale" (§42) | DERIVED in the source (algebra on steps 13 to 15), re-run: zero for every u with 0 < u < 2T_H | **NOT STATED** why the selected sector is thermal (section 5, item 5) |
| 17 | 19 | u/T_H ≪ 1: **k_BT_obs ≃ K g_*e^(−1/4) u^(−1/2)**, K = 𝒜ħ/√(2T_H). "The u^(−1/2) exponent follows from the proposed 4D record-distance geometry plus inverse-length quantum localization. The g_*e^(−1/4) exponent follows from relativistic T⁴ energy density. Only the combined normalization K is fitted". | K "the combined normalization" | mathematics (re-run: the ratio tends to 1 as u → 0) | stated |
| 18 | 20 | J₁ ∝ E² (Fisher information of a weak imprint); J_rec ∝ E²N_rec; "If the new record geometry makes N_rec area-like, N_rec ∝ A_R ∝ u"; J_rec ∝ E²u; "A fixed Granularity boundary J_rec = J_* gives E ∝ u^(−1/2), matching the geometric localization result." | N_rec number of sequential records | IMPORT (Fisher information) plus UNTRACED (N_rec ∝ A_R; J_rec = J_*) plus mathematics (re-run) | stated as "cross-route consistency" |
| 19 | 21 | u → 0⁺ ⟹ r_R → 0, ℓ_rec → 0, E_rec → ∞, T_obs → ∞. "This is the precise "near-infinitely hot point object" reconstruction." "Granularity should replace the continuum singular limit with a first finite record cell u_g > 0, giving a very small but finite recordable radius and a very large but finite characteristic observable energy." | u_g "a first finite record cell" | mathematics (the limits) plus UNTRACED (u_g) | stated |
| 20 | 22, 23 | the 13D firewall ("a loss of distinguishability in ordinary x,y,z can be defeated if an admitted internal-mode, phase, momentum, boundary or mixed record remains accessible"); 𝓘_rec^(ℛ) = sup_{T, C(T)≤ℛ} D_TV[...]; "Increasing ℛ is a destructive control". | ℛ "the resource tuple" | UNTRACED | stated |
| 21 | 24 | "If T_H is set illustratively to 13.797 Gyr and the raw record radius is naively treated as an ordinary localization length, the coefficient required by the fit corresponds to 𝒜 ≈ 2.204e+30 or an effective conversion η ∼ 4.538e−31. At u = 1 s, the raw record-radius ansatz gives r_R ≈ 2.798e+17 m, whereas the corresponding fitted physical localization scale is only ℓ_rec ≈ 1.270e−13 m." "This is a huge mapping. It is not an order-one uncertainty. ... If no lawful building-block construction can produce such a map, the mechanism fails." | | mathematics. Re-run (Julian year): 𝒜 = 2.20352261215 × 10³⁰, η = 4.53818805618 × 10⁻³¹, r_R(1 s) = 2.79756390827 × 10¹⁷ m, ℓ_rec(1 s) = 1.26958711149 × 10⁻¹³ m; all agree with the printed digits | **NOT STATED**: where 13.797 Gyr comes from, which year length, and χ. The printed η = 1/𝒜 requires (30χ/π²)^(1/4) = 1. Also, ℓ_rec(u) at small u equals ħc/(K√u), with T_H cancelling (re-run) (section 5, item 6) |
| 22 | 25 | The source's own account of how the pieces came together, line by line: "Closed Bell/Gaussian evolution. Full distinguishability did not decay. This killed the idea that reversible evolution alone creates a total backward horizon." / "Coarse position record. A finite channel horizon appeared. This established that Granularity can terminate an operational channel but forced a migration audit." / "Fixed-Gaussian energy closure. The energy dependence had the wrong sign: higher energy became less recoverable farther back." / "Naive nine-dimensional mode multiplicity. The sign could be flipped, but only by treating mode count as independent influence count. That violated the multipartite/control logic and was rejected." / "Free exponent fit. An exploratory fit preferred an exponent near 0.49. This was retained as a clue, not prediction credit, because the thermal target had already been opened." / "Information accumulation. J ∝ E²u emerged under finite-correlation record accumulation. This identified the missing linear-in-u structure." / "Current synthesis. The 4D record-distance ansatz supplies r_R² ∝ u and an area-like linear opportunity factor while quantum localization supplies E ∝ 1/r_R." | | UNTRACED (the source's narrative) | this is the nearest the source comes to saying HOW: section 5, item 2 |
| 23 | 26 to 31 | K fixed in log space on 29 rows of Lars Husdal, "On Effective Degrees of Freedom in the Early Universe", Galaxies 4, 78 (2016), Table A1: ln K = (1/N)Σ ln[T_i g_*e,i^(1/4) t_i^(1/2)]; **K = 1.554261056 MeV√s**; RMS multiplicative error 1.13 %, largest 4.45 %; free β = 0.253116 with K_β = 1.570518 MeV√s; without g: K₀ = 0.674515 MeV√s, RMS about 37.4 %, largest about 41.1 %; hold-out K_train = 1.549249374 MeV√s, RMS 1.64 %, largest 4.76 %. "Evidence class. The table is a standard statistical-physics/cosmological calculation, not 29 independent direct early-universe measurements." | t_i benchmark times; T_i benchmark temperatures | IMPORT (the benchmark table) plus mathematics. Re-run on the 29 rows as printed in ORH Appendix B: K = 1.55426105558, RMS 0.0113436, largest 0.0444843, β = 0.253116269, K_β = 1.57051815, K₀ = 0.674514660, 0.373650, 0.410674, K_train = 1.54924937, 0.0164304, 0.0475653: all agree | stated. The time t_i of the table is put in the place of the source's u: section 5, item 7 |
| 24 | 32 | The source's own audit, quoted and not compared here: "Because the benchmark time–temperature table was generated within standard cosmology, the percent-level fit cannot discriminate the two interpretations." "What it is not good for. It does not show that record selection is the cause of the observed thermal history." | | UNTRACED (the source's statement) | stated |
| 25 | 33, 43 to 51 | one transformation 𝓞_cosmology = ℛ_record[Ψ_13D, R_now, Q_grn, ℛ_resources]; eight observables; r_obs ~ u^(1/2) "Derived given record norm"; T_obs ~ u^(−1/2) "One normalization fitted"; the other six "OPEN". | | UNTRACED | stated |
| 26 | 34 | P_rec(E,u) = 1/(1 + exp[−ν(ln E − ln E_c(u))]); "The geometric scaling suggests E_c(u) = E₀(u/u₀)^(−1/2)". "The transition sharpness ν must eventually come from a record-cell/test-family calculation rather than another cosmology fit." | ν sharpness; E₀, u₀ reference values | UNTRACED (a candidate family) | stated |
| 27 | 35 | "Only the first two are naturally suggested by the current recordability argument. The third requires either an underlying thermal prior, a derived maximum-entropy mechanism or another explicit theorem." (the three: the energy floor rises; the mean energy rises; the distribution is thermal) | | UNTRACED | stated |
| 28 | 36 | r_min = c√(2T_H u_g − u_g²); E_max ~ (α/η)ħc/r_min; "A phenomenological regularization is T_obs ∝ (u + u_g)^(−1/2)"; u_g "intentionally left unconstrained". | E_max "a finite maximum record-active energy" | mathematics plus UNTRACED | stated |
| 29 | 37, 42 | "Degenerate quantities include the record horizon scale T_H, the record-to-physical length factor η, the occupancy coefficient χ, the precise record threshold, the localization convention and the first finite record interval." "the maximum observable lookback T_H is an operational record depth, not automatically the age of the parent universe." | | UNTRACED | stated |
| 30 | 52 | The chain, as the source closes it: D² = r_R² + (cL)²; u = T_H − L ⟹ r_R = c√(2T_H u − u²) ≃ c√(2T_H u); ℓ_rec = η r_R, E_rec ~ ħc/ℓ_rec; ρ_rec ~ ħc/ℓ_rec⁴, k_BT_obs ∝ g_*e^(−1/4)u^(−1/2). "these are observable-record relations." | | the chain of steps 8 to 17 | — |
| 31 | 53 | Identities: r_R² = c²(T_H² − L²) = c²(2T_H u − u²); H_R = (T_H − u)/(u(2T_H − u)); r_R = c√(2T_H u)(1 − u/(4T_H) − u²/(32T_H²) + O((u/T_H)³)). | H_R the logarithmic rate of r_R | mathematics, re-run: all three hold | — |

### 4.2 The two other August documents (what they add)

- **The dossier of 13 August** (UNTRACED throughout). §32: "R_obs(u) ∝ √u", "a frozen candidate early-regime target ... not yet derived from the repaired Dynamics" (the radicals are in the MathML; the plain-text copy drops them). §33: "T_obs(u) ∝ 1/√u". "If both laws arise from the same parent packet, their product is constant over the regime of validity." §34, "Why u is not time": "The parameter u is introduced only as an order/history label. A square-root law in u does not yet imply a square-root law in seconds." §37: nested domains, O(u) ⊆ O(v) for u earlier than v, "a cosmological theorem/hypothesis". §3: "the dossier is silent before B₀". §188: "Physical cosmology: OPEN."
- **The orientation of 22 August** (UNTRACED). "Record(e)=Distinguishable(e) AND Persistent(e) AND RefinementStable(e) AND GlueCompatible(e)"; "tau_R(now)=sup{Delta_tau(e,now): e belongs to a stable reconstructible record chain}"; "Omega_R(tau)={x in G : exists lawful record path x -> observer within history depth tau}". It names the open gap "A Shape-native numerical law for Omega_R(tau) that does not import FLRW."

### 4.3 The 16 to 17 October session (what happened when the author's words met the source)

Times are UTC as CW gives them; Pacific time is seven hours earlier. "Management" is the Claude session of that evening. Its text is UNTRACED.

| # | Time (UTC) | Step | Label |
|---|---|---|---|
| O1 | 17 Oct 00:41 | The author (W-0042): "A is correct. We have a better explanation of records in the cosmology section. I'm amazed that it worked actually. It might be useful to understand how we used granularity and records to explain the rapid expansion and cooling of the universe. Interdependene is also interesting. We have maximum differentiation at the present, and no differentiation at the edge of the observable universe." | HINT |
| O2 | 00:44 | Management could not find the section ("I couldn't find the cosmology explanation you mean") and wrote its own reading first, marked "my extrapolation, not your result". | UNTRACED |
| O3 | 00:51 | The author (W-0043) (in full): "You should look at the 26D wave function and notice how it exists in all places in time. Then, imagine how collapsing one wave function effects every single particle in the entire universe in the present, past and future. This is incredible because an observation now effects both the past and present. / it also means that granularity increases in the past and present. The time of the big bang conincides with the time when granularity essentially reaches infinite. Then, we can measure on point. Think of the distance calculation and you can see that as we measure things slightly more resent, we can measure a larger area, and also measure cooler particles. Think of the cross sectional area of a ball as you go from x=-r to + r and r is the radius. / That's my quick explanation. It was all my idea and I'm amazed how well it worked. I'm attaching some  info from a few chatGPT discussions." | HINT |
| O4 | 00:53 | Management's summary (`ledger\cosmology_records_summary.md`): "Your quick explanation maps onto them exactly"; the ball r_R = c√(T_H² − L²); "That's your "granularity reaches infinity, then we can measure one point"." | UNTRACED |
| O5 | 00:56 | The author (W-0044): "1. No, I mean all objects have a non zero wave function in all M3,1 locations in the the observable universe. When you observe an object, yo collapse the wave function. So this observation LITERLY effects every single particle in the observable universe in the present, paste and future. I think it's an incredble mathemetical explanation of how we are all one, but also separate." (Management's check of it used Hegerfeldt's theorem and Reeh–Schlieder: IMPORT, management's.) | HINT; the check IMPORT |
| O6 | 00:59 | The author (W-0045): "yes. It also has a non zero for the the universe that is not in the observable universe, but I don't think it matters because of granularity. So, we can probably ignore that part of the interdependence." | HINT |
| O7 | 01:00 | The author (W-0046): "2. I think the ball is correct, but I think we also have a light cone. ... Run the calculations. My thoughts can never be taken as dogma. They need verification" | HINT |
| O8 | 01:04 | Management's calculation (`calc_2026-10-16_ball_vs_lightcone.md`), with C = 1 and T_H = 1. The circle r_R meets r = 1 − u at u* = 1 − 1/√2, where dr_R/du = 1. And r_R² − u² = 2u(1 − u) ≥ 0. Re-run in general units: r_R(u*) − c(T_H − u*) = 0, dr_R/du at u* equals c, and r_R² − (cu)² = 2c²u(T_H − u). (Its item 4, a comparison with a textbook cosmology, is not reproduced here, as the brief says.) | mathematics; the readings UNTRACED |
| O9 | 01:13 | The author (W-0047): "1. We have no idea what is outside of the ball. The ball is the observable universe. 2. yes. 3. Yes, that's correct. Eventually, it's impossible for their to be a big enough energy transition to be observable. #3 is in important clarification. Otherwise, the observable universe would be inifinte, but energy transitions are finite, which puts an upper size limit on the ball. It's also important to realize/remember that there is a ball (observable universe)for each energy transition size." Item 1 answered management's question on "The other half of the ball", the future side. | HINT |
| O10 | 01:14 | Management: "In the August paper the ball's size, T_H = 13.8 Gyr, is put in by hand." Two readings, both UNTRACED. Reading A: one ball, each energy reaching a different depth. Reading B: "each energy has its own ball, with its own size". | UNTRACED |
| O11 | 02:31 | The author (W-0048): "Which feels like the most elegant and born out of observations. Remember, everything flows from geometry. ... We can fix/calibrate the formulas by fixing them." (He quotes management's Reading B sentence below his words.) | HINT |
| O12 | 12:01 | ChatGPT's round 13r2 return, `ball_calibration_report.md`. b(E) = αħ/(ηE), u_E = T_H − √(T_H² − b(E)²), L_max(E) = √(T_H² − b(E)²) (re-run, agrees). The thermal proxy is u_Θ = T_H − √[T_H² − 2T_H K²/(√g_* Θ²)] (re-run, agrees). The report says: "With only E, ℏ and c, dimensional analysis supplies a length proportional to ℏc/E, not the requested growing horizon." And: "Increasing T_H by a factor a while decreasing η by √a leaves K unchanged". From R7: "a finite coordinate cutoff is not a single total record cell" (B32). | UNTRACED; algebra re-run |
| O13 | 12:03 | Management's question 3: "If the ball has that size, the observable universe (radius cT_H) corresponds to the *smallest* possible transition energy, ħ/T_H ≈ 10⁻³³ eV, not the largest." | UNTRACED (dimensional analysis) |
| O14 | 12:10 | The author (W-0051): "3. If that's what the data is telling us, then  trust the data. I'm happy to accept that the observable universe (radius cT_H) corresponds to the smallest possible transition energy, ħ/T_H ≈ 10⁻³³ eV, not the largest." | HINT |
| O15 | 12:10 | Management recorded D13: "The record ball for transition energy E has a size set by ħc/E. ... Status: dimensional analysis, not yet data." With T_H = 13.797 Gyr (Julian year), ħ/T_H = 1.5117401096 × 10⁻³³ eV, 11 digits shown (re-run, Appendix A, E5). | UNTRACED |

So, of "they all came together, and codex solved it" (msg_1381): the solution was ChatGPT's of August (ORH). On 16 to 17 October the session matched the author's words to it. ChatGPT's round of 17 October then gave the forms of the energy dependence and the ħc/E reading, which the author accepted in W-0051. The ball's size, T_H, was not derived in any of them (O10, O12, ORH §37).

### 4.4 The pieces of msg_1381 and msg_1382, beside the place each stands in the source

| The author's words of 5 December | Where it stands in the recovered sources (quoted) |
|---|---|
| The author (msg_1381): "every particle has an overlap with every other particle within the causal boundary (this includes in the past and future)" | W-0044 and W-0045 (17 October, above); ORH §04: "The article therefore never requires the wavefunction itself to become literally identical or vanish." |
| The author (msg_1381): "The wave function spreads out in the past and future." | ORH §06: "The same spreading occurs forward and backward in this time-reversal-symmetric toy model." |
| The author (msg_1381): "the limit of the causual boundary is where the size of mass is so small that the unvertainy in the position is the size of the observable universe ... This might be where planks constant comes in." | ORH §15 (E_rec ~ αħc/ℓ_rec); round 13r2 (O12: "a length proportional to ℏc/E"); O13 and W-0051 (radius cT_H ↔ ħ/T_H). |
| The author (msg_1381): "Granularity is smallest at the persent, and grows in the past and future." | The author (W-0043): "granularity increases in the past and present"; ORH §21 (r_R → 0, E_rec → ∞ at the edge); management's H-C3 (UNTRACED): "Resolving a distinction farther back needs a more energetic transition". The future side: section 5, item 8. |
| The author (msg_1381): "there is maximum differentiation in the present and in some point in the past and future, we all become one." | W-0042; ORH CLUE 1; ORH §00: "At the maximum operational lookback, the recoverable past can approach one record-equivalence class." The future side: section 5, item 8. |
| The author (msg_1382): "a particle takes all possible paths ... the particle does actually exist in all places in the causal boundary" | ORH §09 (CLUE 3): K(B,A) = ∫𝒟q e^{iS[q]/ħ} and the classes of histories. |

---

## 5. What the source does not state (each with both ends quoted)

1. **Why fewer classes of histories survive farther back.** The first end, ORH §09: "Many mathematical paths can map to fewer finite record-equivalence classes backward." The other end, the same section: "Farther backward, the number of mathematical histories compatible with the present can increase while the number of record-distinguishable history classes decreases." The step between them is not stated. "can" is the source's word.
2. **How the clues lead to the norm D² = r_R² + (cL)².** The first end, ORH §06 (the spreading, the only quantitative clue before the norm): "The same spreading occurs forward and backward in this time-reversal-symmetric toy model." And §08: "The position channel forgot the distinction; the parent quantum state did not." The other end, §10: "At present it is a hypothesis selected because it captures the distance clue and yields a falsifiable coupled program." The source's own account between them is §25: "Current synthesis. The 4D record-distance ansatz supplies r_R² ∝ u and an area-like linear opportunity factor". The same section: "the thermal target had already been opened." The spreading σ(τ) of §06 is not used in any step after §08.
3. **Why the recoverability rises with energy.** The first end, ORH §14: "Near the boundary the proposed sign is ∂P_rec/∂E > 0." The other end, §25: "Fixed-Gaussian energy closure. The energy dependence had the wrong sign: higher energy became less recoverable farther back." §38 lists "Energy-sign failure" among the ways the idea can fail.
4. **Why the localization length is η times r_R, and what fixes η.** The first end, §15: "The raw record-space radius is not yet known to be an ordinary physical length. Therefore introduce the Scale-owned map ℓ_rec = η r_R." The other end, §24: "the defensible interpretation is therefore that r_R is an abstract operational record coordinate and η is a nontrivial Scale/Observer map that remains to be derived."
5. **Why the selected energies are thermal.** The first end, §17: "if the record-density ansatz is equated to a thermal selected sector, T must scale as g_*e^(−1/4)". The other end, §35: "The third requires either an underlying thermal prior, a derived maximum-entropy mechanism or another explicit theorem. Until then, T_obs should be read as an effective thermal scale".
6. **Where T_H's value comes from.** The first end, §11: "Define the maximum lookback T_H = D/c". The other end, §24: "If T_H is set illustratively to 13.797 Gyr". The source states no origin for 13.797 Gyr. It also does not state the length of a year (both give its printed digits) or χ (the printed η requires χ = π²/30). On 17 October (O10): "the ball's size, T_H = 13.8 Gyr, is put in by hand."
7. **Whether u is a time.** The first end, ORH §11: "the time measured forward from the first-record boundary: u = T_H − L", and §26: "k_BT_i = K g_*e,i^(−1/4) t_i^(−1/2)", with the table's times t_i in the place of u. The other end, the dossier §34: "The parameter u is introduced only as an order/history label. A square-root law in u does not yet imply a square-root law in seconds." The archive's readme: "Do not silently identify u across documents".
8. **The future half of the ball.** The first end, ORH §11: L is "lookback time", and r_R is defined for 0 ≤ L ≤ T_H only. W-0043 speaks of "the cross sectional area of a ball as you go from x=-r to + r". The other end, W-0047: "We have no idea what is outside of the ball. The ball is the observable universe." Then msg_149 (18 November): "See what the math says about the future, The ball shows how far we can see into the past, and the amount we can see at each time in the past." No source on file states the future half. The one time-symmetric statement is §06's toy spreading.
9. **The size of each energy's ball (the author's W-0047, "a ball ... for each energy transition size").** The first end, ChatGPT 13r2: "Reading B additionally needs the map E/resources→D(E), or equivalently E→T_H(E)." The other end, management's D13: "Status: dimensional analysis, not yet data."

---

## 6. The addition: the derivation msg_864 refers to

The author (msg_864, 30 November 2026, HINT): "We chose a minimum positive action before, and this twas derived from the wave function interferring with itself in thre past and future. We needed a minimum distance in space and time so that the internal spaces of the particle didn't interfere with themselves. Codex can find the derivation and we can convert it into lean." Same message: "Whatever the vibrations is our "minimum size". Everything else is based on that. It's also based on the planks constant." The next morning, msg_865 (quoted by MIN-1): "we need a standing wave in all internal dimensions, and it can't interfere with itself in the past and future."

What is on file (no earlier derivation from October or before was found: the CW words of 14 October to 7 November hold no such derivation; search 7):

### 6.1 "Minimum Collapse Separation in M^{3,1}": the derivation msg_864 describes

The author's paste (msg_868, 30 November): "It compares the same particle's previous wave configuration with its proposed next configuration, using a profile across space and time. Requiring nonoverlap yields: ΔX^A K_AB ΔX^B ≥ 2. This excludes a neighborhood around the previous configuration, including purely temporal displacement. The document labels this a conditional geometric proof". The file is `PHYSICS_Minimum_Collapse_Step_Full_Proof.md`, 28 November 2026, v1.0, unpublished, SHA-256 `9875235ab8e9c032…`. It is only in Downloads (msg_867: "It's in downloads"), which was not opened. It is recovered here from MIN-1 (`sources_found.md` and `README.md`), from the Lean `MinimumScale/Geometric.lean`, and from the paste.

**Exact statement (MIN-1 README, "PROVED ON P1–P3", "P4", "P4b", "P5–P6").** Let f ≥ 0 be a normalized H¹(ℝ⁴) comparison profile, f_a(X) = f(X − a), B(a) = ∫ f f_a and K_ij = ∫ ∂_i f ∂_j f. Then
- 2[1 − B(a)] = ‖f − f_a‖₂² ≤ Σ a_i a_j K_ij (Lean `geometric_bound`);
- literal nonoverlap, B(a) = 0, gives aᵀKa ≥ 2 (`literal_separation`); B(a) ≤ η < 1 gives aᵀKa ≥ 2(1 − η) (`excluded`), and an open neighbourhood of zero is excluded (`excluded_near_zero`);
- B(−a) = B(a) (`overlap_neg`): the same in the past and the future direction;
- a pure fourth-coordinate shift gives c²Δt²K₄₄ ≥ 2(1 − η) "for either time direction" (`axis_separation`);
- with a positive ruler d_h(a)² = aᵀha and one common Λ with K_f ≼ Λ²h and η_f ≤ η_max < 1 over the class: d_h(a) ≥ √(2(1 − η_max))/Λ > 0 (`ruler_floor`); on a nonempty closed set of passing placements the least distance is attained (`attained_on_closed_set`).

**Its premises, each with its label (MIN-1, sources_found.md).** P1: "Common affine four real coordinates, fourth coordinate ct, common translation-invariant Lebesgue measure." UNTRACED as a physical registration. P2: "One nonnegative, normalized real H¹(ℝ⁴) comparison profile". UNTRACED (and it is a continuum premise). P3: "Candidate f_a(X)=f(X−a) with fixed shape and internal pattern." UNTRACED. P4: "Each permissible candidate has B(a)=∫ff_a=0." UNTRACED; MIN-1: "The manuscript's attribution to the user does not trace this integral to his words." P4b: optional B(a) ≤ η. UNTRACED. P5: a positive comparison ruler. UNTRACED. P6: "One common Λ>0 with K_f≼Λ²h, and η_f≤η_max<1, throughout the class." UNTRACED. P7: "Some candidate satisfies every physical condition." UNTRACED. The mathematics from P1 to P6 is DERIVED (Lean, built, three standard axioms only, per MIN-1).

**FLOOR or UNIT.** A FLOOR, of a limited kind. For each profile it excludes an ellipsoid of displacements around zero, in space and in time, the same into the past and into the future. A common least length or time for every profile holds only on P6, which is UNTRACED. MIN-1 again: "Compact widths can shrink across the class", and "Under the four-dimensional dilation of §6.2 the normalization persists and the step shrinks inversely with the dilation." It carries no action and no unit. MIN-1: "The geometric overlap proof contains no action unit at all."

**A largest frequency.** It states none. Its K is the profile's squared-gradient tensor. MIN-1 records that the later proof "replaces its squared-gradient estimate with an estimate on the first positive frequency moment". No step on file takes the separation to a bound on the frequency of every quantum.

### 6.2 "Minimum Collapse Step in an Accessible Region": the published proof that cites it

Published, release v2.8.0, `Bridge/Minimum-Collapse-Step/Minimum-Collapse-Step.md`, 28 November 2026, v1.0. It cites the separation proof as "Earlier full geometric separation proof (not published)".

**Exact statement.** Theorem (26): "Suppose every transition in 𝒞(D,I) satisfies A1–A7 in the same comparison conventions. Then every accepted candidate has d₊(a) ≥ (1−η_max)ħc/E_D^cap > 0", with d₊(a) = r + c|Δt|. Also (29): d₂ ≥ (1−η_max)ħc/(√2 E_D^cap). Pure time, (32): |Δt| ≥ (1−η)Q/E ≥ (1−η_max)ħ/E_D^cap. Pure space, (33): r ≥ (1−η_max)ħc/E_D^cap, under A5.

**Premises, the source's register with MIN-1's labels.**

| Premise | Statement (source) | Label |
|---|---|---|
| A1 | Q = Σ‖b_j‖² = nħ, n ≥ 1 | conditional: DERIVED on C-LIFT and C-DOMAIN (UNTRACED), with CAL (IMPORT) for the unit |
| A2 | E = Σω_j‖b_j‖², ω_j ≥ 0, finite | DERIVED on each named free positive-frequency family; UNTRACED for an interacting whole |
| A3 | b_j(a) = b_j exp[i(k_j·Δx − ω_jΔt)] | UNTRACED in general |
| A4 | every accepted candidate has ‖A(a)‖ ≤ η < 1 | UNTRACED (a "proposed separation condition") |
| A5 | ‖k_j‖ ≤ ω_j/c | UNTRACED in general |
| A6 | 0 < E ≤ E_D^cap < ∞ on the same positive phase-governing energy | UNTRACED |
| A7 | η ≤ η_max < 1 on the class | UNTRACED; DERIVED with η_max = 0 for literal disjointness |
| A8 | some candidate exists | UNTRACED; not needed for the bound |

**FLOOR or UNIT.** A FLOOR: a lower bound on every accepted step in the declared class, in space, in time and mixed, on A1 to A7. Its size is set by the premise A6 (E_cap) and by Planck's constant through A1. The source limits it: "It does not establish equal steps, an integer coordinate lattice, a common cosmic clock, or an attained global minimum over all possible profiles."

**A largest frequency.** It gives none. It bounds the mean only, (11): ω̄ = E/Q ≤ E/ħ ≤ E_D^cap/ħ, "This is an upper bound on the **mean** positive frequency. It is not a maximum frequency for each component." §5.9: "Even a fixed bounded wave domain can have unbounded mode numbers." The direction is the cap (premise) to the floor (result), not the floor to a cap. This is the step Document 6's STOP 2 finds missing: "that the minimum distance in space and time ... bounds the wavelength of every quantum".

### 6.3 The duration-floor proof of 8 November, and the π/ω_max route

`PHYSICS_TICK_SYNC_v0.1\sources\Duration_Floor_Proof.md` (ChatGPT, "Prepared for Chris Bergstrom · November 8, 2026"). **Statement**: "If every completed elementary transition requires physical propagation over a distance of at least one common positive length, and that propagation cannot exceed the speed of light, then every such transition has a common positive duration floor: Δt ≥ τ_min := ℓ_min/c > 0." Premise 1, the uniform least traversal ℓ_min > 0, is UNTRACED as stated. The author's grain of positions is W-0077 (HINT): "The allowable positions on the space is quantisized (and has a grain)." It was identified with ℓ_min by his pick of management's option, RL-640: "Yes, the grain is the crossing (Recommended)". Premise 2, v ≤ c, is OBSERVED. The proof itself is mathematics: "0<ℓ_min ≤ L = ∫v dt ≤ c(t₁−t₀)". **FLOOR or UNIT**: a FLOOR for time, derived from a floor for length that is a premise. **A largest frequency**: none in the proof. Beside it on file (RL-621, RL-622, management): "with a highest admitted frequency omega_max, the wave's own motion between collapses is fixed by its values pi/omega_max apart (the sampling theorem)". "Every route tried gives a scale, not a floor". There ω_max is the input, not the output (IMPORT: the sampling theorem).

### 6.4 msg_864's "minimum size" and "minimum positive action"

- **"Whatever the vibrations is our "minimum size""**: a UNIT, a reference length. The registry, entry 3.3: "One registered vibration: the size, "what small is"", "the author's anchor (msg_864); not yet registered". MIN-1, Units: "Taking the vibration's size as the reference makes L₀=size, T₀=size/C, E₀=ħC/size. This fixes a unit system."
- **The minimum positive action**: a floor on action, not on length. It comes from a wave closing on itself after a trip (TRIP-1; the standing-wave axiom; C-LIFT and C-DOMAIN): "The positive closing spectrum has least element s_*", set to ħ by CAL (the 7 November Planck anchor). MIN-1 STOPPED at the link the msg_864 sentence names: "STOPPED AT the physical implication from past/future overlap to a complete primitive positive-action cycle. The archived geometric proof contains no action in its comparison norm." That is its gap G6, "Action from past/future overlap alone".

**The three things asked, together.** (1) The minimum distance in space and time from the wave's non-overlap with itself in the past and future (6.1) is a FLOOR for each profile. It is a common floor only on P6 (UNTRACED). msg_864's "minimum size" (6.4) is a UNIT. (2) The exact statements and premises are above, labelled. (3) None of the derivations on file gives a largest frequency. The published step bounds the mean frequency by E_cap/ħ, with E_cap a premise. The separation proof states no frequency. The step "the minimum distance bounds the wavelength of every quantum" (Document 6, STOP 2) is in none of them.

---

## 7. Step 3: what the paths anchor contributes

The anchor (msg_75, the author: "It's not going to be derived. Instead, it will be anchored on observations and it can be used to help contruct Geometry, Granularity and Collapse.") is AP1, checked 13 November (`wp17_paths\AP1_RESULT_FOR_CHRIS_v0.1.md`).

- **To CLUE 3 (ORH §09), it contributes the anchored part only.** "Every opened route adds a number with a size and a phase, and the numbers are summed". Also "the odds come from pairs of routes only". It does not carry what ORH writes: "paths beyond the routes that an experiment opens, an action, a way of counting the paths, an infinite sum" (AP1: "What they do not carry"). So ORH's ∫𝒟q e^{iS[q]/ħ} stays an IMPORT. What one path adds needs "a clock counted along each path" (PAP1-8, UNTRACED). The classes of histories of §09 are ORH's own definition (UNTRACED), and AP1 does not touch them.
- **To CLUE 2 (the spreading, ORH §06), it contributes no kernel.** AP1: "The wave in M3,1 — Not built: nothing on file supplies the rule that carries the wave from one place and time to another. "A forward kernel does not determine a backward kernel."" The time-symmetric spreading of §06 rests on its IMPORT alone. PAP1-17, "The contribution of the paths into the future is a fixed positive multiple of the mirror image of the contribution from the past", is UNTRACED and on the law list.
- **To msg_1382** ("the particle does actually exist in all places in the causal boundary"): AP1's freezing reading F7, the author's model, keeps the wave nonzero everywhere after a collapse ("Your model (F7) keeps the wave nonzero"). That rests on UNTRACED premises. It matches W-0044, and it decides nothing.
- **To steps 8 to 23 (the norm, the bridge, the density, the temperature law, K): nothing.**

---

## 8. Step 4: the sample calculation

> ### TOY CALCULATION (not load bearing)
>
> This is a toy calculation, asked for by the author (msg_1381: "The wave function spreads out in the past and future. ... it's probably worth doing a sample calculation so we can see it."). It is not load bearing and carries no result. No sentence elsewhere cites it as a reason. The author (msg_1399): "Remember that the universe is granular. The math will break if we try to do this over a consinious universe." This toy IS a continuum calculation. Every place it assumes a continuum is listed below.
>
> **The setup.** One wave is narrowest at τ = 0, the moment of the present collapse; that shape is a choice of the toy. The shape a collapse leaves is not fixed on file (AP1, readings F1 to F7). The wave is carried into the future (τ > 0) and into the past (τ < 0), between collapses, by one kernel.
>
> **The kernel, IMPORT, exactly.** Free evolution of a scalar wave in momentum space, ψ(p, τ) = ψ(p, 0) exp(−iE(p)τ/ħ), with E(p) = √(C²|p|² + E₀²). E₀ is the rest energy; E₀ = 0 for a quantum of light, with spin and polarization left out. Position is read as x = iħ∇_p. For E₀ > 0 this is the positive-energy free Klein–Gordon evolution with the Newton–Wigner position. For E₀ = 0 it is the positive-frequency part of the free scalar wave equation. For τ < 0 the toy runs the same import's inverse; nothing on file fixes the backward kernel (AP1: "A forward kernel does not determine a backward kernel."). Beside it, for the particle with rest energy: the source's own form, the free Schrödinger kernel (ORH §06), σ(τ) = σ₀√(1 + (τ/t_d)²), t_d = 2mσ₀²/ħ, with m = E₀/C².
>
> **Mathematics on the import.** [x_j, E(p)] = iħ ∂E/∂p_j gives x_j(τ) = x_j(0) + v_j(p)τ, with v = C²p/E(p), exactly. The initial state is a real Gaussian in momentum, centred at p₀, of width s_p = ħ/(2σ₀) on each axis; in position, a narrowest Gaussian of width σ₀ at x = 0. For it, ⟨x_j⟩(0) = 0 and the symmetrized cross term is 0. So, for every real τ, **σ_j(τ)² = σ₀² + τ² Var(v_j)**, and **σ_j(−τ) = σ_j(τ)**: the spread grows the same way into the past and into the future. This is the import's time symmetry; the author's msg_1243 on free motion reads: "They just are. Time symmetry I suppose."
>
> **Where a continuum is assumed (msg_1399), every place.**
> - K1: positions x and momenta p take every real value (x = iħ∇_p needs a continuous p).
> - K2: τ is a continuous real variable, and the kernel acts at every real τ. There is no least step, where registry 2.2's least step and the Minimum Collapse Step put one.
> - K3: the Gaussian momentum distribution has unbounded support, so the wave carries arbitrarily high momenta and frequencies. There is no top frequency and no largest energy of a quantum, E_cap.
> - K4: σ₀ may be any positive real. There is no least length.
> - K5: every average is an integral over all of momentum space, a continuous infinite sum of modes.
> - K6: the variance identity uses derivatives in a continuous p.
>
> Granularity enters nowhere in this toy. It shows the form of the spreading under the import, and nothing about our universe.
>
> **Plain numbers, each a choice of the toy, exact as chosen.** σ₀ = 1 micrometre. A quantum of light of energy 2 eV, moving along z. A particle with rest energy: the electron, at rest on average.
>
> **Constants, read at the source** (CODATA 2022, Rev. Mod. Phys. 97, 025002 (2025)):
> - Table XXXII: "Speed of light in vacuum c 299 792 458 m s-1 Exact"; "Planck constant h 6.626 070 15 × 10-34 J Hz-1 Exact", with ħ = h/(2π) exact by definition, carried to 50 digits; "Elementary charge e 1.602 176 634 × 10-19 C Exact", so 1 eV is exact.
> - Table XXXIII, page 025002-45: the electron's "energy equivalent ... 0.510 998 950 69(16) MeV 3.1 × 10-10".
>
> All arithmetic is at 50 significant digits (mpmath). Values are shown below to 12 significant digits; the full values are stored in `scripts\toy_spread_results.json`.
>
> **(1) A particle with rest energy: the electron.** C s_p/E₀ = 1.93079633718 × 10⁻⁷.
> - Exact under the import: τ_d := σ₀/√Var(v_x) = 1.72759854975 × 10⁻⁸ s, standard uncertainty 5.41 × 10⁻¹⁸ s (from E₀'s).
> - The source's Schrödinger form: t_d = 1.72759854975 × 10⁻⁸ s, the same; the relative difference (τ_d − t_d)/t_d is 9.31994 × 10⁻¹⁴.
>
> | τ | σ(τ), m (exact under the import) | σ(τ)/σ₀ |
> |---|---|---|
> | −1 s | 57.8838179821 | 5.78838 × 10⁷ |
> | −1 µs | 5.78924553305 × 10⁻⁵ | 57.8925 |
> | −1 ns | 1.00167386728 × 10⁻⁶ | 1.00167 |
> | −1 ps | 1.00000000168 × 10⁻⁶ | 1.00000 |
> | 0 | 1.0 × 10⁻⁶ | 1 |
> | +1 ps | 1.00000000168 × 10⁻⁶ | 1.00000 |
> | +1 ns | 1.00167386728 × 10⁻⁶ | 1.00167 |
> | +1 µs | 5.78924553305 × 10⁻⁵ | 57.8925 |
> | +1 s | 57.8838179821 | 5.78838 × 10⁷ |
>
> The largest |σ(τ) − σ(−τ)| over the table is 0.
>
> **(2) A quantum of light, 2 eV.** p₀/s_p = 20.2709228646; the mean speed along z is 299 062 876.756 m/s.
> - Across the motion: τ_⊥ := σ₀/√Var(v_x) = 6.76991498631 × 10⁻¹⁴ s.
> - Along the motion: τ_∥ := σ₀/√Var(v_z) = 1.36730128166 × 10⁻¹² s.
> - For comparison, the massive form with E/C² in the place of the rest energy over C², 2Eσ₀²/(ħC²), is 6.76165204417 × 10⁻¹⁴ s.
>
> | τ | σ across the motion, m | σ along the motion, m |
> |---|---|---|
> | −1 s | 14 771 234.233 | 731 367.704697 |
> | −1 µs | 14.771234233 | 0.731367704698 |
> | −1 ns | 0.0147712342668 | 7.31368388348 × 10⁻⁴ |
> | −1 ps | 1.48050451119 × 10⁻⁵ | 1.23891029517 × 10⁻⁶ |
> | 0 | 1.0 × 10⁻⁶ | 1.0 × 10⁻⁶ |
> | +1 ps | 1.48050451119 × 10⁻⁵ | 1.23891029517 × 10⁻⁶ |
> | +1 ns | 0.0147712342668 | 7.31368388348 × 10⁻⁴ |
> | +1 µs | 14.771234233 | 0.731367704698 |
> | +1 s | 14 771 234.233 | 731 367.704697 |
>
> The largest |σ(τ) − σ(−τ)| over the table is 0. A cross-check of ⟨p_⊥²/p²⟩ by direct 2D quadrature gives 0.00485536808970427, the same as the closed form to 15 digits.
>
> **What the toy shows, under its import and its continuum.**
> - The spread is least at the present and grows with |τ| the same way into the past and into the future, as √(σ₀² + τ²Var(v)), and linearly in |τ| once |τ| is well past τ_d.
> - For the electron, τ_d is set by its rest energy, 2E₀σ₀²/(ħC²).
> - For light, the spread across the motion has the same time scale with the quantum's energy E in place of E₀, up to the relative difference shown.
> - The ratio τ_⊥(light 2 eV)/τ_d(electron) is 3.91868526822 × 10⁻⁶, against E/E₀ = 3.91390236183 × 10⁻⁶.
>
> The script and its output are printed in full in Appendix B. The import is not on any law list as a law of the theory; it stays inside this box.

---

## 9. Premise table (this report)

| Premise | Where used | Label |
|---|---|---|
| The archive files are the August documents the author meant by "the cosmology section" | sections 1, 4 | Recovered from the session transcript (O1 to O4) and the author's W-0043 (HINT); the archive's readme (UNTRACED) says "the recovered original files, preserved byte for byte" |
| ORH steps 1 to 31 | section 4.1 | each labelled in its row |
| The 16 to 17 October steps O1 to O15 | section 4.3 | each labelled in its row |
| The separation proof's content, read through MIN-1 and the Lean (the file itself not opened) | 6.1 | MIN-1's report (Codex, UNTRACED as a report; its Lean DERIVED) and msg_868 (HINT, the author's paste) |
| The free relativistic scalar evolution, the Newton–Wigner position, the Schrödinger kernel | 8 | IMPORT, inside the toy box only |
| σ₀ = 1 µm, E = 2 eV, the electron, the Gaussian state | 8 | choices of the toy |
| c, h, e exact; m_e c² = 0.510 998 950 69(16) MeV | 8; Appendix A | DEFINITION (SI) and OBSERVED (CODATA 2022, Tables XXXII, XXXIII) |

## 10. Law list (every law met; none adopted here)

| Law, as the source states it | Source | Label | What rests on it | Status |
|---|---|---|---|---|
| D² = r_R² + (cL)², positive definite | ORH §10 | UNTRACED ("hypothesis") | steps 9 to 31 | red flag, to the author's law list |
| ℓ_rec = η r_R | ORH §15 | UNTRACED | steps 16 to 23 | red flag |
| E_rec ~ αħc/ℓ_rec | ORH §15 | IMPORT (uncertainty relation; E = pc) | steps 16 to 23 | red flag |
| ρ_rec = χħc/ℓ_rec⁴ | ORH §16 | UNTRACED ("ansatz") | steps 16, 17 | red flag |
| ρ_th = (π²/30)g_*e(k_BT)⁴/(ħ³c³) | ORH §17 | IMPORT | steps 16, 17 | red flag |
| ∂P_rec/∂E > 0 near the edge | ORH §14 | UNTRACED ("proposed") | CLUE 5 | red flag |
| Fisher information J₁ ∝ E²; N_rec ∝ A_R | ORH §20 | IMPORT; UNTRACED | step 18 | red flag |
| The path integral ∫𝒟q e^{iS/ħ} | ORH §09 | IMPORT | CLUE 3 | red flag (AP1 carries only the sum of opened routes) |
| The free Gaussian spreading | ORH §06 | IMPORT | CLUE 2 and the §07 test | red flag |
| The benchmark table | ORH §27 | IMPORT | K | red flag |
| The ball of energy E has size ħc/E | 17 October, D13 | UNTRACED (dimensional analysis) | W-0051's acceptance | red flag |
| P1 to P7 (separation proof) | MIN-1 | UNTRACED | 6.1 | red flag |
| A1 to A8 (minimum step) | published page | as in 6.2 | 6.2 | red flag (A3 to A8 already with the author per MIN-1) |
| Duration floor, premise 1 (ℓ_min) | 8 November | UNTRACED; HINT W-0077 with RL-640 | 6.3 | red flag |
| The toy's kernel | section 8 | IMPORT | the toy only | not load bearing; inside the box |

Unreviewed laws and imports a result of this report rests on: none. The report recovers and labels; its one calculation is the toy, which carries nothing.

## 11. Checks run

- `scripts\source_checks.py`: every identity in the ORH chain and every printed number re-run. All agree with the digits printed (Appendix A).
- `scripts\toy_spread.py`: run, time symmetry 0 to working precision, 2D cross-check equal to 15 digits (Appendix B).
- `GR-Dec 3\project\tools\check_words.py`: 15 places flagged "in our own sentences", read one by one. Each is inside a quotation of a source: the title "The Observable Record Horizon", ChatGPT's "horizon" and "count", AP1's "rule". None is in our own words. The author's quotations each lead with "The author (".
- `check_numbers.py`: APPROX 0. CHOICE 2, both inside quotations ("one point"). VALUE 114, read: they are the sources' printed numbers and their re-runs (sections 4.1 and 4.3), the constants, and the scripts' text and output in the appendices. The toy box's numbers are set apart by the tool as "in toy boxes". No number carries a result of this report.

## 12. For the author

Nothing from part A is a question for him. The recovered facts that are his to see are in sections 1, 5 and 6.

---

## Appendix A. `scripts\source_checks.py`: output

The script is in the `derive\scripts\` folder (SHA-256 first 16 shown in the hand-back). Its full output, `scripts\source_checks_output.txt`:

```
==============================================================================
A. ORH sections 06 to 08: the wavepacket spreading toy and the shadow test
==============================================================================
t_d (s): 3.38082602209e-23
Phi^-1(0.51): 0.0250689082587
T_x (s)   [ORH prints 'about 6.743e-21 s']: 6.74298117276e-21
I_q at d/sigma0 = 10   [ORH: 'essentially 1/2']: 0.49999999999652801403

==============================================================================
B. ORH sections 10 to 13, 18 to 20, 53: identities (sympy, exact)
==============================================================================
11  r_R^2 - (c^2 T_H^2 - c^2 L^2) at L = T_H - u : 0
12  dr_R/du = c*(T_H - u)/(sqrt(u)*sqrt(2*T_H - u))  ; minus source form: 0
12  dr_R/du = c where u/T_H = [1 - sqrt(2)/2, sqrt(2)/2 + 1]  -> root in [0,1]: [1 - sqrt(2)/2]
13  A_R - 4 pi c^2 (2 T_H u - u^2) = 0 ; leading term: 8*pi*T_H*c**2*u
53  H_R - (T_H-u)/(u(2T_H-u)) = 0
53  series factor of r_R / (c sqrt(2 T_H u)) : 1 - u/(4*T_H) - u**2/(32*T_H**2)
18  kT_obs - Acal g^-1/4 hbar / sqrt(2T_H u - u^2), for every u with 0 < u < 2T_H : 0
19  leading form: kT_obs / (K g^-1/4 u^-1/2) as u -> 0 : 1
20  E from E^2 u = J* : [sqrt(J_star)/sqrt(u)]

==============================================================================
C. ORH section 24: the printed normalization numbers
==============================================================================
[Julian year 365.25 d]  T_H = 4.354002072e+17 s
   Acal            [ORH: 2.204e+30]: 2.20352261215e+30
   eta = 1/Acal    [ORH: 4.538e-31]: 4.53818805618e-31
   r_R(u = 1 s) m  [ORH: 2.798e+17]: 2.79756390827e+17
   l_rec(u = 1 s) m [ORH: 1.270e-13]: 1.26958711149e-13
[tropical-type year 365.2422 d]  T_H = 4.35390909126e+17 s
   Acal            [ORH: 2.204e+30]: 2.20349908366e+30
   eta = 1/Acal    [ORH: 4.538e-31]: 4.53823651399e-31
   r_R(u = 1 s) m  [ORH: 2.798e+17]: 2.7975340368e+17
   l_rec(u = 1 s) m [ORH: 1.270e-13]: 1.26958711149e-13
hbar c / (K sqrt(1 s)) in m (T_H cancels): 1.26958711149e-13

==============================================================================
D. ORH sections 26 to 31: the one-constant fix on Appendix B's 29 printed rows
==============================================================================
K from 29 printed rows (MeV sqrt s)  [ORH: 1.554261056]: 1.55426105558
RMS multiplicative, exp(RMS log)-1   [ORH: 1.13%]: 0.0113436233673
max absolute residual                [ORH: 4.45%]: 0.044484301391
free beta                            [ORH: 0.253116]: 0.253116268533
K_beta (MeV sqrt s)                  [ORH: 1.570518]: 1.57051815302
K_0 without g (MeV sqrt s)           [ORH: 0.674515]: 0.674514660027
RMS without g                        [ORH: about 37.4%]: 0.373649763121
max without g                        [ORH: about 41.1%]: 0.410673805257
K_train, first 14 rows               [ORH: 1.549249374]: 1.54924937364
hold-out RMS, last 15 rows           [ORH: 1.64%]: 0.0164303594529
hold-out max                         [ORH: 4.76%]: 0.0475653415759

==============================================================================
E. 16 to 17 October 2026: management's calc and ChatGPT's Prompt 13r2 ball report
==============================================================================
E1 r_R(u*) - c (T_H - u*) = 0 ; dr_R/du at u* minus c = 0
E2 r_R^2 - (c u)^2 - 2 c^2 u (T_H - u) = 0
E3 L_max from E_rec = E : [sqrt(E**2*T_H**2*eta**2 - alpha**2*hbar**2)/(E*eta)]  ; source: sqrt(T_H^2 - b^2), b = alpha*hbar/(E*eta)
E4 u_Theta roots: [-sqrt(T_H)*sqrt(-2*K**2 + T_H*Theta**2*sqrt(g))/(Theta*g**(1/4)) + T_H, sqrt(T_H)*sqrt(-2*K**2 + T_H*Theta**2*sqrt(g))/(Theta*g**(1/4)) + T_H]
E4 (2T_H u - u^2) - (T_H^2 - R^2) at u = T_H - R : 0
E4 defining equation solved for 2T_H u - u^2 : [2*K**2*T_H/(Theta**2*sqrt(g))]  ; source's X = 2 T_H K^2/(sqrt(g) Theta^2)
E5 hbar/T_H in eV (T_H = 13.797 Gyr, Julian)  [D13: 1.5e-33; W-0051: 'about 10^-33']: 1.5117401096e-33
E5 c T_H in m: 1.3052969833e+26

END source_checks.py
```

Notes on the output. Values print at 12 significant digits (display only). The row "K from 29 printed rows" uses ORH Appendix B's times, which are printed at three significant digits; its agreement with ORH's K to the digits shown is a check of the procedure, not of the table's own digits. E3's square root equals √(T_H² − b²) with b = αħ/(Eη), after dividing by E²η².

## Appendix B. `scripts\toy_spread.py`: the script, printed, and its output

Script: `TR\docs\cosmo-closure\derive\scripts\toy_spread.py`, printed in full in Appendix C (with `source_checks.py`). Its output, `scripts\toy_spread_output.txt`:

```
TOY CALCULATION (not load bearing)
sigma0 = 1.0e-6 m ; momentum width per axis sp = hbar/(2 sigma0) = 5.27285908823e-29 kg m/s

(1) A PARTICLE WITH REST ENERGY: the electron, E0 = 0.51099895069 MeV (CODATA 2022)
    k = C sp / E0 = 1.93079633718e-7
    exact under the import: tau_d := sigma0 / sqrt(Var v_x) = 1.72759854975e-8 s,  u = 5.41e-18 s
    source's form (Schrodinger kernel): t_d = 2 m sigma0^2/hbar  = 1.72759854975e-8 s,  u = 5.41e-18 s
    relative difference (tau_d - t_d)/t_d = 9.31994e-14
        tau |  sigma(tau) exact, m |  sigma(tau) Schr., m | sigma/sigma0
       -1 s |        57.8838179821 |        57.8838179821 | 5.78838e+7
      -1 us |     5.78924553305e-5 |     5.78924553305e-5 |   57.8925
      -1 ns |     1.00167386728e-6 |     1.00167386728e-6 |   1.00167
      -1 ps |     1.00000000168e-6 |     1.00000000168e-6 |       1.0
          0 |               1.0e-6 |               1.0e-6 |       1.0
      +1 ps |     1.00000000168e-6 |     1.00000000168e-6 |       1.0
      +1 ns |     1.00167386728e-6 |     1.00167386728e-6 |   1.00167
      +1 us |     5.78924553305e-5 |     5.78924553305e-5 |   57.8925
       +1 s |        57.8838179821 |        57.8838179821 | 5.78838e+7
    largest |sigma(tau) - sigma(-tau)| over the table: 0.0 m (time symmetry)

(2) A QUANTUM OF LIGHT: E = 2 eV (chosen), moving along z ; p0/sp = 20.2709228646
    mean speed along z <v_z> = 299062876.756 m/s  (C = 299792458.0 m/s)
    across the motion: tau_perp := sigma0/sqrt(Var v_x) = 6.76991498631e-14 s
    along the motion:  tau_par  := sigma0/sqrt(Var v_z) = 1.36730128166e-12 s
    for comparison, 2 E sigma0^2/(hbar C^2) (the massive form with m -> E/C^2) = 6.76165204417e-14 s
        tau |     sigma_perp(tau), m |      sigma_par(tau), m
       -1 s |           14771234.233 |          731367.704697
      -1 us |           14.771234233 |         0.731367704698
      -1 ns |        0.0147712342668 |      0.000731368388348
      -1 ps |       1.48050451119e-5 |       1.23891029517e-6
          0 |                 1.0e-6 |                 1.0e-6
      +1 ps |       1.48050451119e-5 |       1.23891029517e-6
      +1 ns |        0.0147712342668 |      0.000731368388348
      +1 us |           14.771234233 |         0.731367704698
       +1 s |           14771234.233 |          731367.704697
    largest |sigma_perp(tau) - sigma_perp(-tau)| over the table: 0.0 m (time symmetry)

    ratio tau_perp(light 2 eV) / tau_d(electron) = 3.91868526822e-6 ; E_gamma/E0 = 3.91390236183e-6
    cross-check <p_perp^2/p^2> by 2D quadrature: 0.00485536808970427  closed form: 0.00485536808970427

full-precision values written to toy_spread_results.json
END toy_spread.py
```

## Appendix C. The two scripts, printed in full

### `scripts\toy_spread.py` (SHA-256 68c8a4d269e6a4c0359d52acb0d6b09d0dc04b73fff498088c2ad095a3d65492)

```python
"""TOY CALCULATION (not load bearing). COSMO-CLOSURE part A, step 4.

The author (msg_1381): "The wave function spreads out in the past and future. ... it's probably worth
doing a sample calculation so we can see it."  The author (msg_1399): "Remember that the universe is
granular. The math will break if we try to do this over a consinious universe."

What this toy does: one wave, narrowest at tau = 0 (the moment of the present collapse, a choice of the
toy), carried forward (tau > 0) and backward (tau < 0) by ONE kernel taken from standard physics.

IMPORT (the kernel, named exactly): free evolution of a scalar wave in momentum space,
    psi(p, tau) = psi(p, 0) exp(-i E(p) tau / hbar),   E(p) = sqrt(C^2 |p|^2 + E0^2),
with E0 the rest energy (E0 = 0 for a quantum of light, spin and polarization left out), and the
position read as x = i hbar grad_p (for E0 > 0: the positive-energy free Klein-Gordon evolution with the
Newton-Wigner position; for E0 = 0: the positive-frequency part of the free scalar wave equation).
Backward in time, tau < 0, the toy runs the same import's inverse. (AP1, 13 Nov: "A forward kernel does
not determine a backward kernel." Nothing on file fixes the backward kernel; the toy simply takes the
import's own inverse.)

MATHEMATICS used on the import: [x_j, E(p)] = i hbar dE/dp_j gives x_j(tau) = x_j(0) + v_j(p) tau with
v = C^2 p / E(p), exactly. For the toy's initial state (a real Gaussian in momentum, centred at p0, width
sp on each axis, sp = hbar / (2 sigma0); in position a minimum-width Gaussian of width sigma0 at x = 0):
<x_j>(0) = 0 and the symmetrised cross term <x_j v_j + v_j x_j> = 0, so for EVERY real tau
    sigma_j(tau)^2 = sigma0^2 + tau^2 Var(v_j)          (exact under the import)
and sigma_j(-tau) = sigma_j(tau): the spread grows the same way into the past and into the future.

Also printed, for the particle with rest energy: the source's own form (ORH section 06, the free
Schrodinger kernel): sigma(tau) = sigma0 sqrt(1 + (tau/t_d)^2), t_d = 2 m sigma0^2 / hbar, m = E0/C^2.

WHERE A CONTINUUM IS ASSUMED (msg_1399), every place:
 K1 positions x and momenta p take every real value (x = i hbar grad_p needs a continuous p);
 K2 tau is a continuous real variable and the kernel exp(-i E tau/hbar) acts at every real tau
    (no least step: registry 2.2 and the Minimum Collapse Step put a least step where this toy has none);
 K3 the Gaussian momentum distribution has unbounded support, so the wave carries arbitrarily high
    momenta and frequencies (no top frequency, no largest energy of a quantum E_cap);
 K4 sigma0 may be any positive real (no least length);
 K5 every average is an integral over all of momentum space (an infinite, continuous sum of modes);
 K6 the variance identity uses derivatives in a continuous p.
Granularity enters nowhere in this toy. The author's words say this is where the math will break;
the toy therefore shows only the FORM of the spreading under the import, nothing about our universe.

Chosen plain numbers (each a choice of the toy, exact as chosen):
  sigma0 = 1 micrometre = 1e-6 m;  the quantum of light: E = 2 eV, moving along z;
  the particle with rest energy: the electron, at rest on average (p0 = 0).
Constants, read at the source (CODATA 2022, Rev. Mod. Phys. 97, 025002 (2025)):
  Table XXXII: c = 299 792 458 m s-1 (exact); h = 6.626 070 15e-34 J Hz-1 (exact), hbar = h/(2 pi)
  (exact by definition, computed here to 50 digits); e = 1.602 176 634e-19 C (exact), so 1 eV is exact.
  Table XXXIII, p. 025002-45: electron mass energy equivalent in MeV, m_e c^2 = 0.510 998 950 69(16) MeV,
  relative standard uncertainty 3.1e-10.
Arithmetic: mpmath at 50 significant digits throughout; values are displayed to 12 significant digits
(display only) and stored at full working precision in toy_spread_results.json.

Run: python -I -B -X utf8 toy_spread.py
"""
import json
import mpmath as mp

mp.mp.dps = 50

h = mp.mpf('6.62607015e-34')
hbar = h / (2 * mp.pi)
C = mp.mpf(299792458)
eV = mp.mpf('1.602176634e-19')
MeV = eV * 10**6
E0_e = mp.mpf('0.51099895069') * MeV           # electron rest energy, J
u_E0_e = mp.mpf('0.00000000016') * MeV         # its standard uncertainty, J
E_gamma = 2 * eV                                # chosen
sigma0 = mp.mpf('1e-6')                          # chosen, m
sp_ = hbar / (2 * sigma0)                        # momentum width per axis

D = 12  # displayed significant digits

def maxwell_avg(fun):
    """<fun(s)> for s = |p|/sp, p an isotropic 3D Gaussian of unit width per axis."""
    w = lambda s: mp.sqrt(2 / mp.pi) * s**2 * mp.exp(-s**2 / 2)
    return mp.quad(lambda s: w(s) * fun(s), [0, 1, 3, 6, 12, mp.inf])

def var_vx_massive(E0):
    """Var(v_x) for p0 = 0: v_x = C^2 p_x / E(p); <p_x^2/(C^2p^2+E0^2)> = (1/3)<p^2/(C^2 p^2 + E0^2)>."""
    k = C * sp_ / E0
    I = maxwell_avg(lambda s: k**2 * s**2 / (1 + k**2 * s**2))
    return C**2 * I / 3

def light_moments(E):
    """Exact moments of v = C p/|p| for a 3D Gaussian centred at p0 = E/C along z, width sp per axis.
    s = p_perp/sp (Rayleigh), z = p_z/sp ~ N(a, 1), a = p0/sp. Closed forms of the s-integral:
      <s^2/(s^2+z^2)>_s = 1 - (z^2/2) e^{z^2/2} E1(z^2/2)
      <1/sqrt(s^2+z^2)>_s = sqrt(pi/2) e^{z^2/2} erfc(|z|/sqrt 2)"""
    a = (E / C) / sp_
    nz = lambda z: mp.exp(-(z - a)**2 / 2) / mp.sqrt(2 * mp.pi)
    def perp(z):
        if z == 0:
            return mp.mpf(1)
        x = z**2 / 2
        return 1 - x * mp.exp(x) * mp.e1(x)
    def inv_r(z):
        return mp.sqrt(mp.pi / 2) * mp.exp(z**2 / 2) * mp.erfc(abs(z) / mp.sqrt(2))
    pts = sorted([a - 40, mp.mpf(0), a - 10, a - 3, a, a + 3, a + 10])
    pts = [-mp.inf] + pts + [mp.inf]
    s2 = mp.quad(lambda z: nz(z) * perp(z), pts)          # <p_perp^2/p^2>
    mz = mp.quad(lambda z: nz(z) * z * inv_r(z), pts)     # <p_z/|p|>
    var_vx = C**2 * s2 / 2
    var_vz = C**2 * ((1 - s2) - mz**2)
    return a, var_vx, var_vz, C * mz

def sigma(var, tau):
    return mp.sqrt(sigma0**2 + tau**2 * var)

taus_named = [('-1 s', mp.mpf(-1)), ('-1 us', mp.mpf('-1e-6')), ('-1 ns', mp.mpf('-1e-9')), ('-1 ps', mp.mpf('-1e-12')),
              ('0', mp.mpf(0)),
              ('+1 ps', mp.mpf('1e-12')), ('+1 ns', mp.mpf('1e-9')), ('+1 us', mp.mpf('1e-6')), ('+1 s', mp.mpf(1))]

out = {"display_digits": D, "working_digits": mp.mp.dps, "sigma0_m": str(sigma0)}

print("TOY CALCULATION (not load bearing)")
print("sigma0 =", mp.nstr(sigma0, D), "m ; momentum width per axis sp = hbar/(2 sigma0) =", mp.nstr(sp_, D), "kg m/s")
print()

# ---- particle with rest energy: the electron, at rest on average
var_e = var_vx_massive(E0_e)
var_e_hi = var_vx_massive(E0_e + u_E0_e)
var_e_lo = var_vx_massive(E0_e - u_E0_e)
tau_e = sigma0 / mp.sqrt(var_e)
u_tau_e = abs(sigma0 / mp.sqrt(var_e_hi) - sigma0 / mp.sqrt(var_e_lo)) / 2
m_e = E0_e / C**2
t_d_schr = 2 * m_e * sigma0**2 / hbar
u_t_d = 2 * (u_E0_e / C**2) * sigma0**2 / hbar
print("(1) A PARTICLE WITH REST ENERGY: the electron, E0 =", mp.nstr(E0_e / MeV, 12), "MeV (CODATA 2022)")
print("    k = C sp / E0 =", mp.nstr(C * sp_ / E0_e, D))
print("    exact under the import: tau_d := sigma0 / sqrt(Var v_x) =", mp.nstr(tau_e, D), "s,  u =", mp.nstr(u_tau_e, 3), "s")
print("    source's form (Schrodinger kernel): t_d = 2 m sigma0^2/hbar  =", mp.nstr(t_d_schr, D), "s,  u =", mp.nstr(u_t_d, 3), "s")
print("    relative difference (tau_d - t_d)/t_d =", mp.nstr((tau_e - t_d_schr) / t_d_schr, 6))
print("    {:>7} | {:>20} | {:>20} | {:>9}".format("tau", "sigma(tau) exact, m", "sigma(tau) Schr., m", "sigma/sigma0"))
rows_e = []
for name, t in taus_named:
    se = sigma(var_e, t)
    ss = sigma0 * mp.sqrt(1 + (t / t_d_schr)**2)
    rows_e.append({"tau": name, "sigma_exact_m": mp.nstr(se, 50), "sigma_schrodinger_m": mp.nstr(ss, 50)})
    print("    {:>7} | {:>20} | {:>20} | {:>9}".format(name, mp.nstr(se, D), mp.nstr(ss, D), mp.nstr(se / sigma0, 6)))
sym_e = max(abs(sigma(var_e, t) - sigma(var_e, -t)) for _, t in taus_named)
print("    largest |sigma(tau) - sigma(-tau)| over the table:", mp.nstr(sym_e, 3), "m (time symmetry)")
out["electron"] = {"E0_J": mp.nstr(E0_e, 50), "u_E0_J": mp.nstr(u_E0_e, 50), "var_vx": mp.nstr(var_e, 50),
                   "tau_d_exact_s": mp.nstr(tau_e, 50), "u_tau_d_exact_s": mp.nstr(u_tau_e, 10),
                   "t_d_schrodinger_s": mp.nstr(t_d_schr, 50), "u_t_d_schrodinger_s": mp.nstr(u_t_d, 10),
                   "rows": rows_e}
print()

# ---- a quantum of light, E = 2 eV, moving along z
a, var_x, var_z, mean_vz = light_moments(E_gamma)
tau_perp = sigma0 / mp.sqrt(var_x)
tau_par = sigma0 / mp.sqrt(var_z)
tau_parax = 2 * E_gamma * sigma0**2 / (hbar * C**2)
print("(2) A QUANTUM OF LIGHT: E = 2 eV (chosen), moving along z ; p0/sp =", mp.nstr(a, D))
print("    mean speed along z <v_z> =", mp.nstr(mean_vz, D), "m/s  (C =", mp.nstr(C, 12), "m/s)")
print("    across the motion: tau_perp := sigma0/sqrt(Var v_x) =", mp.nstr(tau_perp, D), "s")
print("    along the motion:  tau_par  := sigma0/sqrt(Var v_z) =", mp.nstr(tau_par, D), "s")
print("    for comparison, 2 E sigma0^2/(hbar C^2) (the massive form with m -> E/C^2) =", mp.nstr(tau_parax, D), "s")
print("    {:>7} | {:>22} | {:>22}".format("tau", "sigma_perp(tau), m", "sigma_par(tau), m"))
rows_g = []
for name, t in taus_named:
    sx = sigma(var_x, t); sz = sigma(var_z, t)
    rows_g.append({"tau": name, "sigma_perp_m": mp.nstr(sx, 50), "sigma_par_m": mp.nstr(sz, 50)})
    print("    {:>7} | {:>22} | {:>22}".format(name, mp.nstr(sx, D), mp.nstr(sz, D)))
sym_g = max(abs(sigma(var_x, t) - sigma(var_x, -t)) for _, t in taus_named)
print("    largest |sigma_perp(tau) - sigma_perp(-tau)| over the table:", mp.nstr(sym_g, 3), "m (time symmetry)")
out["light_2eV"] = {"E_J": mp.nstr(E_gamma, 50), "p0_over_sp": mp.nstr(a, 50), "var_vx": mp.nstr(var_x, 50),
                    "var_vz": mp.nstr(var_z, 50), "mean_vz": mp.nstr(mean_vz, 50),
                    "tau_perp_s": mp.nstr(tau_perp, 50), "tau_par_s": mp.nstr(tau_par, 50),
                    "massive_form_with_E_s": mp.nstr(tau_parax, 50), "rows": rows_g}
print()
print("    ratio tau_perp(light 2 eV) / tau_d(electron) =", mp.nstr(tau_perp / tau_e, D),
      "; E_gamma/E0 =", mp.nstr(E_gamma / E0_e, D))

# cross-check of the light moments by a direct 2D quadrature (lower precision)
mp.mp.dps = 25
a2 = (E_gamma / C) / sp_
w2 = lambda s, z: s * mp.exp(-s**2 / 2) * mp.exp(-(z - a2)**2 / 2) / mp.sqrt(2 * mp.pi)
chk = mp.quad(lambda s, z: w2(s, z) * s**2 / (s**2 + z**2), [0, 2, 6, 15], [a2 - 12, a2, a2 + 12])
print("    cross-check <p_perp^2/p^2> by 2D quadrature:", mp.nstr(chk, 15), " closed form:", mp.nstr(2 * var_x / C**2, 15))
mp.mp.dps = 50

with open("toy_spread_results.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)
print("\nfull-precision values written to toy_spread_results.json\nEND toy_spread.py")
```

### `scripts\source_checks.py` (SHA-256 656b30844a9472677eb348d3f51a4094b8e0cfc9f41cae058ceb504e0e418774)

```python
"""COSMO-CLOSURE part A: re-run of the SOURCE'S OWN arithmetic (adds no physics).

Source: "The Observable Record Horizon - Record Cosmology Derivation" (ChatGPT, revised 10 August 2026),
file observable_record_horizon_complete_derivation_v2.html, SHA-256 1fdb8360...a1ba1af, in
HOME\\projects\\geometric-reconstruction\\inputs\\2026-10-16_cosmology_notes\\ (called ORH below),
and the 16 to 17 October 2026 steps (management's calc file; ChatGPT's Prompt 13r2 ball report).

Every check below either verifies an identity the source states (sympy) or recomputes a number the
source prints, from the inputs the source names. Where the source does not name an input, the script
says which value it tries and prints both. Nothing here is load bearing.

Run: python -I -B -X utf8 source_checks.py
"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 50

# Exact SI constants (CODATA 2022, Rev. Mod. Phys. 97, 025002, Table XXXII: "Exact")
h = mp.mpf('6.62607015e-34')          # J s, exact
hbar = h / (2 * mp.pi)                 # J s, exact by definition (computed to 50 digits)
c = mp.mpf(299792458)                  # m/s, exact
eV = mp.mpf('1.602176634e-19')         # J, exact (elementary charge times 1 V)
MeV = eV * 10**6
GeV = eV * 10**9

def show(label, x, digits=12):
    print(f"{label}: {mp.nstr(x, digits)}")

print("=" * 78)
print("A. ORH sections 06 to 08: the wavepacket spreading toy and the shadow test")
print("=" * 78)
# ORH 06: sigma(tau) = sigma0 sqrt(1+(tau/t_d)^2), t_d = 2 m sigma0^2 / hbar
# ORH 07: T_x = t_d sqrt((d/(2 sigma0 Phi^-1(1/2+eps)))^2 - 1), inputs m = 1 GeV/c^2,
#         sigma0 = 1 fm, d = 10 fm, eps = 0.01 ; printed result "about 6.743e-21 s"
m = GeV / c**2
sigma0 = mp.mpf('1e-15')
d = mp.mpf('10e-15')
eps = mp.mpf('0.01')
t_d = 2 * m * sigma0**2 / hbar
phi_inv = mp.sqrt(2) * mp.erfinv(2 * (mp.mpf('0.5') + eps) - 1)   # standard normal quantile
T_x = t_d * mp.sqrt((d / (2 * sigma0 * phi_inv))**2 - 1)
show("t_d (s)", t_d)
show("Phi^-1(0.51)", phi_inv)
show("T_x (s)   [ORH prints 'about 6.743e-21 s']", T_x)
# ORH 08: I_q = (1/2) sqrt(1 - exp(-d^2/(4 sigma0^2))), d/sigma0 = 10 ; printed "essentially 1/2"
I_q = mp.sqrt(1 - mp.exp(-(d / sigma0)**2 / 4)) / 2
show("I_q at d/sigma0 = 10   [ORH: 'essentially 1/2']", I_q, 20)

print()
print("=" * 78)
print("B. ORH sections 10 to 13, 18 to 20, 53: identities (sympy, exact)")
print("=" * 78)
cs, TH, u, L, eta, chi, g, hb, alpha = sp.symbols('c T_H u L eta chi g hbar alpha', positive=True)
rR = cs * sp.sqrt(2 * TH * u - u**2)
# 11: from D^2 = r_R^2 + (cL)^2, D = c T_H, u = T_H - L
print("11  r_R^2 - (c^2 T_H^2 - c^2 L^2) at L = T_H - u :",
      sp.simplify(rR**2 - (cs**2 * TH**2 - cs**2 * (TH - u)**2)))
# 12: derivative and the threshold dr/du > c
drdu = sp.simplify(sp.diff(rR, u))
print("12  dr_R/du =", drdu, " ; minus source form:",
      sp.simplify(drdu - cs * (TH - u) / sp.sqrt(2 * TH * u - u**2)))
x = sp.symbols('x', positive=True)
sol = sp.solve(sp.Eq((1 - x)**2, 2 * x - x**2), x)
print("12  dr_R/du = c where u/T_H =", sol, " -> root in [0,1]:", [sp.nsimplify(s) for s in sol if s.is_real and 0 < s < 1])
# 13: area
A_R = 4 * sp.pi * rR**2
print("13  A_R - 4 pi c^2 (2 T_H u - u^2) =", sp.simplify(A_R - 4 * sp.pi * cs**2 * (2 * TH * u - u**2)),
      "; leading term:", sp.series(A_R, u, 0, 2).removeO())
# 53: H_R = d ln r_R / du
H_R = sp.simplify(sp.diff(sp.log(rR), u))
print("53  H_R - (T_H-u)/(u(2T_H-u)) =", sp.simplify(H_R - (TH - u) / (u * (2 * TH - u))))
ser = sp.series(sp.sqrt(1 - u / (2 * TH)), u, 0, 3).removeO()
print("53  series factor of r_R / (c sqrt(2 T_H u)) :", sp.expand(ser))
# 18-19: equate chi hbar c / l^4 = (pi^2/30) g (kT)^4/(hbar^3 c^3), l = eta r_R
X4 = sp.symbols('X4', positive=True)   # X4 stands for (k_B T_obs)^4; the positive fourth root is taken
lrec = eta * rR
sol_X4 = sp.solve(sp.Eq(chi * hb * cs / lrec**4, sp.pi**2 / 30 * g * X4 / (hb**3 * cs**3)), X4)
kT_exact = sp.powdenest(sol_X4[0]**sp.Rational(1, 4), force=True)
Acal = (30 * chi / sp.pi**2)**sp.Rational(1, 4) / eta
diff18 = kT_exact - Acal * g**sp.Rational(-1, 4) * hb / sp.sqrt(2 * TH * u - u**2)
q = sp.symbols('q', positive=True)        # q = 2 T_H - u > 0 on 0 < u < 2 T_H; T_H = (q + u)/2
print("18  kT_obs - Acal g^-1/4 hbar / sqrt(2T_H u - u^2), for every u with 0 < u < 2T_H :",
      sp.simplify(diff18.subs(TH, (q + u) / 2)))
K = Acal * hb / sp.sqrt(2 * TH)
print("19  leading form: kT_obs / (K g^-1/4 u^-1/2) as u -> 0 :",
      sp.limit(sp.simplify(kT_exact / (K * g**sp.Rational(-1, 4) * u**sp.Rational(-1, 2))), u, 0))
# 20: J = E^2 u held fixed -> E proportional to u^-1/2
E, Js = sp.symbols('E J_star', positive=True)
print("20  E from E^2 u = J* :", sp.solve(sp.Eq(E**2 * u, Js), E))

print()
print("=" * 78)
print("C. ORH section 24: the printed normalization numbers")
print("=" * 78)
# Inputs the source names: K = 1.554261056 MeV sqrt(s) (section 26), T_H = 13.797 Gyr ("illustratively").
# Not named by the source: the length of a year, and chi. Both years are tried; chi is taken so that
# (30 chi / pi^2)^(1/4) = 1, i.e. chi = pi^2/30, which is what the printed eta = 1/Acal requires.
Kval = mp.mpf('1.554261056') * MeV          # J sqrt(s)
for yr_name, yr_days in [("Julian year 365.25 d", mp.mpf('365.25')), ("tropical-type year 365.2422 d", mp.mpf('365.2422'))]:
    yr = yr_days * 86400
    T_H = mp.mpf('13.797e9') * yr
    Acal_v = Kval * mp.sqrt(2 * T_H) / hbar
    eta_v = 1 / Acal_v
    r1 = c * mp.sqrt(2 * T_H * 1 - 1)
    l1 = eta_v * r1
    print(f"[{yr_name}]  T_H = {mp.nstr(T_H, 12)} s")
    show("   Acal            [ORH: 2.204e+30]", Acal_v)
    show("   eta = 1/Acal    [ORH: 4.538e-31]", eta_v)
    show("   r_R(u = 1 s) m  [ORH: 2.798e+17]", r1)
    show("   l_rec(u = 1 s) m [ORH: 1.270e-13]", l1)
show("hbar c / (K sqrt(1 s)) in m (T_H cancels)", hbar * c / Kval)

print()
print("=" * 78)
print("D. ORH sections 26 to 31: the one-constant fix on Appendix B's 29 printed rows")
print("=" * 78)
rows = [  # (time s, g*e, benchmark MeV) as printed in ORH Appendix B (3 significant digits in time)
    ('2.32e-15', '106.75', '1e7'), ('9.29e-15', '106.75', '5e6'), ('5.81e-14', '106.74', '2e6'),
    ('2.32e-13', '106.72', '1e6'), ('9.3e-13', '106.61', '500000'), ('5.83e-12', '105.90', '200000'),
    ('2.36e-11', '103.53', '100000'), ('9.73e-11', '97.40', '50000'), ('6.4e-10', '88.45', '20000'),
    ('2.58e-09', '86.22', '10000'), ('1.04e-08', '85.60', '5000'), ('6.61e-08', '82.50', '2000'),
    ('2.75e-07', '76.34', '1000'), ('1.15e-06', '69.26', '500'), ('2.51e-05', '23.77', '140'),
    ('3.04e-05', '21.76', '130'), ('5.66e-05', '18.00', '100'), ('0.000251', '14.63', '50'),
    ('0.00178', '11.33', '20'), ('0.00732', '10.76', '10'), ('0.0293', '10.74', '5'),
    ('0.18', '10.71', '2'), ('0.74', '10.60', '1'), ('3.11', '10.16', '0.5'), ('23.9', '7.66', '0.2'),
    ('122', '4.46', '0.1'), ('524', '3.39', '0.05'), ('3270', '3.36', '0.02'), ('1.31e+04', '3.36', '0.01')]
rows = [(mp.mpf(t), mp.mpf(gg), mp.mpf(T)) for t, gg, T in rows]
def fixK(rr):
    return mp.exp(sum(mp.log(T * gg**mp.mpf('0.25') * mp.sqrt(t)) for t, gg, T in rr) / len(rr))
def resid(Kx, rr, beta=mp.mpf('0.25')):
    res = [Kx * gg**(-beta) / mp.sqrt(t) / T - 1 for t, gg, T in rr]
    logs = [mp.log(1 + r) for r in res]
    rms = mp.exp(mp.sqrt(sum(l**2 for l in logs) / len(logs))) - 1
    return rms, max(abs(r) for r in res)
K_all = fixK(rows)
rms, mx = resid(K_all, rows)
show("K from 29 printed rows (MeV sqrt s)  [ORH: 1.554261056]", K_all)
show("RMS multiplicative, exp(RMS log)-1   [ORH: 1.13%]", rms)
show("max absolute residual                [ORH: 4.45%]", mx)
# free beta: ln T = ln K_b - beta ln g - (1/2) ln t  (least squares in ln g)
ys = [mp.log(T * mp.sqrt(t)) for t, gg, T in rows]
xs = [mp.log(gg) for t, gg, T in rows]
n = len(rows); xm = sum(xs) / n; ym = sum(ys) / n
beta = -sum((xi - xm) * (yi - ym) for xi, yi in zip(xs, ys)) / sum((xi - xm)**2 for xi in xs)
Kb = mp.exp(ym + beta * xm)
show("free beta                            [ORH: 0.253116]", beta)
show("K_beta (MeV sqrt s)                  [ORH: 1.570518]", Kb)
K0 = mp.exp(sum(mp.log(T * mp.sqrt(t)) for t, gg, T in rows) / n)
res0 = [K0 / mp.sqrt(t) / T - 1 for t, gg, T in rows]
rms0 = mp.exp(mp.sqrt(sum(mp.log(1 + r)**2 for r in res0) / n)) - 1
show("K_0 without g (MeV sqrt s)           [ORH: 0.674515]", K0)
show("RMS without g                        [ORH: about 37.4%]", rms0)
show("max without g                        [ORH: about 41.1%]", max(abs(r) for r in res0))
Ktr = fixK(rows[:14])
rms_h, mx_h = resid(Ktr, rows[14:])
show("K_train, first 14 rows               [ORH: 1.549249374]", Ktr)
show("hold-out RMS, last 15 rows           [ORH: 1.64%]", rms_h)
show("hold-out max                         [ORH: 4.76%]", mx_h)

print()
print("=" * 78)
print("E. 16 to 17 October 2026: management's calc and ChatGPT's Prompt 13r2 ball report")
print("=" * 78)
# management (calc_2026-10-16): the circle r_R meets r = c (T_H - u) at u* = T_H (1 - 1/sqrt 2),
# where dr_R/du = c ; and r_R^2 - (c u)^2 = 2 c^2 u (T_H - u)
us = TH * (1 - 1 / sp.sqrt(2))
print("E1 r_R(u*) - c (T_H - u*) =", sp.simplify(rR.subs(u, us) - cs * (TH - us)),
      "; dr_R/du at u* minus c =", sp.simplify(drdu.subs(u, us) - cs))
print("E2 r_R^2 - (c u)^2 - 2 c^2 u (T_H - u) =", sp.simplify(rR**2 - (cs * u)**2 - 2 * cs**2 * u * (TH - u)))
# ChatGPT P2-1: E_rec = alpha hbar c/(eta r_R) = E  ->  L_max = sqrt(T_H^2 - b^2), b = alpha hbar/(eta E)
Ls = sp.symbols('L', positive=True)
b = alpha * hb / (eta * E)
r_of_L = cs * sp.sqrt(TH**2 - Ls**2)
solL = sp.solve(sp.Eq(alpha * hb * cs / (eta * r_of_L), E), Ls)
print("E3 L_max from E_rec = E :", [sp.simplify(s) for s in solL], " ; source: sqrt(T_H^2 - b^2), b =", b)
# ChatGPT P2-1 thermal proxy: Theta = K g^-1/4 sqrt(2T_H)/sqrt(2T_H u - u^2) -> u_Theta
Th = sp.symbols('Theta', positive=True)
Kk = sp.symbols('K', positive=True)
solu = sp.solve(sp.Eq(Kk * g**sp.Rational(-1, 4) * sp.sqrt(2 * TH) / sp.sqrt(2 * TH * u - u**2), Th), u)
print("E4 u_Theta roots:", [sp.simplify(s) for s in solu])
# General check of the source's u_Theta = T_H - R, R = sqrt(T_H^2 - X), X = 2 T_H K^2/(sqrt(g) Theta^2):
# 2 T_H u - u^2 = T_H^2 - R^2 identically, so with R^2 = T_H^2 - X it equals X, which is the defining
# equation Theta = K g^-1/4 sqrt(2 T_H)/sqrt(2 T_H u - u^2) solved for 2 T_H u - u^2.
Rr, Xx = sp.symbols('R X', positive=True)
uu = TH - Rr
print("E4 (2T_H u - u^2) - (T_H^2 - R^2) at u = T_H - R :", sp.expand(2 * TH * uu - uu**2 - (TH**2 - Rr**2)))
print("E4 defining equation solved for 2T_H u - u^2 :",
      sp.solve(sp.Eq(Kk * g**sp.Rational(-1, 4) * sp.sqrt(2 * TH) / sp.sqrt(Xx), Th), Xx),
      " ; source's X = 2 T_H K^2/(sqrt(g) Theta^2)")
# W-0051 / D13: hbar / T_H in eV, T_H = 13.797 Gyr (management's input; Julian year)
T_H_jul = mp.mpf('13.797e9') * mp.mpf('365.25') * 86400
show("E5 hbar/T_H in eV (T_H = 13.797 Gyr, Julian)  [D13: 1.5e-33; W-0051: 'about 10^-33']", hbar / T_H_jul / eV)
show("E5 c T_H in m", c * T_H_jul)
print("\nEND source_checks.py")
```
