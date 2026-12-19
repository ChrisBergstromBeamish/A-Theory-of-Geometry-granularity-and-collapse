# Reading: Super-Kamiokande 2020, search for p → e⁺π⁰ and p → μ⁺π⁰ with an enlarged fiducial volume

19 December 2026. A Claude reader, one pass, under `fixing\BRIEF_source_reading.md`. Inventory row: O-019 (`fixing\OBSERVATIONS_ON_FILE_v0.1.md`, line 52: "no number on file", "LISTED ONLY"). No block of the fixing map names this source; the map was not read, as the task says.

Why this source (from the task): the author's axiom on conservation names, among its items, that the signed baryon number is kept, and nothing on the baryon number had been read at a source. This file writes what one search, in which a change of the baryon number would have shown, registered. It does not judge the axiom and does not compare with it.

Quotations: the source is a TeX file. Its markup is rendered here in plain characters ("$p\rightarrow e^+\pi^0$" as "p→e⁺π⁰", "kton$\cdot$years" as "kton·years", "\%" as "%", "~" as a space); the words and digits are unchanged. Places are given as the section, table, figure or equation, and the line of `epi0mupi0.tex` ("l."). Section, table, figure and equation numbers are those the TeX gives by its order (Sections I to VIII; Tables I to VII; Figures 1 to 10; Equations (1) to (8)); the typeset journal page was not seen.

## The source

- A. Takenaka, K. Abe, C. Bronner, Y. Hayato, M. Ikeda, S. Imaizumi, et al. (The Super-Kamiokande Collaboration), "Search for proton decay via p→e⁺π⁰ and p→μ⁺π⁰ with an enlarged fiducial volume in Super-Kamiokande I-IV", Phys. Rev. D 102, 112011 (2020).
- arXiv:2010.16098; v1 "Fri, 30 Oct 2020 06:35:47 UTC (955 KB)", v2 "Wed, 23 Dec 2020 06:21:06 UTC (956 KB)"; arXiv comments "16 pages, 10 figures"; journal reference on the arXiv page "Phys. Rev. D 102, 112011 (2020)".
- DOI 10.1103/PhysRevD.102.112011 (printed on the arXiv page as `citation_doi`, and in the Particle Data Group's database row). INSPIRE 1827343 (the Group's database).
- Title check: the arXiv page's title is "Search for proton decay via $p\to e^+π^0$ and $p\to μ^+π^0$ with an enlarged fiducial volume in Super-Kamiokande I-IV", and the TeX `\title` (l. 48) is the same; both match the title the task gives.

## Confirmation from the Particle Data Group 2026 database

Opened read-only: `file:RULES/PHYSICS_SPRINT_ONE_v0.1/wp47_four_part_sequence/pdg_2026/pdgall-2026.0.sqlite?mode=ro`. Queries: `pdgid`, `pdgdata`, `pdgmeasurement` joined to `pdgmeasurement_values` and `pdgreference`, for the nodes below.

- The mode node: `S016.6`, description "N --> e+ pi", parent `S016` ("p"), data type "BFX", mode number 1. Its 2026 row (`pdgdata` id 348203): value_text ">5300 n, >24000 p", display ">5300(n),>24000(p)", confidence_level 90.0, limit_type "X", in_summary_table 1. The p entry first reads ">24000 p" in edition 2024; editions 2019 to 2023 read ">16000 p".
- The partial mean life node: `S016T06`, description "tau(N --> e+ pi)", data type "BR". Its 2026 row (`pdgdata` id 348115): value_text ">5300 E30", unit "years", limit_type "L". This row prints the neutron number only; the proton number of the Group is the ">24000 p" of `S016.6`.
- The node holds 30 measurements, for p → e⁺π⁰ and n → e⁺π⁻ together (column PARTICLE). Every row has CL% 90. LIMIT is in units of 10³⁰ years ("E30", unit "years"). "used" is `used_in_average`/`used_in_fit`.

| sort | Group's name | PARTICLE | LIMIT (E30 years) | EVTS | BKGD EST | used | reference | DOI |
|---|---|---|---|---|---|---|---|---|
| 1 | TAKENAKA 2020 | p | >24000 | 0 | 0.59 | 1/1 | PR D102 112011 | 10.1103/PhysRevD.102.112011 |
| 2 | ABE 2017D | n | >5300 | 0 | 0.41 | 1/1 | PR D96 012003 | 10.1103/PhysRevD.96.012003 |
| 3 | ABE 2017 | p | >16000 | 0 | 0.61 | 0/0 | PR D95 012004 | 10.1103/PhysRevD.95.012004 |
| 4 | NISHINO 2012 | n | >2000 | 0 | 0.27 | 0/0 | PR D85 112001 | 10.1103/PhysRevD.85.112001 |
| 5 | NISHINO 2009 | p | >8200 | 0 | 0.3 | 0/0 | PRL 102 141801 | 10.1103/PhysRevLett.102.141801 |
| 6 | MCGREW 1999 | p | >540 | 0 | 0.2 | 0/0 | PR D59 052004 | 10.1103/PhysRevD.59.052004 |
| 7 | MCGREW 1999 | n | >158 | 3 | 5 | 0/0 | PR D59 052004 | 10.1103/PhysRevD.59.052004 |
| 8 | SHIOZAWA 1998 | p | >1600 | 0 | 0.1 | 0/0 | PRL 81 3319 | 10.1103/PhysRevLett.81.3319 |
| 9 | BERGER 1991 | p | >70 | 0 | 0.5 | 0/0 | ZPHY C50 385 | 10.1007/BF01551450 |
| 10 | BERGER 1991 | n | >70 | 0 | <=0.1 | 0/0 | ZPHY C50 385 | 10.1007/BF01551450 |
| 11 | BECKER-SZENDY 1990 | p | >550 | 0 | 0.7 | 0/0 | PR D42 2974 | 10.1103/PhysRevD.42.2974 |
| 12 | HIRATA 1989C | p | >260 | 0 | <0.04 | 0/0 | PL B220 308 | 10.1016/0370-2693(89)90058-0 |
| 13 | HIRATA 1989C | n | >130 | 0 | <0.2 | 0/0 | PL B220 308 | 10.1016/0370-2693(89)90058-0 |
| 14 | SEIDEL 1988 | p | >310 | 0 | 0.6 | 0/0 | PRL 61 2522 | 10.1103/PhysRevLett.61.2522 |
| 15 | SEIDEL 1988 | n | >100 | 0 | 1.6 | 0/0 | PRL 61 2522 | 10.1103/PhysRevLett.61.2522 |
| 16 | BARTELT 1987 | n | >1.3 | 0 | (blank) | 0/0 | PR D36 1990 | 10.1103/PhysRevD.36.1990 |
| 17 | BARTELT 1987 | p | >1.3 | 0 | (blank) | 0/0 | PR D36 1990 | 10.1103/PhysRevD.36.1990 |
| 18 | HAINES 1986 | p | >250 | 0 | 0.3 | 0/0 | PRL 57 1986 | 10.1103/PhysRevLett.57.1986 |
| 19 | HAINES 1986 | n | >31 | 8 | 9 | 0/0 | PRL 57 1986 | 10.1103/PhysRevLett.57.1986 |
| 20 | ARISAKA 1985 | p | >64 | 0 | <0.4 | 0/0 | JPSJ 54 3213 | 10.1143/JPSJ.54.3213 |
| 21 | ARISAKA 1985 | n | >26 | 0 | <0.7 | 0/0 | JPSJ 54 3213 | 10.1143/JPSJ.54.3213 |
| 22 | BLEWITT 1985 | p (free) | >82 | 0 | 0.2 | 0/0 | PRL 55 2114 | 10.1103/PhysRevLett.55.2114 |
| 23 | BLEWITT 1985 | p | >250 | 0 | 0.2 | 0/0 | PRL 55 2114 | 10.1103/PhysRevLett.55.2114 |
| 24 | PARK 1985 | n | >25 | 4 | 4 | 0/0 | PRL 54 22 | 10.1103/PhysRevLett.54.22 |
| 25 | BATTISTONI 1984 | "p,  n" | >15 | 0 | (blank) | 0/0 | PL 133B 454 | 10.1016/0370-2693(83)90827-4 |
| 26 | BARTELT 1983 | p | >0.5 | 1 | 0.3 | 0/0 | PRL 50 651 | 10.1103/PhysRevLett.50.651 |
| 27 | BARTELT 1983 | n | >0.5 | 1 | 0.3 | 0/0 | PRL 50 651 | 10.1103/PhysRevLett.50.651 |
| 28 | KRISHNASWAMY 1982 | p | >5.8 | 2 | (blank) | 0/0 | PL 115B 349 | 10.1016/0370-2693(82)90385-9 |
| 29 | KRISHNASWAMY 1982 | n | >5.8 | 2 | (blank) | 0/0 | PL 115B 349 | 10.1016/0370-2693(82)90385-9 |
| 30 | GURR 1967 | n | >0.1 | (blank) | (blank) | 0/0 | PR 158 1321 | 10.1103/PhysRev.158.1321 |

- **Which one the Group uses for the proton:** row 1, TAKENAKA 2020, PR D102 112011, title in the database "Search for proton decay via $p\to e^+\pi^0$ and $p\to \mu^+\pi^0$ with an enlarged fiducial volume in Super-Kamiokande I-IV". It is the only proton row with used 1/1. The Group's ">24000 p" (10³⁰ years) rests on it. This is the paper the task expected; no different or later paper stands behind the Group's proton number.
- The Group's neutron number ">5300 n" rests on row 2 (ABE 2017D, a different paper, mode n → e⁺π⁻); it was not read.
- Row 3 (ABE 2017, PR D95 012004, the previous Super-Kamiokande paper on these modes) is listed and not used.
- The database row of TAKENAKA 2020 (EVTS 0, BKGD EST 0.59, LIMIT >24000 E30 years, CL% 90) agrees with the source's own printed numbers below (0 candidates; 0.59 events; 2.4 × 10³⁴ years; 90%).

## How read

Nothing on disk held this paper: no match for "Takenaka", "2010.16098", "112011" or "S016" (other than `S016_dennison1927_ProcRSocA115_volume.pdf`) in `LEAN\patterns\quarks\evidence\census-ed3\raw\` or `LEAN\patterns\evidence\_fetched\`. The arXiv TeX source was fetched, the first choice of the brief after a copy on disk. Plain fetches with a generic client name; nothing else was sent. Folder: `fixing\readings\source_superk_proton_decay_2020_untrusted\`.

| File | Fetched from | Time (UTC) | sha256 |
|---|---|---|---|
| `abs_2010.16098.html` (78512 bytes) | `https://arxiv.org/abs/2010.16098`, HTTP 200 | 2026-12-19T10:37:45Z | `c73f6f749f645b762d64914085406daac968d980b025aaedb827496decd99db5` |
| `eprint_2010.16098` (978666 bytes; gzip of a tar; "last modified: Thu Dec 24 01:10:31 2020") | `https://arxiv.org/e-print/2010.16098`, redirected to `https://arxiv.org/src/2010.16098`, HTTP 200, application/gzip | 2026-12-19T10:37:51Z | `ec665df10547c690882f79750d21d52b467ff86486532c04f8f05c5bb5ece3ef` |

The archive's date (24 December 2020) is the day after v2; it is the v2 source. The tar was listed before it was unpacked (17 files, no folders) and unpacked into `extracted\`:

| `extracted\` file | sha256 |
|---|---|
| `epi0mupi0.tex` (85546 bytes, 992 lines: the paper) | `62168ee82e2f390b0d0528f60b660c623cc03571336a09eab530186948b101d8` |
| `sk_authors_epi0mupi02019.tex` (author list) | `4972498e853c8590fe3a97d861cfa5659cfd90fc58f5b7ac852ffad6de478d24` |
| `sk_paper_acknowledgements.tex` | `57fbe1a42fa8d02149c29d95a9b332abd3e79fd3080d4416d5b0f45e95280522` |
| `epi0mupi0.out` (section bookmarks) | `5ec8cbb02e8b90e2ae6ad8af8cdefe6aa5ec664652c8d8d402c480a6013c2e5b` |
| `epi0mupi0Notes.bib` (103 bytes) | `d3c62dac1ee3038eda6bb41f21707762ceefffde88e243cc1464b9530081e959` |
| `nonnu_bg_wall_sk1_4all.figure1.pdf` (Fig. 1) | `646c631a0ea892e96103adc3674d3b85701dcedcdc59e7a2e928f2cfd3819692` |
| `epi0.sig.free.tmassbox3.comp.figure2.pdf` (Fig. 2) | `39a63a1c38bba3b163e6e06c719a233ffcad0461b4585d7b8b1fb326bc334469` |
| `escale.plot.sk1_4.figure3.pdf` (Fig. 3) | `ea4bc6b78bb2f71abe3fe0dcde857630fb9b5346427b5012b2356737d6232930` |
| `pi0mass_sk4.bothfv.figure4.pdf` (Fig. 4) | `1d40526939a5f71bcbc36ce098ed76602e9343b54c49c63858e06d4941cb0ecf` |
| `timevari.dcye.sk1_4.figure5.pdf` (Fig. 5) | `f31bc8be1e86613ab5d4d0d5b6d04ebac2697866dd73822c340e7f75fa747bbb` |
| `CC1pi.v2.figure6.pdf` (Fig. 6) | `423ecdf93f9c58742c907b93b74614b402b2162ad350ac12e915b987fb299037` |
| Fig. 7a, file `epi0.eff.bg.vs.cut.sk1_4.region.merged.figure7a.pdf` (archive's name) | `36c1a9f2501e2b0fa2d5b9b12e33f2abe06b8d5636565aed4eac3faef183e75b` |
| Fig. 7b, file `mupi0.eff.bg.vs.cut.sk1_4.region.merged.figure7b.pdf` (archive's name) | `1453730899437145901c5543947ef3957717690c98f37a7f41e6ad0a9d3faf80` |
| `epi0.scatter.v2.figure8.png` (Fig. 8) | `7644052bd7c9b0c1e2f480dc26214ac14dc9859a02af40bdef51eb4ce7eb0c1f` |
| `mupi0.scatter.v2.figure9.png` (Fig. 9) | `8fea93d0bb48fa6250d8959d34d7d983e66bf01cf49419855723b0b9f94944c5` |
| `epi0.total.mass.mom.summary.figure10a.pdf` (Fig. 10a) | `274e78d068ddeef02c15f6cc5682dc77f1f764e31dde8921d736a18fd69ff2e7` |
| `mupi0.total.mass.mom.summary.figure10b.pdf` (Fig. 10b) | `5397d7f5122fb8f8f96e708c0323bac884cd49000f25db2aca657e550c954475` |

The text layers of the ten figure PDFs were taken with `pdftotext -layout` into `figure_text\` (one `.txt` per figure, same base name). They hold axis labels, legends and, for Fig. 2 only, three fitted peak values (below). No plotted point is printed as a number in any of them. Figs. 8 and 9 are PNG images with no text layer and were not viewed.

**Read: full text of the arXiv v2 TeX.** Every line of `epi0mupi0.tex`: title, abstract, Sections I to VIII, the seven tables, the ten figure captions, the equations, the acknowledgements and the 37 references. Of the author file, the first author lines and the collaboration line (l. 620, "The Super-Kamiokande Collaboration"); the names and affiliations were not read one by one. The TeX holds lines commented out with "%" that do not print in the paper (an older title "in 450 kiloton·years Exposure", an older abstract sentence with "66 kton·years", an older copy of Table II, a commented clause on "baryogenesis" at l. 74, two commented references). They are noted where they bear on a question and are not taken as statements of the source.

## What was done

- **The detector** (Sec. II, l. 108-112): "Super-Kamiokande (SK) is located about 1,000 m (2,700 meters water equivalent) under Mt. Ikenoyama in, Gifu Prefecture, Japan. The detector is an upright cylindrical vessel, 39.3 m in diameter and 41.4 m in height, and is filled with 50 kton of ultrapure water that is optically separated into two regions, an inner detector (ID) and an outer detector (OD). The ID has a diameter of 33.8 m and a height of 36.2 m that is viewed by more than 11,000 inward-facing 50-cm photomultiplier tubes (PMTs) mounted on a steel structure offset from the tank outer wall by 2 m and forming the boundary with the OD." The OD has "20-cm PMTs installed behind the ID PMTs and facing outward" (l. 115).
- **The running periods** (Sec. II, l. 120-127): SK-I "began in April 1996 and ended in July 2001 with a photocathode coverage of 40%"; SK-II "was operated from October 2002 to October 2005, using 5,182 ID PMTs with 19% photocathode coverage"; "SK-III started in July 2006 with 40% of photocathode coverage"; "In September 2008 the front-end electronics and data acquisition system were upgraded to start the SK-IV period, which continued until May 2018."
- **What each PMT gives, and the reconstruction** (Sec. II, l. 134-180): "Charged particles above the Cherenkov threshold inside the ID are reconstructed using PMT timing and charge information." The vertex maximizes Eq. (1), "goodness = Σᵢ (1/σᵢ²(qᵢ)) exp(−(t′ᵢ − t₀)² / (2 × (⟨σ⟩ × 1.5)²))" (l. 140), where "1.5 is a tuning parameter". Rings are found with "a ring pattern recognition algorithm based on the Hough transformation" (l. 151-152). Each ring is called showering (e-like) or non-showering (μ-like) by Eq. (2), "χ² ∝ −Σ_{θᵢ<(1.5×θc)} log₁₀ P(qᵢ, qᵢ^exp)" (l. 166). Momenta: "The relationship between the total observed charge within a 70 degree half opening angle from the particle direction and particle momentum is based on Monte Carlo (MC) simulation and is tabulated in advance for each particle taking into account corrections for water attenuation length and PMT acceptance." (l. 177-179)
- **Neutron tagging** (Sec. II, l. 183-193): 2.2 MeV gamma rays from neutron capture on hydrogen are tagged by "clusters of at least five hit ID PMTs in a sliding 10 nsec window scanned between 18 μsec and 535 μsec after the primary event trigger", with "A dedicated neural network". "The total neutron tagging efficiency is estimated to be 25.2 ± 2.3% using atmospheric neutrino MC and calibration data from an AmBe neutron source. The estimated false-positive rate of the algorithm is 0.018 neutron-candidates per primary event." (l. 190-192)
- **Events used and the fiducial volume** (Sec. III, l. 197-203, Table I): "fully contained" (FC) events "whose interaction vertex has been reconstructed within the ID and which have no cluster of hits in the OD and which pass other selection criteria". The fiducial volume is set by "the distance between the nearest ID wall and the event's reconstructed vertex (dwall)". Table I, whole:

  | Term | dwall | water mass |
  |---|---|---|
  | Conventional | 200 cm < dwall | 22.5 kton |
  | Additional | 100 < dwall ≤ 200 cm | 4.7 kton |
  | Enlarged | 100 cm < dwall | 27.2 kton |
  | Outside | 50 < dwall ≤ 100 cm | 2.6 kton |

- **New FC selection against cosmic-ray muons and PMT "flasher" events** (Sec. III, l. 229-253): all FC events with vertices more than 50 cm from the wall "were eye-scanned using a graphical event display tool"; "No event has been rejected based on the scanning results but several changes have been made to the existing FC event selection to remove them." The changes: "plastic scintillator-based veto counters are placed above the four bundles located closest to the ID" (installed "Apr. 1997", the cut applied "since then"); removal of downward-going events ("cos θz > 0.6") with vertex "less than 2.5 m from any of the 12 ports housing a cable bundle"; removal of events with goodness "less than 0.77" and "more than 7000 ID PMT hits with more than 70000 photoelectrons ... and more than 5 OD PMT hits around their entrance point"; removal of events with "more than 50 (55 in SK-IV) OD hits in a sliding 200 nsec timing window before an ID trigger".
- **The selection** (Sec. V, l. 540-550), verbatim:
  - "C1 Events must pass the updated FC event selection criteria (see Sec. III) with a vertex within the fiducial volume."
  - "C2 Events must have two or three reconstructed Cherenkov rings."
  - "C3 All rings must be reconstructed as showering for p→e⁺π⁰ and exactly one ring must be a non-showering for p→μ⁺π⁰."
  - "C4 There must be no tagged Michel electrons for p→e⁺π⁰ and exactly one for p→μ⁺π⁰."
  - "C5 For events with three rings, the reconstructed π⁰ mass must be 85 < M_π⁰ < 185 MeV/c²."
  - "C6 The total reconstructed mass must be 800 < M_tot < 1050 MeV/c²."
  - "C7 The total momentum must be P_tot < 250 MeV/c."
  - "C8 For the SK-IV data there must be no tagged neutrons."
  - For C5 in the e⁺π⁰ mode, "The pair giving the π⁰ mass closest to 135 MeV/c² is considered to be two gamma rays from the π⁰ decay." (l. 553)
- **Two signal regions** (Sec. V, l. 565): "a lower total momentum region (P_tot < 100 MeV/c) and a higher total momentum region (100 ≤ P_tot < 250 MeV/c)". With four phases this gives eight signal regions per mode (Sec. VII, l. 818-819).

## What an instrument registered

The detector registers, for each trigger, the charge and the time of each hit PMT of the ID and the OD (Sec. II). The source prints no per-event PMT reading. What it prints from the data (not from simulation):

1. **The number of data candidates in each signal region**, Table IV, "Candidate (events)" columns (copied whole below). RAW as numbers of data events. Each candidate is a data event that passed C1 to C8; those criteria act on reconstructed quantities (vertex, number of rings, particle type, Michel electrons, π⁰ mass, total mass, total momentum, tagged neutrons), so the selection that defines a candidate passes through the reconstruction of Sec. II, whose momentum scale is "based on Monte Carlo (MC) simulation and is tabulated in advance" (l. 177-178).
2. **The one μ⁺π⁰ candidate** (Sec. VI, l. 719-721): "A single candidate was found in the p→μ⁺π⁰ search's upper P_tot part of the conventional fiducial volume and is the same candidate found in the previous search. No additional candidates were found in the additional fiducial volume." In Table IV it stands in the SK-IV column. Its reconstructed mass and momentum are not printed in the text; it is plotted in Figs. 9 and 10b.
3. **Non-neutrino backgrounds found by eye-scanning the data** (Sec. III, l. 257-259): "With the new selection the fraction of non-neutrino backgrounds relative to atmospheric neutrino events is about 0.5% (0.1%) in the additional (conventional) fiducial volume, tolerably worse than that in the conventional fiducial volume. However, this fraction increases to 2.0% for dwall between 50 cm and 100 cm from the wall". RAW (a visual scan of data events; the source names no model for these fractions). Fig. 1 plots them by dwall; its text layer prints the axis "Number of External Background Events [/10 cm]" and the labels "Cosmic-Ray Muon", "No Cherenkov Ring", "Not Scanned", no values.
4. **The exposure** in kton·years (Table IV caption, l. 602): "92.1 (19.3), 49.1 (10.3), 31.9 (6.7) and 199.5 (41.8) kton·years exposures from the conventional (additional) fiducial volume of SK-I, -II, -III, and -IV." Total: "450 kton·years" (abstract l. 55; Sec. VI l. 717; Sec. VIII l. 877). Newly analysed: "144 kton·years of data, including 78 kton·years of additional fiducial volume data" (abstract, l. 57). Previous data: "306 kton·years" (Sec. I, l. 93). Uncertainty: "an uncertainty on the detector exposure is conservatively estimated to be 1%" (Sec. VI, l. 763). NOT STATED how obtained: the exposure is a fiducial mass (set by the dwall of the reconstructed vertex) times a running time; the source does not say how the masses or the livetimes were measured, and prints no livetime in days.
   - My arithmetic on the printed per-phase values (not printed by the source): conventional 92.1 + 49.1 + 31.9 + 199.5 = 372.6; additional 19.3 + 10.3 + 6.7 + 41.8 = 78.1; together 450.7 kton·years. Per phase, conventional plus additional: SK-I 111.4, SK-II 59.4, SK-III 38.6, SK-IV 241.3 kton·years. The source prints the total as "450".
5. **Data plotted, not printed:** data candidates after each cut (Fig. 7, lower panels, "data candidates (lower, black dots)"); the π⁰ mass of two-ring e-like events in SK-IV (Fig. 4); the time variation of the Michel electron momentum (Fig. 5); the total mass against total momentum of all data (Figs. 8, 9); the one-dimensional distributions (Fig. 10). None of their points is printed as a number.

**Table IV, the candidates (RAW, numbers of data events).** Caption (l. 602-606): "Summary of signal selection efficiencies, the expected number of background events and the number of data candidates for 92.1 (19.3), 49.1 (10.3), 31.9 (6.7) and 199.5 (41.8) kton·years exposures from the conventional (additional) fiducial volume of SK-I, -II, -III, and -IV. The "Enlarged" row shows results for the enlarged 27.2 kton fiducial volume. Here "Lower" and "Upper" indicate P_tot < 100 MeV/c and 100 ≤ P_tot < 250 MeV/c, respectively. Errors in the signal selection efficiency and the expected number of background events are the quadratic sum of MC statistical error and systematic errors."

| Mode | Region | P_tot | SK-I | SK-II | SK-III | SK-IV |
|---|---|---|---|---|---|---|
| p→e⁺π⁰ | Conventional | Lower | 0 | 0 | 0 | 0 |
| p→e⁺π⁰ | Conventional | Upper | 0 | 0 | 0 | 0 |
| p→e⁺π⁰ | Additional | Lower | 0 | 0 | 0 | 0 |
| p→e⁺π⁰ | Additional | Upper | 0 | 0 | 0 | 0 |
| p→e⁺π⁰ | Enlarged | Lower | 0 | 0 | 0 | 0 |
| p→e⁺π⁰ | Enlarged | Upper | 0 | 0 | 0 | 0 |
| p→μ⁺π⁰ | Conventional | Lower | 0 | 0 | 0 | 0 |
| p→μ⁺π⁰ | Conventional | Upper | 0 | 0 | 0 | 1 |
| p→μ⁺π⁰ | Additional | Lower | 0 | 0 | 0 | 0 |
| p→μ⁺π⁰ | Additional | Upper | 0 | 0 | 0 | 0 |
| p→μ⁺π⁰ | Enlarged | Lower | 0 | 0 | 0 | 0 |
| p→μ⁺π⁰ | Enlarged | Upper | 0 | 0 | 0 | 1 |

## What came through a model

1. **Expected atmospheric neutrino background** (THROUGH A MODEL). Model (Sec. IV, l. 498-524; Sec. V, l. 555): "Atmospheric neutrinos are simulated using the HKKM flux and NEUT." [SOURCE TERM] The single-π model was updated (NEUT 5.1.4 to NEUT 5.3.6, Fig. 6) with form factors from "a simultaneous fit to neutrino scattering data from bubble chamber experiments"; "In total a 30% reduction of the background is expected with the new model." (l. 514). Neutron production by secondary hadrons is simulated with "the CALOR package, which uses HETC for hadrons below 10 GeV, FLUKA for hadrons above 10 GeV, and MICAP for neutrons below 20 MeV" (l. 519-520). "The expected number of atmospheric neutrino background events is estimated using a 500-year equivalent exposure of atmospheric neutrino MC events for each SK phase (2000 years in total) and is normalized to detector livetime and the latest SK oscillation result." (l. 555). Table IV, "Background (events)" columns, whole:

   | Mode | Region | P_tot | SK-I | SK-II | SK-III | SK-IV |
   |---|---|---|---|---|---|---|
   | p→e⁺π⁰ | Conventional | Lower | <0.01 | 0.01±0.01 | <0.01 | <0.01 |
   | p→e⁺π⁰ | Conventional | Upper | 0.13±0.05 | 0.11±0.04 | 0.05±0.02 | 0.20±0.09 |
   | p→e⁺π⁰ | Additional | Lower | 0.01±0.01 | <0.01 | <0.01 | <0.01 |
   | p→e⁺π⁰ | Additional | Upper | 0.02±0.01 | <0.01 | 0.02±0.01 | 0.05±0.04 |
   | p→e⁺π⁰ | Enlarged | Lower | 0.01±0.01 | 0.01±0.01 | <0.01 | <0.01 |
   | p→e⁺π⁰ | Enlarged | Upper | 0.15±0.06 | 0.11±0.04 | 0.07±0.03 | 0.25±0.11 |
   | p→μ⁺π⁰ | Conventional | Lower | 0.03±0.02 | <0.01 | 0.01±0.01 | <0.01 |
   | p→μ⁺π⁰ | Conventional | Upper | 0.19±0.06 | 0.10±0.04 | 0.06±0.02 | 0.34±0.12 |
   | p→μ⁺π⁰ | Additional | Lower | <0.01 | <0.01 | <0.01 | <0.01 |
   | p→μ⁺π⁰ | Additional | Upper | 0.02±0.02 | 0.03±0.01 | 0.02±0.01 | 0.12±0.06 |
   | p→μ⁺π⁰ | Enlarged | Lower | 0.03±0.02 | 0.01±0.01 | 0.01±0.01 | <0.01 |
   | p→μ⁺π⁰ | Enlarged | Upper | 0.21±0.07 | 0.14±0.04 | 0.08±0.03 | 0.46±0.15 |

   Totals as printed: "for p→e⁺π⁰ 0.59 events and for p→μ⁺π⁰ 0.94 events in total" (Sec. VI, l. 723); by volume, "the livetime-weighted total signal selection efficiency and expected number of background events in the additional fiducial volume are 25.8% (25.2%) and 0.10 (0.19), respectively, while in the conventional fiducial volume they are 39.8% (36.3%) and 0.49 (0.74)" (Sec. V, l. 567-568; values in parentheses for p→μ⁺π⁰). No ± is printed on the totals 0.59 and 0.94; their relative systematic uncertainty is in Table VII. My arithmetic, not the source's: the printed numeric entries of the Enlarged rows add to 0.60 (e⁺π⁰, plus two entries "<0.01") and 0.94 (μ⁺π⁰, plus one "<0.01"); of the Conventional rows to 0.50 (e⁺π⁰, plus three "<0.01") and 0.73 (μ⁺π⁰, plus two "<0.01"). The entries are printed at two decimals; the source does not print them at more digits.
   - "The expected background rate for p→e⁺π⁰ without C8 is 1.83 /Mt·years and is consistent with previous estimations by the K2K 1 kton water Cherenkov detector of 1.63 +0.42 −0.33 (stat) +0.45 −0.51 (sys) /Mt·years" (Sec. V, l. 569-570). The 1.83 is THROUGH A MODEL (the MC above); the 1.63 is cited from another paper (S. Mine et al., Phys. Rev. D 77, 032003 (2008)), not measured here.
   - Table V, "Breakdown of interaction modes for background events remaining in the signal region ... in units of %" (l. 631-650), whole: p→e⁺π⁰ Conventional CCQE 18, CC1π 63, CCDIS 10, NC1π 1, NCDIS 8; Additional 21, 62, 14, 0, 3. p→μ⁺π⁰ Conventional 13, 65, 18, 0, 4; Additional 7, 60, 17, 0, 16.
   - "For the latter the Poisson probability to observe 1 event or more with mean value of 0.94 is 60.9%." (Sec. VI, l. 724)
2. **Signal selection efficiency** (THROUGH A MODEL). "In this analysis p→e⁺π⁰ and p→μ⁺π⁰ MC are used to estimate the signal selection efficiency" (Sec. IV, l. 474). Table IV, "Signal Selection Efficiency (%)" columns, whole:

   | Mode | Region | P_tot | SK-I | SK-II | SK-III | SK-IV |
   |---|---|---|---|---|---|---|
   | p→e⁺π⁰ | Conventional | Lower | 19.9±1.9 | 18.1±1.8 | 20.3±1.8 | 19.6±1.6 |
   | p→e⁺π⁰ | Conventional | Upper | 21.0±3.5 | 20.2±3.2 | 21.1±3.5 | 19.8±3.3 |
   | p→e⁺π⁰ | Additional | Lower | 9.6±1.5 | 8.8±1.4 | 9.9±1.7 | 11.0±1.5 |
   | p→e⁺π⁰ | Additional | Upper | 14.5±2.9 | 14.9±2.7 | 16.4±2.8 | 15.9±2.6 |
   | p→e⁺π⁰ | Enlarged | Lower | 18.3±1.7 | 16.6±1.7 | 18.7±1.7 | 18.2±1.5 |
   | p→e⁺π⁰ | Enlarged | Upper | 20.0±3.3 | 19.4±3.0 | 20.3±3.3 | 19.2±3.1 |
   | p→μ⁺π⁰ | Conventional | Lower | 17.0±1.6 | 16.2±1.5 | 17.5±1.6 | 19.9±1.9 |
   | p→μ⁺π⁰ | Conventional | Upper | 16.7±3.1 | 16.5±2.8 | 16.8±3.0 | 18.9±3.7 |
   | p→μ⁺π⁰ | Additional | Lower | 11.1±1.5 | 8.8±1.2 | 11.0±1.4 | 12.7±1.2 |
   | p→μ⁺π⁰ | Additional | Upper | 12.0±2.3 | 12.6±2.3 | 12.5±2.2 | 14.7±2.6 |
   | p→μ⁺π⁰ | Enlarged | Lower | 16.0±1.5 | 14.9±1.4 | 16.4±1.5 | 18.7±1.7 |
   | p→μ⁺π⁰ | Enlarged | Upper | 16.0±2.9 | 15.8±2.7 | 16.1±2.9 | 18.2±3.4 |

3. **Protons bound in oxygen against free protons of hydrogen** (THROUGH A MODEL; Sec. IV, l. 476-496), in the source's words:
   - "When generating proton decay events, the decay is assumed to happen with equal probability for each proton in the water molecule. Hydrogen nuclei (free protons) are stationary and do not interact with other nucleons, whereas protons in oxygen nuclei (bound protons) are subject to the effects of the Fermi motion, nuclear binding energy, and correlated momentum effects with the surrounding nucleons all of which must be considered during their decays."
   - "The Fermi momentum of nucleons in ¹⁶O is simulated based on the electron-¹²C scattering experiment data."
   - Binding: "the effect of the nuclear binding energy is introduced as an effective mass of the proton, M′_P = M_P − E_b ... Here E_b is drawn from a Gaussian distribution with a mean of 39.0 MeV (15.5 MeV) and a standard deviation of 10.2 MeV (3.8 MeV) for S (P) state protons. The ratio of protons in the S state to those in the P state is taken to be 1:3 based on the nuclear shell model."
   - "Proton decay kinematics can be distorted by repeated collisions with surrounding nuclei during their decay, an effect known as correlated decay, with a predicted probability of about 10%."
   - "Neutral pion absorption, scattering, and charge exchange processes (final state interactions, FSI) are simulated with the NEUT cascade model."
   - "Gamma ray and neutron emission following a bound proton decay is simulated based on [H. Ejiri, Phys. Rev. C 48, 1442 (1993)], where the latter has a probability of less than 10%."
   - In the search (Sec. V, l. 655): "The lower P_tot signal region contains mostly decays from free protons and is nearly background-free in both fiducial volumes." Figs. 8 to 10 show free and bound proton decays of the signal MC separately.
   - Uncertainties (Sec. VI, l. 736-746): "uncertainties in the Fermi momentum, the π FSI, and correlated decays are considered"; "Since all considered uncertainties have impacts only on the bound proton decay events, this smaller bound proton decay event fraction leads smaller uncertainties in the additional fiducial volume and higher P_tot signal region for every physics model item." The Fermi momentum uncertainty "is estimated based on the initial ¹⁶O proton momentum distribution in models based on data (see Sec. IV) in comparison with the NEUT's Fermi gas model."
   - The source does not print the number of free or of bound protons, nor their ratio.
4. **Systematic uncertainties** (THROUGH A MODEL). Table VI, "Summary of systematic uncertainties [%] on the signal selection efficiency for each fiducial volume" (l. 767-788), whole (Correlated Decay, Fermi momentum, π FSI, Reconstruction, Total):
   - p→e⁺π⁰: Conventional Lower 1.7, 7.2, 2.8, 3.5, 8.6; Upper 9.0, 6.7, 11.9, 2.8, 16.6. Additional Lower 2.7, 7.8, 3.8, 10.3, 13.7; Upper 8.4, 1.0, 10.6, 10.0, 16.8. Enlarged Lower 1.9, 7.2, 2.9, 3.6, 8.8; Upper 8.9, 5.7, 11.7, 3.2, 16.1.
   - p→μ⁺π⁰: Conventional Lower 1.9, 7.3, 2.7, 4.5, 9.2; Upper 9.3, 8.3, 13.3, 4.0, 18.7. Additional Lower 2.0, 6.8, 2.9, 7.1, 10.4; Upper 8.4, 4.0, 11.3, 9.5, 17.5. Enlarged Lower 1.9, 7.2, 2.7, 4.8, 9.3; Upper 9.2, 7.7, 13.0, 4.5, 18.2.

   Table VII, "Summary of systematic uncertainties [%] on the expected number of atmospheric neutrino background events for each fiducial volume" (l. 792-807), whole ("Neutrino flux" [SOURCE TERM], Neutrino interaction, π FSI and SI, Reconstruction, Total):
   - p→e⁺π⁰: Conventional 7.3, 21.2, 12.8, 21.3, 33.5; Additional 7.2, 17.3, 13.9, 25.2, 34.3; Enlarged 7.3, 19.8, 12.7, 20.5, 32.0.
   - p→μ⁺π⁰: Conventional 7.2, 19.0, 9.3, 16.5, 27.8; Additional 7.3, 16.8, 11.3, 21.4, 30.3; Enlarged 7.3, 18.3, 8.0, 15.6, 26.3.

   Single-π form factors (Sec. VI, l. 759-762): "In the additional (conventional) fiducial volume this results in a 9.1% (11.8%) change in the p→e⁺π⁰ background and a 9.1% (13.9%) change for p→μ⁺π⁰. In the previous analysis this uncertainty was 7.9% and 5.3% for the conventional fiducial volume of the two modes, respectively." Exposure: 1% (l. 763).
5. **Energy scale** (THROUGH A MODEL: data against MC control samples; Sec. III, l. 380-404). Table III, "Summary of the energy scale uncertainty and zenith angle dependent non-uniformity of the energy scale for both the conventional and additional fiducial volumes in units of %", whole (SK-I, SK-II, SK-III, SK-IV): Energy scale uncertainty, Conventional 3.3, 2.0, 2.4, 2.1, with (Abs., Var.) (3.1, 0.9), (2.0, 0.6), (1.6, 1.8), (2.1, 0.4); Additional 3.3, 3.9, 2.4, 2.2, with (3.1, 0.9), (3.9, 0.6), (1.6, 1.8), (2.1, 0.6). Zenith angle dependent non-uniformity, Conventional 0.6, 1.1, 0.6, 0.5; Additional 1.4, 1.5, 1.3, 0.4. "The absolute scale uncertainty is taken to be the value of the most discrepant control sample in each SK phase and fiducial volume." (l. 392)
6. **Reconstruction performance on free-proton MC** (THROUGH A MODEL). Table II (l. 339-363), "Summary of reconstruction performance in different ID regions using only free proton decay MC events and weighted by the combined SK-I to -IV livetime." Columns: vertex resolution, 2-ring fraction, 3-ring fraction, PID efficiency, Michel electron tagging efficiency, M_π⁰ peak (3-ring), M_tot peak (2-ring), M_tot peak (3-ring). p→e⁺π⁰: Conventional 17.1 cm, 39.3%, 58.7%, 95.8%, N.A., 135, 910, 933 MeV/c²; Additional 24.1 cm, 51.9%, 44.5%, 87.7%, N.A., 134, 898, 927 MeV/c²; Outside 25.9 cm, 55.9%, 37.6%, 89.6%, N.A., 125, 828, 852 MeV/c². p→μ⁺π⁰: Conventional 20.6 cm, 36.8%, 62.0%, 96.2%, 88.6%, 135, 917, 936 MeV/c²; Additional 24.8 cm, 49.1%, 48.1%, 90.7%, 78.9%, 132, 917, 941 MeV/c²; Outside 26.7 cm, 55.3%, 39.8%, 82.6%, 64.8%, 125, 905, 925 MeV/c². "The outside region is not used for the present analysis." Fig. 2's text layer prints "Fitted Peak, Sigma" values "933 MeV/c2, 27.6 MeV/c2" (200 cm < dwall), "927 MeV/c2, 41.9 MeV/c2" (100 < dwall ≤ 200 cm), "852 MeV/c2, 68.4 MeV/c2" (50 < dwall ≤ 100 cm), from free-proton e⁺π⁰ MC with three rings.
7. **Neutron tagging efficiency** 25.2 ± 2.3% and false-positive rate 0.018 per primary event (Sec. II, l. 190-192): THROUGH A MODEL ("using atmospheric neutrino MC and calibration data from an AmBe neutron source").
8. **The limit** (THROUGH A MODEL; Sec. VII, l. 811-865). "Since no significant event excess was observed in either decay mode, lower limits on the partial lifetime of each have been calculated using a Bayesian method" (references: C. Amsler et al. (Particle Data Group), Phys. Lett. B 667, 1 (2008); B. P. Roe and M. B. Woodroofe, Phys. Rev. D 63, 013009 (2000)). Inputs: "numbers from the "Enlarged" rows in Tables IV, VI and VII"; "separate exposures from SK-I to -IV"; the two P_tot regions "considered separately". The equations, as written (l. 820-863):
   - (3) P_i(Γ | n_i) = (1/A_i) ∭ [e^{−(Γ λ_i ε_i + b_i)} (Γ λ_i ε_i + b_i)^{n_i} / n_i!] × P(Γ) P(λ_i) P(ε_i) P(b_i) dε_i dλ_i db_i, "where i is the index of each signal region, A_i is a normalization factor representing the total integral of P_i(Γ | n_i), n_i is the number of observed candidates, λ_i is the exposure, ε_i is the signal selection efficiency and b_i is the expected number of background events."
   - "The prior probability on the decay rate P(Γ) is assumed to be uniform"; (4) P(λ_i) ∝ exp(−(λ_i − λ_0i)² / (2σ²_λi)) for λ_i > 0, 0 otherwise; (5) P(ε_i) ∝ exp(−(ε_i − ε_0i)² / (2σ²_εi)) for ε_i > 0, 0 otherwise.
   - (6) P(b_i) ∝ ∫₀^∞ (e^{−B} B^{n_bi} / n_bi!) exp(−(C_i b_i − B)² / (2σ²_bi)) dB for b_i > 0, 0 otherwise, "where n_bi is the expected number of backgrounds in each 500 years atmospheric neutrino MC (before livetime normalization), C_i is a constant factor to normalize MC to the data livetime and σ_bi is the systematic uncertainty on the number of background events."
   - (7) C.L. = ∫_{Γ=0}^{Γ=Γ_limit} ∏_{i=1}^{8} P_i(Γ | n_i) dΓ.
   - (8) τ_limit / B = 1 / Γ_limit, "where B represents the branching ratio of a particular decay mode."
   - Result (l. 865): "Using the above formulae the resulting limits at 90% C.L. are τ/B(p→e⁺π⁰) > 2.4 × 10³⁴ years and τ/B(p→μ⁺π⁰) > 1.6 × 10³⁴ years."
   - (l. 866-867): "The lifetime limit for the p→e⁺π⁰ mode has improved by a factor of 1.5 as is expected from the increased exposure. On the other hand, for the p→μ⁺π⁰ mode the limit has improved by a factor of two because one of the two candidates reported in the last paper moved out of the present analysis's signal region after the updates in the detector calibration described therein."
   - Sensitivity (Sec. V, l. 573-574): "the enlarged fiducial volume leads to an increase in the search sensitivity at the 90% C.L. of about 12%."
   - The unit of λ_i and any conversion of kton·years into a number of protons are not printed.

## The numbers the task asks about

| Number | As printed | Place | Mark |
|---|---|---|---|
| Exposure, total | "450 kton·years" | abstract l. 55; Sec. VI l. 717; Sec. VIII l. 877 | NOT STATED how obtained (a mass set by the reconstructed vertex's dwall, times running time); uncertainty "1%" "conservatively estimated" (l. 763) |
| Exposure per phase, conventional (additional) | SK-I 92.1 (19.3), SK-II 49.1 (10.3), SK-III 31.9 (6.7), SK-IV 199.5 (41.8) kton·years | Table IV caption, l. 602 | NOT STATED how obtained |
| Fiducial masses | 22.5, 4.7, 27.2 kton (Outside 2.6 kton, not used); whole detector "50 kton of ultrapure water" | Table I; Sec. II l. 110 | NOT STATED how obtained (defined by dwall) |
| e⁺π⁰ candidates | 0 in every region and phase | Table IV; Sec. VI l. 717-718; abstract l. 58 | RAW (data events; selection through the reconstruction) |
| μ⁺π⁰ candidates | 1 (SK-IV, Conventional, Upper); 0 elsewhere | Table IV; Sec. VI l. 719-721 | RAW (as above) |
| e⁺π⁰ expected background, total | 0.59 events (Conventional 0.49, Additional 0.10) | Sec. VI l. 723; Sec. V l. 568 | THROUGH A MODEL (atmospheric neutrino MC) |
| μ⁺π⁰ expected background, total | 0.94 events (Conventional 0.74, Additional 0.19) | Sec. VI l. 723; Sec. V l. 568 | THROUGH A MODEL |
| Background per region | Table IV, above, each with its ± | Table IV | THROUGH A MODEL |
| Background systematic, Enlarged | 32.0% (e⁺π⁰), 26.3% (μ⁺π⁰) | Table VII | THROUGH A MODEL |
| Efficiency, totals over the four phases (the source: "livetime-weighted") | e⁺π⁰: 39.8% (Conventional), 25.8% (Additional); μ⁺π⁰: 36.3%, 25.2% | Sec. V l. 567-568 | THROUGH A MODEL (proton decay MC) |
| Efficiency per region | Table IV, above, each with its ± | Table IV | THROUGH A MODEL |
| Limit, e⁺π⁰ | τ/B(p→e⁺π⁰) > 2.4 × 10³⁴ years, 90% C.L. | abstract l. 59; Sec. VII l. 865; Sec. VIII l. 879 | THROUGH A MODEL (Bayesian, Eqs. (3)-(8)) |
| Limit, μ⁺π⁰ | τ/B(p→μ⁺π⁰) > 1.6 × 10³⁴ years, 90% C.L. | same places | THROUGH A MODEL |
| Earlier limits (306 kton·years) | 1.6 × 10³⁴ years (e⁺π⁰), 7.7 × 10³³ years (μ⁺π⁰), 90% C.L. | Sec. I l. 93-94 (cited from Phys. Rev. D 95, 012004 (2017)) | THROUGH A MODEL (another paper's) |
| Poisson probability, μ⁺π⁰ | "60.9%" for ≥ 1 event at mean 0.94 | Sec. VI l. 724 | THROUGH A MODEL (computed from the MC mean) |
| Non-neutrino background fraction | about 0.5% (Additional), 0.1% (Conventional), 2.0% (50-100 cm) | Sec. III l. 257-259 | RAW (visual scan of data) |
| Neutron tagging | 25.2 ± 2.3%; 0.018 false candidates per primary event | Sec. II l. 190-192 | THROUGH A MODEL |
| Number of protons | not printed | — | — |

## What is independent of what

- The e⁺π⁰ and μ⁺π⁰ searches select from the same FC data of the same detector over the same 450 kton·years; they differ in C3 and C4. They are two selections of one data set, not two independent data sets.
- The conventional-volume data of SK-I to SK-IV up to the earlier 306 kton·years are the data of the previous paper (K. Abe et al., Phys. Rev. D 95, 012004 (2017)), analysed again here; the μ⁺π⁰ candidate "is the same candidate found in the previous search" (l. 719-720). The present limits and the 2017 limits share those data and cannot test each other. (The Particle Data Group lists the 2017 paper and does not use it.)
- Efficiencies and backgrounds rest on the same reconstruction and the same energy scale estimates (Table III), so their uncertainties from reconstruction are not independent. The backgrounds are normalized with "the latest SK oscillation result" (K. Abe et al., Phys. Rev. D 97, 072001 (2018)), which comes from this detector's own atmospheric neutrino data.
- The energy scale control samples (Michel electrons from stopping cosmic-ray muons, π⁰ from neutral current atmospheric neutrino events, cosmic-ray muon momentum over range) are other events of the same detector, not the signal-region events.
- The K2K background rate (1.63 /Mt·years) is from a different detector and paper; it is cited, not measured here.
- The limit uses the candidates, the efficiencies, the backgrounds and the exposures together; it is not a separate reading.

## What the source does not say

- The number of protons watched, the number of protons per kton, the conversion of kton·years to proton·years, and the numbers (or ratio) of free and bound protons. Only water masses and exposures in kton·years are printed, and the rule "equal probability for each proton in the water molecule" (l. 476-477).
- How the fiducial masses (22.5, 4.7, 27.2, 2.6 kton) were obtained from the dwall definition, and the livetimes in days of each phase ("about 25% more livetime", l. 57; "about 25% more live days of data", l. 95).
- The reconstructed values of the one μ⁺π⁰ candidate (plotted only, Figs. 9 and 10b).
- The numbers of data events after each cut C1 to C8 (plotted only, Fig. 7).
- The per-region backgrounds at more than two decimals, and a ± on the totals 0.59 and 0.94.
- A limit on any total lifetime of the proton; any neutron mode; any proton mode other than e⁺π⁰ and μ⁺π⁰.
- The baryon number of the particles in the initial or final state (p, e⁺, μ⁺, π⁰) is not printed anywhere in the source. The words "baryon number" appear once, in the Introduction (Question 6).
- What its result means for the baryon number (Question 6).

## Answers to the questions in the task

1. **What did the detector register?** Over "450 kton·years" (abstract l. 55; per phase, conventional (additional): 92.1 (19.3), 49.1 (10.3), 31.9 (6.7), 199.5 (41.8) kton·years, Table IV caption), the number of data candidates was 0 in all eight signal regions (four phases × Lower, Upper) of p→e⁺π⁰, in both the conventional and the additional volume, and 1 in p→μ⁺π⁰ (SK-IV, conventional, Upper; 0 elsewhere) (Table IV; Sec. VI l. 717-721). The candidates are RAW as numbers of data events, selected by cuts on reconstructed quantities; the exposure is NOT STATED as to how it was obtained (1% uncertainty, l. 763). The expected backgrounds (THROUGH A MODEL) are 0.59 events in total for e⁺π⁰ (0.49 conventional, 0.10 additional) and 0.94 for μ⁺π⁰ (0.74, 0.19), with each region's value and ± in Table IV (copied above) and a total systematic of 32.0% and 26.3% (Table VII, Enlarged).
2. **What limit, and through what model?** "τ/B(p→e⁺π⁰) > 2.4 × 10³⁴ years" and "τ/B(p→μ⁺π⁰) > 1.6 × 10³⁴ years" "at 90% confidence level" (abstract l. 59; Sec. VII l. 865; Sec. VIII l. 879), THROUGH A MODEL. The efficiency comes from proton decay MC (Sec. IV l. 474; Table IV; totals 39.8%/25.8% for e⁺π⁰ and 36.3%/25.2% for μ⁺π⁰ in the conventional/additional volume, Sec. V l. 567-568). Free protons of hydrogen are taken as "stationary" and free of nuclear effects; protons in ¹⁶O get Fermi motion from electron-¹²C scattering data, a binding energy through M′_P = M_P − E_b (E_b Gaussian, 39.0 MeV ± 10.2 MeV for S, 15.5 MeV ± 3.8 MeV for P, S:P = 1:3), correlated decay "about 10%", π FSI by the NEUT cascade, and deexcitation after Ejiri (Sec. IV l. 476-496); every decay is taken with "equal probability for each proton in the water molecule". The limit is Bayesian over eight signal regions per mode, with a uniform prior on Γ, Gaussian priors on exposure and efficiency, and a Gaussian-Poisson prior on background (Sec. VII, Eqs. (3) to (8)).
3. **Any registered event in which a proton decayed, in the source's own words?** No. The source's own sentence: "As no proton decay signal has been found, lifetime limits are calculated in Section VII before concluding in Section VIII." (Sec. I, l. 103-104). Of the one μ⁺π⁰ candidate: "one candidate remains for p→μ⁺π⁰ in the conventional 22.5 kton fiducial volume and it is consistent with the atmospheric neutrino background prediction." (abstract, l. 58). Conclusion: "No significant event excess above the atmospheric neutrino backgrounds has been found for either mode." (Sec. VIII, l. 878).
4. **Which modes, and what is not covered?** Only p→e⁺π⁰ and p→μ⁺π⁰ (title; abstract; Sec. V). The source has no sentence listing the modes it leaves out. It says what it does not use: "The outside region is not used for the present analysis." (Table II caption, l. 348); low-energy backgrounds "are not simulated in the MC" but modelled with random trigger data (Sec. IV, l. 521-524); C8 acts only on SK-IV data; the cut tied to the "veto counters" acts from April 1997 on ("The veto counters were installed in the middle of SK-I, Apr. 1997 and the cut associated with them is applied to the data since then.", Sec. III, l. 243); the data run "from April 1996 to May 2018" (abstract). Its limits are on τ/B for each mode, "where B represents the branching ratio of a particular decay mode" (l. 864), not on a total lifetime.
5. **How many protons were watched?** The source does not say. It prints water masses (50 kton in the tank; fiducial 22.5, 4.7 and 27.2 kton, Table I; the dwall cut on the reconstructed vertex defines them, Sec. III) and exposures in kton·years (Table IV caption; 450 kton·years in total), with a 1% exposure uncertainty (l. 763). It states that "the decay is assumed to happen with equal probability for each proton in the water molecule" (l. 476-477), but prints no number of protons, no protons per kton, no free-to-bound ratio, and no conversion inside the limit formula (λ_i "is the exposure", l. 827).
6. **Does the source use the words "baryon number"?** Once, in the Introduction: "Furthermore, by incorporating quarks and leptons into common multiplets, GUTs generically predict transitions between the two which result in baryon-number-violating proton decays, whose observation would provide strong support for such models." (Sec. I, l. 73). It does not say what its result means for the baryon number: Sections VI to VIII never use the words; the conclusion says only that no excess was found and that the limits "are the world's most stringent constraints for these decay modes" (l. 880). A clause on "baryogenesis" (l. 74) and a reference on "baryon asymmetry" (l. 913-915) are commented out in the TeX and do not print.

**The one sentence of the source that best states what was registered** (Sec. VI "Search Results", l. 717-718): "Applying the search criteria above to a 450 kton·years exposure of the data resulted in no signal candidates for the p→e⁺π⁰ mode in either the conventional or additional fiducial volume."

## Not read

- The typeset journal version (Phys. Rev. D 102, 112011); the arXiv v2 TeX was read instead. Any change made between v2 and the journal is not known here.
- Figs. 8 and 9 (PNG images, no text layer) were not viewed; the plotted points of all ten figures were not read (only the text layers of Figs. 1 to 7 and 10).
- The author names and affiliations one by one.
- The papers the source cites (the previous Super-Kamiokande paper, the oscillation analysis used for normalization, the NEUT, HKKM, Ejiri and limit-method papers, the K2K paper); and ABE 2017D, on which the Group's neutron number rests.
- The fixing map (not asked: no block names this source).
