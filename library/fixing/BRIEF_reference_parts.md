# Brief: write one part of the reference file "The three objects, fully numerically defined", version 0.1

18 December 2026. From the lead (Claude) to three writers (Claude). Each writer writes one part. The lead joins the parts into one file.

## Why this file exists

The author, 18 December 2026:

- msg_2164: "We have discussions about how we fixed the geometry from data about particles. We can fix the geometry that way. It might be useful to do this for once and all and create the fully numerically defined geometry, granularity and collapse."
- msg_2166: "Make sure all the info is written to Github so we don't lose the context and have to do it again. We need the fully numerically defined three objects as one individual file as a reference in Github."

The reference file is the one place where an agent or a reader finds, number by number, what in the Geometry, Granularity and the Collapse is fixed, by what, and what is not yet fixed. Version 0.1 is made from two inventories that two readers finished today. It does not fix anything new. It must not claim more than the files carry, and it must not claim less.

## What you read

All paths below start at `GR\`.

1. `engine_no_textbook\trial1\fixing\TO_FIX_v0.1.md`, whole. It lists every number, choice and table, each with a state. Its rows are named F-GEO-nn, F-INT-nn, F-PTH-nn, F-GRN-nn, F-COL-nn, F-UNI-nn. Sections 2 and 3 (the site's fixes; the disagreements between files) bear on many rows: read them before you write.
2. `engine_no_textbook\trial1\fixing\OBSERVATIONS_ON_FILE_v0.1.md`, whole. Its rows are named O-001 to O-165.
3. `engine_no_textbook\tools\check_three_objects.py`: read its docstring. It gives the exact form of an entry. Your part must be in that form.
4. For your part only, the documents named under "The three parts" below, and any file that a row of TO_FIX points to when you need a value at every digit, a unit, an uncertainty or the file's exact words.

Read only. Change no file other than the one you write. No web. No Lean run.

## The three parts

| Part | Rows of TO_FIX | Entry names | You also read | You write |
|---|---|---|---|---|
| A | F-GEO, F-INT, F-PTH | GEO-0nn, INT-0nn, PTH-0nn | `engine_no_textbook\trial1\premise_geometry\GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.4.md`; `engine_no_textbook\trial1\premise2\PREMISE_2_MATH_UNDER_EACH_SENTENCE_v0.6.md` | `engine_no_textbook\trial1\fixing\reference_parts\PART_A.md` |
| B | F-GRN, F-UNI | GRN-0nn, UNI-0nn | `theory_repo\library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`; `engine_no_textbook\trial1\premise_standing_wave\STANDING_WAVE_AXIOM_MATH_UNDER_EACH_SENTENCE_v0.3.md` | `...\reference_parts\PART_B.md` |
| C | F-COL | COL-0nn | `theory_repo\library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`; `engine_no_textbook\trial1\premise2\PREMISE_2_MATH_UNDER_EACH_SENTENCE_v0.6.md` (its items on the collapse) | `...\reference_parts\PART_C.md` |

The entry name keeps the row's number: F-GEO-07 becomes GEO-007, F-GRN-12 becomes GRN-012. Every row of your sections becomes exactly one entry, in the order of TO_FIX. A row that TO_FIX marks as a pointer ("held by ...") is not an entry: list it in your hand-back. The rows of TO_FIX section 1.7 (superseded) are not entries.

## What a part holds

1. A heading of level 2 for each section (for example `## The Geometry: space and time`). Never a heading of level 3 other than an entry name: the check refuses it.
2. Under each level-2 heading, before the entries, a short passage "The object in mathematics, as on file": what the object is, as mathematics, in 10 to 40 lines, each statement with the file and item where it stands (for part A the items of the Geometry document, version 0.4). State mathematics, not prose about mathematics. Where the Granularity or Collapse object file is written on the seven internal spaces of 2 December, say that the author's decision of 18 December (msg_2159: the site's 16: x, y, z, ct and 12 internal directions, 1 for electric charge, 3 for spin, 8 for colour) supersedes those spaces, and that the object's per-space rows have not been rewritten on the 16.
3. The entries.
4. At the end of the part, the observations your entries name, as entries (see "Observations").

## The form of an entry

```
### GRN-012: the short name of the number

- What: what it is, as mathematics where the files give mathematics; its symbol.
- Inventory id: F-GRN-12
- Kind: a number | a choice | a table
- Where it enters: the equations or items that use it, with file and place.
- State: (one of the nine states of the check, in capitals, exactly)
- (the labels that the state requires: see the check's docstring)
- The files say: the file's own words on the value and on what fixed it, quoted, with file and line.
- Test on file: a test that a file reports for this number, with its numbers and the place. Omit the line if there is none.
- Note: anything else a reader needs. Omit the line if there is nothing.
```

A label's text may run over several lines; a continuation line must not start with "- ". Use exactly the label names of the check's docstring for the labels it reads. The other labels above (Inventory id, Kind, Where it enters, Test on file, Note) are free.

## Which state

This is the heart of the job. Decide each entry from what the files say, not from what is standard and not from what you expect.

| TO_FIX says | What the file gives as the reason | State to write | Required labels |
|---|---|---|---|
| FIXED ON FILE | an observation, or a fit to several observations | FIXED ON FILE, NOT RE-CHECKED | Value, Uncertainty, Unit, Fixed by |
| FIXED ON FILE | mathematics: a proof, a theorem, a calculation from other entries | GIVEN BY THE MATHEMATICS | Value, Derived in |
| FIXED ON FILE | a premise or axiom of the model, or a choice that the file calls a choice | SET BY A PREMISE | Value, Premise |
| FIXED ON FILE | the definition of a unit (a defining value of the SI) | SET BY THE DEFINITION OF THE UNITS | Value, Unit, Defined in |
| FREE BY RESULT | a result that no reading fixes this combination | FREE BY RESULT | Shown in |
| NOT FIXED | | NOT FIXED | Would be fixed by |
| NOT STATED ON FILE | | NOT STATED ON FILE | Would be fixed by |
| FILES DISAGREE | | FILES DISAGREE | The files say (each version, with its place) |

- **Value:** every digit the file prints, with nothing rounded and nothing padded. Exact values stay exact (whole numbers, fractions, π, radicals). A table is given whole, as lines under the label. Where two forms are on file (a fraction and a decimal), give both.
- **Uncertainty:** as the file prints it. Write `exact` only where the file says exact or the value is a whole number or a fraction by mathematics. Where the file prints no uncertainty, write `not stated on file`.
- **Unit:** the unit, or `pure number`.
- **Fixed by:** the observations by their entry names (OBS-...), then how the file says they fix the number, quoted. If any of them did not come RAW, the text must hold the words THROUGH A MODEL and name the model. If the number comes out of a fit to several observations together, say so, name them all, and say how many numbers the fit fixes from how many observations where the file says it.
- **Derived in:** file, section or item, and the Lean name where the file gives one. If the value is calculated from other entries, name them.
- **Premise:** which premise or axiom (for example A1; A2 as the author approved it on 18 December; P2 "a particle takes all possible paths"; the standing-wave axiom), and where it stands.
- **Would be fixed by:** the observation that a file names as able to fix it, quoted with its place. If no file names one, write: `No file names an observation that would fix it.` and, if a file says what is not yet understood, quote that. Do not propose an observation of your own here; put a proposal, marked as yours, under Note.
- **No entry is FIXED AND TESTED in version 0.1.** No test has yet been run under the present standard. A held-out test that a file reports goes under `Test on file`.
- **Do not weaken.** If a file derives a value, the state is GIVEN BY THE MATHEMATICS, with the place. Never write NOT FIXED for something a file fixes, and never add a doubt that no file states.
- **Do not strengthen.** If a file says "about", "≈" or "to be confirmed", carry that. If TO_FIX section 3 lists a disagreement that touches the entry, the state is FILES DISAGREE, or the disagreement is quoted under Note when it does not touch the value.
- If you find that TO_FIX is wrong about a row (you opened the file and it says something else), write what the file says, and list the row in your hand-back.

## Observations

An observation that an entry names becomes an entry at the end of your part. Its name keeps the inventory's number: O-037 becomes OBS-037.

```
### OBS-037: the short name of the observation

- What was observed: exactly what was measured, in the source's words where the inventory quotes them.
- Inventory id: O-037
- Value: every digit as printed.
- Uncertainty: as printed, or `not stated on file`.
- Unit: the unit, or `pure number`.
- Source: the publication, as the inventory gives it.
- Quote: the quotation the inventory gives.
- Read: full text | abstract only | compilation only | named only | from memory
- Kind: RAW | THROUGH A MODEL: the model's name
- Where on disk: the path the inventory gives.
```

Map the inventory's marks: READ FROM THE PRIMARY becomes `full text`; LISTED ONLY becomes `compilation only` (or `abstract only` where the inventory says it is an abstract); NAMED ONLY becomes `named only`; FROM MEMORY becomes `from memory`. Map its second column: RAW stays RAW; THROUGH A MODEL keeps the model's name; NOT STATED becomes `THROUGH A MODEL: not stated on file which`; FILES DIFFER becomes `THROUGH A MODEL: the files differ` with both labels quoted under a Note line; DEFINITION is not an observation: an entry whose value is a defining value of a unit has the state SET BY THE DEFINITION OF THE UNITS and names no observation.

If a file says a number is fixed by an observation that the inventory does not have, do not invent its digits. Give it an entry numbered from OBS-701 (part A), OBS-801 (part B) or OBS-901 (part C), with `Inventory id: none`, the value exactly as the naming file prints it, `Read: named only`, and list it in your hand-back.

## Words

These hold for every sentence you write in your own words.

- Three words are never written, in any sense, mathematical senses included, with their plurals and compounds: "field", "operator" and "flux" (the author's trip wire, msg_2105 and msg_2106, 17 December 2026). Say the thing itself: a function on a set, a linear map, an integral over a surface.
- Never write "gravitational coupling" or "charge coupling".
- "Law" and "laws" mark a place where something is not understood. Never use them to close a step.
- Do not quote a sentence that holds any of these. Give the file and line, say that the sentence there holds a refused word and is not quoted, and list the place in your hand-back.
- Also never, in your own words: "pull" for gravity, "weight", "matter", "history", "store", "merge", "count" (say "number" or "amount"), "process", "stage", "shape" (say Geometry), "bookkeeping", "record" for an observation, "event horizon", "light cone", "rule" as something to adopt.
- Never offer a rule of physics. Where nothing fixes a number, say what is not yet understood.
- Nothing from general relativity fixes anything here, and no textbook result that the theory does not derive.

## Before you hand back

Run the check on your part:

```
python -I -B -X utf8 "GR\engine_no_textbook\tools\check_three_objects.py" <your part>
```

A part has no line of totals and no line "Complete:", so the check will refuse T07 and T08: those two are expected. Every other refusal must be gone. Then check by program that every row of your sections in TO_FIX has its entry, and that every digit string of a Value in your part is found in the file it is quoted from.

## Hand-back (short; the detail is in your file)

- the number of entries per state, and the number of observations;
- rows of TO_FIX that were pointers, and rows where TO_FIX was wrong;
- observations that the inventory does not have;
- places where a source sentence holds a refused word and was not quoted;
- what you did not read.
