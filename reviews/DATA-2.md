**State, Sat 5 Dec 2026, written 23:53 PST (by `date`; work began 23:39 PST): DONE.** DATA-2, a Claude data agent (Codex is out until 10 December). The tasks are `particle-muon` a1 and a2, `particle-tau` a1, `particle-electron-neutrino` S067 and `particle-z` S007. No specification was edited: an alignment pass applies these values. Rule 11 holds throughout. Every value below carries every digit its source prints, with each uncertainty and its unit. Where the PDG database file holds more digits than the page prints, both are given.

# DATA-2 · muon and tau listing lines read again on the PDF; S067 and S007 read at source

## 0. Where the sources are, and how they were read

**The listing PDFs on file** (task 1). These are PDG 2026 Particle Listings and Summary Tables, fetched 2026-11-30 from https://pdg.lbl.gov/2026/ (census-ed2 `MANIFEST.txt`). Their sha256 values match that manifest.

| Short name | File | Pages | sha256 (first 16) |
|---|---|---|---|
| L-MU | `LEAN\patterns\quarks\evidence\census-ed2\raw\rpp2026-list-muon.pdf` | 16 | 9f1ca5e7aad7be8a |
| L-TAU | `...\census-ed2\raw\rpp2026-list-tau.pdf` | 95 | 0aeb2d78244f3555 |
| L-Z | `...\census-ed2\raw\rpp2026-list-z-boson.pdf` | 70 | 722e1189a0fccba4 |
| L-NUP | `...\census-ed2\raw\rpp2026-list-neutrino-prop.pdf` (S066) | 34 | d69d32cd9699aaed |
| SUM-L | `...\census-ed2\raw\rpp2026-sum-leptons.pdf` (Summary Tables, leptons; **holds S007 and S067 summary values**, pp. 10–11) | 11 | 8479aace452921b2 |
| L-NUMIX | `T\reviews\DATA-2_work\sources\rpp2026-list-neutrino-mixing\rpp2026-list-neutrino-mixing.pdf` (S067; **fetched today**, https://pdg.lbl.gov/2026/listings/rpp2026-list-neutrino-mixing.pdf) | 67 | eb504870e5c754a9 |
| L-NNT | `T\reviews\DATA-2_work\sources\rpp2026-list-number-neutrino-types\rpp2026-list-number-neutrino-types.pdf` (S007; **fetched today**, https://pdg.lbl.gov/2026/listings/rpp2026-list-number-neutrino-types.pdf) | 7 | 60932d2a353fc91a |
| DB | `RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\pdg_2026\pdgall-2026.0.sqlite`. This is the PDG's own database file, data release 2026-05-30 13:41:24 PDT, and the source of the frozen extraction `III-pat\neutrinos.md`. Its sha256 c82dab0c0a7c5264… matches `III-pat\MANIFEST.txt`. | – | c82dab0c0a7c5264 |

There are identical copies of L-MU, L-TAU, L-Z and SUM-L, with equal sha256, in `LEAN\patterns_codex\` and `...\patterns_codex2\` (same subpaths). No listing PDF is in `LEAN\patterns\evidence\`: it holds only `_fetched\` primary papers on other subjects. Before today, the theory repository held no PDF at all. **S067 and S007 were never only in the frozen extraction.** SUM-L, on file since 30 November, prints their summary values, and DB, also on file, holds every measurement. The two full listings were not on file, and they are now under `DATA-2_work\sources\`.

**How the PDFs were read.**
- Tool and folders: xpdf `pdftotext` 4.06, run from the scratchpad, never from a source folder. Python was run as `python -I -B -X utf8`.
- `-layout` and `-raw`: these text modes shift the comment and document-ID columns against the values, as the specs say. In L-MU, for example, "Surface µ+ at PSI" lands on the "OUR AVERAGE" row.
- `-simple2` and `-table`: these modes keep each row whole (value, document ID, technique, charge sign, comment). Every pairing taken from them below was checked against DB's own pairing of each measurement with its reference. All of them agree. No row of the muon or tau tables is shifted once it is read this way.
- Bold text: bold is drawn as an overprint, so `-simple2` repeats every glyph; `DATA-2_work\text\*.clean.txt` collapses the repeats.
- Overbars: every text mode drops them (ν̄, p̄, Λ̄). Wherever a bar matters, DB's mode descriptions supply it, and that is said at the line.
- Limit: no page images were seen. `pdftoppm` is not installed, so the Read tool cannot render pages. "On the PDF" here means the PDF's text layer read row by row, with DB as a second reading.

Abbreviations: "used" means above the listing's "We do not use the following data…" line (DB flag A and/or F). "DB" digits are DB's numeric fields. Pages are PDF pages, and they equal the printed "Page n" footer.

## 1. Muon (`particle-muon` a1): every muon line, read again on L-MU

| # | Quantity (listing's words) | Value | Uncertainties | Unit | Document ID (listing) | Source, page | Replaces spec line | Spec now | Difference |
|---|---|---|---|---|---|---|---|---|---|
| M1 | "µ MASS", the bold row | 105.6583755 | ± 0.0000023 | MeV | MOHR 25 (RVUE, "2022 CODATA value"), RMP 97 025002 | L-MU p1; DB S004M 105.6583755 ± 2.3e-06 | 3.4 (I) | 105.6583755 ± 0.0000023 MeV, MOHR 25 | same |
| M2 | "µ MASS (atomic mass units u)", bold | 0.1134289257 | ± 0.0000000025 | u | MOHR 25 | L-MU p1 | 3.4 (I) | same digits | same |
| M3 | conversion, block note | 1 u = 931.494 103 72 | (29) in the last digits | MeV/c² | "2022 CODATA value, MOHR 25" | L-MU p1 | 3.4 (I) | 931.494 103 72(29) MeV | same (the listing writes MeV/c²) |
| M4 | "µ MEAN LIFE τ", OUR AVERAGE | 2.1969811 | ± 0.0000022 | 10⁻⁶ s | OUR AVERAGE of 8 used rows | L-MU p2; DB S004T 2.196981148893498 × 10⁻⁶ s ± 2.196152998470871 × 10⁻¹² s | 3.8 (census cell S004T) | same, with the DB digits | same |
| M5 | mean life, used row | 2.1969803 | ± 0.0000021 (stat.) ± 0.0000007 (syst.) | 10⁻⁶ s | TISHCHENKO 13 (CNTR, CHG +, comment "Surface µ+ at PSI"), PR D87 052003. Note 1: "TISHCHENKO 13 uses 1.6 × 10¹² µ+ events and supersedes WEBBER 11." | L-MU p2 | 3.8 (TM-10 anchor) | same | same. The comment is "Surface µ+ at PSI" (in `-layout` text it sits one row up, on the average row) |
| M6 | mean life, not used | 2.1969803 | ± 0.0000022 | 10⁻⁶ s | WEBBER 11 (CNTR, +, "Surface µ+ at PSI") | L-MU p2 | 3.8 | same | same |
| M7 | mean life, used, **negative muon** | 2.197025 | ± 0.000155 | 10⁻⁶ s | BARDIN 84 (CNTR, CHG **−**) | L-MU p2; DB flags A, F, charge "−" | 3.8 ("as the extracted text aligns it") and H4 | 2.197025 ± 0.000155 μs, in the average | **confirmed**: the "−" sign and the use in OUR AVERAGE both belong to this row |
| M8 | the other used rows (all CHG +) | 2.197083; 2.197013; 2.197078; 2.19695; 2.19711; 2.1973 | ± 0.000032 ± 0.000015; ± 0.000021 ± 0.000011; ± 0.000073; ± 0.00006; ± 0.00008; ± 0.0003 | 10⁻⁶ s | BARCZYK 08 ("Muons from π+ decay at rest"); CHITWOOD 07 ("Surface µ+ at PSI"); BARDIN 84; GIOVANETTI 84; BALANDIN 74; DUCLOS 73 | L-MU p2 | 3.8 | not listed | information: OUR AVERAGE takes 8 rows, 7 μ⁺ and 1 μ⁻ |
| M9 | "τµ+/τµ− MEAN LIFE RATIO", bold | 1.000024 | ± 0.000078 | – | BARDIN 84 (CNTR); block note "A test of CPT invariance." | L-MU p2; DB summary display "1.00002 ± 0.00008" | 3.10 | 1.000024 ± 0.000078 | same |
| M10 | same block, not used | 1.0008; 1.000 | ± 0.0010; ± 0.001 | – | BAILEY 79 (CNTR, "Storage ring"); MEYER 63 (CNTR, "Mean life µ+/µ−") | L-MU p2 | 3.9 | BAILEY 79 1.0008 ± 0.0010 | same |
| M11 | "(τµ+ − τµ−)/τaverage", OUR EVALUATION | (2 ± 8) × 10⁻⁵ | as printed | – | OUR EVALUATION ("Calculated from the mean-life ratio, above.") | L-MU p2; DB 2.399971200347996 × 10⁻⁵ ± 7.799812803369546 × 10⁻⁵ | 3.10 | (2 ± 8) × 10⁻⁵ | same as printed; DB digits added |
| M12 | "µ/p MAGNETIC MOMENT RATIO", bold | 3.183345142 | ± 0.000000071 | – | TIESINGA 21 (RVUE, "2018 CODATA value"); MOHR 16 prints the same digits, not used | L-MU p2; DB summary display "3.18334514 ± 0.00000007", numeric 3.183345142 ± 7.1e-08 | 3.6 (λ) | same, with the DB rounding noted | same. This block prints no 2022 CODATA (MOHR 25) row |
| M13 | "(gµ−2)/2", bold (the one used row) | 11659207.15 | ± 1.45 | 10⁻¹⁰ | AGUILLARD 25 (MUG2, CHG ±, "Combined FNAL and BNL values"), PRL 135 101802. Note 1: "AGUILLARD 25 combined their value with the previous independent BNL measurement of BENNETT 06." | L-MU p3, note p4; DB S004MM 0.001165920715 ± 1.45e-10 (display "(11.6592072 ± 0.0000015)E6") | 3.6 | same | same |
| M14 | same block, not used | 11659207.05 | ± 1.48 | 10⁻¹⁰ | AGUILLARD 25 (MUG2, **+**, "Storage ring"), note 2 | L-MU p3, note p4 | 3.6 | same | same |
| M15 | note 2, verbatim | "AGUILLARD 25 quote the combined value from all RUNS 1–6 (at 127 ppm precision). For the 2020–2023 data (Runs 4, 5, 6) alone AGUILLARD 25 measure a value of (11659207.10 ± 1.62) × 10−10 (at precision of 139 ppb)." | 11659207.10 ± 1.62 | 10⁻¹⁰ | AGUILLARD 25 | L-MU p4 | 3.6 and a1 ("127 ppm") | Runs 4–6 value 11659207.10 ± 1.62 | **DIFF (in the listing itself):** "127 ppm" is printed. Exact arithmetic on the printed digits (`DATA-2_work\checks_output.txt`): 1.48/11659207.05 = 126.938306666404… × 10⁻⁹ (127 ppb), and 1.62/11659207.10 = 138.945983728173… × 10⁻⁹ (139 ppb). DB gives AGUILLARD 2025's title as "…to 127 ppb". "ppm" disagrees with the printed numbers by 10³. The values are unaffected |
| M16 | same block, not used | 11659208.0 | ± 5.4 ± 3.3 | 10⁻¹⁰ | BENNETT 06 (MUG2, ±, "Average µ+ and µ−") | L-MU p3 | 3.6 | same | same |
| M17 | ABI 21 note 5 (comparison only) | 11659181.0 | ± 4.3 | 10⁻¹⁰ | AOYAMA 20, "standard model value"; the note adds "has a significance of 4.2 σ" | L-MU p4 | E3 | same | same |
| M18 | BAILEY 79 anomaly rows, not used | 11659100; 11659360; 11659230 | ± 110; ± 120; ± 85 | 10⁻¹⁰ | BAILEY 79 (CNTR; +, −, ±; "Storage ring"). Note 6: "BAILEY 79 values recalculated by HUGHES 99 using the COHEN 87 µ/p magnetic moment." | L-MU p3–4 | – | not carried | information |
| M19 | "(gµ+ − gµ−)/gaverage", bold | −0.11 | ± 0.12 | 10⁻⁸ | BENNETT 04 (MUG2); not used: BAILEY 79 −2.6 ± 1.6 | L-MU p4 | 3.10 | same | same |
| M20 | "µ ELECTRIC DIPOLE MOMENT (d)", bold | < 1.8, CL 95 % | – | 10⁻¹⁹ e cm | BENNETT 09 (MUG2, ±, "Storage ring"). Note 1: "This is the combination of the two BENNETT 09 measurements quoted here separately for µ+ and µ−. The result is also presented as a measurement of (0.0 ± 0.9) × 10−19 e cm." | L-MU p4 | 3.6 | < 1.8 × 10⁻¹⁹ e cm at 95 % | same; the measured form (0.0 ± 0.9) × 10⁻¹⁹ e cm is added |
| M21 | "MUON-ELECTRON CHARGE RATIO ANOMALY qµ+/qe− + 1", bold | (1.1 ± 2.1) × 10⁻⁹ | as printed | – | MEYER 00 (CNTR, +, "1s–2s muonium interval"). Note: "MEYER 00 measure the 1s–2s muonium interval, and then interpret the result in terms of muon-electron charge ratio qµ+/qe−." | L-MU p5 | 3.2 (S004MEC) | same | same |
| M22 | "µ− DECAY MODES", summary list ("µ+ modes are charge conjugates of the modes below.") | Γ1 e⁻ν̄_eν_μ ≈ 100 %; Γ2 e⁻ν̄_eν_μγ [a] (6.0 ± 0.5) × 10⁻⁸; Γ3 e⁻ν̄_eν_μe⁺e⁻ [b] (3.4 ± 0.4) × 10⁻⁵ | as printed | – | summary | L-MU p5 (bars from DB S004.1, .2, .7) | 3.2, 3.8 | "≈ 100%"; "~100E-2 [V]" | same |
| M23 | "Γ(e− ν̄e νµ γ)/Γtotal", bold | (6.03 ± 0.14 ± 0.53) × 10⁻⁸ | ± 0.14 (stat.) ± 0.53 (syst.) | – | **BALDINI 16A** (SPEC, EVTS 13k, "γ KE > 40 MeV"), EPJ C76 108. Note: "BALDINI 16 measurement refers to µ+ → e+ ν ν γ decay and requires energy of e+ > 45 MeV and energy γ > 40 MeV." | L-MU p5; DB doc ID "BALDINI 2016A" | 3.8 | "(BALDINI 16, μ⁺, …)" | **DIFF:** the document ID is BALDINI 16A. BALDINI 16 is EPJ C76 434, the e⁻γ limit; the note itself writes "BALDINI 16" |
| M24 | "Γ(e− ν̄e νµ e+ e−)/Γtotal", bold | 3.4 | ± 0.2 (stat.) ± 0.3 (syst.) | 10⁻⁵ | BERTL 85 (SPEC, +, EVTS 7443, "SINDRUM"). Note 1: "BERTL 85 has transverse momentum cut pT > 17 MeV/c. Systematic error was increased by us." | L-MU p5–6 | 3.8 | (3.4 ± 0.2 ± 0.3) × 10⁻⁵, p_T > 17 MeV/c | **DIFF (label):** the ± 0.3 is the listing's increased systematic, not BERTL 85's own; carry the note |
| M25 | "ρ PARAMETER", OUR AVERAGE | 0.74979 | ± 0.00026 | – | BAYES 11 0.74977 ± 0.00012 ± 0.00023; DERENZO 69 0.7518 ± 0.0026 | L-MU p9; DB 0.7497900106923675 ± 0.0002581406425417332 | 3.7 | 0.74979 ± 0.00026 | same; DB digits added |
| M26 | "η PARAMETER", OUR AVERAGE | 0.057 | ± 0.034 | – | DANNEBERG 05, BURKARD 85B, DERENZO 69 | L-MU p10; DB 0.05662789417316096 ± 0.03374424067714395 | 3.7 | 0.057 ± 0.034 | same; DB digits added |
| M27 | "δ PARAMETER", OUR AVERAGE | 0.75047 | ± 0.00034 | – | BAYES 11 0.75049 ± 0.00021 ± 0.00027; BALKE 88 0.7486 ± 0.0026 ± 0.0028 | L-MU p10; DB 0.7504749745192635 ± 0.0003406902569673786 | 3.7 | 0.75047 ± 0.00034 | same; DB digits added |
| M28 | "(ξ PARAMETER)×(µ LONGITUDINAL POLARIZATION)", OUR AVERAGE | 1.0009 | +0.0016 −0.0007 | – | BUENO 11 1.00084 ± 0.00029 +0.00165 −0.00063; BELTRAMI 87 1.0027 ± 0.0079 ± 0.0030 | L-MU p10; DB 1.000865244374813 +0.001643309060077973 −0.0006912176073794817 | 3.7 | 1.0009 +0.0016 −0.0007 | same; DB digits added |
| M29 | header | J = 1/2 | – | – | no reference printed for J | L-MU p1 | 3.3 | "J=1/2 printed in header only" | same |

**M30. The modes labelled with lepton family number, read on L-MU** (`particle-muon` 3.8: "a1 reads their rows at the PDF"). All are used limits at CL 90 %. The laws named in the block heads are IMPORT.

| Row | Mode or ratio | Limit | Document ID (comment) | Page |
|---|---|---|---|---|
| Γ4 | e⁻ν_eν̄_μ (LF) [c] | < 1.2 % (listing row: < 0.012) | FREEDMAN 93 ("ν oscillation search"). Block note: "Forbidden by the additive conservation law for lepton family number. A multiplicative law predicts this branching ratio to be 1/2." | p5–6 |
| Γ5 | e⁻γ (LF) | < 1.5 × 10⁻¹³ | AFANACIEV 25A (SPEC, +, "MEG II at PSI") | p6 |
| Γ6 | e⁻e⁺e⁻ (LF) | < 1.0 × 10⁻¹² | BELLGARDT 88 (SINDRUM); note "These experiments assume a constant matrix element." | p7 |
| Γ7 | e⁻2γ (LF) | < 7.2 × 10⁻¹¹ | BOLTON 88 (CBOX, LAMPF) | p7 |
| conv. | σ(µ⁻³²S → e⁻³²S)/σ(µ⁻³²S → ν_µ³²P*) | < 7 × 10⁻¹¹ | BADERT... 80 (STRC, SIN) | p7 |
| conv. | σ(µ⁻Ti → e⁻Ti)/σ(µ⁻Ti → capture) | < 4.3 × 10⁻¹² | DOHMEN 93 (SINDRUM II); note: assumes the nucleus is left in its ground state | p7 |
| conv. | σ(µ⁻Pb → e⁻Pb)/σ(µ⁻Pb → capture) | < 4.6 × 10⁻¹¹ | HONECKER 96 (SINDRUM II) | p8 |
| conv. | σ(µ⁻Au → e⁻Au)/σ(µ⁻Au → capture) | < 7 × 10⁻¹³ | BERTL 06 (SPEC, −, SINDRUM II) | p8 |
| conv. | σ(µ⁻Cu → e⁻Cu)/σ(µ⁻Cu → capture) | < 1.6 × 10⁻⁸ (not used) | BRYMAN 72 | p7 |
| e⁺ conv. | σ(µ⁻³²S → e⁺³²Si*)/σ(µ⁻³²S → ν_µ³²P*) | < 9 × 10⁻¹⁰ | BADERT... 80; block note "Forbidden by total lepton number conservation." | p8 |
| e⁺ conv. | σ(µ⁻¹²⁷I → e⁺¹²⁷Sb*)/σ(µ⁻¹²⁷I → anything) | < 3 × 10⁻¹⁰ | ABELA 80 (radiochemical) | p8 |
| e⁺ conv. | σ(µ⁻Ti → e⁺Ca)/σ(µ⁻Ti → capture) | < 3.6 × 10⁻¹¹ | KAULARD 98 (SPEC, −); note 1: assumes a giant-resonance excitation of the daughter | p8 |
| e⁺ conv. | σ(µ⁻Cu → e⁺Co)/σ(µ⁻Cu → ν_µ Ni) | < 2.6 × 10⁻⁸ (not used) | BRYMAN 72 | p8 |
| M→M̄ | R_g = G_C/G_F | < 0.0030 | WILLMANN 99 (SPEC, +); note 1: "quote both probability P_MM < 8.3 × 10−11 at 90%CL in a 0.1 T field and R_g = G_C/G_F". The block assumes an effective Lagrangian (IMPORT) | p9 |

## 2. Tau (`particle-tau` a1): every tau line, read again on L-TAU (and L-Z for S044CTT and CTN)

| # | Quantity | Value | Uncertainties | Unit | Document ID | Source, page | Replaces spec line | Spec now | Difference |
|---|---|---|---|---|---|---|---|---|---|
| T1 | header text, verbatim | "τ discovery paper was PERL 75. e+ e− → τ+ τ− cross-section threshold behavior and magnitude are consistent with pointlike spin-1/2 Dirac particle. BRANDELIK 78 ruled out pointlike spin-0 or spin-1 particle. FELDMAN 78 ruled out J = 3/2. KIRKBY 79 also ruled out J=integer, J = 3/2." | – | – | PERL 75, BRANDELIK 78, FELDMAN 78, KIRKBY 79 | L-TAU p1 | 3.3 | quotes FELDMAN 78 and KIRKBY 79 only | **DIFF:** BRANDELIK 78's sentence is also printed. It belongs with a2's sources not reached |
| T2 | "τ MASS", OUR AVERAGE | 1776.93 | ± 0.09 | MeV | OUR AVERAGE of **10** used rows (13 on the node) | L-TAU p1; DB S035M 1776.93246513409 +0.08491495391323055 −0.08758019173411406 | 3.4 | same; "13 readings on the node" | same (13 on the node, of which 10 are used) |
| T3 | used rows, in printed order | ADACHI 23C 1777.09 ± 0.08 ± 0.11 (EVTS 175M, BEL2, "190 fb−1, Ecm = 10.6 GeV", note 1); ANASHIN 23A 1776.69 +0.17 −0.19 ± 0.15 (KEDR, "(6.7+8.5) pb−1, Ecm = 3.54–3.78 GeV", note 2); ABLIKIM 14D 1776.91 ± 0.12 +0.10 −0.13 (EVTS 1171, BES3, "23.3 pb−1, Ecm = 3.54–3.60 GeV", note 3); AUBERT 09AK 1776.68 ± 0.12 ± 0.41 (682k, BABR, "423 fb−1, Ecm=10.6 GeV", note 1); BELOUS 07 1776.61 ± 0.13 ± 0.35 (BELL, "414 fb−1 Ecm=10.6 GeV", note 1); ABBIENDI 00A 1775.1 ± 1.6 ± 1.0 (13.3k, OPAL, note 4); **ANASTASSOV 97 1778.2 ± 0.8 ± 1.2** (CLEO, "Ecm = 10.6 GeV", no note); BAI 96 1776.96 +0.18 −0.21 +0.25 −0.17 (EVTS 65, BES, "Ecm = 3.54–3.57 GeV", note 5); ALBRECHT 92M 1776.3 ± 2.4 ± 1.4 (11k, ARG, "Ecm = 9.4–10.6 GeV", note 6); **BACINO 78B 1783 +3 −4** (EVTS 692, DLCO, "Ecm = 3.1–7.4 GeV", note 7) | each first ± is stat., second syst. (DB fields) | MeV | as listed | L-TAU p1; DB pairs identical | 3.4 | names 8 rows in "two kinds" | **DIFF:** two used rows are not named. BACINO 78B's note 7 reads: "BACINO 78B value comes from e± X∓ threshold. Published mass 1782 MeV increased by 1 MeV using the high precision ψ(2S) mass measurement of ZHOLENTZ 80 to eliminate the absolute SPEAR energy calibration uncertainty." That is a fourth threshold reading, with a recalibration (IMPORT). ANASTASSOV 97 has no note saying its kind. The spec's pairing of every named row is **confirmed**; the shift it reports is in `-layout` and `-raw` only |
| T4 | notes on the rows | note 1: "ADACHI 23C, AUBERT 09AK and BELOUS 07 ﬁt τ pseudomass spectrum in τ → π π+ π− ντ decays. Result assumes mντ = 0."; note 3: "ABLIKIM 14D ﬁt σ(e+ e− → τ+ τ−) at diﬀerent energies near threshold."; note 4: ABBIENDI 00A pseudomass in τ → π± ≤ 2π⁰ν_τ and τ → π±π⁺π⁻ ≤ 1π⁰ν_τ, "Result assumes mντ = 0."; note 5: BAI 96 threshold; note 6: ALBRECHT 92M pseudomass in τ⁻ → 2π⁻π⁺ν_τ, "assumes mντ = 0." | – | – | – | L-TAU p1–2 | 3.4 | as spec | same |
| T5 | "(mτ+ − mτ−)/maverage" | < 2.8 × 10⁻⁴ CL 90 (used); < 5.5 × 10⁻⁴ CL 90 (not used), with note 1 "(mτ+ − mτ−)/maverage = (− 3.4 ± 1.3 ± 0.3) × 10−4"; < 3.0 × 10⁻³ CL 90 (not used) | as printed | – | BELOUS 07; AUBERT 09AK; ABBIENDI 00A | L-TAU p2 | 3.12 | same | same. Exact: 3.4 > 2 × (1.3 + 0.3) = 16/5 |
| T6 | "τ MEAN LIFE", OUR AVERAGE | 290.3 | ± 0.5 | 10⁻¹⁵ s | OUR AVERAGE of 6 used rows (19 on the node) | L-TAU p2; DB 2.902908481725749 × 10⁻¹³ s ± 5.252136673846729 × 10⁻¹⁶ s | 3.8 | same | same |
| T7 | used rows | BELOUS 14 290.17 ± 0.53 ± 0.33 (EVTS 1.1M, BELL, "711 fb−1 Ecm=10.6 GeV"); ABDALLAH 04T 290.9 ± 1.4 ± 1.0 (DLPH, "1991-1995 LEP runs"); ACCIARRI 00B 293.2 ± 2.0 ± 1.5 (L3, "1991–1995 LEP runs"); BARATE 97R 290.1 ± 1.5 ± 1.1 (ALEP, "1989–1994 LEP runs"); ALEXANDER 96E 289.2 ± 1.7 ± 1.2 (OPAL, "1990–1994 LEP runs"); BALEST 96 289.0 ± 2.8 ± 4.0 (57.4k, CLEO, "Ecm= 10.6 GeV") | stat., syst. | 10⁻¹⁵ s | as listed | L-TAU p2 | 3.8 | same six | same. In wording, "(LEP runs)" covers ALEXANDER 96E too; BALEST 96 is at 10.6 GeV |
| T8 | "(ττ+ − ττ−)/τaverage" | < 7.0 × 10⁻³, CL 90 | – | – | BELOUS 14; note: "BELOUS 14 quote limit on the absolute value of the relative lifetime diﬀerence." | L-TAU p2 | 3.12 | same | same |
| T9 | "(gτ−2)/2", bold | −0.0024 to 0.0047, CL 95 | – | – | AAD 25BB (ATLS, "140 fb−1, Ecm pp = 13 TeV"). Note 1: "AAD 25BB limits are obtained by comparing the inclusive τ+τ− ﬁducial cross-section in p p collisions as a function of visible invariant mass at large masses to the Standard Model prediction." Block line: "For a theoretical calculation [(gτ −2)/2 = 117 721(5) × 10−8], see EIDELMAN 07." | L-TAU p3 | 3.6 | same | same |
| T10 | "Re(dτ)", "Im(dτ)", bold | −0.185 to 0.061; −0.103 to 0.023, CL 95 | – | 10⁻¹⁶ e cm | INAMI 22 (BELL). Notes add the measured values: "Re(dτ) = (− 0.62 ± 0.63) × 10−17 ecm" and "Im(dτ) = (− 0.40 ± 0.32) × 10−17 ecm", from "833 fb−1" | L-TAU p4–5 | 3.6 | the two intervals | same; the measured forms are added |
| T11 | decay constants as the listing names them, OUR FIT (OUR AVERAGE) | ρ(e or µ) 0.745 ± 0.008 (0.749 ± 0.008); ξ(e or µ) 0.985 ± 0.030 (0.981 ± 0.031); η(e or µ) 0.013 ± 0.020 (0.015 ± 0.021); (δξ)(e or µ) 0.746 ± 0.021 (0.744 ± 0.022); ξ(π) 0.993 ± 0.022 (0.994 ± 0.023); ξ(all hadronic modes) 0.995 ± 0.007 (0.997 ± 0.007) | as printed | – | OUR FIT | L-TAU p83–89; DB S035RHO, XI, ETA, DXI, XPI, XAL | 3.7 | the OUR FIT values | same |
| T12 | η note 3, verbatim | "ACKERSTAFF 99D result is dominated by a constraint on η from the OPAL measurements of the τ lifetime and B(τ− → µ− ν̄µ ντ) assuming lepton universality for the total coupling strength." (row: 0.027 ± 0.055 ± 0.005, 46k) | – | – | ACKERSTAFF 99D | L-TAU p87 | 3.7 | same | same |
| T13 | branching fractions, OUR FIT (Produced by HFLAV) | e⁻ν̄_eν_τ 17.85 ± 0.04; μ⁻ν̄_μν_τ 17.37 ± 0.04; π⁻ν_τ 10.82 ± 0.05; K⁻ν_τ 0.697 ± 0.010; π⁻π⁰ν_τ 25.49 ± 0.09; π⁻π⁺π⁻ν_τ 9.31 ± 0.05; "1-prong" 85.24 ± 0.06 | as printed | % | OUR FIT | L-TAU p20, p19, p25, p25, p27, p42, p17 (summary list p6–8). DB: 0.1784677289 ± 0.0003680678929; 0.1736568957 ± 0.0003552621718; 0.1081512536 ± 0.0005120351249; 0.00696539233 ± 0.00009598156738; 0.2549309362 ± 0.0008932430891; 0.09305919166 ± 0.0005129994559; 0.8523630666 ± 0.0006170926312 | 3.8 | the same printed values | same, with DB digits added. **DIFF (content):** the π⁻π⁺π⁻ν_τ row has no measurement of its own. It is printed as "Γ67/Γ = (0.34598Γ36+Γ70+0.0153Γ178)/Γ", so it contains 0.34598 × Γ(π⁻K̄⁰ν_τ) (the K⁰_S → π⁺π⁻ share) and 0.0153 × Γ(π⁻ων_τ). The node without K⁰, Γ68 "(ex.K0)", is 9.02 ± 0.05 % (DB 0.09015833202 ± 0.0005119491116). This matters for 3.10's strange-transfer tally |
| T14 | Γ112 e⁻e⁻e⁺ν̄_eν_τ | summary (2.8 ± 1.5) × 10⁻⁵; the one measurement 2.8 ± 1.4 ± 0.4 | stat., syst. | 10⁻⁵ | ALAM 96 (CLEO, **EVTS 5**, "Ecm = 10.6 GeV") | L-TAU p9 (summary), p53 (row) | 3.2, H3 | "(2.8+-1.5)E-5 [D]" | same; added: the census's τ⁻ charge cell rests on a 5-event row |
| T15 | "CTT" (L-Z, "TRANSVERSE SPIN CORRELATIONS IN Z → τ+ τ−") | 1.01 ± 0.12 OUR AVERAGE; rows ABREU 97G 0.87 ± 0.20 +0.10 −0.12 (9.1k, DLPH, Ecm = 91.2 GeV) and BARATE 97D 1.06 ± 0.13 ± 0.05 (120k, ALEP) | as printed | – | OUR AVERAGE | L-Z p47; DB S044CTT 1.00749730185171 +0.1182241313986141 −0.1195837405449003 | 3.3 | 1.01 ± 0.12, OUR AVERAGE | same |
| T16 | "CTN" | **0.08 ± 0.13 ± 0.04**, one row (bold), **no OUR AVERAGE line printed** | stat., syst. | – | BARATE 97D (120k, ALEP, Ecm = 91.2 GeV). Note 1: combined with "Pτ = − 0.140 ± 0.007" to give "tan(Φg_V τ − Φg_A τ) = − 0.57 ± 0.97" | L-Z p47; DB summary "0.08 ± 0.14" (0.08 ± 0.1360147050873544, type AC) | 3.3 | "0.08 ± 0.14, OUR AVERAGE" | **DIFF:** the PDF prints one measurement with ± 0.13 (stat.) ± 0.04 (syst.). The ± 0.14 is DB's quadrature display |
| T17 | J sources | Bacino et al. (DELCO), PRL 41, 13 (1978), on file as `census-ed3\raw\S035_delco_bacino1978_SLAC-PUB-2113.pdf` (preprint), read by the census; DB lists it as BACINO 78B, the same paper as T3's rest-energy row | – | – | – | census-ed5 CEN-0013 | 3.3 | as spec | same; note that the same 692 events give T3's 1783 MeV row |

**T18. The modes violating lepton family number (LF), lepton number (L) or baryon number (B), read on L-TAU pp. 11–13 and checked against DB S035 modes 186–252** (`particle-tau` 3.10: "a1 reads them on the PDF"). Every limit is at CL 90 %, and no row carries a measurement. The text layer drops the bars: p̄ and Λ̄ below are DB's, and Γ223 and Γ224, scrambled in the text layer, are DB's pairing. The law labels are IMPORT.

| Γ | Mode, limit | Γ | Mode, limit | Γ | Mode, limit |
|---|---|---|---|---|---|
| 186 | e⁻γ < 3.3 × 10⁻⁸ | 187 | e⁻γγ < 2.5 × 10⁻⁴ | 188 | μ⁻γ < 4.2 × 10⁻⁸ |
| 189 | μ⁻γγ < 5.8 × 10⁻⁴ | 190 | e⁻π⁰ < 8.0 × 10⁻⁸ | 191 | μ⁻π⁰ < 1.1 × 10⁻⁷ |
| 192 | e⁻K⁰_S < 8 × 10⁻⁹ | 193 | μ⁻K⁰_S < 1.2 × 10⁻⁸ | 194 | e⁻η < 9.2 × 10⁻⁸ |
| 195 | μ⁻η < 6.5 × 10⁻⁸ | 196 | e⁻ρ⁰ < 2.2 × 10⁻⁸ | 197 | μ⁻ρ⁰ < 1.7 × 10⁻⁸ |
| 198 | e⁻ω < 2.4 × 10⁻⁸ | 199 | μ⁻ω < 3.9 × 10⁻⁸ | 200 | e⁻K*(892)⁰ < 1.9 × 10⁻⁸ |
| 201 | μ⁻K*(892)⁰ < 2.9 × 10⁻⁸ | 202 | e⁻K̄*(892)⁰ < 1.7 × 10⁻⁸ | 203 | μ⁻K̄*(892)⁰ < 4.3 × 10⁻⁸ |
| 204 | e⁻η′(958) < 1.6 × 10⁻⁷ | 205 | μ⁻η′(958) < 1.3 × 10⁻⁷ | 206 | e⁻f₀(980) → e⁻π⁺π⁻ < 3.2 × 10⁻⁸ |
| 207 | μ⁻f₀(980) → μ⁻π⁺π⁻ < 3.4 × 10⁻⁸ | 208 | e⁻φ < 2.0 × 10⁻⁸ | 209 | μ⁻φ < 2.3 × 10⁻⁸ |
| 210 | e⁻e⁺e⁻ < 2.5 × 10⁻⁸ | 211 | e⁻μ⁺μ⁻ < 2.4 × 10⁻⁸ | 212 | e⁺μ⁻μ⁻ < 1.3 × 10⁻⁸ |
| 213 | μ⁻e⁺e⁻ < 1.6 × 10⁻⁸ | 214 | μ⁺e⁻e⁻ < 1.5 × 10⁻⁸ | 215 | μ⁻μ⁺μ⁻ < 1.9 × 10⁻⁸ |
| 216 | e⁻π⁺π⁻ < 2.3 × 10⁻⁸ | 217 | e⁺π⁻π⁻ (L) < 2.0 × 10⁻⁸ | 218 | μ⁻π⁺π⁻ < 2.1 × 10⁻⁸ |
| 219 | μ⁺π⁻π⁻ (L) < 3.9 × 10⁻⁸ | 220 | e⁻π⁺K⁻ < 3.7 × 10⁻⁸ | 221 | e⁻π⁻K⁺ < 3.1 × 10⁻⁸ |
| 222 | e⁺π⁻K⁻ (L) < 3.2 × 10⁻⁸ | 223 | e⁻K⁰_SK⁰_S < 7.1 × 10⁻⁸ | 224 | e⁻K⁺K⁻ < 3.4 × 10⁻⁸ |
| 225 | e⁺K⁻K⁻ (L) < 3.3 × 10⁻⁸ | 226 | μ⁻π⁺K⁻ < 8.6 × 10⁻⁸ | 227 | μ⁻π⁻K⁺ < 4.5 × 10⁻⁸ |
| 228 | μ⁺π⁻K⁻ (L) < 4.8 × 10⁻⁸ | 229 | μ⁻K⁰_SK⁰_S < 8.0 × 10⁻⁸ | 230 | μ⁻K⁺K⁻ < 4.4 × 10⁻⁸ |
| 231 | μ⁺K⁻K⁻ (L) < 4.7 × 10⁻⁸ | 232 | e⁻π⁰π⁰ < 6.5 × 10⁻⁶ | 233 | μ⁻π⁰π⁰ < 1.4 × 10⁻⁵ |
| 234 | e⁻ηη < 3.5 × 10⁻⁵ | 235 | μ⁻ηη < 6.0 × 10⁻⁵ | 236 | e⁻π⁰η < 2.4 × 10⁻⁵ |
| 237 | μ⁻π⁰η < 2.2 × 10⁻⁵ | 238 | p e⁻e⁻ (L,B) < 3.0 × 10⁻⁸ | 239 | p̄ e⁺e⁻ (L,B) < 3.0 × 10⁻⁸ |
| 240 | p̄ e⁺μ⁻ (L,B) < 2.0 × 10⁻⁸ | 241 | p̄ e⁻μ⁺ (L,B) < 1.8 × 10⁻⁸ | 242 | p μ⁻μ⁻ (L,B) < 4.0 × 10⁻⁸ |
| 243 | p̄ μ⁺μ⁻ (L,B) < 1.8 × 10⁻⁸ | 244 | p̄ γ (L,B) < 3.5 × 10⁻⁶ | 245 | p̄ π⁰ (L,B) < 1.5 × 10⁻⁵ |
| 246 | p̄ 2π⁰ (L,B) < 3.3 × 10⁻⁵ | 247 | p̄ η (L,B) < 8.9 × 10⁻⁶ | 248 | p̄ π⁰η (L,B) < 2.7 × 10⁻⁵ |
| 249 | Λπ⁻ (L,B) < 4.7 × 10⁻⁸ | 250 | Λ̄π⁻ (L,B) < 4.3 × 10⁻⁸ | 251 | e⁻ light boson < 4.5 × 10⁻⁴ |
| 252 | μ⁻ light boson < 2.8 × 10⁻⁴ | | | | |

Rows not marked (L) or (L,B) are LF. Block note, p11: "L means lepton number violation (e.g. τ− → e+ π− π−). Following common usage, LF means lepton family violation and not lepton number violation (e.g. τ− → e− π+ π−). B means baryon number violation."

## 3. S067 (`particle-electron-neutrino` 3.6) and S007 (`particle-z` 3.6, H-4), read at source

Before today, the full listings were not on file. They are now fetched (L-NUMIX, L-NNT). SUM-L, on file all along, prints the summary values. DB, also on file, gives the same digits as the frozen extraction (checked for S007NE line by line).

| # | Quantity | Value | Uncertainties | Unit | Document ID | Source, page | Replaces spec line | Spec now | Difference |
|---|---|---|---|---|---|---|---|---|---|
| N1 | "Number of Light ν Types" | **2.9963** (listing); summary 2.996 | ± 0.0074 (listing); ± 0.007 (summary) | – | JANOT 20 (PL B803 135319), the bold row. Note 1: "JANOT 20 applies a correction to LEP-SLC 06 using an updated Bhabha cross section calculation. This result also includes a correction to account for correlated luminosity bias as presented in VOUTSINAS 20." Not used: VOUTSINAS 20 2.9918 ± 0.0081; LEP-SLC 06 2.9840 ± 0.0082 (RVUE); LEP 92 3.00 ± 0.05 (RVUE) | L-NNT p3; SUM-L p10 ("Standard Model ﬁts to LEP-SLC data"); DB 2.9963 ± 0.0074, type AC | `particle-z` 3.6; `particle-electron-neutrino` "For the series" | "2.996 ± 0.007 (AC; numeric 2.9963 ± 0.0074; 4 measurements, JANOT 2020 [AF])" | same digits. Label: the PDF prints **no "OUR AVERAGE" line**; the value is JANOT 20's single used row ("AC" is DB's type) |
| N2 | the reduction behind N1 (review text) | "(Γν/Γℓ)SM = 1.991±0.001, is used instead of (Γν)SM", with Nν = (Γinv/Γℓ)(Γℓ/Γν)SM. The text also prints "Nν = 2.984 ± 0.008" (LEP) and "Nν = 2.9963 ± 0.0074" | as printed | – | review by C.-J. Lin, D. Karlen (revised June 2020) | L-NNT p1 | `particle-z` 3.6 ("divide by one model species width … (IMPORT)") | the IMPORT, unnamed digits | added: the IMPORT's printed digits, 1.991 ± 0.001 |
| N3 | "Number of Light ν Types from Direct Measurement of Invisible Z Width", OUR AVERAGE | 2.92 | ± 0.05; "Error includes scale factor of 1.2." | – | 7 used of 10: ABDALLAH 05B 2.84 ± 0.10 ± 0.14 (√s = 180–209 GeV); ACHARD 04E 2.98 ± 0.05 ± 0.04 (1990-2000 LEP runs); HEISTER 03C 2.86 ± 0.09 (√s = 189–209 GeV); ABBIENDI,G 00D 2.69 ± 0.13 ± 0.11 (1998); ABREU 97J 2.89 ± 0.32 ± 0.19; AKERS 95C 3.23 ± 0.16 ± 0.10; BUSKULIC 93L 2.68 ± 0.20 ± 0.20. Not used: ABREU 00Z 2.84 ± 0.15 ± 0.14; ACCIARRI 99R 3.01 ± 0.08; ADAM 96C 3.1 ± 0.6 ± 0.1. Block note: "the invisible Z width is obtained from studies of single-photon events from the reaction e+ e− → ν ν̄ γ. All are obtained from LEP runs in the E cm range 88–209 GeV." | L-NNT p3–4; SUM-L p10 "(S = 1.2)"; DB 2.924311348253774 ± 0.05292751590865721, S = 1.163727 | same | same values, 10 measurements | same |
| N4 | sin²(θ₁₂) | 0.307 | ± 0.012 | – | ABE 24B (FIT, "KamLAND+global solar; 3ν"), the one used row | L-NUMIX p19; SUM-L p10 | `ν_e` 3.6 | 0.307 ± 0.012 (AC) | same |
| N5 | Δm²₂₁, OUR AVERAGE | 7.60 | ± 0.17 | 10⁻⁵ eV² | ABREU 25A 7.96 +0.48 −0.42 (SNO+); ALLEGA 25 8.85 +1.10 −1.33 (SNO+); ABE 24B 7.50 +0.19 −0.18 ("KamLAND + global solar; 3ν") | L-NUMIX p24; SUM-L p10; DB 7.596351811384622 × 10⁻⁵ +1.74479690711908 × 10⁻⁶ −1.642293112832004 × 10⁻⁶, S = 1.000296 | `ν_e` 3.6 (S067DM3) | same | same |
| N6 | Δm²₃₂, OUR FIT, normal | 2.445 | ± 0.023 | 10⁻³ eV² | OUR FIT ("Assuming normal ordering") | L-NUMIX p36; SUM-L p11; DB 0.002444797463431942 +2.290034882622281 × 10⁻⁵ −2.371320535729313 × 10⁻⁵ (S = 1.005552) | `ν_e` 3.6 (S067DM1) | same | same |
| N7 | Δm²₃₂, OUR FIT, inverted | −2.52 | ± 0.04; "Error includes scale factor of 1.3." | 10⁻³ eV² | OUR FIT ("Assuming inverted ordering") | L-NUMIX p36; SUM-L p11 "(S = 1.3)"; DB −0.002516509514471402 +4.004872544557284 × 10⁻⁵ −4.077315199205133 × 10⁻⁵, S = 1.259586 | `ν_e` 3.6 | value and DB digits, no S | **DIFF:** add the printed scale factor 1.3 (DB 1.259586) |
| N8 | sin²(θ₁₃), OUR AVERAGE | 2.17 | ± 0.07; "Error includes scale factor of 1.4." | 10⁻² | 5 used: JEON 25 2.36 +0.12 −0.11 ± 0.11 (RENO); ACERO 24 2.2 ± 0.5 (NOVA); AN 24A 2.128 ± 0.057 (DAYA); ABE 23F 2.80 +0.28 −0.65 (T2K); DE-KERRET 20 2.70 ± 0.37 (DCHZ) | L-NUMIX p45; SUM-L p11 "(S = 1.4)"; DB 0.02171230090328958 +0.0007443481550062476 −0.0007512936387519211, S = 1.430974 | `ν_e` 3.6 | "0.0217 ± 0.0007 (AC; …)" | **DIFF:** add the scale factor 1.4 (DB 1.430974) and the DB digits |
| N9 | δ, "CP violating phase", OUR AVERAGE | 1.21 | +0.19 −0.17; "Error includes scale factor of 1.2." | π rad | ABE 25B 1.31 +0.39 −0.15 (T2K); WESTER 24 1.44 +0.24 −0.40 (SKAM); ACERO 22 0.82 +0.27 −0.87 (NOVA). Block note: "Measurements of δ come from atmospheric and accelarator experiments looking at νe appearance." | L-NUMIX p52; SUM-L p11 "(S = 1.2)"; DB 1.207839732594692 +0.1942577937618826 −0.165276927784777, S = 1.192008 | `ν_e` 3.6 | "1.21 +0.19 −0.17 π rad (AC; …)" | **DIFF:** add the scale factor 1.2 (DB 1.192008) and the DB digits |
| N10 | "Day-Night Asymmetry (⁸B)", A = (φnight − φday)/φaverage | 2.86 | ± 0.85 (stat.) ± 0.32 (syst.) | 10⁻² | ABE 24B (SKAM, "SK combined; Based on φES"), the one used row | L-NUMIX p16; DB 0.0286 ± 0.009082400563727631 (display 2.9 ± 0.9) | `ν_e` 3.6 | "0.029 ± 0.009 (AC)" | **DIFF:** the source prints 2.86 ± 0.85 ± 0.32 (× 10⁻²); 0.029 ± 0.009 is DB's rounded display |
| N11 | CPT test Δm²₂₁ − Δm̄²₂₁ | < 1.1, CL 99.7 % | – | 10⁻⁴ eV² | DEGOUVEA 05 (FIT, "solar vs. reactor"); note: "obtained this bound at the 3σ CL from the KamLAND (ARAKI 05) and solar neutrino data." | L-NUMIX p62 | `ν_e` 3.6 (S067CPT) | same | same |
| N12 | CPT test Δm²₃₂ − Δm̄²₃₂ | −0.12 | +0.26 −0.24 | 10⁻³ eV² | ADAMSON 13B (MINS, "beam and atmosperic"); note 1: "ADAMSON 13B quotes this diﬀerence as a negative of our convention." Summary: (−0.12 ± 0.25) × 10⁻³ eV² | L-NUMIX p62; SUM-L p11; DB −0.00012 +0.00026 −0.00024 | `ν_e` 3.6 (S067CP2) | "(−1.2 ± 2.5) × 10⁻⁴ eV² (database …)" | same value (exact: −0.12 × 10⁻³ = −1.2 × 10⁻⁴). Add the printed asymmetric uncertainties and note 1's sign convention |
| N13 | sin²(θ₂₃), OUR FIT | 0.533 (normal); 0.523 (inverted) | ± 0.018; +0.031 −0.027 with "scale factor of 1.3" | – | OUR FIT | L-NUMIX p29; SUM-L p10; DB 0.5332766370629638 +0.01760725032280703 −0.01939162075479745; 0.5233553166548395 +0.03065884017046941 −0.02748916001038307, S = 1.300628 | – | not carried | information: the summary table prints it beside the values the spec carries |

## 4. The sources the census did not reach (`particle-muon` a2)

| Source | On file? | Reached today? | Exactly what is needed |
|---|---|---|---|
| Bailey et al. 1977, Nature 268, 301, doi:10.1038/268301a0. The DOI is on file in the Decay page and in DB, as BAILEY 1977B, "Measurements of Relativistic Time Dilatation for Positive and Negative Muons in a Circular Orbit". | No. Only the Decay page's transcription (64.419 ± 0.058 μs, 64.368 ± 0.029 μs, γ = 29.327) is on file, and it is not a source. | No. nature.com answered with a redirect to its sign-in service (idp.nature.com), which was not followed. | The paper's full text: the two stored-muon means and their uncertainties as printed, γ with the momentum, the magnetic setting B and the radius it is reduced from, the stopped-muon mean it is compared with, and how the decay-electron registrations were reduced to a mean. Related, also not on file: BAILEY 79, NP B150 1, doi:10.1016/0550-3213(79)90292-X ("Final Report on the CERN Muon Storage Ring … and a Direct Test of Relativistic Time Dilation"), the source of the listing's 1.0008 ± 0.0010 (M10). |
| Rossi and Hall 1941, doi:10.1103/PhysRev.59.223 (the DOI as the Decay page prints it) | No | Not tried. APS refused automated fetches today (AGUILLARD 25 below), and the census found APS 403 for the APS papers. Other APS pages were not retried. | The paper's full text: the coincidence rates at the two elevations, the absorber thicknesses and momentum ranges, and the printed mean "(2.4 ± 0.3) × 10⁻⁶ s at approximately 5 × 10⁸ eV/c" (the decay draft's register gives it unchecked), with its reduction. |
| Garwin, Lederman, Weinrich 1957, Phys. Rev. 105, 1415, doi:10.1103/PhysRev.105.1415 (the citation as census-ed5 `measured_sources.csv` gives it) | No. On file, and **not** substitutes: `census-ed3\raw\S004_garwin1962_physique_des_leptons_C61-09-14.pdf` (a 1961 conference review, not the 1957 paper), and S004_iurato and S004_roberts (secondary histories). | Not tried, as above (APS). The census notes "APS 403". | The paper's full text: the positron-asymmetry readings against precession angle, the reduction to the muon's moment, and any statement on J with its premises. |
| Hughes, McColm, Ziock, Prepost 1960, Phys. Rev. Lett. 5, 63, doi:10.1103/PhysRevLett.5.63 (as census-ed5 gives it) | No | Not tried, as above (APS). | The paper's full text: the muonium precession readings and the step from them to the muon's J. |
| AGUILLARD 25, Phys. Rev. Lett. 135, 101802, doi:10.1103/7clf-sm2v (DB title: "Measurement of the Positive Muon Anomalous Magnetic Moment to 127 ppb") | No | No. journals.aps.org returned HTTP 403 to curl (PDF) and to WebFetch (PDF and abstract). | The paper's R (ω_a over the proton or shielded-probe frequency) for each run group and combined, every external input of its reduction with digits (the listing's λ = μ_μ/μ_p, or whatever ratios the paper uses), and the reduction as printed. The listing on file gives only the reduced a_μ values (M13 to M15). |
| BRANDELIK 78, FELDMAN 78, KIRKBY 79 (the tau's J; `particle-tau` a2) | No | Not tried | Each paper's statement on J with its premises (T1). |

Nothing in this file was supplied from memory. Every citation above is quoted from a file on file: DB, the census, the Decay page, or the listing.

## 5. Every difference, in one list (for the alignment pass)

1. M15. L-MU note 2 prints "127 ppm". The printed numbers give 126.938306666404… ppb, and DB's title of the paper reads "127 ppb". This is a typo in the listing, not in the spec; the spec should quote it with that remark.
2. M23. `particle-muon` 3.8: the document ID is **BALDINI 16A** (EPJ C76 108), not BALDINI 16.
3. M24. `particle-muon` 3.8: BERTL 85's ± 0.3 systematic is "increased by us" (the listing's), so label it.
4. M7. `particle-muon` 3.8 and H4: BARDIN 84's "−" row is confirmed as used in OUR AVERAGE, read row-whole and in DB. The spec's "as the extracted text aligns it" can drop the hedge.
5. T1. `particle-tau` 3.3: add BRANDELIK 78 ("ruled out pointlike spin-0 or spin-1 particle"), and add it to a2.
6. T3. `particle-tau` 3.4: 10 rows are used. ANASTASSOV 97 (1778.2 ± 0.8 ± 1.2 MeV, kind not stated) and BACINO 78B (1783 +3 −4 MeV, e±X∓ threshold, recalibrated by +1 MeV on ZHOLENTZ 80, IMPORT) are missing from the spec's "two kinds". The spec's pairing of the 8 named rows is confirmed. Its sentence "The text layer shifts the document-ID column…" holds for `-layout` and `-raw` only.
7. T13. `particle-tau` 3.8 and 3.10: π⁻π⁺π⁻ν_τ, 9.31 ± 0.05 %, is a combination of the listing's evaluation that includes 0.34598 Γ(π⁻K̄⁰ν_τ). The value without K⁰ is 9.02 ± 0.05 %.
8. T14. `particle-tau` 3.2 and H3: S035.210 rests on ALAM 96's 5 events (2.8 ± 1.4 ± 0.4) × 10⁻⁵.
9. T16. `particle-tau` 3.3: S044CTN is one row, 0.08 ± 0.13 ± 0.04 (BARATE 97D), and not an OUR AVERAGE of ± 0.14.
10. N1. `particle-z` 3.6: S007NE's listing prints 2.9963 ± 0.0074 as JANOT 20's single used row, with no average line. Add N2's IMPORT digits, (Γν/Γℓ)SM = 1.991 ± 0.001.
11. N7, N8, N9. `particle-electron-neutrino` 3.6: add the printed scale factors: 1.3 on inverted Δm²₃₂, 1.4 on sin²θ₁₃ and 1.2 on δ. Add DB digits for sin²θ₁₃ and δ.
12. N10. `particle-electron-neutrino` 3.6: the day-night asymmetry at source is (2.86 ± 0.85 ± 0.32) × 10⁻².
13. N12. `particle-electron-neutrino` 3.6: add the asymmetric +0.26 −0.24 (× 10⁻³ eV²) and note 1's sign convention.
14. `particle-z` H-4 and `particle-electron-neutrino` a1: S007 and S067 are on file as a PDF (SUM-L pp. 10–11) and in DB. Their full listings are now L-NNT and L-NUMIX.

Everything else in the four specifications' muon, tau, S067 and S007 lines agrees digit for digit with the PDF and with DB, including the census rows CEN-0011 to CEN-0014 read by script from `census-ed5\census.csv`. Exact checks (`DATA-2_work\checks.py` and its output):
- the muon Lean band is 105.6583755 ∓ 0.0000023 exactly;
- the tau Lean band is DB's 1776.93246513409 less 0.08758019173411406 and plus 0.08491495391323055 exactly;
- 1/(2.1969803 × 10⁻⁶ s) = 10¹³/21969803 s⁻¹ exactly.

Premises: the values above are OBSERVED-as-evaluated or OBSERVED through the models each line names (IMPORT), as the specs already label them. No law is used here. The laws met in the listings (lepton family number, CPT, V−A, lepton universality, the Standard Model width ratio) are IMPORT, and nothing here rests on them.

## 6. Files

- `T\reviews\DATA-2_work\text\`: each listing's text in `-layout`, `-raw`, `-simple2`, `-table` and `*.clean.txt` (bold collapsed, page markers).
- `T\reviews\DATA-2_work\sqlite_*.txt` and `compact_*.txt`: DB nodes S004, S035, S007, S067 and S044CT, read by script.
- `T\reviews\DATA-2_work\sources\rpp2026-list-neutrino-mixing\` and `...\rpp2026-list-number-neutrino-types\`: the two PDFs fetched from pdg.lbl.gov, each in its own folder and read only from another folder.
- `T\reviews\DATA-2_work\checks.py` and `checks_output.txt`: exact arithmetic.
- `T\reviews\DATA-2_work\scripts\`: the scripts that read the PDFs' text and DB (`debold.py`, `dump_pdg.py`, `compact_pdg.py`, `pagegrep.py`). They are copied here from the session scratchpad, where they were run, outside the source folders.
