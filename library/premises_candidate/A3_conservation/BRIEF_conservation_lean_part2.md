# Brief: conservation (axiom A3), its definitions in Lean. Second part: the note beside item 4, and the items under the author's own sentences

19 December 2026. From the lead (Claude) to one Lean writer (Claude). You extend one Lean file and get Lean to accept it.

## Where things stand

The first part is done and accepted: `premise_conservation\lean\ConservationPremise.lean` (1132 lines, namespace `Premise.Conservation`, `import Mathlib` only). It holds the items under S1 to S21 and S29 to S30 of `premise_conservation\CONSERVATION_MATH_UNDER_EACH_SENTENCE_v0.3.md`, in four sections: conservation of energy (no clock rate), each observer's reading (with the clock rate), momentum, the totals at a collapse. Codex's third check of that document found all 43 items labelled MATHEMATICS true.

You write the second part: the items under the sentences S22 to S28 (the note beside item 4: an overlap, the centres, the moment) and the mathematics under the author's own sentences S31 to S48, appended to the same file. The first brief, `premise_conservation\BRIEF_conservation_lean.md`, holds for you too: read it whole, its sections "What must not happen" and "How to compile" above all. What follows adds to it.

## What you read first

All paths start at `GR\engine_no_textbook\trial1\` unless a drive is given.

1. `premise_conservation\BRIEF_conservation_lean.md`, whole.
2. `premise_conservation\lean\ConservationPremise.lean`, whole: you build on its objects and you keep its style.
3. `premise_conservation\CONSERVATION_MATH_UNDER_EACH_SENTENCE_v0.3.md`: section 0 (O17 above all) and the sentences S22 to S28 and S31 to S48 with every item under them, whole and with care.
4. The proof gate: `RULES\PROOF_GATE.md`, whole.

## What you write

Append new sections to `premise_conservation\lean\ConservationPremise.lean`, after the first part's last section and inside the same namespace. Change no declaration of the first part: no statement, no name, no proof. In the head (the module docstring) add what the second part needs: its objects of the library, what it proves, what is a premise or a hypothesis, what is only stated, what is not written and why. Keep the head's sentences on the first part as they are, apart from the lists you extend.

**The objects (O17 of the document):** a finite set of options with odds; a pass share and the odds after it; the removed share ρ with 0 < ρ < 1 and k = ρ/(1 − ρ); each body's mean place before and after; amounts 𝓔_a > 0; the centres X₀, X_R, X₁; and the wedge of two vectors, (u ∧ w)_ij = u_i w_j − u_j w_i. Write the places as a real space of any finite number d of coordinates (`ι → ℝ` for a finite type ι, or `EuclideanSpace ℝ ι`), so that every d is covered, d = 0 and d = 1 included, and the document's ℝ³ is one of them; say in the head which you use and why the wedge written there is the document's (O17: "in ℝ³ its three entries are the cross product"; u ∧ w = 0 exactly when u and w are linearly dependent, which you prove or state).

**The items, by sentence:**

- S22: N22a (the two-body setting of an overlap); N22b; N22c (the three statements equivalent). Momentum.lean on file writes these for ℝ³ with the cross product; write them with the wedge on any d ≥ 2 where the item needs it, and say in the head how the ℝ³ form follows.
- S23: N23a is N22c; restate it only if a line is needed.
- S25: N25a is a statement about which hypotheses a theorem has. It is not written as a theorem; the head says that the hypotheses of your N22b and N22c hold no statement that a total is kept, which a reader can see from their statements.
- S27: N27a (N bodies, for every N ≥ 1 where the centres are defined, as version 0.3 says); N27b; N27c; N27d; N27e.
- S28: N28a; N28b (the construction for every N ≥ 3, with the two kept options and the value of M(O); its "Members" sentence on the polygon in coordinates, as version 0.3 has it, if it can be written generally, otherwise `Statement_` with one line why); N28c.
- S31 to S48: N34b (both directions, as version 0.3 has it); N35a, N36a, N37b (each is a restatement of an item of the first part: one line each, by the first part's theorem); N40b (N12a (iii)); N48a (the restrictions by the number of bodies, by your theorems).
- Model premises and definitions under S31 to S48 that only name items of the first part (N31a, N32a, N33a, N34a, N42a, N43a, N44a, N45a) are not written again; the head says so. The items labelled NOT FIXED, NOT STATED ON FILE, NOT YET UNDERSTOOD, OBSERVED and COMPARISON SIDE get nothing in Lean.

## What must not happen (added to the first brief's list)

- **The first part stays as Lean accepted it.** Append only. If you find a fault in the first part, do not correct it: report it.
- **Momentum is not derived, and nothing is added to item 4.** The theorems of S22 to S28 say what a pass share at an overlap does to the centres and to the moment, on their own hypotheses. None of them states that momentum is kept, and none is a derivation of N21b. "What gives the condition is not yet understood" (S24) stands: no definition or theorem of yours says what gives X_R = X₀. Say so in the head.
- **How the collapse works is out of scope.** The pass share and the odds are arguments. Nothing selects or computes an outcome.
- **General case.** Every theorem for every type and every case of its setting: every number of bodies the item covers, every finite number of coordinates the item covers, every finite set of options. Where an item holds only with a condition that Lean shows is needed (d ≥ 2, N ≥ 1, N ≥ 3, a nonzero vector), state it, mark it in the docstring, and report it. The document's toy calculations are not written.
- **The three words** ("field", "operator", "flux") must not appear anywhere in the file, also not inside a library or tactic name. Check the whole file by program before every Lean run. The other words of the first brief's list must not appear in your own docstrings and names.

## How to compile

As in the first brief:

`python -I -B -X utf8 "GR\engine_no_textbook\trial1\lead\compile_premise_lean.py" "GR\engine_no_textbook\trial1\premise_conservation\lean" ConservationPremise`

Before your first change, copy the accepted file to `premise_conservation\lean\ConservationPremise.part1_accepted.lean.txt` with your file tool (read it, write the copy), so that the first part can be put back. Keep the Lean runs few. Notes from earlier writers on this library version: `if_pos`/`if_neg` and `Set.mem_setOf_eq` are deprecated (use `ite_eq_left`/`ite_eq_right` and `Set.mem_ofPred_eq`); `push_neg` is deprecated; `ContinuousLinearMap.smul_apply` and `zero_apply` are now the root `smul_apply` and `zero_apply`; the compile tool cuts its printout at 6000 characters, so remove warnings early. You are done when a run ends with exit 0 and no error, with no `sorry` and no warning that you can remove, and the first part's declarations are unchanged (compare them by program with the copy and say what the program printed).

## Hand-back (short, plain, facts only)

Item by item: proved, a predicate or hypothesis (premise), `Statement_` only (why), or not written (why). Every place where the document's statement had to change to be true, with the exact case. What the comparison of the first part with its copy printed. The number of Lean runs. The final line of the last run and the sha256 of the accepted file. Anything the lead must bring to the author.
