# Brief: the Collapse (axiom A5), its definitions in Lean. Second part: the items under the author's own sentences S5 to S26

18 December 2026. From the lead (Claude) to one Lean writer (Claude). You extend one Lean file and get Lean to accept it.

## Where things stand

The first part is done and accepted: `premise_collapse\lean\CollapsePremise.lean` (716 lines, namespace `Premise.Collapse`; it imports Mathlib and premise 2's `AllPossiblePaths`). It holds the objects of section 0 and the items under S1 to S4 of `premise_collapse\COLLAPSE_MATH_UNDER_EACH_SENTENCE_v0.4.md`. Codex's fourth check of that document found all 33 items labelled MATHEMATICS true.

You write the second part: the items under the sentences S5 to S26, appended to the same file. The first brief, `premise_collapse\BRIEF_collapse_lean.md`, holds for you too: read it whole, its sections "What must not happen" and "How to compile" above all. What follows adds to it.

## What you read first

All paths start at `GR\engine_no_textbook\trial1\` unless a drive is given.

1. `premise_collapse\BRIEF_collapse_lean.md`, whole.
2. `premise_collapse\lean\CollapsePremise.lean`, whole: you build on its objects and you keep its style.
3. `premise_collapse\COLLAPSE_MATH_UNDER_EACH_SENTENCE_v0.4.md`: section 0 and the sentences S5 to S26 with every item under them, whole and with care.
4. `premise_geometry\lean\GeometryPremise.lean`: its head, and the declarations for G, H, the quotient G/H, h₁, h₂, N9c, N9d, N9i and N11d (search for these item numbers). You import it for the items that speak of G/H.
5. The proof gate: `RULES\PROOF_GATE.md`, whole.

## What you write

Append new sections to `premise_collapse\lean\CollapsePremise.lean`, after the first part's last section and inside the same namespace. Change no declaration of the first part: no statement, no name, no proof. In the head (the module docstring) add what the second part needs: its objects of the library, what it proves, what is a premise, what is only stated, what is not written and why. Keep the head's sentences on the first part as they are, apart from the lists you extend.

**The items, by sentence:**

- S5, S6, S7: N5a; N6a (the second form of the odds: shares p_o ≥ 0, factors w_o > 0, a mask m_o); N6b (i), (ii), (iii); N6c, the general statement on a finite set K and its application to the passing options exactly as version 0.4 words it; N7a.
- S8, S11: N8b and N11b speak of G/H. Import `GeometryPremise` (add `import GeometryPremise` beside the other imports). N8b's first sentence (no element of H other than the identity differs from it in one factor alone) is proved there as N11d: restate it from that theorem. Its second sentence (closed paths whose lift does not close) and N11b's sentences on G/H: restate each from a theorem of `GeometryPremise.lean` if that file proves it; otherwise `Statement_` with one line why. Do not prove again what that file proves, and do not write its objects again.
- S12: N12a (the centre); N12b (i), (ii), (iii).
- S13: N13a is a calculation on the author's own numbers. It is not written in Lean (the proof gate: no numbers).
- S14: N14a, for every real vector space and every nonzero d.
- S15: N15a, as version 0.4 has it (a label o ∈ O, a time T, a block whose value set has two or more members).
- S16: N16a (the pairing of two coefficient vectors on one finite set of modes); N16b; N16c (i), (ii), (iii), (iv); N16d as a predicate.
- S17: N17a (the domain as a set, for an observer type P and sets B_P(t)); N17b as a predicate if it can be written without inventing structure, otherwise say in the head why it is not written.
- S18: N18a, for every number of parts and every real vector space.
- S19, S20: N19a; N19b (i) and (ii), with (ii) as version 0.4 has it (configurations exist; "exactly when"); N19c as version 0.4 has it (the candidates reached; the two families with the constant maps, under its condition); N19d (i) and (ii) on G/H, from `GeometryPremise`'s objects; N20a as a structure or by the type; N20b, the general statements (the joint outcome a function of the label with T and z fixed; independent separate draws give the joint outcome exactly when it is the product of its marginals; the class where they differ), not its toy calculation.
- S21: N21b, with its closing sentence as version 0.4 has it (ratios not all equal).
- S22: N22a; N22b as a structure of two premises; N22c; N22d, the general statement (not its toy calculation); N22e.
- S23: N23b (i) and (iii). N23b (ii) (the shift of a square-integrable function on ℝ³ and its centre) only if the library's integral makes it short; otherwise `Statement_` with one line why.
- S24, S25: N24a; N24b (i), (ii); N25a as a predicate; N25b (i), (ii).
- The items labelled NOT FIXED, NOT STATED ON FILE and OUT OF SCOPE BY THE AUTHOR'S WORD get nothing in Lean.

## What must not happen (added to the first brief's list)

- **The first part stays as Lean accepted it.** Append only. If you find a fault in the first part, do not correct it: report it.
- **How the collapse works is out of scope.** N15a, N19c and N20b use maps of the event's type as examples; none is the collapse's map. Say so in each docstring. Nothing selects or computes a drawn label. In N20b the label is a variable that a probability is given on; the draw itself is not written.
- **General case.** Every theorem for every type and every case of its setting, the empty and the zero cases included. Where the document's item holds only with a condition that Lean shows is needed (for example a space with a nonzero member), state the condition, mark it in the docstring, and report it.
- **The three words** ("field", "operator", "flux") must not appear anywhere in the file, also not inside a library or tactic name. Probability in N20b and N24b: use finite sums and series of real numbers (`Finset.sum`, `tsum`, `HasSum`), not the library's measure-theoretic probability, unless you have checked by program that every name you use is free of the three letter sequences. Check the whole file by program before every Lean run.

## How to compile

As in the first brief, with the two build folders as further arguments:

`python -I -B -X utf8 "GR\engine_no_textbook\trial1\lead\compile_premise_lean.py" "GR\engine_no_textbook\trial1\premise_collapse\lean" CollapsePremise "GR\engine_no_textbook\trial1\premise2\lean\build" "GR\engine_no_textbook\trial1\premise_geometry\lean\build"`

Before your first change, copy the accepted file to `premise_collapse\lean\CollapsePremise.part1_accepted.lean.txt` with your file tool (read it, write the copy), so that the first part can be put back. Keep the Lean runs few. You are done when a run ends with exit 0 and no error, with no `sorry` and no warning that you can remove, and the first part's declarations are unchanged (compare them by program with the copy and say what the program printed).

## Hand-back (short, plain, facts only)

Item by item: proved, a predicate (premise), by the type, `Statement_` only (why), or not written (why). Every place where the document's statement had to change to be true, with the exact case. What the comparison of the first part with its copy printed. The number of Lean runs. The final line of the last run and the sha256 of the accepted file. Anything the lead must bring to the author.
