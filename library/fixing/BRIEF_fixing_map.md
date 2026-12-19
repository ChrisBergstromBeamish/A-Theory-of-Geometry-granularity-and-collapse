# Brief: the fixing map (step 3 of the plan), version 0.1

18 December 2026. From the lead (Claude) to the writers of the map (Claude). Each writer takes one part of the reference file.

## What the map is

The reference file `theory_repo\library\THREE_OBJECTS_NUMERICALLY_DEFINED.md` lists every number, choice and table of the Geometry, Granularity and the Collapse with its state. The fixing map says, for every entry that is not yet done, how it can be fixed from an observation and how the result can be tested, using only what the files carry.

"Not yet done" means one of the states NOT FIXED, NOT STATED ON FILE, FILES DISAGREE and FIXED ON FILE, NOT RE-CHECKED.

The author's words:

- msg_2164 (18 December 2026): "We have discussions about how we fixed the geometry from data about particles. We can fix the geometry that way. It might be useful to do this for once and all and create the fully numerically defined geometry, granularity and collapse."
- 27 November 2026: "We can fix as long as there are parameters to fix. We can never have a rule. A rule means we don't understand something." And: "The observations above can be one of two things. 1. Constraints used to help us choose geomery, or 2. observations that can be used as anchors to fully numerically define the geometry."
- msg_2152 (18 December 2026): "prose can never be load bearing. We need the formal math beneath each sentence in prose."

## What you read

All paths start at `GR\`.

1. `theory_repo\library\THREE_OBJECTS_NUMERICALLY_DEFINED.md`: your part's entries, whole, and the observations at its end.
2. `engine_no_textbook\trial1\fixing\TO_FIX_v0.1.md`: sections 2 (what the site's pages fix) and 3 (the disagreements between files).
3. `engine_no_textbook\trial1\fixing\OBSERVATIONS_ON_FILE_v0.1.md`, whole.
4. The mathematics of the premises: `engine_no_textbook\trial1\premise_geometry\GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.4.md`, `...\premise2\PREMISE_2_MATH_UNDER_EACH_SENTENCE_v0.6.md`, `...\premise_standing_wave\STANDING_WAVE_AXIOM_MATH_UNDER_EACH_SENTENCE_v0.4.md`.
5. Any file that an entry names, when you need the equation itself.

Read only, apart from the one file you write. No web. No Lean run.

## One block for each entry that is not yet done

```
#### GRN-012: the short name (its state)

1. The equation. The equation on file in which this number stands together with something that an instrument can register. Write the equation out, name every symbol, and give the file and item. If several are on file, give each. If none is on file, write: NO EQUATION ON FILE ties this number to an observation.
2. What the equation needs first. Every other entry of the reference file that the equation contains, by name, with its state. A number cannot be fixed through an equation whose other numbers are not fixed, unless they are fixed together: say which.
3. The observation that can fix it. From the inventory, by its number (O-037), with how it was read and whether it is RAW or THROUGH A MODEL. If the only candidates came through a model, name the model and say whether the theory derives that model (give the place) or not. If the inventory has none, write: NO OBSERVATION ON DISK, and say what kind of reading would do, marked "(the writer's proposal)".
4. The observation held out to test it. A second observation, never one used in item 3. Prefer the ones the files already hold out. If none, write: NONE ON DISK.
5. What stands in the way. One line each, only what applies: the source was not read at full text; the observation came through a model that the theory does not derive; the equation contains entries that are not fixed; two files disagree (say which words of the author decide between them, if any are on file, and quote them; if none, say that the disagreement is the author's to settle or the mathematics'); nothing on file.
6. Verdict, exactly one of:
   READY: an equation on file, a fixing observation read at full text, a held-out observation read at full text, and nothing in the way.
   NEEDS A SOURCE READ: as READY, once the named sources have been read at full text. Name them.
   NEEDS OTHER ENTRIES FIRST: name them.
   NOT YET UNDERSTOOD: no equation on file ties it to an observation, or the only route is through a model the theory does not derive. Say in one sentence what is not yet understood.
   THE AUTHOR'S: two versions of his own words are on file and none is later, or the files say the question is with him. Quote the question.
```

For an entry in the state FILES DISAGREE, item 1 is replaced by the two versions with their dates, and the verdict says what would settle it.

## At the end of your file

- **The order.** The entries of your part in an order in which they can be fixed: an entry comes after every entry its equation needs. Entries that must be fixed together are one line.
- **Sources to read at full text.** Every source named in a NEEDS A SOURCE READ verdict, once, with the entries that wait for it.
- **Tally.** The number of entries per verdict.

## What must not happen

- **Never offer a rule.** Where nothing on file fixes a number, the verdict is NOT YET UNDERSTOOD and you say what is not yet understood. Never write that something should be imposed, adopted, chosen by convention or set by hand.
- **Nothing standard fixes anything.** Do not bring in an equation from textbook physics or from general relativity to tie a number to an observation. Only equations that stand in the files named above. If an equation on file is itself labelled IMPORT or UNTRACED there, say so; it does not carry.
- **Do not weaken and do not strengthen.** If a file derives something, say so with the place. Do not call a route "not understood" when a file carries it, and do not call a route READY when a source was not read at full text.
- **Full precision.** Any number you write has every digit its file prints.
- **Words.** In your own sentences never write "field", "operator" or "flux" in any sense; never "gravitational coupling" or "charge coupling"; never "law" or "laws" to close a step; never "pull" for gravity, "weight", "matter", "history", "store", "merge", "count" (say "number"), "process", "stage", "shape", "bookkeeping", "record" for an observation. Do not quote a sentence that holds one of the first five; give its place and list it in the hand-back.
- Use level-4 headings (`####`) for the blocks, level 2 for sections. Write files with your file-writing tool, never through a shell heredoc; `python -I -B -X utf8` for any Python; never search or list from HOME itself.

## Hand-back (short)

The tally per verdict; the five entries on which most others wait; the sources to read; the disagreements that are the author's to settle, each as one question in plain words; what you did not read.
