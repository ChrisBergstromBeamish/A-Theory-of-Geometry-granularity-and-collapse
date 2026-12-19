# Fixing the three objects from observations: the plan and its state

Version 0.1, 18 December 2026. Brought up to date after every step. Working files, in progress. Written by Claude.

## The goal

The Geometry, Granularity and the Collapse are to be **fully numerically defined**. Every number, choice and table in them ends in one of two states:

- **fixed**: its full value, its uncertainty, its unit, the observation that fixes it, and a second observation, held out, that tests it;
- **not yet fixed**: what is not yet understood, and which observation would fix it.

The result is kept in **one reference file**: [`../THREE_OBJECTS_NUMERICALLY_DEFINED.md`](../THREE_OBJECTS_NUMERICALLY_DEFINED.md). The axioms document points to it at its end.

## The author's words (18 December 2026)

- msg_2164: "We have discussions about how we fixed the geometry from data about particles. We can fix the geometry that way. It might be useful to do this for once and all and create the fully numerically defined geometry, granularity and collapse. If you think it's a good idea, let's create a plan for this and then ask Codex or claude agents to do it."
- msg_2165: "We should write a few articles and post them to our Github about fixing the goemetry, collapse and granularity. You can decide where to put them."
- msg_2166: "Make sure all the info is written to Github so we don't lose the context and have to do it again. We need the fully numerically defined three objects as one individual file as a reference in Github. We should have pointers to this file at the end of axoims doc."

## The plan: seven steps

| Step | What is done | What it writes | State |
|---|---|---|---|
| 1 | List everything left to fix in the three objects: every number, choice and table, each marked FIXED ON FILE (with the value and what fixed it), NOT FIXED, NOT STATED ON FILE, or FILES DISAGREE. | `TO_FIX_v0.1.md` | running |
| 2 | List every observation on disk: what was measured, every digit, the uncertainty, the unit, the source, how the source was read, and whether it is RAW or came THROUGH A MODEL. | `OBSERVATIONS_ON_FILE_v0.1.md` | running |
| 3 | The fixing map: for each thing to fix, the equation of ours that ties it to an observation, the observation that fixes it, and a second observation, held out, that tests it. | `FIXING_MAP_v0.1.md` | waits for steps 1 and 2 and for the Geometry's formal file |
| 4 | Codex computes each value at full precision; a Claude agent checks each computation independently. | one folder per computation, with the message, the reply and the check | waits for step 3 |
| 5 | The held-out tests: each fixed value is tested on the observation held out for it. The numbers are reported whichever way they come out. | `HELD_OUT_TESTS_v0.1.md` | waits for step 4 |
| 6 | The reference file is filled in, and the engine gets a check that refuses a constant with no observation that fixes it or none that tests it. | `../THREE_OBJECTS_NUMERICALLY_DEFINED.md` | version 0.1 written after step 1; filled in as steps 4 and 5 return |
| 7 | Four articles on the site, in the section on the three objects, after its sixteen pages: 17 "How the three objects are fixed: what is left to fix, and the observations"; 18 "Fixing the Geometry"; 19 "Fixing Granularity"; 20 "Fixing the Collapse". | pages on the site | 17 after steps 1 and 2; 18 to 20 after step 5 |

## What "fixed" means here

- **An observation is written as exactly what was observed**, with its source, a quotation from the source, and how the source was read (full text, or abstract only).
- **RAW or THROUGH A MODEL.** A number that someone's model produced from a measurement is marked so, with the model named. A number that came through general relativity or through a textbook result that the theory does not derive fixes nothing here.
- **Full precision.** Every number is carried at every digit its source gives, with its uncertainty and its unit. Exact values stay exact. Nothing is rounded in the middle of a calculation; a rounded number carried into a calculation is an error to report.
- **Held out.** The observation that tests a value is never one that was used to fix it.
- **Nothing is closed by decree.** Where no observation fixes a number, the file says what is not yet understood and which observation would fix it. The author, 27 November 2026: "We can fix as long as there are parameters to fix. We can never have a rule. A rule means we don't understand something."
- **Prose carries nothing.** Each equation used to fix a number is written out, with the mathematics under each sentence (the form of `../premises_candidate/README.md`).

## Where the Geometry stands for this work

The Geometry is the site's 16 (the author, msg_2159): x, y, z, ct and 12 internal directions (1 for electric charge, 3 for spin, 8 for colour). Its mathematics under each sentence is `../premises_candidate/P1_geometry/GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.3.md`. What that document marks as not fixed is the first input of step 1: which invariant metric the internal space G/H carries (a family of 56 numbers; the site fixes one, α = 12/73), the three lengths R_S, R_C and R_E, what the wave's values are, the number of copies that flavour uses, and their mixing table.

## How to pick this work up

1. Read this file, then `TO_FIX_v0.1.md` and `OBSERVATIONS_ON_FILE_v0.1.md` when they are here.
2. Read the reference file `../THREE_OBJECTS_NUMERICALLY_DEFINED.md`: it says, number by number, what is fixed today.
3. Go on at the first step of the table above whose state is not "done".
4. After every step: bring this table up to date, bring the reference file up to date, and copy both to GitHub (tool: `publish_fixing_library.py`, commands `collect` and `copy`, then commit and push after the account check).
