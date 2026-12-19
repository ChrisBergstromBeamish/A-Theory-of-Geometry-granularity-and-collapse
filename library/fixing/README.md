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
| 1 | List everything left to fix in the three objects: every number, choice and table, each marked FIXED ON FILE (with the value and what fixed it), NOT FIXED, NOT STATED ON FILE, or FILES DISAGREE. | `TO_FIX_v0.1.md` | **done**, 18 December: 138 rows, 26 disagreements between files, 18 sections on what the site's pages fix |
| 2 | List every observation on disk: what was measured, every digit, the uncertainty, the unit, the source, how the source was read, and whether it is RAW or came THROUGH A MODEL. | `OBSERVATIONS_ON_FILE_v0.1.md` | **done**, 18 December: 165 observations |
| 3 | The fixing map: for each thing to fix, the equation of ours that ties it to an observation, the observation that fixes it, and a second observation, held out, that tests it. | `FIXING_MAP_v0.1.md` | **version 0.1 written**, 18 December: 109 blocks; none ready; 7 need a source read at full text; 24 need other entries first; 71 not yet understood; 7 are the author's to settle. Not yet checked by a second reader |
| 4 | Codex computes each value at full precision; a Claude agent checks each computation independently. | one folder per computation, with the message, the reply and the check | waits for step 3 |
| 5 | The held-out tests: each fixed value is tested on the observation held out for it. The numbers are reported whichever way they come out. | `HELD_OUT_TESTS_v0.1.md` | waits for step 4 |
| 6 | The reference file is filled in, and the engine gets a check that refuses a constant with no observation that fixes it or none that tests it. | `../THREE_OBJECTS_NUMERICALLY_DEFINED.md` | **version 0.1 written**, 18 December: 135 entries and 43 observations; the check (`check_three_objects.py`) refuses nothing and the file says "Complete: no". It is filled in as steps 4 and 5 return |
| 7 | Four articles on the site, in the section on the three objects, after its sixteen pages: 17 "How the three objects are fixed: what is left to fix, and the observations"; 18 "Fixing the Geometry"; 19 "Fixing Granularity"; 20 "Fixing the Collapse". | pages on the site | 17 after steps 1 and 2; 18 to 20 after step 5 |

## What steps 1 and 2 found (18 December 2026)

The numbers below are the two readers' own tallies. The detail, with every quotation and its place, is in the two files.

**Step 1, `TO_FIX_v0.1.md`: 138 rows.**

| Group | Rows | Fixed on file | Not fixed | Not stated on file | Free by result | Files disagree | Other |
|---|---|---|---|---|---|---|---|
| The Geometry: space and time | 20 | 8 | 8 | 3 | | | 1 pointer |
| The Geometry: the internal space | 29 | 11 | 11 | 5 | | 2 | |
| The sum over paths | 16 | 2 | 8 | 5 | | | 1 takes its value from an anchor |
| Granularity | 31 | 7 | 16 | 2 | 2 | 3 | 1 pointer |
| The Collapse | 29 | 12 | 15 | | 1 | 1 | |
| Units and constants | 13 | 5 | 7 | | | 1 | |

"Fixed on file" means that an earlier file gives a value and says what fixed it. None of these values has yet been re-checked under the standard of this plan (the observation read at its source, and a held-out test).

The reader's five most consequential findings:

1. **The internal metric and its lengths are not fixed.** Nothing on file fixes which metric the internal space G/H carries (a family of 56 numbers), nor the three lengths R_S, R_C, R_E, nor the speed v. The site's pages use three different metrics. The two lengths the site prints ("R_S ≈ 17.1 μm per radian", "R_E ≈ 1.16 pm per radian") come from "a hypothetical 10 meV neutral partner". Article 4.1 fixes α = 12/73, p and q from the up-type quarks and then tests the result on the down-type quarks, which were held out: "The predicted highest-to-lowest down ratio is 1.00725. The comparison gives 1,037.78." The page prints both numbers, and its triangle test for one metric serving both kinds of quark reads: "0 of 6 pairings pass. No common side exists." (Both quotations checked against the page by the lead.)
2. **The wave itself.** Not fixed or not stated: what kind of wave it is (four kinds on four pages), its return phase, and which closed paths it must close on.
3. **The paths and the wave equation.** The step table and the finite set of points of premise 2 on the 16 arguments are not stated; the turn factors are not fixed; the wave equation and the link from frequency to rest energy differ from page to page.
4. **G and the unit of length: the files disagree.** One file carries G = 6.674 30(15) × 10⁻¹¹ m³ kg⁻¹ s⁻², approved on 3 December (msg_1225); another says G is not fixed since 8 December (msg_1598). The unit of length is "NOT YET REGISTERED" in one file while another uses the SI metre.
5. **The unit of action and η_max: the files disagree.** One file says Millikan 1916 fixes the unit of action; another says the SI value of h fixes it and Millikan tests it. η_max is not fixed in one place and equals 0 in another.

**Step 2, `OBSERVATIONS_ON_FILE_v0.1.md`: 165 observations.**

| | Number |
|---|---|
| Read from the primary source (the publication, or a transcription of its pages, is on disk) | 31 |
| Listed only (a compilation such as a PDG 2026 node, or an abstract) | 98 |
| Named only (the source is not on disk) | 32 |
| From memory | 4 |

| | Number |
|---|---|
| Raw | 27 |
| Through a model | 81 |
| No model stated on file | 53 |
| A defining value of the SI (c, h, the caesium frequency) | 3 |
| The files differ on which | 1 |

Already held out on file for tests: Millikan 1913 drop 58; Millikan 1916, lithium, Table III; Cavendish, experiment 17; Pavan's CH2 sets; two rows on paths (Tonomura; Zeilinger); the Z invisible width on the site ("499.3 ± 1.5 MeV", "left out of the fit"); the down-type quark values ("enter only after the fit").

**What this means for step 3.** Only 31 of the 165 observations were read at their primary source, and 27 are raw. Every observation that the fixing map uses to fix or to test a number has to be read at its source first.

## The reference file, version 0.1 (18 December 2026)

Three writers turned the 138 rows of the first inventory into 135 entries (three rows are pointers to another row and are not entries). The check passes. None of the entries is fixed and tested yet.

| State | Entries |
|---|---|
| Fixed and tested | 0 |
| Fixed on file, not re-checked | 8 |
| Given by the mathematics | 13 |
| Set by the definition of the units | 3 |
| Set by a premise | 17 |
| A definition | 2 |
| Free by result | 3 |
| Not fixed | 59 |
| Not stated on file | 15 |
| Files disagree | 15 |

Nine of the entries that are given by the mathematics or set by a premise rest on something that the files themselves label IMPORT or UNTRACED: GRN-022, GRN-025, GRN-026, UNI-008, COL-006, COL-018, COL-021, COL-024 and COL-029. They are not done either.

The eight entries that an earlier file fixes from an observation: INT-005 (the numbers of Article 4.1's metric), INT-015 (the quark matrices of Article 4.4), INT-018 (the lepton constants of Article 4.3), INT-023 (the lepton orientation), INT-029 (the constants the site takes for the interaction between waves), PTH-015 (the tested instance of the sum over paths), UNI-010 (c/a of the spin readout) and COL-015 (the muon's decay constant).

The entries name 43 observations. Of these, 21 were read at full text, 7 from a compilation, 2 from an abstract, 9 are named only and 4 are from memory; 10 are raw and 33 came through a model.

The fifteen places where files disagree, and the nine entries that rest on something imported or untraced, are the first work of step 3.

## Sources read at full text for the map (18 December 2026)

The fixing map names sources that must be read before an entry can move. Four were read; each has a reading file in `readings/` that says what an instrument registered and what came through a model.

| Source | Read | What the reading found |
|---|---|---|
| MuLan 2013 (the positive muon's mean life), arXiv:1211.0960 | full text | The mean life 2 196 980.3 ± 2.2 ps comes through a fit of N e^(−t/τ) + C to the registered positron times. The paper prints no decay rate. The fitted form has no term for a fraction that never decays. The PDG 2026 value on file has the digits of the paper's own average of all listed measurements, MuLan's included, and the Group's database on disk shows that its value is an average of eight measurements of which MuLan's is one, so it is not a separate test. A measurement that is separate (FAST 2008) is named and not yet read. |
| H1 2012 (charged-current cross sections at two polarizations), arXiv:1206.7007 | full text | The site's two numbers, 66.5 and 33.7 pb, stand in Table 12 at those digits, with uncertainties that the site does not print. Both come through a simulation reweighted with a fit that includes the same data, and one extrapolation factor taken from the Standard Model expectation. The paper prints no numbers of events and no ratio. |
| Pavan 2001 (pion–proton elastic cross sections), arXiv:nucl-ex/0103006 | full text | No printed column of its tables is a registered reading; every cross section comes through simulated and calculated factors. At 193.15 MeV the solid-target results are "consistently larger" than the liquid-target ones, the cause is "unclear", and the two agree within their bands because the authors raised both normalization uncertainties to 2.5%. |
| Wen 2026 (single photons over all paths of 5 steps) | less than full text: the supplement and the data set could not be fetched (the sites refused automated requests) | The paper never measures a whole path; a path's contribution is the product of separately measured single steps. The one comparison of a direct reading (the camera's five-step distribution) with that product is its Figure 3, for which no number is printed. The numbers are in `Fig3.xlsx` of the data set (doi 10.5061/dryad.x0k6djj14). |

| Phipps and Taylor 1927 (a ray of hydrogen atoms in an inhomogeneous magnet), Phys. Rev. 29, 309 | full text, through the text layer of the publisher's scan; the figures not seen | With the magnet on, the deposit shows two deflected lines, and by reflected light a central undeflected line as well, which the authors assign, "tentatively", to hydrogen that is not atomic. The paper concludes a magnetic moment of one Bohr magneton within 10 percent, through a deflection equation and a speed of the atoms taken from the temperature. It gives no value of a spin. Our inventory's row says "split into two deflected beams" and "e− J = 1/2"; neither the central line nor the absence of a spin value is in the row. |

The reference file's entries for these observations carry the readings (OBS-075, OBS-045, OBS-095). No entry has changed state: each of these observations came through a model, and none has yet a second, separate observation read at its source to test it. The reading of Phipps and Taylor gives the Geometry's formal file its one observed line on spin.

Every reading is named in `readings/READ_AT_SOURCE.json`, with what it is a reading of and how far it was read.

## The measurements behind the Group's values: a program (18 December 2026)

`tools/pdg_sources.py` prints, for a node of the Particle Data Group's database, for a census row, or for an entry of the reference file, the Group's value and every single measurement behind it: its value, its reference, its DOI, whether the Group used it, and whether a reading in `readings/` is a reading of it. Its cases are in `tools/test_pdg_sources.py` (a toy database; 16 of 16 pass).

`SOURCES_BEHIND_GROUP_VALUES_v0.1.md` is its report over the whole reference file: 8 entries reach 28 values of the Group, behind which the database lists 375 measurements (a measurement that enters several entries is listed under each); the Group used 118 of them; one has been read at its source here (MuLan 2013).

Two things the program brought out:

- **It reaches a value only where a file names the node.** Four observations named the Group only in words. Their nodes were found by program, by the exact value each prints, and written into them on a line "Group node:" (the charged leptons' rest energies; the W, the Z and the Higgs boson; three quantities of the Z; the antineutrino limit).
- **Its first version marked a measurement as read whenever a reading file mentioned its reference.** That marked nine measurements of the muon's mean life as read where one was. Now a measurement is marked only if `READ_AT_SOURCE.json` names it as what a reading is a reading of.

## Sources fetched and not yet read (18 December 2026)

Ten readers were started on the sources below. All ten stopped on a usage limit before writing a reading. What they fetched is on disk (not on GitHub: the papers are other people's), and each reader can be taken up again where it stopped.

| Kind | Sources | State |
|---|---|---|
| Spin | Goldhaber, Grodzins and Sunyar 1958; Dennison 1927; UA1 1989 (the W); the LEP and SLD report of 2006 (the Z); ATLAS 2013 (the Higgs boson); DELCO 1978 (the tau) | copies made, text layers made; not read |
| Spin, early experiments | Gerlach and Stern 1922; Beth 1936 | for Beth the publisher's file was fetched, not read; for Gerlach and Stern only the publisher's page |
| Speeds and clocks | the Fermi report on GRB 090510 (2009); Botermann and others 2014 (stored lithium ions); Fizeau 1849 | fetched; Fizeau's scan has no text layer; none read |
| Speeds and clocks, not fetched | Evenson and others 1972; Bertozzi 1964; Alväger and others 1964 | nothing on disk |
| A second measurement of the muon's mean life | FAST 2008; MuLan 2007 | fetched from arXiv; not read |
| The charged leptons' rest energies | BESIII 2014 and Belle II 2023 (the tau) | fetched; not read |
| The running quark values | Antusch, Hinze and Saad 2025, versions 1 and 2 | fetched; not read |
| Newer heavy states | LHCb, arXiv:1911.08594, 2603.28456, 2609.21921 | fetched; not read |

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

1. Read this file, then `TO_FIX_v0.1.md` and `OBSERVATIONS_ON_FILE_v0.1.md`. Where the observations come from, each source pinned by its edition and its hash, is in `DATA_SOURCES_v0.1.md`: the Particle Data Group's 2026 database on disk holds 43,872 single measurements with their references, which is the route from any of the Group's values to the sources to read.
2. Read the reference file `../THREE_OBJECTS_NUMERICALLY_DEFINED.md`: it says, number by number, what is fixed today.
3. Go on at the first step of the table above whose state is not "done".
4. After every step: bring this table up to date, bring the reference file up to date, and copy both to GitHub (tool: `publish_fixing_library.py`, commands `collect` and `copy`, then commit and push after the account check).
