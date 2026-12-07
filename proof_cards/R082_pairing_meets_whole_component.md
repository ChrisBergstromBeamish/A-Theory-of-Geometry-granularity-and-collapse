# Card R082 · `pairing_meets_whole_component` (SH-2 of DERIVE-SHARED-TICK)

Written 6 December 2026 by DERIVE-SHARED-TICK (`docs\objects-framework\derive\DERIVE-SHARED-TICK.md`, ST-6 and section 10; register row R082 CONN, the Collapse list's question 8). Form: `specs\PRE_PROOF_GATE.md`, last section. Not written in Lean; waits on CHECK-SHARED-TICK, the pre-proof gate run and the author's go.

- **Name:** `pairing_meets_whole_component` (DERIVE-SHARED-TICK ST-6 (i) and (iii): the author's transitive argument (msg_1466), explicit; UNCHECKED).
- **Root and file:** ROOT-L (`LEAN\patterns\`), beside DERIVE-T's TC-3 (`moments_fixed_by_pairing`) when that is placed; pure mathematics, for Codex by the division.
- **Inputs (hypotheses, labelled):** `{𝔈 ι : Type*}`; `part : 𝔈 → ι` (each site on one body's worldline: DEFINITION); `R : Setoid 𝔈` (the pairing: a class per collapse event, DEFINITION of DERIVE-SHARED-TICK section 2); `G : ι → ι → Prop` (the links); `hlink : ∀ i j, G i j → ∀ e : 𝔈, (∃ e', part e' = i ∧ R e e') ↔ (∃ e', part e' = j ∧ R e e')` (every class that meets one end of a link meets the other: what ST-3's forced regime, or MEET between two bodies of one causal universe, gives on that link; the physics stays in the derivation).
- **Output:** `∀ i j, Relation.EqvGen G i j → ∀ e : 𝔈, (∃ e', part e' = i ∧ R e e') ↔ (∃ e', part e' = j ∧ R e e')`; and its corollary for TC-3: `∀ e : 𝔈, ∀ j, Relation.EqvGen G (part e) j → ∃ e', part e' = j ∧ R e e'` (every class meets every body of the component of one of its own sites: TC-3's `hconn` on the component).
- **Anchor:** mathematics (an equivalence closure carries an equivalence of predicates). Its reading: CONN on each overlap-connected component (R082), on ONE-SEQ (UNTRACED) and MEET; across groups with no chain, CONN fails and the offsets are free (`offsets_free_between_unreached_groups`, DERIVE-T, the check's).
- **Pseudo code:**
  1. intro i j h; induction h (`Relation.EqvGen.rec`):
  2. case rel i j hij: exact hlink i j hij e.
  3. case refl i: `Iff.rfl`.
  4. case symm i j _ ih: `(ih).symm`.
  5. case trans i j k _ _ ih1 ih2: `ih1.trans ih2`.
  6. Corollary: intro e j hj; the left side holds at i = part e with e' = e (`R.refl e`, i.e. `Setoid.refl`); rewrite by the main statement at (part e, j).
- **Mathlib lemmas:** `Relation.EqvGen` with its recursor (found, `Mathlib/Logic/Relation.lean`; in some versions `EqvGen` sits in core as `EqvGen` with `EqvGen.rec`: the writer checks the namespace); `Setoid.refl` (found). No gap.
- **Test case:** possible; worked when it compiles; `docs\objects-framework\derive\scripts\shared_tick_checks.py` line C11 holds the exhaustive members (every graph on four bodies, every family of up to three classes: 10 000 cases) and the member without the link condition.
- **Gate (this deriver's reading):** 1 PASS (mathematics; no question waits); 2 PASS (every type of events and bodies, every pairing, every relation); 3 PASS (carries R082; feeds `moments_fixed_by_pairing`'s `hconn`; taking it away leaves CONN on components unproved); 4 PASS (searched: DERIVE-T's TC-3 and its two companions take `hconn` or its local form as a hypothesis, none derives it; not by name in `plan\FROZEN.json` at this writing); 5 PASS (mathematics); 6 PASS; 7 LIKELY; 8 PASS. **Verdict: GO**, pending CHECK-SHARED-TICK and the author's go.
- **[Fix 15] Minimum-chain verdict (CHECK-SHARED-TICK, correction 15):** ONE-LINE: `Setoid.eqvGen_le` with `s := Setoid.ker (fun i e => ∃ e', part e' = i ∧ R e e')` (Mathlib `Order\Setoid\Basic.lean` line 320); the link hypothesis gives `G ≤ ker` by `funext` and `propext`. PROOF_GATE G2: no new proof. Not WRITE. The pre-proof gate decides.
- **Corrections applied** (FIX-SHARED-TICK, 6 December 2026): [Fix 15] the minimum-chain verdict. Nothing else changed. Not among the check's places for this card, left as written: the anchor's "on ONE-SEQ (UNTRACED) and MEET", which the check's corrections 4 and 5 remove from the route through C2 in the derivation (DERIVE-SHARED-TICK section 8, R082). The copy before the fix is `R082_pairing_meets_whole_component.md.before_fix`.
