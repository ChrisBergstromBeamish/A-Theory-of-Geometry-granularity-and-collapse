# CHECK-DERIVE-THEOREM-A-N · the independent check of `derive\DERIVE-THEOREM-A-N.md` (`gr-doc5-at-once` a3; O2, E1; DERIVE-T NU-5)

**State: DONE.** Sunday 6 December 2026 (by `date`): read and computed 05:35 to about 05:50 PST; stopped by a usage limit; resumed 06:22 PST on another login (no finished step redone); written from 06:25 PST. GR_PROMPT.md read; PROOF_GATE.md read; PHYSICS_RULES items 7 to 14 (handed by the harness); THEORY_COMMON not read whole (the brief did not name it; its line 52, the archive search, read and used). Template T2 of `specs\THEORY_STEP_BRIEFS.md` with T1 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md` (its eight points), and the standing additions (no sub-agents: none spawned; searches only inside named folders). Checked file: `derive\DERIVE-THEOREM-A-N.md`, sha256 `737a879d…1af68`, last written 05:34 PST, unchanged during the check. Own scripts in `reviews\CHECK-DERIVE-THEOREM-A-N_work\` (`slip_diff.py`, `check_ta_n.py`: 21 lines, 21 True, exact arithmetic). Own Lean in `LEAN\patterns_codex2\check_theorem_a_n\` (an exact copy of the deriver's file, compiled: exit 0, both cards on `propext`, `Classical.choice`, `Quot.sound`; a second copy with witnesses for every hypothesis set, compiled: exit 0, no `sorry`, the same three axioms). No `lake build`; nothing written in `patterns`, `patterns_codex` or `gemini`; no file of the deriver changed.

**Result in one line.** The mathematics of TA-1 to TA-5 and the two cards is exact and general and agrees with my recomputation. Six places say more than their carriers, or name fewer hypotheses than they use: the V0 finding as told to the author (a condition dropped), TA-6 (an unnamed hypothesis: the per-part form of the clock term), A3 (i)'s "READ-AO reproduces itself" (not carried), R2's "elsewhere the per-part maps differ" (not carried), decider (a) (its instrument is the page's NU-15 as written), and the at-once sentence of section 9 (A3.4's at-once clause used as a source). One place says less than the mathematics: TA-6's reach is every part at a positive distance from l, with onset at T₀ itself. 18 corrections (21 replacements), each with exact old and new text (section 7).

---

## 1. The slip: the backup against the report

`slip_diff.py` (output `slip_diff_output.txt`), byte level and character level, line ends normalised for the text comparison:

- **The four phrases.** The replacement made four phrase forms read "the integral of f · dr along a path between". They stand at **seven places**, not four:
  1. "the integral of f · dr between every two places of k's parts": line 56 (results table, TA-4) and line 163 (TA-4, its second occurrence there);
  2. "the integral of f · dr between every two parts of the instrument": line 62 (results table, R2), line 195 (section 7, R2) and line 286 (objection 9);
  3. "the integral of f · dr between them": line 163 (TA-4, its first occurrence);
  4. "the integral of f · dr between k's own places": line 289 (objection 12).
  Each is an insertion of "along a path" and nothing else.
- **No backslash, formula or Lean text was changed by it.** No changed span holds a backslash or a formula character. The two code fences (the Lean statement of `at_once_from_energy` and Card 1) are identical character for character. The rise in backslashes (68 to 72) and backticks (296 to 308) comes only from line 313, which was added after the backup.
- **A side effect the deriver did not report.** The backup has LF line ends (312); the report has CRLF (313). Text-mode Python writing on Windows does this, so it is most likely the replacement's. No visible character changes, and no hash on file names the report.
- **Three further changes stand between the backup and the report** (the backup is from 05:33, the report from 05:34). They are line 3's times ("written from 05:28 PST (by `date`; the finishing time and" became "written 05:28 to 05:34 PST (by `date`;"), NU-T4 on line 205 (a phrase naming an order of approximation, which the word list forbids, became "that is, the second derivatives in the places of the law of the clocks at N clock rates"), and line 313 (the "Finished" line). They are plain text, and they keep the meaning: NU-T4's new wording removes a forbidden phrase and says the same thing. The diff cannot tell which tool made them; the deriver reports the file tools.
- My own slip, told: in my scratch Lean folder I renamed a namespace in a fresh copy with `sed`. I deleted that copy at once and redid it as a plain copy, edited only with the file tools. Nothing of the deriver's was touched.

## 2. Premise table and law list: the audit before recomputing

| Row | Label in the derivation | Audit |
|---|---|---|
| A3.1, A3.2 | DEFINITION | Correct (GR_PROMPT §4). Each use is named: `hE`, the entries, the jump. |
| A3.3 with SR-P | DEFINITION; IMPORT, reduced | Correct. Used only for m_a = γμC² and R2's map. |
| L2 | DERIVED (Lean, REV-11) | Correct (`energy_rate_eq_mismatch_power`, AtOnce.lean line 216, on A4 and H2). |
| DT-8 (iii) | DERIVED in DERIVE-T, checked | Correct (DERIVE-T line 171; CHECK-DERIVE-T 5.4). |
| M-2 | UNTRACED for change in time | Correct (`free_amount_rate`, Motion.lean line 436: "UNTRACED for an arrangement that changes in time"). |
| A4 | IMPORT | Correct. |
| V0 | HYPOTHESIS, UNTRACED | Correct: AtOnce.lean line 466, "H3, V0 (HYPOTHESIS, UNTRACED)"; the page's 3.2 table, "UNTRACED"; SPEC P8. The author neither confirms nor denies it (msg_1256, found word for word). |
| H1, H2, H4, H5, COL, U | as Document 5 | Correct (the page's 3.2 table). |
| READ-AO | READING | The label is correct. Its standing at N clock rates is narrower than A3 (i) says: corrections 7 and 8. |
| 𝔇-CLK | IMPORT, comparison side, under test | Correct. It is used only as the premise whose consequences are derived. |
| CS | DERIVED with STUB-AT-ONCE | Correct (Clock.lean lines 77 to 80 and 326). Its derivation's `hrest` (every other entry has derivative zero in the probe's place) is where NU-T1 sits: named in NU-T1. |
| W-A3 | UNTRACED at N clock rates (NU-T1) | Correct, and load bearing for TA-6, A3 and the physics-item-8 finding. The report to the author omits it: correction 2. |
| INF, CONT | DEFINITION | Correct. |
| **missing: PC** | (not in the table) | TA-6 step 4, A3 (ii) and R1's third bullet use it: the clock term is a sum of per-part terms, each fixed by the part's state and the clock data at its place. Without it the cancellation fails (section 3, line TA-6b). It is DT-8 (iii)'s form, wider than M-2's, and CHECK-DERIVE-T 5.4 states the same condition for Theorem B. Corrections 3 to 6. |

**What came in silently** (point 1 of T1):
- One number carried across observers: none.
- Zero divergence used as conservation: none.
- General relativity's description of a region taken as given: none (𝔇-CLK is only the premise under test).
- Straightest paths: none.
- A delay in our own description: none.
- A place singled out: none. L appears only beside the no-difference sentence; G4 passes.
- Paper 1: absent.
- An older document as a source: one sentence, correction 16. Section 9 cites A3.4 for "every change acts at once". The page and SPEC P1 say that clause is what Document 5 derives and is never used.

**Law list:** complete except PC (correction 6 adds it to the line of unreviewed laws). No law is offered to be imposed, and every place where the derivation stops names what is not yet understood.

## 3. Recomputation (own scripts, exact arithmetic; own Lean)

`check_ta_n.py` → `check_ta_n_output.txt`, **21 of 21 True**. The members have n = 1 to 7 parts and d = 1 to 4 distance coordinates, with K random. The outcome sets include repeated velocity differences and linear combinations, so that relations among v and the outcomes exist. Every equivalence was tested on members of both kinds. The lines:

- **TA-1 (i)** holds exactly on 1 500 members.
- **TA-1 (ii), necessity**, holds on 1 500 members.
- **TA-1 (ii), both directions with free values, finite dimensions:** a V0 list with `hE` exists exactly when the values meet every relation (1 050 members where one exists, 450 where none does).
- Two outcomes with the same velocity differences and different X′ admit no V0 list (300 members).
- **TA-1 (iii)** holds in both directions (772 members on the class, 728 off it).
- **TA-1 (iv)**, the identity with every agreeing ℓ (328 members with full span) and the iff, both hold.
- **TA-2** holds.
- **TA-3 (a)** holds. **TA-3 (b)**: F = −∇𝒰 leaves Ψ_m(v) ≠ 0 on 796 of 800 members.
- **TA-3 (c)** and **(d)** hold. **TA-3 (e)**: the law of (b) meets V0 exactly when Σ_K δm_c Λ_c = 0, and that gives S1 = 0 (2 676 changes where it fails).
- **TA-4**: the shift by r and the uniform-θ′ zero hold (2 000 members). **The f·dr condition is sufficient, not necessary**: S1 = 0 with θ′ not uniform on the exchanging parts on 1 634 of 2 000 members. The exact condition is (f δm) ⟂ θ′.
- **V0 at one change**, under the at-once reading with the jump kept (Σ_K f δm = 0): a V0 law exists on 386 outcome sets and none on 214.
- **C1 (ii)'s hypothesis set at one change is not empty**: S1 = 0 at every outcome of a full span, the jump kept, and ψ changed, on 340 of 400 members. Note that ψ unchanged on K's own entries with δm ≠ 0 needs a clock map with structure: 0 of 400 generic members have it.
- **TA-6a** (per-part clock term under 𝔇-CLK): the probe's X-differences agree and cancel, and TA-1 (i) holds in α and β with the same F exactly when 𝒰′^β = 𝒰′^α on the probe's entries.
- **TA-6b**: a clock term whose probe difference depends on l's state does not cancel (580 of 600 members). **PC is needed.**
- **READ-AO returned by the clock step** (sympy, Φ any function): the probe's ψ per unit amount has ∂/∂m_c = ∂_{x_P}Φ(x_c; x)/m_P. This is zero only where the clock rate at x_c does not depend on the probe's place.

The deriver's `check_theorem_a_n.py` (13 of 13) agrees wherever the two overlap. Its TA-6 line tests only the subtraction step. Its "TA-1 (ii) on S1" line tests the relations among the outcomes alone, which decides the question only where v is not in their span, as its own note says. My line includes v.

**Lean.**
- `DeriveTheoremAN_copy.lean` (sha256 `051dad61…0b927`, identical to the deriver's) compiles with `lake env lean` from `patterns_codex2` (exit 0, 6.6 s). `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for both cards.
- `CheckTheoremAN.lean` (sha256 `e2889f66…7e3b5`, log `witness_compile.log`) compiles with exit 0, no `sorry`, the same three axioms. It is the copy plus witnesses:
  - `card1_witness_beyond`: every hypothesis of Card 1, the full span included, holds with X′ ≠ X. The card applied to it gives F ≠ −∇𝒰 there.
  - `card1_witness_class`: the published class, X′ = X, is not empty.
  - `card2_witness`: (c)'s hypotheses hold with S1 = 1 ≠ 0.
  - `card2d_witness`: the jump is kept and the sum is nonzero for unequal θ, zero for equal θ.

  No hypothesis set is empty. The witnesses use one or two parts because a witness needs only one member; they carry no result.

## 4. Verdicts, one per numbered statement

| Statement | Verdict | Reason or computation |
|---|---|---|
| TA-1 (i) | AGREE | Lean; script, 1 500 members. Exact. |
| TA-1 (ii) | AGREE | Necessity: Lean. The converse is not claimed: it holds wherever the span of v and the outcomes has finite dimension (script, both ways). It fails for an infinite-dimensional span; see section 5, test 2. |
| TA-1 (iii) | AGREE | Both directions: Lean and script. Exact, general. |
| TA-1 (iv) | AGREE | Lean; script. |
| TA-2 | AGREE | Algebra; script. |
| TA-3 (a), (b), (c), (d) | AGREE | Lean (Card 2) and script. Their reading READ-AO is a premise; its N-clock standing is correction 7. |
| TA-3 (e) | AGREE | Exact (script). "The law that keeps the amount" there means the law of (b); C1 (ii) gives the closed class, as the text says. |
| TA-4 | AGREE | Exact. The f·dr form is the place-free sufficient condition, as NU-T5 says, and orthogonality is the exact one (script, 1 634 members). The brief's compressed sentence ("zero where … not changing") must keep "sufficient". |
| TA-5 | AGREE | Algebra; script. |
| TA-6 | AGREE AFTER CORRECTION | Corrections 3, 4, 5, 6: PC is used and unnamed (TA-6b). Correction 9: the conclusion reaches every part at a positive distance from l, with onset at T₀ (as written it reads narrower than the mathematics). |
| A3 (i) | AGREE AFTER CORRECTION | The formula's condition is right for f(T, ·) as a whole. (At a single place P the exact condition is that the integral of g_P per unit amount from P out to infinite distance is zero; the condition at every place implies it.) The last sentence is not carried: corrections 7 and 8. |
| A3 (ii) | AGREE AFTER CORRECTION | "No condition on X" holds for a per-part X only, on TA-6's hypotheses (W-A3, the clock step's label): corrections 14 and 15. |
| C1 (i) | AGREE | The (⇐) and (⇒) recomputed; the clause X ≡ 0 is right. |
| C1 (ii) | AGREE | The argument is right (TA-3 (d), CONT, V0 on the whole list). Its hypothesis set is not empty at one change (script). Whether the changes of a whole class meet it is NU-T5 (the Collapse's workings, out of scope). It rests on READ-AO (correction 7) and on M-2. |
| C1 (iii) | AGREE | — |
| R1 | AGREE | Every bullet recomputed. The third bullet uses PC (correction 6 names it). |
| R2 | AGREE AFTER CORRECTION | "Elsewhere the per-part maps differ" and "it is where" say more than NU-4 allows: corrections 10 and 11. |
| Section 9, the premise as general relativity holds it | AGREE AFTER CORRECTION | Not a straw figure: it is stated with its companion t^λ_σ, the denial of H1. TA-6 reads it pointwise in one time, with the platforms outside the reach the same in α and β; say so (correction 13). |
| Section 9, decider (a) | AGREE AFTER CORRECTION | As written, a clock's own rate at one site, on one clock, is the page's NU-15. Through the clock step it is the held instrument's onset (correction 12). |
| Section 9, "Changes are at once" | AGREE AFTER CORRECTION | It cites A3.4's at-once clause as a source (correction 16). |
| §13 item 1, item 2, item 5 | AGREE | — |
| §13 item 3 (the V0 finding) | AGREE AFTER CORRECTION | Correction 1: C1 (ii)'s condition S1 = 0 at every change was dropped. Without it TA-1 (iv) gives F = −∇𝒰 − ψ + ℓ̃, and V0 asks only ψ_{m′} − ψ_m = ℓ̃^{H′} − ℓ̃^{H}, which the algebra does not exclude. |
| §13 item 4 (TA-6 to the author) | AGREE AFTER CORRECTION | Correction 2: W-A3 (UNTRACED), STUB-AT-ONCE, H5, COL and PC are unnamed, and the reach is understated. |
| §14 slip sentence | AGREE AFTER CORRECTION | Correction 17: seven places, the CRLF change, and the three further changes. |
| Card 1 `at_once_at_N_clock_rates` | AGREE (gate: GENERAL, G1 to G8 pass) | Freeze now, as written. |
| Card 2 `clock_term_absorbed` | AGREE AFTER CORRECTION | Correction 18 (G2, G7): (c) is TA-1 (i) by substitution with (a); at the freeze it becomes an `example`, not a conjunct. |

## 5. The brief's tests

1. **TA-1, general N.** The identity is exact: Lean for every n, E, K, Ω, X, X′, and my script on 1 500 members of 1 to 7 parts and 1 to 4 coordinates. "Theorem A holds as published exactly when X(H′_o) = X(H)" is right in both directions (TA-1 (iii)): ⇒ by evaluating at z(o), and ⇐ because a linear map that vanishes on the outcomes vanishes on their span. Both directions were run on members on and off the class. Its instance: `at_once_from_energy` is X′ = X (the compiled `example`).
2. **"No law with V0 exists unless …".** The condition is **necessary**, by Lean (the linear map ℓ₀, the mismatch over every part). It is **sufficient** wherever the span of v and the outcomes is finite-dimensional, in particular for every finite number of distance coordinates (script, 1 050 and 450, both ways). For an infinite-dimensional span it is not sufficient. A general family: E any infinite-dimensional real inner-product space, any n, any K, a ∈ K, outcomes z_j = Pi.single a e_j with (e_j) orthonormal, v = 0, 𝒰′ = 0, X = 0, and values X − X′(z_j) = c_j with Σ c_j² divergent. The only relations have every c_j = 0, so the values meet them all. Yet an F would need ⟪F_a, e_j⟫ = c_j for every j, so ‖F_a‖² ≥ Σ_{j≤J} c_j² for every J: no F exists. The derivation claims only necessity and says no claim rests on the converse, so nothing changes.
3. **The absorption and S1's zero set.** The absorption is exact (Lean (a), (b); script). S1 = (Ψ_{m′} − Ψ_m)(v + z) is recomputed. "Zero where the f·dr integral between the exchanging parts is not changing at that moment" is **exact as a sufficient condition** and **not necessary**: the exact zero set is (f δm) ⟂ θ′ across k's places, which the derivation states (TA-4, NU-T5). The equivalence "θ′ uniform on the exchanging parts ⟺ the integral of f · dr along a path between every two of their places does not change, the places held fixed" is exact: ∂_T of C² ln(f_d/f_c) is C²(θ′_d − θ′_c), the bridge at each moment (Clock.lean (ii)). **G4: pass.** The condition is on the integral between k's own places, wherever they are, and no place is singled out.
4. **TA-6's double difference.** Recomputed. **What cancels:** subtract TA-1 (i) for the probe in α from TA-1 (i) in β:

   Σ_{a∈P} (⟪F^β_a − F^α_a, z_a⟫ + (𝒰′^β − 𝒰′^α)(single a z_a)) = [X^β − X′^β(o)] − [X^α − X′^α(o)].

   - The left F term is zero by step 3 (the clock step, W-A3 and U).
   - The right side is zero under PC: each history's difference is −Σ_{a∈P}(m′_a c′_a − m_a c_a). The probe's amounts and outcome are the same in α and β (step 3). The clock data c, c′ at the probe's places are the same by 𝔇-CLK itself, applied to α, β and to α_k, β_k. So the cancellation uses the premise under test, as Theorem B's does at N clock rates.
   - What remains, (𝒰′^β − 𝒰′^α) on the probe's entries, must vanish.

   With a clock term whose probe difference depends on l's state, the right side does not cancel (TA-6b). **Does Corollary A3's at-once conclusion carry no condition?** It carries no condition on a per-part X. It does carry:
   - the coupling Σ_b 𝒰_ab u_b ≠ 0 at the part;
   - H1, H2, H5, V0, H4 for the probe, COL and U;
   - the clock step at every moment, whose "at the moment" label is STUB-AT-ONCE, the at-once document itself;
   - W-A3, UNTRACED at N clock rates;
   - PC.

   No reading of general relativity enters except 𝔇-CLK as the premise under test, and none leaves. The conclusion is an incompatibility of 𝔇-CLK with these hypotheses, H1 among them, which general relativity denies (t^λ_σ). It is not a statement that a solution of Einstein's equations breaks the conservation laws. Its strength is stated in correction 9: the onset is at T₀, at every coupled part at a positive distance.
5. **V0.**
   - **Label and source.** HYPOTHESIS, UNTRACED (H3): the session's premise of Document 5 3.2 (iii), in AtOnce.lean line 466, in the page's 3.2 table and in SPEC P8. The author neither confirms nor denies it (msg_1256).
   - **Is the conflict carried by mathematics?** Yes: by algebra, Lean (Card 2 (a), (b); Card 1 through (c)) and continuity. It holds for every N, every outcome set and every continuously differentiable Φ of the places, in two ways:
     - at one change, wherever S1 fails the linear relations among v and the outcomes (TA-1 (ii) with 𝒰′ + Ψ_m; 214 of 600 sets with the jump kept);
     - on the closed class, where S1 = 0 at every change and some change alters ψ (C1 (ii); not empty at one change; whether whole classes of actual changes meet it is NU-T5).
   - **What it rests on.** READ-AO (a reading, whose N-clock standing correction 7 narrows); M-2's form (UNTRACED); DT-8 (iii)'s entries, with NU-T1 open. If the clock rates also depend on the amounts, it is not computed.
   - **The published places that rest on V0** (Document 5 v2.24.0, `page_visible.txt` lines; for the next-release list, no page changed here):
     - line 33, Section 1 step 3.2;
     - line 68, F5.1;
     - line 78, F5.3 ("with V0, nothing acts between bodies");
     - line 128, item 4;
     - lines 646 to 650: Theorem A, Corollaries A1 and A2;
     - line 656, Corollary A3 (through A1);
     - line 664, C1;
     - line 692, the table's row H3;
     - line 735, "It shows";
     - lines 754 to 760, Theorem B2 (its words for what acts; its step (2) gets V0 from R);
     - lines 1105, 1110, 1118, 1152, 1168 and 1201: 3.6 R1, R2 and (vi), the table and "It shows";
     - line 1224, 3.7 step 1, and line 2023, 7.4 item 6 (through R1);
     - line 1849, Theorem A's physics proof;
     - line 1988, 7.4 item 1;
     - lines 2069, 2074 and 2079: D5-6, D5-7 and D5-8;
     - line 2239, the law list;
     - line 2316, B.1;
     - line 2346 (NU-2) and line 2367 (NU-5);
     - line 3350, Appendix C.
   - **Published statements wider than the carrier at N clock rates.** They are read so because the page's scope is "an arbitrary distribution of energy" (line 48) and its 3.1 has f·m = 𝓜 at every place. Each is true on its own hypotheses, A4 included, which in one observer's units at N clock rates is DT-8 (iii)'s F·v + X:
     - 3.2 (ii), line 640: "Under the at-once law … the amount of energy … the same at every moment". Under READ-AO, F = −∇𝒰 leaves Ψ_m(v) (796 of 800 members); the statement is carried where X = 0.
     - line 735's "Under that law every conservation law of A3 holds at every moment, and the clock rate at a moment is set by the arrangement at that moment".
     - 3.2 (iii), F_a = −∇𝒰 (TA-1 (iii), (iv)).
     - Corollary A3's formula (A3 (i)).
     - C1's "exactly when it is the at-once law with F = −∇𝒰" (C1 (i), (ii)).
     - R1's and R2's formulas.
     - **R3, line 1126, which the derivation does not name**: "at once (ŵ ≡ 0) … the amount of energy … the same at every moment" needs X = 0 at N clock rates.
     - **R4, line 1134, also not named**: "the energy the instrument's parts gain is exactly the work of −∇𝒰 … plus the energy of the light and of the bodies". The parts' entries also gain X_a.
     - D5-7 and D5-8, and B.1.

     I add R3 and R4 to the derivation's list.
6. **Physics item 8.** 𝔇 read for the clocks is stated as general relativity holds it: the metric fixed by earlier histories, unchanged outside what light from the change reaches up to relabelling, with t^λ_σ as its companion. It is not a straw figure. One precision is needed: TA-6 uses f^β(T, P) = f^α(T, P) in one time with the platforms outside the reach the same in α and β, which the relabelling permits (correction 13). Agreement is never used as a result: section 9 says "a bridge, never a result". **The decider, performable?** As written, "the onset of the clock rate at a separated site … read at that site on one clock" needs a clock that registers its own rate's change apart from what acts, which the page's 3.6 (vi) leaves as NU-15. Through the clock step, the onset of the gradient of the clock rate is the onset of the work per unit rest amount a holder supplies there. The instruments are:
   - at the separated site: an instrument held on a platform, with the holder's force read continuously (R2's held case);
   - a detector of the light from the same change;
   - one clock reading both;
   - at the changing site: a change that the earlier state does not fix.

   What must be computed first is the onset's size (SPEC a6), and at N clock rates its rate term (NU-T4). The lead is the one-way light time for at once and zero for the delayed clocks. It is the same observation as (c), for what acts (correction 12).
7. **The proof gate.** Card 1 and Card 2 are GENERAL: every n, E, K, Ω, F, 𝒰′, X, X′, every family Λ, every set of amounts. They name no number of bodies, no clock, no place and no shape, and no approximation is used. Instances: `at_once_from_energy` is an `example` calling Card 1, with no proof of its own (pass). Card 2 (c) is an instance written as a conjunct, so it goes to an `example` at the freeze (correction 18). Numbers in the text are quantifiers ("two outcomes", "every two places") or labels: pass. G8: N = 2, S = W = T = 0, as reported. My witnesses are members of non-emptiness, not worked examples.
8. **Both directions, and the pull.**
   - Every equivalence was run both ways (section 3).
   - Two claimed one-way conditions were checked for necessity and sufficiency: TA-4's f·dr condition is sufficient only, and TA-1 (ii) is necessary, and sufficient in finite dimensions.
   - Two unstated hypotheses were shown to be needed: PC (TA-6b), and the condition S1 = 0 in the V0 finding (correction 1).
   - **Pull toward the standard:** none found. No caveat is added for being new, and no step is steered to the textbook.
   - **Pull toward the new:**
     - TA-6's "cannot" lists its premises, and one of them, the clock step's "at the moment", rests on the at-once document. So TA-6 is an incompatibility statement, as worded ("cannot hold together with … the clock step"), not a derivation of at once from premises free of it.
     - A3 (i)'s "READ-AO reproduces itself" was written as carried and is not (correction 7).
     - Section 9 puts "every change acts at once" on A3.4's at-once clause (correction 16).

## 6. Objections, each with the place that answers it

The derivation's §12 list stands (objections 1 to 14, each answered where it says). Four more, raised by this check:

| # | Objection | The place that answers it |
|---|---|---|
| 15 | "TA-6 assumes at once (the clock step's STUB-AT-ONCE) to exclude the delayed clocks, so it is circular." | TA-6 is stated as an incompatibility: 𝔇-CLK cannot hold together with the listed hypotheses, the clock step among them (section 9; correction 2 names the label). The local content of the clock step, the holder's work and the gradient at one place and moment, is what is used. |
| 16 | "The X term cancels in TA-6 only because the delayed premise is assumed." | That is the structure of a proof from the premise under test, as in Theorem B at N clock rates (DERIVE-T DT-8 (iii)). It holds for every per-part term (PC, correction 3). |
| 17 | "The V0 conflict holds only for a chosen clock law." | It holds for every continuously differentiable Φ of the places and every N (TA-3, C1 (ii); at one change, TA-1 (ii)). What it rests on is listed in correction 1. |
| 18 | "A clock rate's onset cannot be read at one site, so the decider is empty." | The gradient's onset is the held instrument's onset, by the clock step (correction 12; R2's held case). The clock's own rate as such is NU-15. |

## 7. Corrections (exact old text in `derive\DERIVE-THEOREM-A-N.md`, each found exactly once; new text; why)

1. **§13 item 3.**
   - Old: `Where some change alters it, no law with V0 keeps the amount on the closed class of histories, and the law that keeps it is at once.`
   - New: `On the closed class of histories, where every change leaves S1 = 0 and some change alters ψ, no law with V0 keeps the amount, and the law that keeps it is at once (C1 (ii)); at a single change, wherever S1 does not meet the linear relations among v and the outcomes, no law with V0 keeps the amount in H and every H′_o (TA-1 (ii) with 𝒰′ + Ψ_m). Both rest on the at-once reading of the clocks (READ-AO, a reading whose standing at N clock rates is A3 (i)) and on M-2's moving work step (UNTRACED).`
   - Why: C1 (ii)'s (⇒) needs S1 = 0 at every change. The second route is carried and was not told. Physics item 7 asks the report to name the unreviewed premises.
2. **§13 item 4.**
   - Old: `Theorem A for probes with the clock step leaves no coupling through the potential energy between a changing body and anything its light has not reached (TA-6). The clock term plays no part in that result.`
   - New: `Theorem A for probes (H1, H2, H5, V0, H4, the Collapse), with the clock step at every moment (its "at the moment": STUB-AT-ONCE) and Corollary A3's reading of w at N clock rates (W-A3, UNTRACED; NU-T1), leaves no coupling through the potential energy between a part of the changing body and any part at a positive distance from it whose body has outcomes in every direction, from the moment of the change itself (TA-6): Theorem B2 (i)'s conclusion, with the clocks in place of what acts. A clock term that is a sum of per-part terms (each fixed by the part's state and the clock data at its place, DT-8 (iii)'s form) plays no part in that result: it cancels.`
   - Why: the unreviewed premises are named, PC is named, and the reach is stated at its full strength (correction 9).
3. **§7, TA-6 step 4.**
   - Old: `4. The probe's X-differences are the same in α and β: under 𝔇-CLK the probe's change alters the clock data only at its own places`
   - New: `4. The probe's X-differences are the same in α and β, for every clock term that is a sum of per-part terms each fixed by the part's state and the clock data at its place (PC: DT-8 (iii)'s form; M-2's form is one instance; for a term whose probe difference depends on parts outside the probe they need not agree, CHECK-DERIVE-THEOREM-A-N, check_ta_n.py line TA-6b): under 𝔇-CLK the probe's change alters the clock data only at its own places`
   - Why: the cancellation uses PC (580 of 600 non-local members do not cancel).
4. **§7, after step 6.**
   - Old: `The X term never enters: it cancels between α and β, as it does in Theorem B's double difference (CHECK-DERIVE-T 5.4).`
   - New: `A per-part X term (PC) never enters: it cancels between α and β, as it does in Theorem B's double difference (CHECK-DERIVE-T 5.4, which states the same per-part condition).`
5. **Results table, TA-6 row.**
   - Old: `| as TA-1, with H2, H4 for probes and l; the clock step; Corollary A3's reading of w |`
   - New: `| as TA-1, with H2, H4 for probes and l; the clock step; Corollary A3's reading of w; PC (the clock term a sum of per-part terms) |`
6. **Premise table, a row after M-2, and the line of unreviewed laws.**
   - Old (a): `| TA-2 to TA-5 only; TA-1 and TA-6 do not use it |`
   - New (a): `| TA-2 to TA-5 only; TA-1 and TA-6 do not use it |` followed by a new row: `| PC | The clock term is a sum of per-part terms, each fixed by the part's state and the clock data at its place (DT-8 (iii)'s form; M-2's form is one instance) | HYPOTHESIS (DT-8 (iii)'s reading of A3.2; the form CHECK-DERIVE-T 5.4 states for Theorem B) | TA-6, A3 (ii), R1's third bullet; not TA-1 to TA-5 |`
   - Old (b): `TA-6 and A3 also on W-A3 at N clock rates (UNTRACED) and the clock step's STUB-AT-ONCE label.`
   - New (b): `TA-6 and A3 also on W-A3 at N clock rates (UNTRACED), the clock step's STUB-AT-ONCE label and PC (HYPOTHESIS).`
7. **A3 (i), last sentence.**
   - Old: `READ-AO reproduces itself there (a consistency of the reading, not a derivation of it).`
   - New: `with the clock step, f(T, ·) is then set by the places and the amounts at T. That is READ-AO's form (the places alone) only where the probe's ψ per unit of its amount, Σ_c (m_c/m_P) ∂_{x_P}Φ(x_c; x(T)), is set by the places alone, as where no other part's clock rate depends on the probe's place; elsewhere it depends on the other parts' amounts (its derivative in m_c is ∂_{x_P}Φ(x_c; x)/m_P), and a reading in which f depends on the amounts gives c_a a term in the amounts' rates and lets f(T, x_c) change where a change alters amounts, which TA-3 and TA-4 do not cover: not yet understood (NU-T2).`
   - Why: g_P = −ψ_P depends on the amounts (sympy line of `check_ta_n.py`). **A narrowing, told** (physics item 9): the claim that the reading reproduces itself is not carried. Nothing derived is lost, because TA-3 and C1 (ii) state READ-AO as their premise.
8. **NU-T2.**
   - Old: `is not derived; under READ-AO it is consistent (A3 (i)).`
   - New: `is not derived; READ-AO's form (the places alone) is returned by it only where the probe's ψ per unit amount is set by the places alone (A3 (i)); with a reading in which f depends on the amounts as well, TA-3's absorption and TA-4's jump are not written.`
9. **§7, TA-6's conclusion, at its full strength.**
   - Old: `with V0 and Corollary A1's form, nothing acts across that distance through it.`
   - New: `with V0 and Corollary A1's form, nothing acts across that distance through it. Just after T₀ the light from l's change has reached no part at a positive distance from l's parts, so with H4 for every body this is Theorem B2 (i)'s conclusion at x(T₀), with 𝔇 read for the clocks in place of 𝔇: 𝒰_ab = 0 for every part b of l and every part a outside l at a positive distance from l's parts. And since coupling_eq_mixed_deriv needs the vanishing only on some window (T₀, T₀ + τ′), τ′ > 0, the clock rates about every coupled part cannot stay as they were on any such window: their onset is at T₀ itself.`
   - Why: as written the result reads narrower than the mathematics (physics item 9).
10. **§7, R2.**
    - Old: `Elsewhere the per-part maps differ, and writing them needs`
    - New: `Elsewhere the clock rates at the instrument's parts differ (same_clock_iff_fdr_integral_zero), and whether the per-part maps are one map, and what they are, needs`
    - Why: that they differ is not carried without NU-4.
11. **Results table, R2.**
    - Old: `at N clock rates it is where the integral of f · dr along a path between every two parts of the instrument is zero; elsewhere the per-part map needs`
    - New: `at N clock rates it holds where the integral of f · dr along a path between every two parts of the instrument is zero; elsewhere whether it holds needs`
    - Why: the condition is sufficient; "it is where" reads as exact.
12. **§9, decider (a).**
    - Old: `- (a) The onset of the clock rate at a separated site for a change at a site, clocked against the light from the same change, both read at that site on one clock (DT-10 (e), read for the clock rate): the lead is the one-way light time read in the time for at once, zero for the delayed clocks.`
    - New: `- (a) The onset of the gradient of the clock rate at a separated site for a change at a site, clocked against the light from the same change, both read at that site on one clock (DT-10 (e), read for the clock rate). By the clock step that onset is the onset of the work per unit rest amount that a holder on a platform there supplies: the instruments are one held on a platform with its holder's force read out (R2's held case), a detector of the light from the change, and one clock for both. The lead is the one-way light time read in the time for at once, zero for the delayed clocks. Whether a clock registers the change of its own rate as such, apart from what acts, is the page's NU-15.`
13. **§9, the premise.**
    - Old: `So a change of the clock rates has a front at the speed of light (Document 5's E1, read for the clocks; SPEC P27).`
    - New: `So a change of the clock rates has a front at the speed of light (Document 5's E1, read for the clocks; SPEC P27). TA-6 reads it in the time of the hypotheses, with the platforms outside the reach the same in α and β, a choice the relabelling permits: read so, f^β = f^α at every place the light from the change has not reached.`
14. **Results table, A3 row.**
    - Old: `(ii) Its conclusion that the clocks do not wait for the light carries no condition on X: TA-6.`
    - New: `(ii) Its conclusion that the clocks do not wait for the light carries no condition on a per-part clock term X (PC): TA-6, on its hypotheses (W-A3 among them).`
15. **§7, A3 (ii); §11; §13's "Stronger than the source" sentence.**
    - Old (a): `**Its conclusion that the clocks do not wait for the light carries no condition on X**: TA-6.`
    - New (a): `**Its conclusion that the clocks do not wait for the light carries no condition on a per-part clock term X (PC)**: TA-6, with its hypotheses (W-A3, UNTRACED at N clock rates; the clock step's STUB-AT-ONCE).`
    - Old (b): `with no condition on X (TA-6)`
    - New (b): `with no condition on a per-part X (TA-6)`
    - Old (c): `A3's at-once conclusion holds at N clock rates with no condition (TA-6).`
    - New (c): `A3's at-once conclusion holds at N clock rates with no condition on a per-part clock term, on TA-6's hypotheses (W-A3 among them), with its onset at T₀ itself (TA-6).`
16. **§9, "Changes are at once."**
    - Old: `In our own description every change acts at once (A3.4; the author's msg_434 is the hint).`
    - New: `In our own description what acts and the clock rates change at the moment of the change wherever the results above hold on their hypotheses (TA-1 (iv), TA-3 (b), TA-6; Document 5's Theorem A and C1); A3.4's at-once clause is what Document 5 derives and is never used as a premise (SPEC P1); the author's msg_434 is the hint.`
    - Why: the pull toward the new: a clause the page says is derived, cited as a source.
17. **§14, the slip.**
    - Old: ``the file before it is `scripts_theorem_a_n``
    - New: ``(CHECK-DERIVE-THEOREM-A-N: four phrase forms at seven places, lines 56, 62, 163 (twice), 195, 286 and 289; the replacement also wrote every line end as CRLF where the backup has LF; no backslash, formula or Lean text changed; three further changes stand between the backup and this file: line 3's times, NU-T4's wording on line 205, and line 313) the file before it is `scripts_theorem_a_n``
18. **Card 2, the freeze.**
    - Old: `*Freeze:* after the check, with READ-AO's label on Λ.`
    - New: `*Freeze:* after the check, with READ-AO's label on Λ; conjunct (c) is TA-1 (i) by substitution with (a), so at the freeze it is stated as an example calling Card 1 (proof gate point 1; G2, G7), not as a conjunct of the card; (a), (b) and (d) are frozen.`

(The corrections are numbered 1 to 18. Correction 6 has two parts and correction 15 has three, so there are 21 replacements in all. Correction 9 is the one strengthening.)

## 8. What is not yet understood (exact statements)

- NU-T1 to NU-T5 of the derivation stand, with NU-T2 as corrected (correction 8).
- **New.** Whether a reading of the clocks in which f(T, ·) is set by the places and the amounts at T admits TA-3's absorption, and with it the V0 finding. With such a reading, ∂_T f at a part's place gains a term in the amounts' rates, and f at k's places changes where a change alters k's amounts. Neither is written.
- **New.** Whether the changes of the Collapse in a whole class meet S1 = 0 at every change while some change alters ψ (C1 (ii)'s hypothesis). It is met at one change, but whole classes depend on how the amounts are shared at a change (registry 2.1, out of scope; NU-T5).

## 9. Narrowed or weakened (physics item 9, told in so many words)

- **Narrowed, with computation:**
  - A3 (i)'s "READ-AO reproduces itself" is not carried (correction 7, the sympy line).
  - NU-T2's "consistent" follows it (correction 8).
  - R2's "elsewhere the maps differ" is not carried without NU-4 (correction 10).
  - The V0 finding told to the author regains C1 (ii)'s own condition S1 = 0 (correction 1).
  - "No condition" on A3 (ii) becomes "no condition on a per-part X" (corrections 14 and 15).
  - None of these weakens a result the derivation carries: each puts a sentence back to the strength of its own carrier.
- **Strengthened:** TA-6's reach and onset (correction 9), and the V0 finding's second route at one change (correction 1).
- **Unchanged:** TA-1 to TA-5, C1, R1, and both cards' statements.

## 10. For the author

1. Theorem A at N clock rates (TA-1) is exact, general and proved in Lean. The published Theorem A is its case where the clock term does not depend on the outcome. Nothing else needed correcting there.
2. V0 (UNTRACED) gives way at N clock rates in two exact ways: at a single change, and on closed classes where S1 = 0 at every change. Both rest on reading the clocks at once with the places alone, and that reading, with the clock step and W-A3, returns itself only where no other part's clock rate depends on a probe's place. Elsewhere the clocks would depend on the parts' amounts too. That is not yet understood, and it sits beside your words of msg_1214: "For now, we don't know how the universe encodes the rest energy."
3. Under general relativity's premise of a front at the speed of light for the clocks, the potential energy can couple no part of a changing body to any part at a positive distance from it. The clocks' onset at every coupled part is at the moment of the change. This rests on H1 (which his t^λ_σ denies), V0, the clock step and W-A3 (UNTRACED). The observation that decides is a held instrument's onset at a separated site against the light from the same change, on one clock; its size must be computed first (a6).
4. Published places that rest on V0, and the statements that read wider at N clock rates (R3 and R4 added to the derivation's list), are in section 5, test 5, for the next-release list. No page was changed.

## 11. Files

- This report: `docs\gr-doc5-at-once\reviews\CHECK-DERIVE-THEOREM-A-N.md`.
- Scripts and outputs: `reviews\CHECK-DERIVE-THEOREM-A-N_work\slip_diff.py` → `slip_diff_output.txt`; `check_ta_n.py` (sha256 `ee040ea4…acde17e`) → `check_ta_n_output.txt` (21 of 21 True). Run: `python -I -B -X utf8 <script>`.
- Lean: `LEAN\patterns_codex2\check_theorem_a_n\DeriveTheoremAN_copy.lean` (`copy_compile.log`) and `CheckTheoremAN.lean` (`witness_compile.log`), each compiled with `lake env lean` run from `LEAN\patterns_codex2`.
