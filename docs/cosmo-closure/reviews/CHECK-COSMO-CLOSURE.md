STATE (Sat 5 Dec 2026, 08:24 PST, by `date`): CHECK DONE; check_words 0 in our own sentences. 12 verdicts: AGREE 1, AGREE AFTER CORRECTION 10, DOES NOT AGREE 1 (item 4). 4 alarms. Seven corrections change a result (section 4). Started 07:57 PST.

# CHECK-COSMO-CLOSURE: the independent check of parts A and B

Checker: a Claude agent, independent of the deriver, on `TR\specs\CHECK-COSMO-CLOSURE_MESSAGE.md`. Read first, in full: `GR\specs\COMMON_RULES.md`, `PROOF_GATE.md`, `PREMISE_RULE.md`, `PHYSICS_IRON_MAN_PROTOCOL.md`. Then the two reports, their briefs (`COSMO-CLOSURE_MESSAGE.md`, `COSMO-CLOSURE_PART_B.md`), the author's messages they rest on (read whole in CW), and the sources at the lines cited. No file was changed except this report and the scripts under `reviews\scripts\`. No Downloads folder was opened or listed.

**One breach of the brief, said plainly.** At about 08:05 PST I ran one `git grep` in `theory_repo` against the brief's "No git command". It returned nothing (the folder is not a git repository). Nothing below rests on it. Every other search used the Grep tool, `grep -F` or Python.

**Scripts** (each run with `python -I -B -X utf8`; output files beside them):
- `scripts\extract_sources.py`: plain text of the three August documents and the readme, section by section, equations kept as their LaTeX alt text.
- `scripts\transcript_quotes.py` (`transcript_quotes_output.txt`): the ten management quotations of part A, 4.3, looked up word for word in transcript 09e0e697. All ten were found, at the times part A gives.
- `scripts\check_cosmo_closure.py` (`check_cosmo_closure_output.txt`): my own re-run, written without the deriver's code. It parses ORH Appendix B from the HTML itself and recomputes ORH 07, 08, 24 and 26 to 31 and D13. It also covers Plancherel's identity for K, item 4 at its limit, the shared-time reading, the roots and the exact near root, (c) and (c′), and the light-time integral.
- The deriver's four scripts were re-run in my scratchpad. All four outputs are byte-identical to theirs. The SHA-256 of `source_checks.py` and `toy_spread.py` match part A's Appendix C.

---

## 1. Premise table and law list, audited first

**Part A.** The labels are right, row by row. ORH steps are UNTRACED where ChatGPT wrote them and IMPORT where they are standard physics; the October steps are labelled the same way. "DERIVED in the source" is used only for algebra the source does on its own premises. Two points:
- The table lacks one source of a quotation (O4, section 2, A1 (e)).
- Part A says the separation proof states no frequency. That is true of its words, but its P6 is a frequency premise (A4).

**Part B.** The labels of P-ID (UNTRACED, HINT-supported) and P-T (NOT ON FILE) are right (B2). Missing or mislabelled:
- *"AN-3 is the top-frequency vibration", labelled UNTRACED.* It is the author's HINT, msg_864 and msg_1384 (B4, ALARM 1).
- *Missing from the law list: light at C on each observer's own instruments (SA-5, IMPORT).* The light time of 1a and the tie of depth to places in 3.5 rest on it.
- *Missing from the law list: a registered quantum comes from an earlier moment, the retarded reading.* "Nothing is received from there" (3.3) rests on it. UNTRACED, touching an IMPORT (ALARM 4).
- *s(−T) = s(T), labelled UNTRACED.* That is right as an equation. The future half itself is the author's HINT (msg_1381), and part B does not cite it.
- *The job (item 8 of the physics instructions).* Part B names no premise of general relativity. Reading (ii) of 3.1 is exactly the merge that Document 6 names (D7b; Q6). The retarded reading is the "same-T vs. retarded" premise of the IRON MAN guardrail G.1.

**Unreviewed laws and imports the corrected verdict rests on:** D8 (HINT, on the list), P-ID (UNTRACED), P-T (NOT ON FILE), MCS A3 to A7 and CB-INSIDE (UNTRACED), SA-5 (IMPORT). Item 4 adds σ_p ≤ E·s/C (UNTRACED) and the uncertainty relation in its IMPORT form. Section 3.5 adds the IMPORT inside the DES value.

---

## 2. Part A, the recovery

### A1. Quotations word for word at their places; labels. AGREE AFTER CORRECTION

Every ORH quotation of sections 1, 4.1 and 5 was looked up in the extracted text. The October quotations were looked up in CHRIS_WORDS_v0.3.md, the two summary files of 16 October, the 13r2 return and the transcript. The MIN-1, MCS, AP1, duration-floor, RL-640 and registry quotations were looked up at their files. All stand word for word except these.

- (a) **O3 is marked "(in full)" but stops early.** W-0043 continues: "The info might miss some of the important context which is why I'm writing it here. It's in the downloads folder and is a .zip file. Please read it and ask questions" (CHRIS_WORDS_v0.3.md, W-0043). Exact text: delete "(in full)", or append those three sentences.
- (b) **Dossier §32 is not word for word.** Part A has "a frozen candidate early-regime target ... not yet derived from the repaired Dynamics". The source reads "The project has frozen a candidate early-regime target:" and "it is not yet derived from the repaired Dynamics". Exact text: quote those two strings.
- (c) **Section 5, item 1, has the wrong place.** "Many mathematical paths can map to fewer finite record-equivalence classes backward." stands in ORH §00 (CLUE 3), not §09. Exact text: "The first end, ORH §00 (CLUE 3):".
- (d) **Row 1's label quotation is in §03, not §02.** "draft changes, not ratified authority" is in §03 ("Interdependence · 4.2/4.3 drafts ... These are draft changes, not ratified authority."). §02 itself says "The draft physical Interdependence block defines".
- (e) **O4's quotations are not in the file part A names.** "Your quick explanation maps onto them exactly" and "That's your "granularity reaches infinity, then we can measure one point"" are in the session's chat reply of 2026-10-17 00:53:28 UTC (transcript 09e0e697). `ledger\cosmology_records_summary.md` holds neither; it holds only the ball "r_R = c√(T_H² − L²)". Exact text: "Management's reply of 00:53 (transcript), with its summary file `ledger\cosmology_records_summary.md`".
- (f) **Typographic points only.**
  - Row 20: the source has "A loss of distinguishability ... remains accessible at comparable finite cost".
  - Rows 15 and 20: the source capitalises "The effective energy degrees of freedom" and "The resource tuple".
  - Section 1: W-0043 is typed "some  info", with two spaces.
  - Part B, heading 3.7: msg_1381 is typed "smallest at the persent". COMMON_RULES keeps the author's words as typed.

The step labels (HINT, IMPORT, UNTRACED, DERIVED in the source, mathematics) are right in every row I checked: all of 4.1, 4.3 and 6.2.

### A2. The source's arithmetic, re-run. AGREE AFTER CORRECTION

Every printed number agrees with my independent re-run (12 digits shown):
- T_x = 6.74298117276 × 10⁻²¹ s; I_q = 0.49999999999652801403.
- 𝒜 = 2.20352261215 × 10³⁰; η = 4.53818805618 × 10⁻³¹.
- r_R(1 s) = 2.79756390827 × 10¹⁷ m; ℓ_rec(1 s) = 1.26958711149 × 10⁻¹³ m.
- K = 1.55426105558 MeV√s; RMS 0.0113436233673; largest 0.044484301391.
- K_train = 1.54924937364; hold-out RMS 0.0164303594529; hold-out largest 0.0475653415759.
- ħ/T_H = 1.5117401096 × 10⁻³³ eV.

The 29 rows parsed from the HTML reproduce the source's own "model MeV" column to its six printed digits.

The claim that the printed η = 1/𝒜 requires (30χ/π²)^(1/4) = 1 holds to the printed digits: the product of the printed values lies between 0.999838 and 1.00051.

**One recovered formula is wrong** (row 21, last column). Part A writes "ℓ_rec(u) at small u equals ħc/(K√u), with T_H cancelling". The leading term of η·r_R is **ħc√u/K**, which is proportional to √u, as ℓ_rec = η·r_R must be. The form ħc/(K√u) also has the wrong dimension (m/s). Both forms agree at u = 1 s only, which is the one value the deriver's script tested. At u = 4 s:
- η·r_R = 2.53917422299 × 10⁻¹³ m = ħc√u/K;
- ħc/(K√u) = 6.34793555746 × 10⁻¹⁴ m.

Exact text: "Also, ℓ_rec(u) at small u equals ħc√u/K, with T_H cancelling (re-run)." T_H cancels as stated.

### A3. What the source does not state: does the list hold, is it complete, was anything added? AGREE AFTER CORRECTION

The nine items hold, each with both ends at its place (apart from the place correction in A1 (c)). The list is not complete. The source leaves four more steps unstated or open, which part A's rows label but its section 5 omits. Exact text to add:
- "10. **Why one quantum per correlation volume.** ORH §16: "A minimally structured energy-density ansatz takes one characteristic record quantum"; "BB-GRN-4.0 does not itself derive this energy density; it is a candidate bridge"."
- "11. **Why the record capacity is area-like.** ORH §13: "The area-to-record-capacity identification remains a hypothesis."; §20: "If the new record geometry makes N_rec area-like"."
- "12. **The redshift law and the source-clock law.** ORH §43: "The remaining six are open." (table: "Redshift law OPEN", "Source time dilation OPEN"); §44: "The function 𝒵 must be derived from the same transformation"." Part B's comparison rests on this item ("ORH has no share s at all").
- "13. **The first record cell.** ORH §36: "The parameter is therefore intentionally left unconstrained rather than reported with false precision.""

Added beyond the source: only the formula of A2 and the misplaced source of A1 (e). Nothing else in the recovery goes past the source.

### A4. The finding on msg_864. AGREE AFTER CORRECTION

These parts are carried by the sources:
- A FLOOR for each profile (`excluded`, `literal_separation`, `axis_separation`: an excluded ellipsoid, the same for a and −a by `overlap_neg`).
- A common floor only on P6 (`ruler_floor` takes hP6; MIN-1: "Compact widths can shrink across the class").
- No action (sources_found: "The geometric overlap proof contains no action unit at all").

Two corrections.

**(i) "States no frequency" is true of its words but weaker than its mathematics** (no watering down, item 9). By Plancherel's theorem, K is the second moment of the profile's spectrum. I checked this exactly on a compact profile: ∫f′² = π², and (1/2π)∫k²|F|² dk agrees to 5 digits under oscillatory quadrature. So P6 is a frequency premise. Exact text to append to 6.1, "A largest frequency":

"By Plancherel's theorem (mathematics), K_ij = ∫∂_i f ∂_j f is the second moment of the profile's four-dimensional spectrum. So P6, K_f ≼ Λ²h over the class, is a common bound on the root-mean-square wavenumber of every profile in the ruler h, taken as a premise; the common floor √(2(1 − η_max))/Λ follows from it. As in the published step, whose A6 bounds the mean frequency, the direction is the bound (premise) to the floor (result). Neither proof states or derives a largest frequency of each component."

**(ii) "Minimum size" is a UNIT on file, but the word "minimum" is the author's.** Exact text for 6.4:

""Whatever the vibrations is our "minimum size"": on file it acts as a UNIT, a reference length (MIN-1 `three_anchors`; registry entry 3.3). That the same vibration is also the least size, as the author's word "minimum" says, and as his msg_1384 says of time ("It will define the minimum clock tick."), is the author's HINT. No derivation on file makes the unit a floor, and none shows that it is not one." (ALARM 1.)

---

## 3. Part B, the test of the candidate

### B1. The comparison with October, and msg_1403. AGREE AFTER CORRECTION

The five shared features and the five differences stand at their sources. The algebra of difference 3 is right: from L_max = √(T_H² − b²) with b = αħ/(ηE), E·√(T_H² − L²) = (α/η)ħ.

The reading of msg_1403 is right: L is "lookback time in the record reconstruction" (ORH §10), cL is a length, and no clock is named (ORH §11; dossier §34).

Corrections:
- (a) **Difference 2 states a direction the source does not.** ORH §36 has u_g "gives" r_min and "a finite maximum record-active energy" E_max. Exact text: "In ORH the first finite record interval u_g and the largest energy E_max are tied by §36; neither fixes T_H, which "is put in by hand"."
- (b) **Difference 3: "(with α = 1)" names the wrong condition.** §24's η = 1/𝒜 rests on (30χ/π²)^(1/4) = 1, and α does not enter 𝒜. Exact text: "(with (30χ/π²)^(1/4) = 1, as part A found; α/η is then 2.2 × 10³⁰ with α = 1)".
- (c) **1a states a divergence the mathematics does not carry.** It reads "Where f falls toward zero along the path, L grows without bound for a path of finite rods' length." Whether it does depends on how f falls: ∫dℓ/ℓ diverges, while ∫dℓ/√ℓ = 2. Exact text: "Where f falls toward zero along the path, ∫dℓ/f can grow without bound or stay finite, depending on how f falls; on every path with f ≥ f_min > 0 it is finite (D7)."
- (d) **1a item 3, "Does the candidate need a four-dimensional norm at all? No.", stands without the author's request.** Exact text to set beside it: "The author (msg_1368): "We've defined causual boundary as a function of f dot dr. Now, we need to define it as a function of 4D distance." This "No" is about the project manager's equation only (UNTRACED). In the candidate, the tie of time to places sits inside s(T), through the light time along the path (D7)." (ALARM 3.)
- (e) **msg_1402 is not cited** ("I think it's pretty similar"). PARTLY does not read against it: the five shared features are what it names. Cite it in section 1.

### B2. The verdict; P-ID and P-T; the shared-time reading against (I2) and msg_1119. AGREE AFTER CORRECTION

**What stands.** CLOSES IN FORM, and THE VALUE NEEDS E_cap and s_P(T): I agree. Three things are also carried:
- P-ID is UNTRACED and HINT-supported, and no message states it as an equation.
- P-T is NOT ON FILE. D10 itself says the own reading of a time of a given make "is not on file".
- Reading (ii) puts the boundary at f = ħ/(E_cap·T_H), with no f_P in it (my script). (I2) reads "no place lies on both" (Q2, BOUNDARY_DERIVATION). The author (msg_1119): "if a net force is required to move from one frame of reference to another, then they have different event horizons." Under reading (ii), both fail for observers on platforms with f_P ≠ f_Q.

**Corrections.**
- (a) **"Items 1 and 5 only" is weaker than part B's own steps** (no watering down, item 9).
  - Section 3.7 shows that item 3, for the past, holds in form on exactly the premises of items 1 and 5.
  - Item 4 follows in form with the constant ½ (B3c).
  - Exact text of the verdict: "CLOSES IN FORM (items 1 and 5; item 3 for the past, on the same premises, with T_min read as the strict floor received from depth T, T_min/s(T); item 4 in the same form with the constant ½ in place of 1, on the further UNTRACED premise σ_p ≤ E·s/C), THE VALUE NEEDS: E_cap and s_P(T)."
  - In the state line and in section 6, "items 2 to 4 do not follow as stated" becomes: "item 2 does not follow as stated; item 3 follows for the past and needs s(−T) for the future; item 4 follows in form with ½".
- (b) **Reading (i) states a sufficient condition as a necessary one.** It reads "only if s_P(T) is the same function for every observer" (3.1, and again in section 6). Exact text: "only if every observer's share takes the value T_min/T_H at one common own depth T_H, which is not on file".
- (c) **P-ID's supporting hints are incomplete.** Add: msg_179 through D4 (the causal boundary is the edge of what P observes); W-0047 ("The ball is the observable universe."); msg_1368 ("The big bang ties into the idea of a the causual boundary."); msg_1381 (the limit of the causal boundary and "the size of the observable universe"). None states the equation, so the label stays UNTRACED.
- (d) **Reading (ii) needs the premise of general relativity it touches, and where the burden falls.** Exact text: "One surface for every observer is the merge, the premise of general relativity that Document 6 names (D7b; Q6). Under (ii) the candidate would bring it in through P-ID with P-T(ii). Both are not on file, so the conflict with (I2) and msg_1119 decides against that pair, not against the author's words." (ALARM 2.)

### B3a. "With D8's constant ε there is one root, not two." AGREE AFTER CORRECTION

**Recomputed.**
- With ε one fixed number and s strictly falling, E_cap·s(T) = ε has one root.
- The candidate's equation is a different equation: it fixes ε and the depth together.
- g(T) = s(T)·T has g(0) = 0 and g′(0) = 1. So wherever g rises above T_min, there is a near root T₁ = T_min/s(T₁) > T_min.
- Part B's 3.3 says the near root "appears only when" ħ/T is the floor at every depth. That is stated too strongly: part B's own next sentence gives it as a self-consistent T_H.
- Part B's "ε = E_cap and κ = 0: an edge at zero depth" is an approximation. The number test admits none. Exactly, ε = E_cap·s(T₁) and κ = ln(T₁/T_min). For toy (i) at T_min/τ = 10⁻³, κ = 0.00100100150267189, not 0.

**Exact text for 3.3 and section 6, item 2:**

"With D8's ε one fixed number, E_cap·s(T) = ε has one root for a share that falls with depth. The candidate's equation fixes ε and the depth together. Wherever s(T)·T rises above T_min, it has a near root T₁ = T_min/s(T₁), just above T_min, and it has a far root when s falls faster than T_min/T. Read with P-ID, the near root is a second self-consistent edge, at depth T₁, with ε = E_cap·s(T₁) and κ = ln(T₁/T_min). That gives two values for the one constant ε of D8, and which, if either, is the edge is not derived. Read as "the least step at the present", the near root needs the floor ħ/T at every depth, a registration statement other than D8 (HINT only: msg_1374, msg_1381)."

Item 2's readings still do not follow (T_min is a strict floor, not a step; the future half needs s(−T)). That conclusion stands.

Further wording points:
- In 3.3, "puts the edge at the least step itself" becomes "puts the edge at the floor T_min itself".
- In section 6, "A share with 1 + z in proportion to depth gives one root." is one chosen case standing as a reason (gate 5a). Exact text: "Every share with s(T)·T not falling back below T_min beyond the near root gives one root (for example 1 + z in proportion to depth, toy (ii))."
- The three named shares of 3.3 stand outside the toy box. They carry nothing beyond the general condition, so mark them as instances of it (G3, G8).

### B3b. ħ/E_cap is not Granularity's least step (π times larger in the example). AGREE

Recomputed at the Lean (`LeastStep.lean`, `ms41_facts` line 238 and `route_not_least` line 264). For the MS (41) packet, Q = ħ and E = 2ħΩ. Its floor at η = 0 is 1/(2Ω) in time and its least passing step is π/(2Ω): a ratio of π. `least_step_bound` is strict (line 356).

Two wording points, which change no result:
- In 3.2, "(1 − η_max) times π on the example least step" becomes "π on the example least step (at η = 0)". No formula κ = (1 − η_max)π is on file.
- In 3.4, "It replaces the unknown T_H with the unknown T_min = ħ/E_cap" contradicts part B's own verdict. Exact text: "It replaces the hand-set T_H with the unknown s_P(T); E_cap, equivalently T_min, is needed with or without it (D9: κ = ln(E_cap/ε))."

### B3c. "Item 4 gives only ħ/2, as an inequality." DOES NOT AGREE

**The step.** Part B sets σ_x = C·T for any quantum and reads the result, E·s·T ≥ ħ/2, as an inequality. But msg_1381 names a limit: "the limit of the causual boundary is where the size of mass is so small that the unvertainy in the position is the size of the observable universe." At that limit, the least position spread equals the size: ħC/(2E·s) = C·T. This gives **E·s·T = ħ/2, an equality on the boundary** (my script), with E·s·T ≥ ħ/2 on the side where the spread fits. That is the structure part B itself gives D9 in 3.2: an equality on the boundary, an inequality for registration.

The candidate said "of the order of ħ", and ħ/2 is that. The factor ½ is right, and the two routes still do not give one constant (3.2).

Exact text for 3.8 and section 6:

"Item 4 rests on σ_p ≤ E·s/C (UNTRACED), with its equality case for the least spread, and on msg_1381's limit (HINT). On those it gives E·s·T = ħ/2 on the boundary: the same form as item 1, "of the order of ħ" as the candidate says, with the constant ½ where item 1 has 1."

Move item 4 from "What does not follow" to the form list (B2 (a)).

### B4. The added test (a), (b), (c), and the use of msg_860. AGREE AFTER CORRECTION

**(a) The label is wrong** (ALARM 1). Part B writes "Not on file. They are different kinds of quantity" and calls the identification "a new identification (UNTRACED), with no statement on file". The author's words state it as a HINT:
- msg_864: "Whatever the vibrations is our "minimum size"";
- msg_1384: "the fundamental frequency will be a constant, we can call it F. It will define the minimum clock tick."

Exact text: "Not derived on file. The identification is the author's HINT (msg_864, msg_1384). On file AN-3 acts as a unit (MIN-1 `three_anchors`), and the top frequency as a bound (K-X.13, NOT FIXED). Nothing on file shows that they are different quantities, and nothing derives that they are one." Make the same change in the section 4 premises list (item 1), in the section 8 table, and in section 6 ("(a) is the author's HINT; it is not derived").

**(b) holds, with the speed premise as HINT** (msg_860, "this is just a guess", quoted exactly; MIN-1's SPEED-1 note quoted exactly). Add: "λ₀ is the vibration's wavelength (msg_1384: "I think it was wavelength"). If AN-3 registers a size L₀ in place of a wavelength, then F = f·C/(2π·L₀), with the mode's factor f of MIN-1's Forms table (ω = fC/L₀), and (c)'s relations carry f."

**(c) holds exactly.** My sympy check gives E_cap = hF, 1/F = 2π·T_min/(1 − η_max) and 1/F = h/E_cap. The relations are consistent with MCS (31), d₊ ≥ hc/(2πE_cap).

**(c′) holds and is stronger than stated.** `pure_time` (Pairing.lean:265) takes only 0 < Q, 0 < E and A4. Exact text: "With every ω_j ≤ ω_max, |Δt| ≥ (1 − η)/ω_max follows without A6 and without A1." I checked numerically that Q/E ≥ 1/ω_max over 2000 random packets.

### B5. s(T): the loop reappears; the DES value at its primary publication. AGREE AFTER CORRECTION

**The loop.** "The loop reappears inside s(T)" is carried. W_T(P,x) = ln(f_P/f(T,x)), and f is fixed by the whole arrangement (I3). Unless the arrangement beyond the edge is arranged to leave the clock-rate ratio unchanged, s along the path depends on it too.

**The DES value, read at its primary publication.** White et al. (DES Collaboration), Monthly Notices of the Royal Astronomical Society 533(3), 3365–3378, doi:10.1093/mnras/stae2008, published 21 August 2024. Its abstract:
- "using the light curves of 1504 Type Ia supernovae from the Dark Energy Survey", over 0.1 ≲ z ≲ 1.2;
- "parametrizing the observed duration as" Δt_obs = Δt_em(1+z)^b;
- "find b = 1.003 ± 0.005 (stat) ± 0.010 (sys)".

The digits agree with part B. The value is s against redshift, and never against depth: the form, the paper's equation 2, holds (1+z) only. Part B quotes the arXiv v2 wording ("parameterising"). Exact text: cite the journal publication, with its wording "parametrizing".

On the label: the value also carries the premise that Δt_em, the emitted duration, is of one make across the sample (D3's "given make", in our terms). That premise is an IMPORT inside the OBSERVED value, as part B already says of the light-curve reduction.

**"No raw observation gives depth" is stated too strongly.** The timing of a returned signal is a raw light time for nearby bodies. Exact text: "For the sources at the depths s(T) needs (the DES sample, 0.1 ≲ z ≲ 1.2, and deeper), no raw observation on file gives depth: every depth passes through a premise on how a received power or an angle falls with distance (IMPORT)."

**"No s is on file for depth into the future: nothing is received from there."** This is ALARM 4. Exact text: "No s for depth into the future is on file. On D7 with SA-5 (IMPORT), and on the reading that a registered quantum was sent at an earlier moment (UNTRACED), D9's edge, built on received quanta, has no future side. The author's msg_1368 ("the causal boundary extends forwards and backwards") and msg_1370 ("we're not looking back in time") stand against that reading. Which yields is not yet understood."

### B6. Section 5: the six things "The grain" would have to hold. AGREE AFTER CORRECTION

Each of the six is carried by its source: the register entry (`plan\add_msg1400.py`), GRN-20, GRN-25, NEAREST (PRINCIPLES v0.7), RL-640 ("Yes, the grain is the crossing (Recommended)"), D10, and the duration-floor review ("Open: changes of internal values only").

Corrections:
- **Item 3:** take the AN-3 identifications with the labels of B4.
- **Item 2:** add that P6 is a root-mean-square frequency premise (A4).
- **Add item 7** (completeness): "Whether the grain is a lattice of allowable positions, as the author's W-0077 says ("The allowable positions on the space is quantisized (and has a grain)."), or only a floor on each step. The published step says of itself: "It does not establish equal steps, an integer coordinate lattice, a common cosmic clock, or an attained global minimum over all possible profiles." (MCS, line 339)."

---

## 4. Totals, and the corrections that change a result

**Verdicts:** 12 in all.
- AGREE: 1 (B3b).
- AGREE AFTER CORRECTION: 10 (A1, A2, A3, A4, B1, B2, B3a, B4, B5, B6).
- DOES NOT AGREE: 1 (B3c, item 4: "as an inequality" and "does not follow"; at msg_1381's limit the route gives the equality E·s·T = ħ/2).

**Corrections that change a result:**
1. **Item 4** follows in form with the constant ½, on σ_p ≤ E·s/C (UNTRACED) (B3c).
2. **Item 3** follows in form for the past, on the premises of items 1 and 5. The verdict's "items 1 and 5 only" is corrected (B2 (a)).
3. **(a)** "AN-3 is the top-frequency vibration" is the author's HINT (msg_864, msg_1384), not UNTRACED with "no statement on file" (B4).
4. **The near root** is a root of the candidate's own equation, as a second self-consistent ε. Exactly, ε = E_cap·s(T₁) and κ = ln(T₁/T_min), not 0 (B3a).
5. **Reading (i)** needs one common value of the share at one common depth, not one function (B2 (b)).
6. **Part A, row 21:** ℓ_rec ≈ ħc√u/K, not ħc/(K√u) (A2).
7. **Part A, 6.1 and 6.4:** P6 is a root-mean-square frequency premise, and "minimum" in "minimum size" is the author's HINT (A4).

## 5. Alarms, each with its premises

1. **"(a) does not hold on file: AN-3 is a UNIT and the top frequency is a bound" (part B), and "msg_864's "minimum size" is a UNIT" (part A)**, against msg_864 ("Whatever the vibrations is our "minimum size"") and msg_1384 ("It will define the minimum clock tick.").
   - Premises: AN-3's wording in ANCHORS_candidate2 (an assistant's classification, UNTRACED); MIN-1's units algebra (mathematics, DERIVED, whose reading "This fixes a unit system" is Codex's, UNTRACED); K-X.13 (NOT FIXED).
   - The classification is UNTRACED, so the result decides nothing. The hint stands against it.
2. **Reading (ii): one edge for every observer**, against msg_1119 and (I2).
   - Premises: P-ID (UNTRACED); P-T(ii) (NOT ON FILE); ε = ħ/T_H (HINT, msg_317); D9 (DERIVED given D8, HINT).
   - It decides against P-ID with P-T(ii). The premise of general relativity it touches is the merge.
3. **"Does the candidate need a four-dimensional norm at all? No."**, against msg_1368 ("Now, we need to define it as a function of 4D distance.").
   - Premises: the project manager's equation (UNTRACED); D9 at one moment (DERIVED given D8, HINT); D7's light time (SA-5, IMPORT).
   - It decides nothing against msg_1368.
4. **"No s is on file for depth into the future: nothing is received from there"**, against msg_1368 ("the causal boundary extends forwards and backwards"), msg_1381 ("this includes in the past and future"; "in some point in the past and future, we all become one") and msg_1370 ("we're not looking back in time").
   - Premises: D9 built on received quanta (D8, HINT); D7 with SA-5 (IMPORT); a registered quantum sent at an earlier moment (UNTRACED; the "same-T vs. retarded" premise of the IRON MAN guardrail G.1).
   - It decides nothing against the author's words.

**Not alarms, read and recorded:**
- PARTLY beside msg_1402 ("I think it's pretty similar"): there is no conflict (B1 (e)).
- Part A's "the solution was ChatGPT's of August" beside msg_1381 ("codex solved it"): it rests on the author's own W-0043 ("info from a few chatGPT discussions"), and there is no conflict in substance.

## 6. Searched

- Searched: CW, msg_139, 149, 317, 318, 320, 327, 611, 860, 864, 865, 867, 868, 1119, 1243, 1247, 1368, 1370, 1371, 1374, 1381 to 1384, 1397, 1399, 1400, 1402 and 1403, each read whole. Every quotation of them in part B matches, except the typo of heading 3.7. check_words on part B: 0 in our own sentences.
- Searched: CHRIS_WORDS_v0.3.md, W-0042 to W-0051; IDEA_HINTS_v0.1.md, section M.
- Searched: transcript 09e0e697 (`HOME\.claude\projects\C--Users-user\09e0e697-e65c-4796-9939-1bd069aa2d81.jsonl`), the 16 to 17 October window, for ten quotations (`transcript_quotes.py`). All ten were found.
- Searched: the October archive. SHA-256 of all four files match part A. The three HTML files were extracted to text, and every quotation of part A, sections 1, 4 and 5, and of part B, section 1, was looked up there.
- Searched: `ledger\cosmology_records_summary.md`, `ledger\calc_2026-10-16_ball_vs_lightcone.md` and the 13r2 return (`ball_calibration_report.md`, `proposed_blockers_r2.md`). Their hashes match.
- Searched: MIN-1 `README.md` and `reports\sources_found.md` (hashes match); `Geometric.lean` lines 63 and 219 to 283; `minimum-scale\MinimumScale\LeastStep.lean` lines 238, 264 and 356; `Pairing.lean` line 265.
- Searched: the published `Minimum-Collapse-Step.md` (SHA-256 3006f619cdc52041 matches), lines 20 to 60, 109, 122, 150 to 349, 416 and 550.
- Searched: `doc6\derive\BOUNDARY_DERIVATION.md`, D1 to D12, STOP 2, Q1 to Q6 and (I2).
- Searched: OBJECT_GRANULARITY_v0.3_candidate (GRN-20, K-X.13); PRINCIPLES_DRAFT_v0.7_candidate, lines 67 to 69; ANCHORS_candidate2, AN-1 to AN-3; THINGS_THAT_JUST_ARE, entry 3.3; THEORY_COMMON, section 2a; DECISIONS RL-640; DURATION_FLOOR_REVIEW_v0.1; Duration_Floor_Proof; AP1_RESULT_FOR_CHRIS_v0.1; `lean\gemini\Proofs\SR\LightInertia.lean` (LI-1); COLLAPSE_DOMAIN_DERIVATION, P14.
- Searched (web, physics terms only): "slow supernovae show cosmological time dilation out to z ~ 1 Dark Energy Survey light curve width b = 1.003". Read the journal page (doi:10.1093/mnras/stae2008, academic.oup.com) and the OSTI record.
- Not opened: any Downloads folder. The separation proof was checked only through MIN-1 and the Lean, as the brief says.
