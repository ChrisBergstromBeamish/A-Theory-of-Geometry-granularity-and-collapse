# Brief: conservation (axiom A3), its definitions in Lean. First part: the items of A3 itself, without the note beside item 4

18 December 2026. From the lead (Claude) to one Lean writer (Claude). You write one Lean file and get Lean to accept it.

## Why

The author is putting every model premise (axiom) of his theory into one form of four parts: (1) the premise in his words; (2) the mathematics under each sentence, with Lean definitions; (3) the observed lines; (4) what is model and not observed. His words (18 December 2026, msg_2150): "without the mathematical rigor, the agents will drift, and/or have gaps because they can't fully derive the items in the lean proof chain."

Part (2) of conservation is written: `CONSERVATION_MATH_UNDER_EACH_SENTENCE_v0.3.md` in this folder. You write its Lean. The author's standing instruction for Lean work is: the shortest chain first, the rest later. So this brief covers the objects of the document's section 0 that these items use, and the items under sentences S1 to S21 and S29 to S30 (A3's row, its items 1, 2 and 3, the first sentences of item 4, and item 5). The note beside item 4 (S22 to S28: the overlap, the centres, the wedge products) and the items under the author's own sentences (S31 to S48) are a second brief, later. Do not write them now.

## What you read first

All paths start at `GR\engine_no_textbook\trial1\` unless a drive is given.

1. `premise_conservation\CONSERVATION_MATH_UNDER_EACH_SENTENCE_v0.3.md`: its head (with the passage on the author's decision of 9 December 2026), section 0, and the sentences S1 to S21, S29 and S30 with every item under them, whole and with care. Read the rest once.
2. The pattern: `premise_collapse\lean\CollapsePremise.lean`, whole (716 lines): its head, the way it names items, how it writes a model premise as a predicate or a structure, and its `Statement_` form.
3. The proof gate: `RULES\PROOF_GATE.md`, whole. Its tests G1 to G10 hold for every theorem you write.

## The file you write

`premise_conservation\lean\ConservationPremise.lean`, namespace `Premise.Conservation`, `import Mathlib` only.

Its head (a module docstring, as in the Collapse's file) says: what the file is; which objects of the mathematics library stand for which objects of the document, and why they are the same objects; what is proved; what is only stated; what is a premise; what is not written and why. It says, in one paragraph, what the document's head says of the author's decision of 9 December 2026: conservation of energy in his words is the amount of N4a (N32a, N33a), with no place, no observer and no clock rate; the statement about each observer's reading (N15a, N17c) is a separate premise, written with the clock rate. Keep the two apart in the file: two sections, and no theorem of the first section takes the clock rate as an argument.

**The objects (section 0 of the document), each with its O number in its docstring:** the entries (any finite set, the empty set allowed) and their values; the number C with C ≠ 0; the amount 𝓜 (N11a); the moments (the real numbers, or a set of moments where the item says so); the clock rate f on a set D_f of moments and places; the amount m; the bodies i = 1, …, N for every N in ℕ, zero included; momentum p_i and force F_i as maps from the moments into a real normed space of finite dimension in the place of ℝ³; the faces, the test, the readings q, wtotal, Roll, FaceCondition, Occurs, Cons5 and RollsOccurAt of item 5 (N30a, N30b).

**The items:**

- Section "conservation of energy" (no clock rate): N4a as a predicate (the amount the same at every two moments); N4b (i), (ii), (iii); N9a, N9b; N10a, N10b; N10c and N10d (two identities); N11a, N11c, N11d; N12a (i), (ii), (iii). N11b and N12b (the continuum of entries, a signed measure): write them if the library's signed measures make it short; otherwise `Statement_` and say so.
- Section "each observer's reading" (with the clock rate): N14a, N15a; N15b; N15c; N17a, N17b; N17c as a predicate; N17d; N17e; N17f; N17g (i), (ii) and its closing sentence as the document's version 0.3 has it, with its example; N18a.
- Section "momentum" (no clock rate): N19a; N20a as a predicate; N20c; N21a; N21b and N21c as predicates; N21d; N21e; N21f (i), (ii) and, if you can state it without a convention of your own, (iii) (otherwise `Statement_` and say why); N21g.
- Section "the totals at a collapse" (no clock rate): N30a, N30b; N30c as a predicate; N30d; N30e (i), (ii), (iii); N30f; N30g, the general statement (not its toy calculation); N30h.
- The items labelled NOT FIXED, NOT STATED ON FILE, NOT YET UNDERSTOOD and OBSERVED get nothing in Lean. Neither does the COMPARISON SIDE item.

## What must not happen

- **Conservation is an axiom by the author's word, and it is never derived.** No theorem of your file has one of the conservation premises (N4a, N17c, N21b, N30c) as its conclusion from other things, except where the document itself proves an equivalence under a stated hypothesis (N21d with N21e). A model premise is a predicate, a structure or a hypothesis, never an `axiom`.
- **No work on general relativity, and never its definition of conservation.** Nothing in your file states or uses a test of zero covariant divergence, a metric, or anything of the comparison side.
- **How the collapse works is out of scope, by the author's word** (msg_955). In item 5 the relation Occurs and the outcomes are arguments. No definition, function or theorem selects or computes which outcome occurs.
- **Nothing is taken as given.** No `axiom`, no `sorry`, no `native_decide`, no `admit`. An item you cannot prove is written as `def Statement_<item> : Prop := ...`, which names the proposition and claims nothing; say in the head why it is not proved.
- **General case (the proof gate).** Every theorem holds for every type and every case of its setting: every finite set of entries, the empty set included; every number of bodies, zero and one included; every finite dimension; every set D of moments and places; every real 𝓜 where the item does not ask a sign. No theorem fixes a number that the mathematics does not itself produce. The document's toy calculations are NOT written in Lean.
- **Do not weaken and do not strengthen.** A Lean statement says what the document's item says, with the item's hypotheses and no others. If an item turns out to be false as written, or needs a hypothesis that the document does not state, do not repair it silently: write the true statement, mark it in its docstring, and report it in your hand-back with the exact case.
- **Words.** Three words never appear in this work: "field", "operator" and "flux", in any sense. In your Lean file they must not appear ANYWHERE: not in a docstring, not in a name of your own, and not as part of a library name or a tactic name (so no tactic and no library lemma whose name holds one of these letter sequences; use other routes: `div_add_div`, `mul_div_cancel₀`, `div_eq_iff`, `eq_div_iff`, `simp`, `ring`, `linarith`, `nlinarith`, `positivity`, and so on). If a proof needs such a name and you find no other route, leave the item as `Statement_` and say so. Check the file by program before every Lean run (a case-insensitive search for the three letter sequences must find nothing). In your own docstrings and names and in your hand-back also never write: "law", "laws" (the document's function Λ is named `Lam` or by what it is, a map from an amount to a linear map), "process", "weight", "matter", "history", "store", "merge", "count" (say "number" or "amount"; the document's wtotal keeps its name), "stage", "shape", "bookkeeping", "record".
- **Lean, one run at a time, never lake.** See the next section. Never build, run or change anything in `LEAN\patterns` or `LEAN\gemini` (you may read there; the in-house Lean is not copied in and not imported: prove each item here, in this file's own terms). Change no file outside `premise_conservation\lean\`.
- Write the Lean file with your file-writing or file-editing tool only, never through a shell heredoc or a shell redirect.

## How to compile

One command, from any folder (it takes the trial's Lean lock itself, so that only one Lean runs at a time):

`python -I -B -X utf8 "GR\engine_no_textbook\trial1\lead\compile_premise_lean.py" "GR\engine_no_textbook\trial1\premise_conservation\lean" ConservationPremise`

The tool prints Lean's exit code, its time and its messages, and writes `ConservationPremise.LEAN_RESULT.json` beside your file with the file's sha256. Lean is v4.37.0-rc1 with the mathematics library read-only. A run can take from a quarter of a minute to several minutes. Keep the runs few: write a part with care, compile, correct. Where a lemma name you expect is not there, search the library's source that the tool's paths point to (read-only) for the right name; do not guess repeatedly. You are done when a run ends with exit 0 and no error, with no `sorry` and no warning that you can remove.

## Hand-back (short, plain, facts only)

Item by item: proved, a predicate (premise), or `Statement_` only (why). Every place where the document's statement had to change to be true, with the exact case. The objects of the mathematics library you used for the document's objects. The number of Lean runs. The final line of the last run and the sha256 of the accepted file. Anything the lead must bring to the author.
