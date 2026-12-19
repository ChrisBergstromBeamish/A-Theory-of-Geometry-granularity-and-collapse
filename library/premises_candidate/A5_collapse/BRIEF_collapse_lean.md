# Brief: the Collapse (axiom A5), its definitions in Lean. First part: A5's four clauses

18 December 2026. From the lead (Claude) to one Lean writer (Claude). You write one Lean file and get Lean to accept it.

## Why

The author is putting every model premise (axiom) of his theory into one form of four parts: (1) the premise in his words; (2) the mathematics under each sentence, with Lean definitions; (3) the observed lines; (4) what is model and not observed. His words (18 December 2026, msg_2150): "without the mathematical rigor, the agents will drift, and/or have gaps because they can't fully derive the items in the lean proof chain."

Part (2) of the Collapse is written: `COLLAPSE_MATH_UNDER_EACH_SENTENCE_v0.2.md` in this folder. You write its Lean. The author's standing instruction for Lean work is: the shortest chain first, the rest later. So this brief covers the objects of the document's section 0 and the items under sentences S1 to S4 (axiom A5's four clauses). The items under S5 to S26 are a second brief, later. Do not write them now.

## What you read first

All paths start at `GR\engine_no_textbook\trial1\` unless a drive is given.

1. `premise_collapse\COLLAPSE_MATH_UNDER_EACH_SENTENCE_v0.2.md`: its head, section 0, and sentences S1 to S4 with every item under them (N1a to N4d), whole and with care. Read the rest once, so that your definitions will serve the later items too.
2. The pattern: `premise_geometry\lean\GeometryPremise.lean`, lines 1 to 130 and then the way it names items and writes `Statement_` propositions (search it for "Statement_"); `premise2\lean\AllPossiblePaths.lean`, whole (it is short).
3. The proof gate: `RULES\PROOF_GATE.md`, whole. Its tests G1 to G10 hold for every theorem you write.

## The file you write

`premise_collapse\lean\CollapsePremise.lean`, namespace `Premise.Collapse`, `import Mathlib` (and, only if you use them, the two premise files named above; see "How to compile").

Its head (a module docstring, as in the Geometry's file) says: what the file is; which objects of the mathematics library stand for which objects of the document, and why they are the same objects; what is proved; what is only stated; what is not written and why.

**The objects (section 0 of the document), each with its item or section number in its docstring:**

- the options: a type O with finitely many members (the empty type allowed), the test `passes`, the vectors b_o in a finite-dimensional complex space with the norm of the document (‖x‖² = Σ_i |x_i|²), B_o, Q_pass, Choice;
- the frames F (any type), the blocks I with a type W_i for each, a configuration on all frames, the event (a real number T, a label o, a map component_i for each block) and the configuration after it;
- the step: write it for a real normed space V of finite dimension in the place of ℝ³ (every norm on ℝ³ is then an instance, and so is every number of place coordinates), with c > 0 and d_c(x, t) = ‖x‖ + c|t|; a pairing A : V × ℝ → ℂ; Pass(A, η);
- the pairing of a finite packet, A(x, t) = Σ_j r_j e^{i(k_j·x − ω_j t)}, with shares r_j ≥ 0 that add to 1 (here k_j·x needs an inner product: say in the head which space you use for it).

**The items under S1 to S4:**

- N1a (the odds). N1b (occurrence) as a predicate or a structure: Choice is not empty, and a drawn label that lies in Choice is GIVEN as data. N1c (i), (ii), (iii). N1d.
- N1e and N1f are premise 2's. Do not write premise 2's objects again. If `AllPossiblePaths.lean` proves the statement of N1f, import it and restate N1f from it; if it does not, write `Statement_N1f` and say so in the head.
- N2a. N2b (i), (ii), (iii). N2c (the sequence of configurations, the steps, Pass_k). N2d: SUCC-OPT and NEAREST as two predicates on a sequence. N2e. N2f. N2g: the general statement (a sequence that meets SUCC-OPT and fails NEAREST exists exactly when d_c takes two different values on some Pass_k), not its toy calculation.
- N3a (by the type of the event). N3b as a predicate. N3c (i), (ii).
- S4 (N4a to N4d) gets NOTHING in Lean. See below.

## What must not happen

- **How the collapse works is out of scope, by the author's word** (msg_955). No definition, function or theorem of your file selects, constructs or computes which label is drawn, or gives values to the maps component_i. The drawn label is an argument; the maps are arguments. Never use a choice function to produce a drawn label. The head of the file says, in one sentence, that N4a to N4d are out of scope by the author's word and that nothing in the file stands for them.
- **Nothing is taken as given.** No `axiom`, no `sorry`, no `native_decide`, no `admit`. A model premise of the document (N1b, N2d, N3b) is a hypothesis of a theorem or a field of a structure, never an axiom. An item you cannot prove is written as `def Statement_<item> : Prop := ...`, which names the proposition and claims nothing; say in the head why it is not proved.
- **General case (the proof gate).** Every theorem holds for every type and every case of its setting: every finite set of options, the empty set included; every set of frames; every finite dimension; every sequence. No theorem fixes a number that the mathematics does not itself produce. The document's toy calculations (the two-mode packet, the dice) are NOT written in Lean.
- **Do not weaken and do not strengthen.** A Lean statement says what the document's item says, with the item's hypotheses and no others. If an item turns out to be false as written, or needs a hypothesis that the document does not state, do not repair it silently: write the true statement, mark it in its docstring, and report it in your hand-back with the exact case.
- **Words.** Three words never appear in this work: "field", "operator" and "flux", in any sense. In your Lean file they must not appear ANYWHERE: not in a docstring, not in a name of your own, and not as part of a library name or a tactic name (so no tactic and no library lemma whose name holds one of these letter sequences; use other routes: `div_add_div`, `mul_div_cancel₀`, `div_eq_iff`, `simp`, `ring`, `linarith`, `nlinarith`, `positivity`, and so on). If a proof needs such a name and you find no other route, leave the item as `Statement_` and say so. Check the file by program before every Lean run (a case-insensitive search for the three letter sequences must find nothing). In your own docstrings and in your hand-back also never write: "law", "laws", "process", "weight", "matter", "history", "store", "merge", "count" (say "number" or "amount"), "stage", "shape", "bookkeeping", "record".
- **Lean, one run at a time, never lake.** See the next section. Never build, run or change anything in `LEAN\patterns` or `LEAN\gemini`. Change no file outside `premise_collapse\lean\`.
- Write the Lean file with your file-writing or file-editing tool only, never through a shell heredoc or a shell redirect.

## How to compile

One command, from any folder (it takes the trial's Lean lock itself, so that only one Lean runs at a time):

`python -I -B -X utf8 "GR\engine_no_textbook\trial1\lead\compile_premise_lean.py" "GR\engine_no_textbook\trial1\premise_collapse\lean" CollapsePremise`

If your file imports `AllPossiblePaths` or `GeometryPremise`, add the folder of the compiled file as a further argument (`...\trial1\premise2\lean\build` or `...\trial1\premise_geometry\lean\build`). The tool prints Lean's exit code, its time and its messages, and writes `CollapsePremise.LEAN_RESULT.json` beside your file with the file's sha256. Lean is v4.37.0-rc1 with the mathematics library read-only.

A run can take from a quarter of a minute to several minutes. Keep the runs few: write a part with care, compile, correct. You are done when a run ends with exit 0 and no error, with no `sorry` and no warning that you can remove.

## Hand-back (short, plain, facts only)

Item by item: proved, or `Statement_` only (why). Every place where the document's statement had to change to be true, with the exact case. The objects of the mathematics library you used for the document's objects. The number of Lean runs. The final line of the last run and the sha256 of the accepted file. Anything the lead must bring to the author.
