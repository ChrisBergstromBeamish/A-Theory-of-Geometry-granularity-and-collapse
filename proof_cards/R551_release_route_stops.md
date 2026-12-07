# Proof card R551 `release_route_stops`

Written Sun Dec  6 16:43:05 PST 2026 by PRE-PROOF-GATE-W2 (the gate of `specs/PRE_PROOF_GATE.md`; the card stays with the proof: its pseudo code goes word for word into the theorem's docstring, and the proof follows its steps). Key EXC-COUPLING; source B #40.

- **Name:** `release_route_stops`
- **Root and file:** patterns root; draft docs/attr-exclusion/codex_draft/AttrExclusion.lean:716 (holds the sorry)
- **Inputs (hypotheses, labelled):**
  - twoJ >= 1, l, J : N (the class)
  - the spin matrices of spin j and the exchange (-1)^l (swap (x) id)
- **Output (Lean-like):** a nonzero joint eigenvector of the full exchange and the total Casimir with values s and J(J+1) exists iff some S <= 2j meets the triangle conditions with l and J and s = (-1)^(2j - S + l)
- **Anchor:** mathematics
- **Pseudo code:**
  1. include docs/attr-exclusion/codex_draft/AttrExclusion.lean
  2. GAP: the su(2) relations [S_a, S_b] = i eps_abc S_c of the spin-j matrices
  3. GAP: in each spin-S part of the pair's spin space a top vector killed by the raising generator; the exchange acts on it by (-1)^(2j - S)
  4. GAP: the decomposition of the tensor product of spin S and orbital l into J = |S - l| .. S + l
  5. combine: the exchange sign on the joint eigenvector is (-1)^(2j - S + l)
- **Mathlib lemmas:** gap: no su(2) representation theory (relations, top vectors killed by the raising generator, Clebsch-Gordan decomposition) in Mathlib; size L
- **Test case:** Possible: not before the gap is filled. Worked: true where recomputed (2j up to 4, l up to 4: register); EX section 10's table as instances
- **Gate verdict:** HOLD (BLOCKED). Waits on: Mathlib gap: the representation theory of su(2) (relations, top vectors, decomposition of the tensor product)
- **Claim carried:** attr-exclusion (C8) (ii')
- **Changes:** first card (no earlier card on file for this row).
