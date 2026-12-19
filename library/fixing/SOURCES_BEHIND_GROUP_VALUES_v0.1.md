# The measurements behind the Group's values that the reference file's entries name

Made by program: `engine_no_textbook/tools/pdg_sources.py report`. Nothing here is typed by hand, and nothing is judged: the program lists.

The database: the Particle Data Group's, edition 2026, `pdgall-2026.0.sqlite`, sha256 `c82dab0c0a7c5264f23508066cabb8df9eacc1dbfc83c8d20fade6053394ba8a`.

For each entry of the reference file (`../THREE_OBJECTS_NUMERICALLY_DEFINED.md`) that names a value of the Group, directly, through an observation or through a census row: the Group's value, and every single measurement the database lists behind it, with its reference, whether the Group used it, and whether a reading file in `readings/` is a reading of that reference. A value of the Group fixes nothing and tests nothing; the single measurement does, once it has been read at its source.

Entries that name a value of the Group: 8. Nodes: 28. Measurements listed: 375, of which the Group used 118. Measurements read at their source here: 24.

What the program can and cannot reach. It reaches a value of the Group only where the reference file, an observation or the observation's row in the inventory names the node (for example S004T) or a census row (CEN-nnnn). An observation that names the Group only in words ("the 2026 lepton tables") is not reached until its node is written into it, on a line "Group node:". A measurement that enters several entries is listed under each, so the numbers above add it once for each entry.

Entries of the reference file that name no value of the Group (127): GEO-001, GEO-002, GEO-003, GEO-004, GEO-005, GEO-006, GEO-007, GEO-008, GEO-009, GEO-010, GEO-011, GEO-012, GEO-013, GEO-014, GEO-015, GEO-016, GEO-017, GEO-018, GEO-019, INT-001, INT-002, INT-003, INT-004, INT-005, INT-006, INT-007, INT-008, INT-009, INT-010, INT-011, INT-012, INT-013, INT-015, INT-016, INT-017, INT-020, INT-022, INT-023, INT-025, INT-026, INT-027, INT-028, PTH-001, PTH-002, PTH-003, PTH-005, PTH-006, PTH-007, PTH-008, PTH-009, PTH-010, PTH-011, PTH-012, PTH-013, PTH-014, PTH-015, PTH-016, GRN-001, GRN-002, GRN-003, GRN-004, GRN-005, GRN-006, GRN-007, GRN-008, GRN-009, GRN-010, GRN-011, GRN-012, GRN-013, GRN-014, GRN-015, GRN-016, GRN-017, GRN-018, GRN-019, GRN-020, GRN-021, GRN-022, GRN-023, GRN-024, GRN-025, GRN-026, GRN-027, GRN-028, GRN-029, GRN-030, UNI-001, UNI-002, UNI-003, UNI-004, UNI-005, UNI-006, UNI-007, UNI-009, UNI-010, UNI-011, UNI-012, UNI-013, COL-001, COL-002, COL-003, COL-004, COL-005, COL-006, COL-007, COL-008, COL-009, COL-010, COL-011, COL-012, COL-013, COL-014, COL-016, COL-017, COL-018, COL-019, COL-020, COL-021, COL-022, COL-023, COL-024, COL-025, COL-026, COL-027, COL-028, COL-029.

Readings on file (`readings/READ_AT_SOURCE.json`): `READING_mulan_2013.md` (full text); `READING_h1_2012.md` (full text); `READING_pavan_2001.md` (full text); `READING_antusch_2025.md` (full text); `READING_fast_2008.md` (full text (the arXiv preprint, version 2; the journal's typeset text not read)); `READING_chitwood_2007.md` (full text (the arXiv version 2, 'as published'; the journal's typeset page not seen)); `READING_lepton_rest_energies.md` (full text of the two papers' bodies (the arXiv versions; the figures and the author lists not read)); `READING_ua1_1989.md` (full text (the text layer of a scan; the figures through their captions only)); `READING_lep_zpole_2006.md` (less than full text (the abstract, chapters 1 and 2, sections 7.1 and 7.2, and the summary)); `READING_gerlach_stern_1922.md` (full text (the text layer of a public-domain scan of the volume; the figures not seen)); `READING_beth_1936.md` (full text (the text layer of the publisher's scan, which drops the powers of ten; the figures not seen)); `READING_phipps_taylor_1927.md` (full text (the text layer of the publisher's scan; the figures not seen)); `READING_lhcb_xicc_mass_2019.md` (full text (the arXiv TeX source; the figures' contents not readable)); `READING_lhcb_2603_28456.md` (full text (the arXiv TeX source; the figures' contents not readable)); `READING_lhcb_2609_21921.md` (full text (the arXiv TeX source; the figures' contents not readable)); `READING_delco_1978.md` (full text of the preprint SLAC-PUB-2113, from page pictures of the scan; the journal version not read (the preprint prints 1782 +2 -7 MeV where the Group lists 1783 +3 -4 MeV for the journal)); `READING_atlas_higgs_spin_2013.md` (full text (the arXiv version 1 TeX; the journal version and the figures not read)); `READING_goldhaber_1958.md` (full text (all three pages, from page pictures of the scan)); `READING_dennison_1927.md` (full text (the four leaves of the paper, from page pictures of the scan)); `READING_fermi_grb090510_2009.md` (less than full text (the arXiv version 1 and the journal's supplement in full; the published main text not read; the figures and Table 1's numbers not readable)); `READING_botermann_2014.md` (full text (the arXiv version 1 TeX; the journal's typeset version and the two figures not read)); `READING_fizeau_1849.md` (full text (pages 90 to 92 from a public-domain scan, every number checked on page pictures)); `READING_evenson_1972.md` (full text (all four pages, from page pictures of NIST's copy)); `READING_wen_2026_supplement.md` (less than full text).

#### INT-014: the equation of the wave and the frequency read as a rest energy (FILES DISAGREE)

**S043M, W MASS.** Reached through OBS-071 (inventory row O-071) (named). The Group's 2026 value: 80.3625 +-0.0077 GeV [OUR EVALUATION: not from direct measurement, but evaluated from measurements of related quantities].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 80.3602 +-0.0024 +-0.0096 GeV | NAT 652 321 | 2026 | 10.1038/s41586-026-10168-5 | no |
| in its average | 80.3665 +-0.0098 +-0.0125 GeV | EPJ C84 1309 | 2024 | 10.1140/epjc/s10052-024-13190-x | no |
| in its average | 80.354 +-0.023 +-0.022 GeV | JHEP 2201 036 | 2022 | 10.1007/JHEP01(2022)036 | no |
| in its average | 80.375 +-0.011 +-0.020 GeV | PRL 108 151804 | 2012 | 10.1103/PhysRevLett.108.151804 | no |
| in its average | 80.336 +-0.055 +-0.039 GeV | EPJ C55 1 | 2008 | 10.1140/epjc/s10052-008-0585-7 | no |
| in its average | 80.415 +-0.042 +-0.031 GeV | EPJ C45 307 | 2006 | 10.1140/epjc/s2005-02440-5 | no |
| in its average | 80.270 +-0.046 +-0.031 GeV | EPJ C45 569 | 2006 | 10.1140/epjc/s2005-02459-6 | no |
| in its average | 80.440 +-0.043 +-0.027 GeV | EPJ C47 309 | 2006 | 10.1140/epjc/s2006-02576-8 | no |
| in its average | 80.483 +-0.084 GeV | PR D66 012001 | 2002 | 10.1103/PhysRevD.66.012001 | no |
| no | 80.4335 +-0.0064 +-0.0069 GeV | SCI 376 170 | 2022 | 10.1126/science.abk1781 | no |
| no | 80.370 +-0.007 +-0.017 GeV | EPJ C78 110 | 2018 | 10.1140/epjc/s10052-017-5475-4 | no |
| no | 80.520 +-0.070 +-0.092 GeV | EPJ C78 777 | 2018 | 10.1140/epjc/s10052-018-6236-8 | no |
| no | 80.387 +-0.012 +-0.015 GeV | PRL 108 151803 | 2012 | 10.1103/PhysRevLett.108.151803 | no |
| no | 80.367 +-0.013 +-0.022 GeV | PRL 108 151804 | 2012 | 10.1103/PhysRevLett.108.151804 | no |
| no | 80.401 +-0.021 +-0.038 GeV | PRL 103 141801 | 2009 | 10.1103/PhysRevLett.103.141801 | no |
| no | 80.413 +-0.034 +-0.034 GeV | PRL 99 151801 | 2007 | 10.1103/PhysRevLett.99.151801 | no |
| no | 82.87 +-1.82 +0.30-0.16 GeV | PL B632 35 | 2006 | 10.1016/j.physletb.2005.10.035 | no |
| no | 80.3 +-2.1 +-1.2 +-1.0 GeV | PL B539 197 | 2002 | 10.1016/S0370-2693(02)02093-2 | no |
| no | 80.433 +-0.079 GeV | PR D64 052001 | 2001 | 10.1103/PhysRevD.64.052001 | no |
| no | 81.4 +2.7-2.6 +-2.0 +3.3-3.0 GeV | EPJ C12 411 | 2000 | 10.1007/s100529900280 | no |
| no | 80.84 +-0.22 +-0.83 GeV | PL B276 354 | 1992 | 10.1016/0370-2693(92)90332-X | no |
| no | 80.79 +-0.31 +-0.84 GeV | PL B241 150 | 1990 | 10.1016/0370-2693(90)91502-3 | no |
| no | 80.0 +-3.3 +-2.4 GeV | PRL 62 1005 | 1989 | 10.1103/PhysRevLett.62.1005 | no |
| no | 82.7 +-1.0 +-2.7 GeV | ZPHY C44 15 | 1989 | 10.1007/BF01548582 | `READING_ua1_1989.md (full text (the text layer of a scan; the figures through their captions only))` |
| no | 81.8 +6.0-5.3 +-2.6 GeV | ZPHY C44 15 | 1989 | 10.1007/BF01548582 | `READING_ua1_1989.md (full text (the text layer of a scan; the figures through their captions only))` |
| no | 89 +-3 +-6 GeV | ZPHY C44 15 | 1989 | 10.1007/BF01548582 | `READING_ua1_1989.md (full text (the text layer of a scan; the figures through their captions only))` |
| no | 81. +-5. GeV | PL 122B 103 | 1983 | 10.1016/0370-2693(83)91177-2 | no |
| no | 80 +10-6 GeV | PL 122B 476 | 1983 | 10.1016/0370-2693(83)91605-2 | no |

**S044M, Z MASS.** Reached through OBS-071 (inventory row O-071) (named). The Group's 2026 value: 91.1879+-0.0020 GeV [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 91.1857 +-0.0083 +-0.0039 GeV | PRL 135 161802 | 2025 | 10.1103/ydn7-qx1d | no |
| in its average | 91.1923 +-0.0071 GeV | SCI 376 170 | 2022 | 10.1126/science.abk1781 | no |
| in its average | 91.1876 +-0.0021 GeV | PRPL 427 257 | 2006 | 10.1016/j.physrep.2005.12.006 | `READING_lep_zpole_2006.md (less than full text (the abstract, chapters 1 and 2, sections 7.1 and 7.2, and the summary))` |
| no | 91.084 +-0.107 GeV | EPJ C78 777 | 2018 | 10.1140/epjc/s10052-018-6236-8 | no |
| no | 91.1872 +-0.0033 GeV | EPJ C33 173 | 2004 | 10.1140/epjc/s2004-01595-9 | no |
| no | 91.272 +-0.032 +-0.033 GeV | PL B585 42 | 2004 | 10.1016/j.physletb.2004.01.074 | no |
| no | 91.1852 +-0.0030 GeV | EPJ C19 587 | 2001 | 10.1007/s100520100627 | no |
| no | 91.1863 +-0.0028 GeV | EPJ C16 371 | 2000 | 10.1007/s100520000392 | no |
| no | 91.1898 +-0.0031 GeV | EPJ C16 1 | 2000 | 10.1007/s100520050001 | no |
| no | 91.1875 +-0.0039 GeV | PL B489 93 | 2000 | 10.1016/S0370-2693(00)00889-3 | no |
| no | 91.1885 +-0.0031 GeV | EPJ C14 1 | 2000 | 10.1007/s100520050732 | no |
| no | 91.151 +-0.008 GeV | PL B347 171 | 1995 | 10.1016/0370-2693(95)00038-M | no |
| no | 91.74 +-0.28 +-0.93 GeV | PL B276 354 | 1992 | 10.1016/0370-2693(92)90332-X | no |
| no | 90.9 +-0.3 +-0.2 GeV | PRL 63 720 | 1989 | 10.1103/PhysRevLett.63.720 | no |
| no | 91.14 +-0.12 GeV | PRL 63 2173 | 1989 | 10.1103/PhysRevLett.63.2173 | no |
| no | 93.1 +-1.0 +-3.0 GeV | ZPHY C44 15 | 1989 | 10.1007/BF01548582 | `READING_ua1_1989.md (full text (the text layer of a scan; the figures through their captions only))` |

**S126M, H MASS.** Reached through OBS-071 (inventory row O-071) (named). The Group's 2026 value: 125.13+-0.11 GeV [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 125.04 +-0.12 GeV | PR D111 092014 | 2025 | 10.1103/PhysRevD.111.092014 | no |
| in its average | 125.10 +-0.11 GeV | PRL 131 251802 | 2023 | 10.1103/PhysRevLett.131.251802 | no |
| in its average | 125.78 +-0.26 GeV | PL B805 135425 | 2020 | 10.1016/j.physletb.2020.135425 | no |
| in its average | 125.09 +-0.21 +-0.11 GeV | PRL 114 191803 | 2015 | 10.1103/PhysRevLett.114.191803 | no |
| no | 124.99 +-0.18 +-0.04 GeV | PL B843 137880 | 2023 | 10.1016/j.physletb.2023.137880 | no |
| no | 124.94 +-0.17 +-0.03 GeV | PL B843 137880 | 2023 | 10.1016/j.physletb.2023.137880 | no |
| no | 125.11 +-0.11 GeV | PRL 131 251802 | 2023 | 10.1103/PhysRevLett.131.251802 | no |
| no | 125.17 +-0.11 +-0.09 GeV | PL B847 138315 | 2023 | 10.1016/j.physletb.2023.138315 | no |
| no | 125.22 +-0.11 +-0.09 GeV | PL B847 138315 | 2023 | 10.1016/j.physletb.2023.138315 | no |
| no | 125.46 +-0.16 GeV | PL B805 135425 | 2020 | 10.1016/j.physletb.2020.135425 | no |
| no | 125.38 +-0.14 GeV | PL B805 135425 | 2020 | 10.1016/j.physletb.2020.135425 | no |
| no | 124.79 +-0.37 GeV | PL B784 345 | 2018 | 10.1016/j.physletb.2018.07.050 | no |
| no | 124.93 +-0.40 GeV | PL B784 345 | 2018 | 10.1016/j.physletb.2018.07.050 | no |
| no | 124.86 +-0.27 GeV | PL B784 345 | 2018 | 10.1016/j.physletb.2018.07.050 | no |
| no | 124.97 +-0.24 GeV | PL B784 345 | 2018 | 10.1016/j.physletb.2018.07.050 | no |
| no | 125.26 +-0.20 +-0.08 GeV | JHEP 1711 047 | 2017 | 10.1007/JHEP11(2017)047 | no |
| no | 125.07 +-0.25 +-0.14 GeV | PRL 114 191803 | 2015 | 10.1103/PhysRevLett.114.191803 | no |
| no | 125.15 +-0.37 +-0.15 GeV | PRL 114 191803 | 2015 | 10.1103/PhysRevLett.114.191803 | no |
| no | 126.02 +-0.43 +-0.27 GeV | PRL 114 191803 | 2015 | 10.1103/PhysRevLett.114.191803 | no |
| no | 124.51 +-0.52 +-0.04 GeV | PRL 114 191803 | 2015 | 10.1103/PhysRevLett.114.191803 | no |
| no | 125.59 +-0.42 +-0.17 GeV | PRL 114 191803 | 2015 | 10.1103/PhysRevLett.114.191803 | no |
| no | 125.02 +0.26-0.27 +0.14-0.15 GeV | EPJ C75 212 | 2015 | 10.1140/epjc/s10052-015-3351-7 | no |
| no | 125.36 +-0.37 +-0.18 GeV | PR D90 052004 | 2014 | 10.1103/PhysRevD.90.052004 | no |
| no | 125.98 +-0.42 +-0.28 GeV | PR D90 052004 | 2014 | 10.1103/PhysRevD.90.052004 | no |
| no | 124.51 +-0.52 +-0.06 GeV | PR D90 052004 | 2014 | 10.1103/PhysRevD.90.052004 | no |
| no | 125.6 +-0.4 +-0.2 GeV | PR D89 092007 | 2014 | 10.1103/PhysRevD.89.092007 | no |
| no | 122 +-7 GeV | JHEP 1405 104 | 2014 | 10.1007/JHEP05(2014)104 | no |
| no | 124.70 +-0.31 +-0.15 GeV | EPJ C74 3076 | 2014 | 10.1140/epjc/s10052-014-3076-z | no |
| no | 125.5 +-0.2 +0.5-0.6 GeV | PL B726 88 | 2013 | 10.1016/j.physletb.2013.08.010 | no |
| no | 126.8 +-0.2 +-0.7 GeV | PL B726 88 | 2013 | 10.1016/j.physletb.2013.08.010 | no |
| no | 124.3 +0.6-0.5 +0.5-0.3 GeV | PL B726 88 | 2013 | 10.1016/j.physletb.2013.08.010 | no |
| no | 125.8 +-0.4 +-0.4 GeV | PRL 110 081803 | 2013 | 10.1103/PhysRevLett.110.081803 | no |
| no | 126.2 +-0.6 +-0.2 GeV | PRL 110 081803 | 2013 | 10.1103/PhysRevLett.110.081803 | no |
| no | 126.0 +-0.4 +-0.4 GeV | PL B716 1 | 2012 | 10.1016/j.physletb.2012.08.020 | no |
| no | 125.3 +-0.4 +-0.5 GeV | PL B716 30 | 2012 | 10.1016/j.physletb.2012.08.021 | no |

**S003M, e MASS.** Reached through OBS-069 (inventory row O-069) (named). The Group's 2026 value: 0.51099895069+-0.00000000016 MeV [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 0.51099895069 +-0.00000000016 MeV | RMP 97 025002 | 2025 | 10.1103/RevModPhys.97.025002 | no |
| no | 0.51099895000 +-0.00000000015 MeV | RMP 93 025010 | 2021 | 10.1103/RevModPhys.93.025010 | no |
| no | 0.5109989461 +-0.0000000031 MeV | RMP 88 035009 | 2016 | 10.1103/RevModPhys.88.035009 | no |
| no | 0.510998928 +-0.000000011 MeV | RMP 84 1527 | 2012 | 10.1103/RevModPhys.84.1527 | no |
| no | 0.510998910 +-0.000000013 MeV | RMP 80 633 | 2008 | 10.1103/RevModPhys.80.633 | no |
| no | 0.510998918 +-0.000000044 MeV | RMP 77 1 | 2005 | 10.1103/RevModPhys.77.1 | no |
| no | 0.510998901 +-0.000000020 MeV | PRL 88 011603 | 2002 | 10.1103/PhysRevLett.88.011603 | no |
| no | 0.510998902 +-0.000000021 MeV | JPCRD 28 1713 | 1999 | 10.1063/1.556049 | no |
| no | 0.510998903 +-0.000000020 MeV | PRL 75 3598 | 1995 | 10.1103/PhysRevLett.75.3598 | no |
| no | 0.510998895 +-0.000000024 MeV | RMP 59 1121 | 1987 | 10.1103/RevModPhys.59.1121 | no |
| no | 0.5110034 +-0.0000014 MeV | JPCRD 2 664 | 1973 | 10.1063/1.3253130 | no |

**S004M, mu MASS.** Reached through OBS-069 (inventory row O-069) (named). The Group's 2026 value: 105.6583755+-0.0000023 MeV [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 105.6583755 +-0.0000023 MeV | RMP 97 025002 | 2025 | 10.1103/RevModPhys.97.025002 | no |
| no | 105.6583755 +-0.0000023 MeV | RMP 93 025010 | 2021 | 10.1103/RevModPhys.93.025010 | no |
| no | 105.6583745 +-0.0000024 MeV | RMP 88 035009 | 2016 | 10.1103/RevModPhys.88.035009 | no |
| no | 105.6583715 +-0.0000035 MeV | RMP 84 1527 | 2012 | 10.1103/RevModPhys.84.1527 | no |
| no | 105.6583668 +-0.0000038 MeV | RMP 80 633 | 2008 | 10.1103/RevModPhys.80.633 | no |
| no | 105.6583692 +-0.0000094 MeV | RMP 77 1 | 2005 | 10.1103/RevModPhys.77.1 | no |
| no | 105.6583568 +-0.0000052 MeV | JPCRD 28 1713 | 1999 | 10.1063/1.556049 | no |
| no | 105.658353 +-0.000016 MeV | RMP 59 1121 | 1987 | 10.1103/RevModPhys.59.1121 | no |
| no | 105.658386 +-0.000044 MeV | PRL 49 993 | 1982 | 10.1103/PhysRevLett.49.993 | no |
| no | 105.65836 +-0.00026 MeV | PR D5 2145 | 1972 | 10.1103/PhysRevD.5.2145 | no |
| no | 105.65865 +-0.00044 MeV | PRL 27 474 | 1971 | 10.1103/PhysRevLett.27.474 | no |

**S035M, tau MASS.** Reached through OBS-069 (inventory row O-069) (named). The Group's 2026 value: 1776.93+-0.09 MeV [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 1777.09 +-0.08 +-0.11 MeV | PR D108 032006 | 2023 | 10.1103/PhysRevD.108.032006 | `READING_lepton_rest_energies.md (full text of the two papers' bodies (the arXiv versions; the figures and the author lists not read))` |
| in its average | 1776.69 +0.17-0.19 +-0.15 MeV | PPN 54 185 | 2023 | 10.1134/S1063779623010033 | no |
| in its average | 1776.91 +-0.12 +0.10-0.13 MeV | PR D90 012001 | 2014 | 10.1103/PhysRevD.90.012001 | `READING_lepton_rest_energies.md (full text of the two papers' bodies (the arXiv versions; the figures and the author lists not read))` |
| in its average | 1776.68 +-0.12 +-0.41 MeV | PR D80 092005 | 2009 | 10.1103/PhysRevD.80.092005 | no |
| in its average | 1776.61 +-0.13 +-0.35 MeV | PRL 99 011801 | 2007 | 10.1103/PhysRevLett.99.011801 | no |
| in its average | 1775.1 +-1.6 +-1.0 MeV | PL B492 23 | 2000 | 10.1016/S0370-2693(00)01022-4 | no |
| in its average | 1778.2 +-0.8 +-1.2 MeV | PR D55 2559 | 1997 | 10.1103/PhysRevD.55.2559 | no |
| in its average | 1776.96 +0.18-0.21 +0.25-0.17 MeV | PR D53 20 | 1996 | 10.1103/PhysRevD.53.20 | no |
| in its average | 1776.3 +-2.4 +-1.4 MeV | PL B292 221 | 1992 | 10.1016/0370-2693(92)90634-G | no |
| in its average | 1783 +3-4 MeV | PRL 41 13 | 1978 | 10.1103/PhysRevLett.41.13 | `READING_delco_1978.md (full text of the preprint SLAC-PUB-2113, from page pictures of the scan; the journal version not read (the preprint prints 1782 +2 -7 MeV where the Group lists 1783 +3 -4 MeV for the journal))` |
| no | 1776.81 +0.25-0.23 +-0.15 MeV | JETPL 85 347 | 2007 | 10.1134/S0021364007080012 | no |
| no | 1777.8 +-0.7 +-1.7 MeV | PR D47 3671 | 1993 | 10.1103/PhysRevD.47.R3671 | no |
| no | 1776.9 +0.4-0.5 +-0.2 MeV | PRL 69 3021 | 1992 | 10.1103/PhysRevLett.69.3021 | no |

#### INT-018: the lepton constants of Article 4.3 (FIXED ON FILE, NOT RE-CHECKED)

**S003M, e MASS.** Reached through OBS-069 (inventory row O-069) (named). The Group's 2026 value: 0.51099895069+-0.00000000016 MeV [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 0.51099895069 +-0.00000000016 MeV | RMP 97 025002 | 2025 | 10.1103/RevModPhys.97.025002 | no |
| no | 0.51099895000 +-0.00000000015 MeV | RMP 93 025010 | 2021 | 10.1103/RevModPhys.93.025010 | no |
| no | 0.5109989461 +-0.0000000031 MeV | RMP 88 035009 | 2016 | 10.1103/RevModPhys.88.035009 | no |
| no | 0.510998928 +-0.000000011 MeV | RMP 84 1527 | 2012 | 10.1103/RevModPhys.84.1527 | no |
| no | 0.510998910 +-0.000000013 MeV | RMP 80 633 | 2008 | 10.1103/RevModPhys.80.633 | no |
| no | 0.510998918 +-0.000000044 MeV | RMP 77 1 | 2005 | 10.1103/RevModPhys.77.1 | no |
| no | 0.510998901 +-0.000000020 MeV | PRL 88 011603 | 2002 | 10.1103/PhysRevLett.88.011603 | no |
| no | 0.510998902 +-0.000000021 MeV | JPCRD 28 1713 | 1999 | 10.1063/1.556049 | no |
| no | 0.510998903 +-0.000000020 MeV | PRL 75 3598 | 1995 | 10.1103/PhysRevLett.75.3598 | no |
| no | 0.510998895 +-0.000000024 MeV | RMP 59 1121 | 1987 | 10.1103/RevModPhys.59.1121 | no |
| no | 0.5110034 +-0.0000014 MeV | JPCRD 2 664 | 1973 | 10.1063/1.3253130 | no |

**S004M, mu MASS.** Reached through OBS-069 (inventory row O-069) (named). The Group's 2026 value: 105.6583755+-0.0000023 MeV [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 105.6583755 +-0.0000023 MeV | RMP 97 025002 | 2025 | 10.1103/RevModPhys.97.025002 | no |
| no | 105.6583755 +-0.0000023 MeV | RMP 93 025010 | 2021 | 10.1103/RevModPhys.93.025010 | no |
| no | 105.6583745 +-0.0000024 MeV | RMP 88 035009 | 2016 | 10.1103/RevModPhys.88.035009 | no |
| no | 105.6583715 +-0.0000035 MeV | RMP 84 1527 | 2012 | 10.1103/RevModPhys.84.1527 | no |
| no | 105.6583668 +-0.0000038 MeV | RMP 80 633 | 2008 | 10.1103/RevModPhys.80.633 | no |
| no | 105.6583692 +-0.0000094 MeV | RMP 77 1 | 2005 | 10.1103/RevModPhys.77.1 | no |
| no | 105.6583568 +-0.0000052 MeV | JPCRD 28 1713 | 1999 | 10.1063/1.556049 | no |
| no | 105.658353 +-0.000016 MeV | RMP 59 1121 | 1987 | 10.1103/RevModPhys.59.1121 | no |
| no | 105.658386 +-0.000044 MeV | PRL 49 993 | 1982 | 10.1103/PhysRevLett.49.993 | no |
| no | 105.65836 +-0.00026 MeV | PR D5 2145 | 1972 | 10.1103/PhysRevD.5.2145 | no |
| no | 105.65865 +-0.00044 MeV | PRL 27 474 | 1971 | 10.1103/PhysRevLett.27.474 | no |

**S035M, tau MASS.** Reached through OBS-069 (inventory row O-069) (named). The Group's 2026 value: 1776.93+-0.09 MeV [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 1777.09 +-0.08 +-0.11 MeV | PR D108 032006 | 2023 | 10.1103/PhysRevD.108.032006 | `READING_lepton_rest_energies.md (full text of the two papers' bodies (the arXiv versions; the figures and the author lists not read))` |
| in its average | 1776.69 +0.17-0.19 +-0.15 MeV | PPN 54 185 | 2023 | 10.1134/S1063779623010033 | no |
| in its average | 1776.91 +-0.12 +0.10-0.13 MeV | PR D90 012001 | 2014 | 10.1103/PhysRevD.90.012001 | `READING_lepton_rest_energies.md (full text of the two papers' bodies (the arXiv versions; the figures and the author lists not read))` |
| in its average | 1776.68 +-0.12 +-0.41 MeV | PR D80 092005 | 2009 | 10.1103/PhysRevD.80.092005 | no |
| in its average | 1776.61 +-0.13 +-0.35 MeV | PRL 99 011801 | 2007 | 10.1103/PhysRevLett.99.011801 | no |
| in its average | 1775.1 +-1.6 +-1.0 MeV | PL B492 23 | 2000 | 10.1016/S0370-2693(00)01022-4 | no |
| in its average | 1778.2 +-0.8 +-1.2 MeV | PR D55 2559 | 1997 | 10.1103/PhysRevD.55.2559 | no |
| in its average | 1776.96 +0.18-0.21 +0.25-0.17 MeV | PR D53 20 | 1996 | 10.1103/PhysRevD.53.20 | no |
| in its average | 1776.3 +-2.4 +-1.4 MeV | PL B292 221 | 1992 | 10.1016/0370-2693(92)90634-G | no |
| in its average | 1783 +3-4 MeV | PRL 41 13 | 1978 | 10.1103/PhysRevLett.41.13 | `READING_delco_1978.md (full text of the preprint SLAC-PUB-2113, from page pictures of the scan; the journal version not read (the preprint prints 1782 +2 -7 MeV where the Group lists 1783 +3 -4 MeV for the journal))` |
| no | 1776.81 +0.25-0.23 +-0.15 MeV | JETPL 85 347 | 2007 | 10.1134/S0021364007080012 | no |
| no | 1777.8 +-0.7 +-1.7 MeV | PR D47 3671 | 1993 | 10.1103/PhysRevD.47.R3671 | no |
| no | 1776.9 +0.4-0.5 +-0.2 MeV | PRL 69 3021 | 1992 | 10.1103/PhysRevLett.69.3021 | no |

#### INT-019: the lengths a, b, c₀ and η of the lepton directions (NOT FIXED)

**S003M, e MASS.** Reached through OBS-069 (inventory row O-069) (named). The Group's 2026 value: 0.51099895069+-0.00000000016 MeV [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 0.51099895069 +-0.00000000016 MeV | RMP 97 025002 | 2025 | 10.1103/RevModPhys.97.025002 | no |
| no | 0.51099895000 +-0.00000000015 MeV | RMP 93 025010 | 2021 | 10.1103/RevModPhys.93.025010 | no |
| no | 0.5109989461 +-0.0000000031 MeV | RMP 88 035009 | 2016 | 10.1103/RevModPhys.88.035009 | no |
| no | 0.510998928 +-0.000000011 MeV | RMP 84 1527 | 2012 | 10.1103/RevModPhys.84.1527 | no |
| no | 0.510998910 +-0.000000013 MeV | RMP 80 633 | 2008 | 10.1103/RevModPhys.80.633 | no |
| no | 0.510998918 +-0.000000044 MeV | RMP 77 1 | 2005 | 10.1103/RevModPhys.77.1 | no |
| no | 0.510998901 +-0.000000020 MeV | PRL 88 011603 | 2002 | 10.1103/PhysRevLett.88.011603 | no |
| no | 0.510998902 +-0.000000021 MeV | JPCRD 28 1713 | 1999 | 10.1063/1.556049 | no |
| no | 0.510998903 +-0.000000020 MeV | PRL 75 3598 | 1995 | 10.1103/PhysRevLett.75.3598 | no |
| no | 0.510998895 +-0.000000024 MeV | RMP 59 1121 | 1987 | 10.1103/RevModPhys.59.1121 | no |
| no | 0.5110034 +-0.0000014 MeV | JPCRD 2 664 | 1973 | 10.1063/1.3253130 | no |

**S004M, mu MASS.** Reached through OBS-069 (inventory row O-069) (named). The Group's 2026 value: 105.6583755+-0.0000023 MeV [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 105.6583755 +-0.0000023 MeV | RMP 97 025002 | 2025 | 10.1103/RevModPhys.97.025002 | no |
| no | 105.6583755 +-0.0000023 MeV | RMP 93 025010 | 2021 | 10.1103/RevModPhys.93.025010 | no |
| no | 105.6583745 +-0.0000024 MeV | RMP 88 035009 | 2016 | 10.1103/RevModPhys.88.035009 | no |
| no | 105.6583715 +-0.0000035 MeV | RMP 84 1527 | 2012 | 10.1103/RevModPhys.84.1527 | no |
| no | 105.6583668 +-0.0000038 MeV | RMP 80 633 | 2008 | 10.1103/RevModPhys.80.633 | no |
| no | 105.6583692 +-0.0000094 MeV | RMP 77 1 | 2005 | 10.1103/RevModPhys.77.1 | no |
| no | 105.6583568 +-0.0000052 MeV | JPCRD 28 1713 | 1999 | 10.1063/1.556049 | no |
| no | 105.658353 +-0.000016 MeV | RMP 59 1121 | 1987 | 10.1103/RevModPhys.59.1121 | no |
| no | 105.658386 +-0.000044 MeV | PRL 49 993 | 1982 | 10.1103/PhysRevLett.49.993 | no |
| no | 105.65836 +-0.00026 MeV | PR D5 2145 | 1972 | 10.1103/PhysRevD.5.2145 | no |
| no | 105.65865 +-0.00044 MeV | PRL 27 474 | 1971 | 10.1103/PhysRevLett.27.474 | no |

**S035M, tau MASS.** Reached through OBS-069 (inventory row O-069) (named). The Group's 2026 value: 1776.93+-0.09 MeV [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 1777.09 +-0.08 +-0.11 MeV | PR D108 032006 | 2023 | 10.1103/PhysRevD.108.032006 | `READING_lepton_rest_energies.md (full text of the two papers' bodies (the arXiv versions; the figures and the author lists not read))` |
| in its average | 1776.69 +0.17-0.19 +-0.15 MeV | PPN 54 185 | 2023 | 10.1134/S1063779623010033 | no |
| in its average | 1776.91 +-0.12 +0.10-0.13 MeV | PR D90 012001 | 2014 | 10.1103/PhysRevD.90.012001 | `READING_lepton_rest_energies.md (full text of the two papers' bodies (the arXiv versions; the figures and the author lists not read))` |
| in its average | 1776.68 +-0.12 +-0.41 MeV | PR D80 092005 | 2009 | 10.1103/PhysRevD.80.092005 | no |
| in its average | 1776.61 +-0.13 +-0.35 MeV | PRL 99 011801 | 2007 | 10.1103/PhysRevLett.99.011801 | no |
| in its average | 1775.1 +-1.6 +-1.0 MeV | PL B492 23 | 2000 | 10.1016/S0370-2693(00)01022-4 | no |
| in its average | 1778.2 +-0.8 +-1.2 MeV | PR D55 2559 | 1997 | 10.1103/PhysRevD.55.2559 | no |
| in its average | 1776.96 +0.18-0.21 +0.25-0.17 MeV | PR D53 20 | 1996 | 10.1103/PhysRevD.53.20 | no |
| in its average | 1776.3 +-2.4 +-1.4 MeV | PL B292 221 | 1992 | 10.1016/0370-2693(92)90634-G | no |
| in its average | 1783 +3-4 MeV | PRL 41 13 | 1978 | 10.1103/PhysRevLett.41.13 | `READING_delco_1978.md (full text of the preprint SLAC-PUB-2113, from page pictures of the scan; the journal version not read (the preprint prints 1782 +2 -7 MeV where the Group lists 1783 +3 -4 MeV for the journal))` |
| no | 1776.81 +0.25-0.23 +-0.15 MeV | JETPL 85 347 | 2007 | 10.1134/S0021364007080012 | no |
| no | 1777.8 +-0.7 +-1.7 MeV | PR D47 3671 | 1993 | 10.1103/PhysRevD.47.R3671 | no |
| no | 1776.9 +0.4-0.5 +-0.2 MeV | PRL 69 3021 | 1992 | 10.1103/PhysRevLett.69.3021 | no |

#### INT-021: the number of copies of the Geometry (NOT STATED ON FILE)

**S044W6, G(Z --> invisible).** Reached through OBS-088 (inventory row O-088) (named). The Group's 2026 value: 499.3+-1.5 MeV [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 506 +-2 +-12 MeV | PL B854 138705 | 2024 | 10.1016/j.physletb.2024.138705 | no |
| in its average | 523 +-3 +-16 MeV | PL B842 137563 | 2023 | 10.1016/j.physletb.2022.137563 | no |
| in its average | 499.0 +-1.5 MeV | PRPL 427 257 | 2006 | 10.1016/j.physrep.2005.12.006 | `READING_lep_zpole_2006.md (less than full text (the abstract, chapters 1 and 2, sections 7.1 and 7.2, and the summary))` |
| in its average | 498 +-12 +-12 MeV | PL B431 199 | 1998 | 10.1016/S0370-2693(98)00519-X | no |
| in its average | 539 +-26 +-17 MeV | ZPHY C65 47 | 1995 | 10.1007/BF01571303 | no |
| in its average | 450 +-34 +-34 MeV | PL B313 520 | 1993 | 10.1016/0370-2693(93)90027-F | no |
| in its average | 540 +-80 +-40 MeV | PL B275 209 | 1992 | 10.1016/0370-2693(92)90877-7 | no |
| no | 498.1 +-2.6 MeV | EPJ C19 587 | 2001 | 10.1007/s100520100627 | no |
| no | 498.1 +-3.2 MeV | EPJ C16 371 | 2000 | 10.1007/s100520000392 | no |
| no | 499.1 +-2.9 MeV | EPJ C16 1 | 2000 | 10.1007/s100520050001 | no |
| no | 499.1 +-2.5 MeV | EPJ C14 1 | 2000 | 10.1007/s100520050732 | no |

**S044W4, G(Z --> lepton+ lepton-).** Reached through OBS-088 (inventory row O-088) (named). The Group's 2026 value: 83.984+-0.086 MeV [OUR FIT: from constrained or overdetermined multi-parameter fit of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 83.82 +-0.15 MeV | EPJ C19 587 | 2001 | 10.1007/s100520100627 | no |
| in its average | 83.85 +-0.17 MeV | EPJ C16 371 | 2000 | 10.1007/s100520000392 | no |
| in its average | 84.14 +-0.17 MeV | EPJ C16 1 | 2000 | 10.1007/s100520050001 | no |
| in its average | 84.02 +-0.15 MeV | EPJ C14 1 | 2000 | 10.1007/s100520050732 | no |

**S044AE, A(e).** Reached through OBS-088 (inventory row O-088) (named). The Group's 2026 value: 0.1515+-0.0019  [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 0.1454 +-0.0108 +-0.0036 | EPJ C21 1 | 2001 | 10.1007/s100520100714 | no |
| in its average | 0.1516 +-0.0021 | PRL 86 1162 | 2001 | 10.1103/PhysRevLett.86.1162 | no |
| in its average | 0.1504 +-0.0068 +-0.0008 | EPJ C20 401 | 2001 | 10.1007/s100520100689 | no |
| in its average | 0.1382 +-0.0116 +-0.0005 | EPJ C14 585 | 2000 | 10.1007/s100520000363 | no |
| in its average | 0.1678 +-0.0127 +-0.0030 | PL B429 387 | 1998 | 10.1016/S0370-2693(98)00406-7 | no |
| in its average | 0.162 +-0.041 +-0.014 | PRL 78 17 | 1997 | 10.1103/PhysRevLett.78.17 | no |
| in its average | 0.202 +-0.038 +-0.008 | PRL 74 2880 | 1995 | 10.1103/PhysRevLett.74.2880 | no |

#### INT-024: the neutrino option, the ordering and the lightest energy (FILES DISAGREE)

**S066MAE, nubar MASS (electron based).** Reached through OBS-062 (inventory row O-062) (named). The Group's 2026 value: <0.45 eV [BEST LIMIT: best limit among available data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | <0.45 eV | SCI 388 180 | 2025 | 10.1126/science.adq9592 | no |
| no | <155 eV | PRL 131 102502 | 2023 | 10.1103/PhysRevLett.131.102502 | no |
| no | <0.8 eV | NATP 18 160 | 2022 | 10.1038/s41567-021-01463-1 | no |
| no | <1.1 eV | PRL 123 221802 | 2019 | 10.1103/PhysRevLett.123.221802 | no |
| no | <2.05 eV | PR D84 112003 | 2011 | 10.1103/PhysRevD.84.112003 | no |
| no | <5.8 eV | ASP 33 287 | 2010 | 10.1016/j.astropartphys.2010.02.007 | no |
| no | <2.3 eV | EPJ C40 447 | 2005 | 10.1140/epjc/s2005-02139-7 | no |
| no | <21.7 eV | PRL 91 161802 | 2003 | 10.1103/PhysRevLett.91.161802 | no |
| no | <5.7 eV | PR D65 063002 | 2002 | 10.1103/PhysRevD.65.063002 | no |
| no | <2.5 eV | PL B460 227 | 1999 | 10.1016/S0370-2693(99)00781-9 | no |
| no | <2.8 eV | PL B460 219 | 1999 | 10.1016/S0370-2693(99)00780-7 | no |
| no | <4.35 eV | PL B350 263 | 1995 | 10.1016/0370-2693(95)00335-I | no |
| no | <12.4 eV | IJMP A10 2841 | 1995 | 10.1142/S0217751X95001340 | no |
| no | <92 eV | JP G21 639 | 1995 | 10.1088/0954-3899/21/5/008 | no |
| no | 15 +32-15 eV | JP G21 639 | 1995 | 10.1088/0954-3899/21/5/008 | no |
| no | <19.6 eV | NP B437 243 | 1995 | 10.1016/0550-3213(94)00595-6 | no |
| no | <7.0 eV | PRL 75 3237 | 1995 | 10.1103/PhysRevLett.75.3237 | no |
| no | <7.2 eV | PL B300 210 | 1993 | 10.1016/0370-2693(93)90355-L | no |
| no | <11.7 eV | PL B287 381 | 1992 | 10.1016/0370-2693(92)91000-Y | no |
| no | <13.1 eV | PL B256 105 | 1991 | 10.1016/0370-2693(91)90226-G | no |
| no | <9.3 eV | PRL 67 957 | 1991 | 10.1103/PhysRevLett.67.957 | no |
| no | <14 eV | PR D41 682 | 1990 | 10.1103/PhysRevD.41.682 | no |
| no | <16 eV | PL B200 366 | 1988 | 10.1016/0370-2693(88)90790-3 | no |
| no | 17 to 40  eV | PRL 58 2019 | 1987 | 10.1103/PhysRevLett.58.2019 | no |

**S066M2E, nubar MASS SQUARED (electron based).** Reached through OBS-062 (inventory row O-062) (named). The Group's 2026 value: -0.14+0.13-0.15 eV**2 [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | -0.14 +0.13-0.15 eV**2 | SCI 388 180 | 2025 | 10.1126/science.adq9592 | no |
| in its average | -0.67 +-2.53 eV**2 | PR D84 112003 | 2011 | 10.1103/PhysRevD.84.112003 | no |
| in its average | -0.6 +-2.2 +-2.1 eV**2 | EPJ C40 447 | 2005 | 10.1140/epjc/s2005-02139-7 | no |
| no | 0.1 +-0.3 eV**2 | NATP 18 160 | 2022 | 10.1038/s41567-021-01463-1 | no |
| no | -1.0 +0.9-1.1 eV**2 | PRL 123 221802 | 2019 | 10.1103/PhysRevLett.123.221802 | no |
| no | -1.9 +-3.4 +-2.2 eV**2 | PL B460 227 | 1999 | 10.1016/S0370-2693(99)00781-9 | no |
| no | -3.7 +-5.3 +-2.1 eV**2 | PL B460 219 | 1999 | 10.1016/S0370-2693(99)00780-7 | no |
| no | -22 +-4.8 eV**2 | PL B350 263 | 1995 | 10.1016/0370-2693(95)00335-I | no |
| no | 129 +-6010 eV**2 | JP G21 639 | 1995 | 10.1088/0954-3899/21/5/008 | no |
| no | 313 +-5994 eV**2 | JP G21 639 | 1995 | 10.1088/0954-3899/21/5/008 | no |
| no | -130 +-20 +-15 eV**2 | PRL 75 3237 | 1995 | 10.1103/PhysRevLett.75.3237 | no |
| no | -31 +-75 +-48 eV**2 | CJNP 15 261 | 1993 | none | no |
| no | -39 +-34 +-15 eV**2 | PL B300 210 | 1993 | 10.1016/0370-2693(93)90355-L | no |
| no | -24 +-48 +-61 eV**2 | PL B287 381 | 1992 | 10.1016/0370-2693(92)91000-Y | no |
| no | -65 +-85 +-65 eV**2 | PL B256 105 | 1991 | 10.1016/0370-2693(91)90226-G | no |
| no | -147 +-68 +-41 eV**2 | PRL 67 957 | 1991 | 10.1103/PhysRevLett.67.957 | no |

#### INT-029: the constants the site takes for the interaction between waves (FIXED ON FILE, NOT RE-CHECKED)

**S043M, W MASS.** Reached through OBS-071 (inventory row O-071) (named). The Group's 2026 value: 80.3625 +-0.0077 GeV [OUR EVALUATION: not from direct measurement, but evaluated from measurements of related quantities].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 80.3602 +-0.0024 +-0.0096 GeV | NAT 652 321 | 2026 | 10.1038/s41586-026-10168-5 | no |
| in its average | 80.3665 +-0.0098 +-0.0125 GeV | EPJ C84 1309 | 2024 | 10.1140/epjc/s10052-024-13190-x | no |
| in its average | 80.354 +-0.023 +-0.022 GeV | JHEP 2201 036 | 2022 | 10.1007/JHEP01(2022)036 | no |
| in its average | 80.375 +-0.011 +-0.020 GeV | PRL 108 151804 | 2012 | 10.1103/PhysRevLett.108.151804 | no |
| in its average | 80.336 +-0.055 +-0.039 GeV | EPJ C55 1 | 2008 | 10.1140/epjc/s10052-008-0585-7 | no |
| in its average | 80.415 +-0.042 +-0.031 GeV | EPJ C45 307 | 2006 | 10.1140/epjc/s2005-02440-5 | no |
| in its average | 80.270 +-0.046 +-0.031 GeV | EPJ C45 569 | 2006 | 10.1140/epjc/s2005-02459-6 | no |
| in its average | 80.440 +-0.043 +-0.027 GeV | EPJ C47 309 | 2006 | 10.1140/epjc/s2006-02576-8 | no |
| in its average | 80.483 +-0.084 GeV | PR D66 012001 | 2002 | 10.1103/PhysRevD.66.012001 | no |
| no | 80.4335 +-0.0064 +-0.0069 GeV | SCI 376 170 | 2022 | 10.1126/science.abk1781 | no |
| no | 80.370 +-0.007 +-0.017 GeV | EPJ C78 110 | 2018 | 10.1140/epjc/s10052-017-5475-4 | no |
| no | 80.520 +-0.070 +-0.092 GeV | EPJ C78 777 | 2018 | 10.1140/epjc/s10052-018-6236-8 | no |
| no | 80.387 +-0.012 +-0.015 GeV | PRL 108 151803 | 2012 | 10.1103/PhysRevLett.108.151803 | no |
| no | 80.367 +-0.013 +-0.022 GeV | PRL 108 151804 | 2012 | 10.1103/PhysRevLett.108.151804 | no |
| no | 80.401 +-0.021 +-0.038 GeV | PRL 103 141801 | 2009 | 10.1103/PhysRevLett.103.141801 | no |
| no | 80.413 +-0.034 +-0.034 GeV | PRL 99 151801 | 2007 | 10.1103/PhysRevLett.99.151801 | no |
| no | 82.87 +-1.82 +0.30-0.16 GeV | PL B632 35 | 2006 | 10.1016/j.physletb.2005.10.035 | no |
| no | 80.3 +-2.1 +-1.2 +-1.0 GeV | PL B539 197 | 2002 | 10.1016/S0370-2693(02)02093-2 | no |
| no | 80.433 +-0.079 GeV | PR D64 052001 | 2001 | 10.1103/PhysRevD.64.052001 | no |
| no | 81.4 +2.7-2.6 +-2.0 +3.3-3.0 GeV | EPJ C12 411 | 2000 | 10.1007/s100529900280 | no |
| no | 80.84 +-0.22 +-0.83 GeV | PL B276 354 | 1992 | 10.1016/0370-2693(92)90332-X | no |
| no | 80.79 +-0.31 +-0.84 GeV | PL B241 150 | 1990 | 10.1016/0370-2693(90)91502-3 | no |
| no | 80.0 +-3.3 +-2.4 GeV | PRL 62 1005 | 1989 | 10.1103/PhysRevLett.62.1005 | no |
| no | 82.7 +-1.0 +-2.7 GeV | ZPHY C44 15 | 1989 | 10.1007/BF01548582 | `READING_ua1_1989.md (full text (the text layer of a scan; the figures through their captions only))` |
| no | 81.8 +6.0-5.3 +-2.6 GeV | ZPHY C44 15 | 1989 | 10.1007/BF01548582 | `READING_ua1_1989.md (full text (the text layer of a scan; the figures through their captions only))` |
| no | 89 +-3 +-6 GeV | ZPHY C44 15 | 1989 | 10.1007/BF01548582 | `READING_ua1_1989.md (full text (the text layer of a scan; the figures through their captions only))` |
| no | 81. +-5. GeV | PL 122B 103 | 1983 | 10.1016/0370-2693(83)91177-2 | no |
| no | 80 +10-6 GeV | PL 122B 476 | 1983 | 10.1016/0370-2693(83)91605-2 | no |

**S044M, Z MASS.** Reached through OBS-071 (inventory row O-071) (named). The Group's 2026 value: 91.1879+-0.0020 GeV [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 91.1857 +-0.0083 +-0.0039 GeV | PRL 135 161802 | 2025 | 10.1103/ydn7-qx1d | no |
| in its average | 91.1923 +-0.0071 GeV | SCI 376 170 | 2022 | 10.1126/science.abk1781 | no |
| in its average | 91.1876 +-0.0021 GeV | PRPL 427 257 | 2006 | 10.1016/j.physrep.2005.12.006 | `READING_lep_zpole_2006.md (less than full text (the abstract, chapters 1 and 2, sections 7.1 and 7.2, and the summary))` |
| no | 91.084 +-0.107 GeV | EPJ C78 777 | 2018 | 10.1140/epjc/s10052-018-6236-8 | no |
| no | 91.1872 +-0.0033 GeV | EPJ C33 173 | 2004 | 10.1140/epjc/s2004-01595-9 | no |
| no | 91.272 +-0.032 +-0.033 GeV | PL B585 42 | 2004 | 10.1016/j.physletb.2004.01.074 | no |
| no | 91.1852 +-0.0030 GeV | EPJ C19 587 | 2001 | 10.1007/s100520100627 | no |
| no | 91.1863 +-0.0028 GeV | EPJ C16 371 | 2000 | 10.1007/s100520000392 | no |
| no | 91.1898 +-0.0031 GeV | EPJ C16 1 | 2000 | 10.1007/s100520050001 | no |
| no | 91.1875 +-0.0039 GeV | PL B489 93 | 2000 | 10.1016/S0370-2693(00)00889-3 | no |
| no | 91.1885 +-0.0031 GeV | EPJ C14 1 | 2000 | 10.1007/s100520050732 | no |
| no | 91.151 +-0.008 GeV | PL B347 171 | 1995 | 10.1016/0370-2693(95)00038-M | no |
| no | 91.74 +-0.28 +-0.93 GeV | PL B276 354 | 1992 | 10.1016/0370-2693(92)90332-X | no |
| no | 90.9 +-0.3 +-0.2 GeV | PRL 63 720 | 1989 | 10.1103/PhysRevLett.63.720 | no |
| no | 91.14 +-0.12 GeV | PRL 63 2173 | 1989 | 10.1103/PhysRevLett.63.2173 | no |
| no | 93.1 +-1.0 +-3.0 GeV | ZPHY C44 15 | 1989 | 10.1007/BF01548582 | `READING_ua1_1989.md (full text (the text layer of a scan; the figures through their captions only))` |

**S126M, H MASS.** Reached through OBS-071 (inventory row O-071) (named). The Group's 2026 value: 125.13+-0.11 GeV [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 125.04 +-0.12 GeV | PR D111 092014 | 2025 | 10.1103/PhysRevD.111.092014 | no |
| in its average | 125.10 +-0.11 GeV | PRL 131 251802 | 2023 | 10.1103/PhysRevLett.131.251802 | no |
| in its average | 125.78 +-0.26 GeV | PL B805 135425 | 2020 | 10.1016/j.physletb.2020.135425 | no |
| in its average | 125.09 +-0.21 +-0.11 GeV | PRL 114 191803 | 2015 | 10.1103/PhysRevLett.114.191803 | no |
| no | 124.99 +-0.18 +-0.04 GeV | PL B843 137880 | 2023 | 10.1016/j.physletb.2023.137880 | no |
| no | 124.94 +-0.17 +-0.03 GeV | PL B843 137880 | 2023 | 10.1016/j.physletb.2023.137880 | no |
| no | 125.11 +-0.11 GeV | PRL 131 251802 | 2023 | 10.1103/PhysRevLett.131.251802 | no |
| no | 125.17 +-0.11 +-0.09 GeV | PL B847 138315 | 2023 | 10.1016/j.physletb.2023.138315 | no |
| no | 125.22 +-0.11 +-0.09 GeV | PL B847 138315 | 2023 | 10.1016/j.physletb.2023.138315 | no |
| no | 125.46 +-0.16 GeV | PL B805 135425 | 2020 | 10.1016/j.physletb.2020.135425 | no |
| no | 125.38 +-0.14 GeV | PL B805 135425 | 2020 | 10.1016/j.physletb.2020.135425 | no |
| no | 124.79 +-0.37 GeV | PL B784 345 | 2018 | 10.1016/j.physletb.2018.07.050 | no |
| no | 124.93 +-0.40 GeV | PL B784 345 | 2018 | 10.1016/j.physletb.2018.07.050 | no |
| no | 124.86 +-0.27 GeV | PL B784 345 | 2018 | 10.1016/j.physletb.2018.07.050 | no |
| no | 124.97 +-0.24 GeV | PL B784 345 | 2018 | 10.1016/j.physletb.2018.07.050 | no |
| no | 125.26 +-0.20 +-0.08 GeV | JHEP 1711 047 | 2017 | 10.1007/JHEP11(2017)047 | no |
| no | 125.07 +-0.25 +-0.14 GeV | PRL 114 191803 | 2015 | 10.1103/PhysRevLett.114.191803 | no |
| no | 125.15 +-0.37 +-0.15 GeV | PRL 114 191803 | 2015 | 10.1103/PhysRevLett.114.191803 | no |
| no | 126.02 +-0.43 +-0.27 GeV | PRL 114 191803 | 2015 | 10.1103/PhysRevLett.114.191803 | no |
| no | 124.51 +-0.52 +-0.04 GeV | PRL 114 191803 | 2015 | 10.1103/PhysRevLett.114.191803 | no |
| no | 125.59 +-0.42 +-0.17 GeV | PRL 114 191803 | 2015 | 10.1103/PhysRevLett.114.191803 | no |
| no | 125.02 +0.26-0.27 +0.14-0.15 GeV | EPJ C75 212 | 2015 | 10.1140/epjc/s10052-015-3351-7 | no |
| no | 125.36 +-0.37 +-0.18 GeV | PR D90 052004 | 2014 | 10.1103/PhysRevD.90.052004 | no |
| no | 125.98 +-0.42 +-0.28 GeV | PR D90 052004 | 2014 | 10.1103/PhysRevD.90.052004 | no |
| no | 124.51 +-0.52 +-0.06 GeV | PR D90 052004 | 2014 | 10.1103/PhysRevD.90.052004 | no |
| no | 125.6 +-0.4 +-0.2 GeV | PR D89 092007 | 2014 | 10.1103/PhysRevD.89.092007 | no |
| no | 122 +-7 GeV | JHEP 1405 104 | 2014 | 10.1007/JHEP05(2014)104 | no |
| no | 124.70 +-0.31 +-0.15 GeV | EPJ C74 3076 | 2014 | 10.1140/epjc/s10052-014-3076-z | no |
| no | 125.5 +-0.2 +0.5-0.6 GeV | PL B726 88 | 2013 | 10.1016/j.physletb.2013.08.010 | no |
| no | 126.8 +-0.2 +-0.7 GeV | PL B726 88 | 2013 | 10.1016/j.physletb.2013.08.010 | no |
| no | 124.3 +0.6-0.5 +0.5-0.3 GeV | PL B726 88 | 2013 | 10.1016/j.physletb.2013.08.010 | no |
| no | 125.8 +-0.4 +-0.4 GeV | PRL 110 081803 | 2013 | 10.1103/PhysRevLett.110.081803 | no |
| no | 126.2 +-0.6 +-0.2 GeV | PRL 110 081803 | 2013 | 10.1103/PhysRevLett.110.081803 | no |
| no | 126.0 +-0.4 +-0.4 GeV | PL B716 1 | 2012 | 10.1016/j.physletb.2012.08.020 | no |
| no | 125.3 +-0.4 +-0.5 GeV | PL B716 30 | 2012 | 10.1016/j.physletb.2012.08.021 | no |

**S044W6, G(Z --> invisible).** Reached through OBS-088 (inventory row O-088) (named). The Group's 2026 value: 499.3+-1.5 MeV [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 506 +-2 +-12 MeV | PL B854 138705 | 2024 | 10.1016/j.physletb.2024.138705 | no |
| in its average | 523 +-3 +-16 MeV | PL B842 137563 | 2023 | 10.1016/j.physletb.2022.137563 | no |
| in its average | 499.0 +-1.5 MeV | PRPL 427 257 | 2006 | 10.1016/j.physrep.2005.12.006 | `READING_lep_zpole_2006.md (less than full text (the abstract, chapters 1 and 2, sections 7.1 and 7.2, and the summary))` |
| in its average | 498 +-12 +-12 MeV | PL B431 199 | 1998 | 10.1016/S0370-2693(98)00519-X | no |
| in its average | 539 +-26 +-17 MeV | ZPHY C65 47 | 1995 | 10.1007/BF01571303 | no |
| in its average | 450 +-34 +-34 MeV | PL B313 520 | 1993 | 10.1016/0370-2693(93)90027-F | no |
| in its average | 540 +-80 +-40 MeV | PL B275 209 | 1992 | 10.1016/0370-2693(92)90877-7 | no |
| no | 498.1 +-2.6 MeV | EPJ C19 587 | 2001 | 10.1007/s100520100627 | no |
| no | 498.1 +-3.2 MeV | EPJ C16 371 | 2000 | 10.1007/s100520000392 | no |
| no | 499.1 +-2.9 MeV | EPJ C16 1 | 2000 | 10.1007/s100520050001 | no |
| no | 499.1 +-2.5 MeV | EPJ C14 1 | 2000 | 10.1007/s100520050732 | no |

**S044W4, G(Z --> lepton+ lepton-).** Reached through OBS-088 (inventory row O-088) (named). The Group's 2026 value: 83.984+-0.086 MeV [OUR FIT: from constrained or overdetermined multi-parameter fit of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 83.82 +-0.15 MeV | EPJ C19 587 | 2001 | 10.1007/s100520100627 | no |
| in its average | 83.85 +-0.17 MeV | EPJ C16 371 | 2000 | 10.1007/s100520000392 | no |
| in its average | 84.14 +-0.17 MeV | EPJ C16 1 | 2000 | 10.1007/s100520050001 | no |
| in its average | 84.02 +-0.15 MeV | EPJ C14 1 | 2000 | 10.1007/s100520050732 | no |

**S044AE, A(e).** Reached through OBS-088 (inventory row O-088) (named). The Group's 2026 value: 0.1515+-0.0019  [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 0.1454 +-0.0108 +-0.0036 | EPJ C21 1 | 2001 | 10.1007/s100520100714 | no |
| in its average | 0.1516 +-0.0021 | PRL 86 1162 | 2001 | 10.1103/PhysRevLett.86.1162 | no |
| in its average | 0.1504 +-0.0068 +-0.0008 | EPJ C20 401 | 2001 | 10.1007/s100520100689 | no |
| in its average | 0.1382 +-0.0116 +-0.0005 | EPJ C14 585 | 2000 | 10.1007/s100520000363 | no |
| in its average | 0.1678 +-0.0127 +-0.0030 | PL B429 387 | 1998 | 10.1016/S0370-2693(98)00406-7 | no |
| in its average | 0.162 +-0.041 +-0.014 | PRL 78 17 | 1997 | 10.1103/PhysRevLett.78.17 | no |
| in its average | 0.202 +-0.038 +-0.008 | PRL 74 2880 | 1995 | 10.1103/PhysRevLett.74.2880 | no |

#### UNI-008: the unit of charge, the proton's charge (SET BY A PREMISE)

**S016CMR, pbar/p CHARGE-TO-MASS RATIO, |q(pbar)/mass(pbar)|/(q(p)/mass(p)).** Reached through the entry's own text (named). The Group's 2026 value: 1.000000000003+-0.000000000016  [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | 1.000000000003 +-0.000000000016 | NAT 601 53 | 2022 | 10.1038/s41586-021-04203-w | no |
| in its average | 1.000000000001 +-0.000000000069 | NAT 524 196 | 2015 | 10.1038/nature14861 | no |
| no | 0.99999999991 +-0.00000000009 | PRL 82 3198 | 1999 | 10.1103/PhysRevLett.82.3198 | no |
| no | 1.0000000015 +-0.0000000011 | PRL 74 3544 | 1995 | 10.1103/PhysRevLett.74.3544 | no |
| no | 1.000000023 +-0.000000042 | PRL 65 1317 | 1990 | 10.1103/PhysRevLett.65.1317 | no |

**M169M, f_0(2330) MASS.** Reached through OBS-018 (inventory row O-018) (CEN-0159, rest energy; the text does not say which quantity). The Group's 2026 value: none of this edition.

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| no | 2312 +-7 +7-3 MeV | PR D106 072012 | 2022 | 10.1103/PhysRevD.106.072012 | no |
| no | 2312 +-2 +10-0 MeV | PR D105 072002 | 2022 | 10.1103/PhysRevD.105.072002 | no |
| no | 2419 +-64 MeV | EPJ C82 80 | 2022 | 10.1140/epjc/s10052-022-10014-8 | no |
| no | 2340 +-20 MeV | PL B816 136227 | 2021 | 10.1016/j.physletb.2021.136227 | no |
| no | 2314 +-25 MeV | EPJ C36 161 | 2004 | 10.1140/epjc/s2004-01955-5 | no |
| no | 2337 +-14 MeV | PL B491 47 | 2000 | 10.1016/S0370-2693(00)01018-2 | no |
| no | ~2321 MeV | PL B334 215 | 1994 | 10.1016/0370-2693(94)90614-9 | no |

**M169W, f_0(2330) WIDTH.** Reached through OBS-018 (inventory row O-018) (CEN-0159, width; the text does not say which quantity). The Group's 2026 value: none of this edition.

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| no | 65 +-10 +3-12 MeV | PR D106 072012 | 2022 | 10.1103/PhysRevD.106.072012 | no |
| no | 134 +-5 +30-9 MeV | PR D105 072002 | 2022 | 10.1103/PhysRevD.105.072002 | no |
| no | 274 +-94 MeV | EPJ C82 80 | 2022 | 10.1140/epjc/s10052-022-10014-8 | no |
| no | 165 +-25 MeV | PL B816 136227 | 2021 | 10.1016/j.physletb.2021.136227 | no |
| no | 144 +-20 MeV | EPJ C36 161 | 2004 | 10.1140/epjc/s2004-01955-5 | no |
| no | 217 +-33 MeV | PL B491 47 | 2000 | 10.1016/S0370-2693(00)01018-2 | no |
| no | ~223 MeV | PL B334 215 | 1994 | 10.1016/0370-2693(94)90614-9 | no |

**S016DMM, (|q(pbar)/mass(pbar)|-q(p)/mass(p))/q(p)/mass(p).** Reached through OBS-012 (inventory row O-012) (named). The Group's 2026 value: 0.3+-1.6E-11  [OUR EVALUATION: not from direct measurement, but evaluated from measurements of related quantities].

The database lists no measurement for this node.

#### COL-015: λ_μ = r_μ p_μ for the stopped positive muon (FIXED ON FILE, NOT RE-CHECKED)

**S004T, mu MEAN LIFE tau.** Reached through the entry's own text (named). The Group's 2026 value: (2.1969811+-0.0000022)E-6 s [OUR AVERAGE: from weighted average of selected data].

| Used by the Group | Value | Reference | Year | DOI | Read at its source here |
|---|---|---|---|---|---|
| in its average | (2.1969803+-0.0000021+-0.0000007) E-6 s | PR D87 052003 | 2013 | 10.1103/PhysRevD.87.052003 | `READING_mulan_2013.md (full text)` |
| in its average | (2.197083 +-0.000032 +-0.000015) E-6 s | PL B663 172 | 2008 | 10.1016/j.physletb.2008.04.006 | `READING_fast_2008.md (full text (the arXiv preprint, version 2; the journal's typeset text not read))` |
| in its average | (2.197013 +-0.000021 +-0.000011) E-6 s | PRL 99 032001 | 2007 | 10.1103/PhysRevLett.99.032001 | `READING_chitwood_2007.md (full text (the arXiv version 2, 'as published'; the journal's typeset page not seen))` |
| in its average | (2.197078+-0.000073) E-6 s | PL 137B 135 | 1984 | 10.1016/0370-2693(84)91121-3 | no |
| in its average | (2.197025+-0.000155) E-6 s | PL 137B 135 | 1984 | 10.1016/0370-2693(84)91121-3 | no |
| in its average | (2.19695+-0.00006) E-6 s | PR D29 343 | 1984 | 10.1103/PhysRevD.29.343 | no |
| in its average | (2.19711+-0.00008) E-6 s | JETP 40 811 | 1974 | none | no |
| in its average | (2.1973+-0.0003) E-6 s | PL 47B 491 | 1973 | 10.1016/0370-2693(73)90023-3 | no |
| no | (2.1969803 +-0.0000022) E-6 s | PRL 106 041803 | 2011 | 10.1103/PhysRevLett.106.041803 | no |

