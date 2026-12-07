STATE (Sun 6 Dec 2026, 01:29 PST by `date`; work from 01:20): DONE. FIX-DERIVE-HAND-C4 (Claude, Opus).

# FIX-DERIVE-HAND-C4: hand-back

**File fixed:** `docs\attr-handedness\derive\DERIVE-HAND-C4.md` (sha256 after the fix ef02db69…f311a9f041; 96 867 bytes). **Backup:** `DERIVE-HAND-C4.md.before_fix` beside it (sha256 92c1b180…5ab201a64, identical to the first version). **Check applied:** `docs\attr-handedness\reviews\CHECK-DERIVE-HAND-C4.md`, its 19 corrections, in its words. Record of where each went: the derivation's new section 12. Verified by script: the new text of every correction is present, and every replaced old text is gone.

**Nothing else changed.** No spec, no Lean in any root, no review, no `lake build`, no commit. One scratch file outside every root (the session scratchpad) was elaborated to test correction 10's Lean text: `lake env lean`, run in `LEAN\gemini`, gave one warning, "declaration uses `sorry`", and no error.

## What changed in the claims (rule 9: what was claimed, what stands, why)

1. **P6 (rule 7).** Claimed: P6 FOLLOWS in both directions. Now stands: "every A ∈ SL(2,ℂ) is a change of observer" FOLLOWS (SR1-LINE, S-I with E-R, A-2, K+, REG-3.2; no A-1e, no L-1e). "Every change of observer is an A" stays UNTRACED. `hrest` and `hvel` are labelled "UNTRACED readings of the anchor's words, which carry the converse". Why: the check proved that, given the other three hypotheses, they are equivalent to the converse (`rest_vel_iff_inside`). This is said at section 0 items 2, 3, 5 and 6, in section 2, in Step 4, at (5.1) and (5.2), in Step 5's rule 8, at (7a), (7e), in section 6, in section 7 item 1, in section 8 and at G6. No step uses the textbook Lorentz group, and this is said at each of those places.
2. **The linear class.** Claimed: "exactly the maps that keep t² − κ|x|²". Now stands: for κ > 0, exactly the LINEAR maps (SA-2's hypothesis). The new (3.3a) gives the two counterexamples: X ↦ B(φ(X))X without linearity, and (t, x) ↦ (t, Mx) at κ = 0. It also gives the guard for every κ ≥ 0, `c4_hypotheses_met_every_kappa`. Nothing proved is lost: (3.3) was always stated for linear maps and κ > 0.
3. **Rule 8.** Step 0 and Step 6 are rewritten as the check gives them (corrections 14 and 15), and so are section 6's rows 0 and 6.
   - Step 0: what would decide is named (this theory's computed rates of clocks across a freely falling laboratory, against general relativity's at every order). It is not computed.
   - Step 6: the statement in A's units does not mark where A2 stops. Nothing on file decides between this derivation and general relativity there.
   - The conversion D is now named as one that converts times and distances separately ((6c) and section 0 item 4).
4. **DOES NOT AGREE.** Claimed: "no invertible map" exchanges the two boost actions. Now stands: no complex-linear map does. The antilinear map u ↦ σ_y u* exchanges them and keeps every turn. No preference results either way.

## Section 8, the freeze

- **PROVED as the check proved them:** `change_of_frame_every_direction`, `addVel_line` and `c4_hypotheses_jointly_met`. Their text is in the derivation.
- **Correction 10:** (iv) now carries (2.3), the plane and det Q = 1. The text elaborates but is not proved. The angle (2.4) is frozen as a stated obligation.
- **Correction 11:** the guard is now `c4_hypotheses_met_every_kappa`, proved by the check.
- **Correction 17:** applied.
- **`change_of_frame_SL2C`:** only the composition conjunct is proved (`actsAs_comp`). The rest is a GAP. Missing, from both Mathlib and both roots:
  - (a) `LinearMap.det` of `alongLine` (= 1) and of `turnOf Q` (= det Q);
  - (b) the SU(2) cover of SO(3);
  - (c) the determinant of X ↦ AXA†, |det A|⁴;
  - (d) the kernel ±1.

## Additions beyond the 19, from the check's findings

- Two laws are added to the law list, for the author: the one inside A-1e and the one inside L-1e (the check's section 1).
- Section 11 gains an item for the author on the antilinear exchange.

**Unreviewed laws and imports the results rest on:** A3-M; S-I with E-R; A-1e and L-1e (UNTRACED, which carry the converse); SA-2's linearity; BRIDGE (HINT, with the clock hypothesis inside it); M1. No IMPORT.

**NEXT:** the controller's freeze (T3).
