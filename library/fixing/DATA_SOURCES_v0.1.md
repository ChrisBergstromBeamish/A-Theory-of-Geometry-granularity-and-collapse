# Where the observations come from: the data sources, pinned

Version 0.1, 18 December 2026. Written by Claude. Part of the plan for fixing the three objects from observations ([`README.md`](README.md)).

## Why this page

On 18 December 2026 the author passed on a note (msg_2167, a pasted block; not his own words) that names five places to take particle data from and four cautions for using them. This page sets that note against what is already on disk, pins each source by its edition and its hash, and says how each may be used under the plan's standard.

The standard, from the plan: an observation fixes or tests a number only when it is written as exactly what was observed, read at its source at full text, and marked RAW or THROUGH A MODEL.

## The five sources, and what is on disk

| Source | What is on disk | Pinned by |
|---|---|---|
| **The Particle Data Group's Review of Particle Physics** (summary tables and particle listings) | The Group's own database, 2026 edition, in two files, and a census built from it: 1196 rows, 179 columns | `pdgall-2026.0.sqlite`, 67,457,024 bytes, sha256 `c82dab0c0a7c5264f23508066cabb8df9eacc1dbfc83c8d20fade6053394ba8a` (recomputed for this page; it is the hash the census's manifest names). `pdg-2026.0.sqlite`, 25,751,552 bytes, sha256 `40dc2587d9ae912d26fafb6b41f300f341d2a1f4bd620ff5b5f03827c39453fe`. The census: `census-ed5\MANIFEST.txt`, every file's hash checked for this page, all agree |
| **The Group's Monte Carlo numbering** | `mass_width_2026.txt` ("MASSES, WIDTHS, AND MC ID NUMBERS FROM 2026 EDITION OF RPP", "generated on 11-May-2026 by the Berkeley Particle Data Group"); the census column `mc_number`, filled in 616 rows | 31,863 bytes, sha256 `bc0f63b6ad65657ecacaa9d5df87b06a4076d7e3a14372bf9052b58fab62ac17` |
| **HEPData, INSPIRE and like archives of measured tables** | Transcriptions of pion–proton scattering tables (HEPData ins400646, ins194351, ins44325; the IAEA's EXFOR C2635; the SAID collection), listed in the inventory of observations, rows O-095 to O-103 | The inventory rows name each file. No single snapshot |
| **The discovery papers of LHCb, ATLAS, CMS and other experiments** | Not collected as a set. On disk: the D0 and CDF papers on the top quark's charge, the ATLAS paper on the Higgs boson's spin, and the Group's entries for the newer states (56 census rows in the family "exotic or candidate") | The inventory rows name each file |
| **NIST's CODATA values** | The 2022 values of C, h, Δν_Cs (exact) and G (with its uncertainty), in `CONSTANTS.md`, read on NIST's pages; the report is arXiv:2409.03787 | `CONSTANTS.md` quotes each value as printed |

The census can be rebuilt byte for byte from the database with the commands in its manifest.

The database names itself: edition "2026", data release "2026-05-30 13:41:24 PDT", citation "F. Takahashi et al. (Particle Data Group), Int. J. Mod. Phys. A 41, 2630011 (2026)", license "CC BY 4.0".

## The database holds the single measurements, not only the Group's values

| In `pdgall-2026.0.sqlite` | Number |
|---|---|
| Particles | 1,170 |
| Single measurements (table `pdgmeasurement`) | 43,872 |
| Values of those measurements (table `pdgmeasurement_values`) | 49,080, of which 25,140 enter one of the Group's averages and 25,066 one of its fits |
| References (table `pdgreference`) | 14,594, of which 13,978 carry a DOI |
| The Group's values of the 2026 edition (table `pdgdata`) | 19,587 |

So for every value of the Group the database gives the list of measurements behind it, each with its reference and its DOI, and says which of them the Group used. That list is the route from a census row to the sources to read.

An example, read from the database for this page. The Group's mean life of the muon, "(2.1969811+-0.0000022)E-6" s, is its average of eight measurements. The first is the MuLan measurement, "(2.1969803+-0.0000021+-0.0000007) E-6" s (Phys. Rev. D 87, 052003, 2013). The others: "(2.197083 +-0.000032 +-0.000015) E-6" (Phys. Lett. B 663, 172, 2008), "(2.197013 +-0.000021 +-0.000011) E-6" (Phys. Rev. Lett. 99, 032001, 2007), "(2.197078+-0.000073) E-6" and "(2.197025+-0.000155) E-6" (Phys. Lett. 137B, 135, 1984), "(2.19695+-0.00006) E-6" (Phys. Rev. D 29, 343, 1984), "(2.19711+-0.00008) E-6" (JETP 40, 811, 1974) and "(2.1973+-0.0003) E-6" (Phys. Lett. 47B, 491, 1973). A ninth, "(2.1969803 +-0.0000022) E-6" (Phys. Rev. Lett. 106, 041803, 2011), is listed and not used. So the Group's value contains the MuLan measurement and cannot test it; the seven other measurements are the candidates for a separate test, once read at their sources.

## What the census holds

| | Rows |
|---|---|
| Baryons | 708 |
| Light mesons | 234 |
| Heavy mesons | 166 |
| Exotic or candidate states | 56 |
| Leptons | 12 |
| Quarks | 12 |
| Gauge and Higgs bosons | 6 |
| Search entries | 2 |

| Quantity | Rows that have a value |
|---|---|
| Rest energy | 1032 |
| Width | 540 |
| Lifetime | 63 |
| Monte Carlo number | 616 |
| Quark content | 596 |

Each value carries a label that says how it was obtained. The census's own tallies:

| Quantity | Labels |
|---|---|
| Rest energy | 605 "OBSERVED-as-evaluated"; 419 "OBSERVED-as-range"; 162 "NOT-GIVEN"; 10 "IMPORT" |
| How the Group formed the rest energy | 455 "OUR AVERAGE: from weighted average of selected data"; 419 "OUR ESTIMATE: from estimate chosen by person rather than statistical procedure"; 135 "OUR FIT: from constrained or overdetermined multi-parameter fit of selected data"; 23 "OUR EVALUATION: not from direct measurement, but evaluated from measurements of related quantities"; 2 "BEST LIMIT"; 162 with none |
| Spin J | 883 "IMPORT"; 186 "NOT-MEASURED"; 82 "OBSERVED"; 24 "OBSERVED through a QED model"; 3 "OBSERVED through an electroweak model"; 18 "NOT-GIVEN" |
| Electric charge | 939 "IMPORT"; 247 "OBSERVED via daughters, on charge conservation (named premise)"; 9 "OBSERVED"; 1 "NOT-GIVEN" |

`measured_sources.csv` in the census holds 65 rows: the measurements behind the spin and parity values that were traced to a source.

## How each source may be used here

- **The Group's values are evaluations.** A value in its tables is an average, a fit or an estimate that the Group forms from several measurements, as the table above shows in the Group's own words. Under the plan's standard such a value is "compilation only" and came THROUGH A MODEL. It is the index to the measurements, and it serves for comparison. It does not fix a number and it does not test one.
- **What fixes or tests is the single measurement behind it,** read at its source. The Group's listings name those measurements with their references; that is the route from a census row to a source. Four sources were read this way on 18 December (`readings/`). In each, the values that our files had used turned out to have come through a model, and one value on file that could have served as a separate test (the Group's mean life of the muon) is an average that contains the measurement it would test (the example above).
- **The archives of measured tables** hold numbers nearer to the readings than the Group's tables do. A transcription is still not a reading at the source: the paper's own account of how each number was obtained has to be read with it. The reading of Pavan and others 2001 shows why: its tables are cross sections that came through simulated and calculated factors, and none of its printed columns is a registered reading.
- **The CODATA values** of C, h and Δν_Cs are defining values of the units. Its value of G is an adjustment of laboratory readings; by the author's later word (msg_1598, 8 December 2026) G is not fixed by it.

## The note's four cautions, and where each stands

1. **Keep the elementary particles apart from the composite ones.** The census does: its families separate the 12 lepton rows, 12 quark rows and 6 gauge and Higgs boson rows from 1108 meson and baryon rows and 56 exotic or candidate rows. In the reference file the definition of "elementary" is entry INT-022.
2. **Before a value that the theory does not reach is taken to need something new, check what its number is.** The note names three things to check: the scheme in which a quark's value is given, the mixing between copies, and the energy of binding in a composite state. The fixing map found the first of these at work: the quark values that the site's pages fit are running values at 1 TeV (the reference file's OBS-072), which came through a model. Nothing is added to the Geometry to absorb a value: the Geometry is the 16 the author chose (msg_2159), and where a value is not reached the files say what is not yet understood.
3. **Follow the width or the lifetime together with the rest energy.** The census holds 540 widths and 63 lifetimes beside the rest energies. In the reference file the entries COL-015 to COL-017 (the muon's decay constant, and the form of the survival function) are where a lifetime meets the theory.
4. **Pin one edition.** Done: the 2026 edition, by the hashes above.

## The program that lists them

`tools/pdg_sources.py` prints the measurements behind any value of the Group: for a node (`node S004T`), for a census row (`census CEN-0011`), for an entry of the reference file (`entry COL-015`), or as a report over the whole reference file (`SOURCES_BEHIND_GROUP_VALUES_v0.1.md`). For each measurement it says whether the Group used it and whether a reading in `readings/` is a reading of it.

## What is missing

- For every entry that the fixing map marks "needs a source read", the single measurements behind the Group's values, read at their sources. The map lists them.
- Read at their sources on 18 December (`readings/`, listed in `readings/READ_AT_SOURCE.json`): nine sources on spin, four on speeds and clocks, and the single measurements behind five values that the files took from compilations. Two sources on speeds were not obtained (Bertozzi 1964; Alväger and others 1964). The inventory's other rows on spin and on speeds and clocks are still from compilations, named only, or from memory.
- No observation of colour has been read at its source.
- The newest measurements of exotic states are on disk only as the Group's entries.
