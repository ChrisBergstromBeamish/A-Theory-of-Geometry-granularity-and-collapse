**State: DONE, Sat 5 December 2026, 23:24 PST (by `date`; work from 23:11).** DATA-1 is a data task on rule 11 (full precision). Codex is out until 10 December, so a Claude agent does it (msg_776). Read: `docs\lib-anchors\SPEC.md` (T.4.1, E19, K2), `docs\particle-tau\SPEC.md` (H4, 3.4, 5), `docs\pattern-inertia\SPEC.md` (the Lean table, R4), `library\SOURCE_FILE_ERRATA.md`, `library\ANCHORS_candidate2.md` (AN-1, sections 5 and 7), `ANCHORS_v0.2.md`:85, `Patterns\Finite\Historical.lean` and `Numerics.lean`, the Millikan transcription `evidence\UNI-14\cal\primary_calibrations.md`, census edition 5's `census.csv`, and the PDG tau listing's text layer. Every computation is a script in `reviews\DATA-1_work\` with its output saved there. **Written:** E19 in `library\SOURCE_FILE_ERRATA.md`, applied in `library\ANCHORS_candidate2.md` (marked **[E19]**); backups `*.before_data1.md` beside both. **Not edited:** the live `ANCHORS_v0.2.md` (it changes only on the author's yes), any Lean in the `patterns` root, and every SPEC. `check_writes.py`: all 12 quotations written in E19 match their lines, and every number of 12 or more digits in E19, in candidate 2's [E19] text and in this report is found in a saved output (PASS).

# DATA-1 · two full-precision corrections (rule 11)

How to read the numbers. Every value is exact (a fraction) where the quantity is rational. Otherwise it is an mpmath evaluation at 120 digits, shown to 40 significant digits unless a line says otherwise. The stored values are in the `*_values.json` files. Nothing was rounded before display.

## Error 1 · E19: the sodium-slope route on `ANCHORS_v0.2.md`:85

**The route, in its own definition** (`Historical.lean`, lines 61, 77 to 94, 185 to 188; `minimum-scale\README.md`:119: “$h=\Delta S/300$ and $s_Q=h/(2\pi)$”). Fit e₁^(2/3) × 10⁸ = A(1 + b/pa) by least squares over drops 1 to 57 of Table XX. Then Δ = (10⁻⁸ A · 1824/1825)^(3/2) statC and s_Q = ΔS/(300 · 2π), with S the reported sodium slope.

### Inputs, each at its source

| Input | Value (every digit the source gives) | Source on file | Uncertainty | Label |
|---|---|---|---|---|
| Table XX, columns 1/pa and e₁^(2/3) × 10⁸, drops 1–57 | 57 pairs, 4 significant digits each as printed | `UNI-14\cal\primary_calibrations.md`:97–153 (Millikan 1913, pp. 134–135; read from the Caltech scan's page images) | none printed per entry; the fit's standard error carries their scatter | OBSERVED as printed; the columns already carry the Stokes reduction (L6, IMPORT) |
| viscosity ratio | 1824/1825 exactly as the route takes it (the tables used .0001825; the final value is reduced to .0001824) | same file :38 (p. 124 footnote), :583 (p. 140) | Millikan: the viscosity gives at most 0.1 % in e, inside his 0.2 % | IMPORT (others' determinations, Table I) |
| sodium slope S | 4.128 × 10⁻¹⁵ V s | same file :695 (p. 375) | “about 1 in 200 or 0.5 per cent” (:693, p. 374), a maximum, his estimate | OBSERVED through L5 (IMPORT) |
| volt conversion | 300 = 10⁸/(3 × 10¹⁰), exact as printed | same file :645 (p. 373) | none stated | L8, IMPORT; whether 3 × 10¹⁰ is C is QS-14 |
| e's apparatus uncertainty | 2 parts in 1,000 | same file :585 (p. 140): the root of the sum of squares of four maximum uncertainties of 0.1 % | itself an uncertainty | Millikan's estimate |
| h | 6.62607015 × 10⁻²⁷ erg s, exact | SI defining value as AN-1 carries it | zero (SI) | DEFINITION (IMPORT) |
| the propagation | u_A, 0.2 %, 0.5 % joined as the root of the sum of squares; δΔ/Δ = (3/2)δA/A | `Historical.lean`:203–212. Its source, T492 of `work/III-patterns.md`, is **not on file**; the Lean's docstring is the statement on file | — | the route's stated choice |

The 58 Table XX pairs in the transcription equal the Lean's `oilX` and `oilY` exactly, and every quoted string was found by script (`e19_sodium_route_output.txt`, top).

### The computation and its results

| Quantity | Full precision | Uncertainty, carried through | The anchors file prints | First differing significant digit |
|---|---|---|---|---|
| A (the intercept) | 2098251864704591/34323461101800 = 61.13170983780985660248413171000195440436 | u_A = 0.02816461674033047724736815736793307217631 (u_A² exact: 10279749366164947940118049/12959099802074554369595640000) | — | — |
| Δ [10⁻¹⁰ statC] | 4.775762954378436312910875832669883836801 | ± 0.01010566798417881281047270556673531669992 | — | — |
| **s_Q** [10⁻²⁷ erg s] | **1.045878722964887193548592731508594326100** | **± 0.005678417629310207367132657055788486927536** | 1.04587872 and 0.00568 (displays; both correct) | — |
| **100 (1 − s_Q/ħ)** [%] | **0.8243245775970487338507102018266414001414** | ± 0.5384571761062842730520944555965618514269 | 0.82432485874311616493 | 7th |
| **ħ − s_Q** [10⁻²⁷ erg s] | **0.008693094681269197713835271793686418622812** | ± 0.005678417629310207367132657055788486927536 | 0.0086930976461563912624 | 7th |
| **(ħ − s_Q)/u_s** | **1.530900903871207845446124282280989936453** | — | 1.5304749377035900110 | 8th |
| **2π s_Q = ΔS/300** [10⁻²⁷ erg s] | **6.571449825224728366565365145753760159438** | ± 0.03567855021651143449084932467208878926368 | 6.5714498065957927146 | 9th |

Here s_Q/ħ = ΔS/(300h), so π cancels in the percentage. The script rebuilds all four printed figures from the display 1.04587872 at every digit shown, which confirms the diagnosis. The Granularity file's 0.824324858743 % is built on the display too, and differs from the 7th digit. `lib-anchors` T.4.1's four route figures check at all 40 digits, but its ratio, 1.530474415716408048210435174944792011058, divides by the display 0.00568 (see finding a).

**Uncertainty without the first-order step.** Mapping A ± u_A exactly through the 3/2 power gives u_s(+) = 0.005678428225775504054411867070459103473082 and u_s(−) = 0.005678407032418293816018788335059744444452 × 10⁻²⁷ erg s, and the ratio on the side toward ħ is 1.530898047070407422723206388703527013278. The difference from the first-order figures is in the 6th significant digit. Joining Millikan's two maximum uncertainties with a standard error in quadrature is the route's stated choice. These numbers carry that choice; they do not make it.

**The line's other figures are correct at every digit shown:** ħ (29 digits, J s and erg s), II-gran's and II-M's ħ, ħc and ħc/√2 (30 digits) with II-M's displays, 0.86129709930704551928 % and 0.63491857236072274303 % (the printed h values against h), and the displays 1.04549264 and 1.04587872. The published-charge route's three figures are E14's, and E14's corrected values were rechecked here: 16298900/18931629 %; 0.009079176756861725108572108497912960173772; 6.569024.

### Findings (rule 11; listed, not applied)

- **a. The ratio's divisor is a display.** “1.5304749377035900110 times … 0.00568” on the anchors line and T.4.1's 1.530474415716408048210435174944792011058 both divide by the 3-digit 0.00568. At full precision the ratio is 1.530900903871207845446124282280989936453. `lib-anchors` T.4.1 (SPEC line 64) should carry this ratio.
- **b. The slope 4.128 is Millikan's rounding of rounded numbers.** It is “the mean of 4.124 and 4.131” (p. 375), and those two are 400/97 (Fig. 6's box) and 1859/450 (Table II's nine slopes). Their exact mean is 360323/87300 = 4.127411225658648339060710194730813287514, which rounds to 4.127. With it, s_Q = 1.045729549865021067648006014842816896437 × 10⁻²⁷ erg s, 0.8384699489572549851690060449709549546892 % below ħ: a change of −0.0143 % in s_Q, in its 4th significant digit.
- **c. The viscosity 1824 is a rounding of Table I's exact mean 1824.02** (×10⁻⁷). With 1824.02/1825, s_Q changes by +0.0000164474135070 (relative). With b and c together, s_Q = 1.045746749411344142949851882120000128089 × 10⁻²⁷ erg s, which lies 1.5541421591219390681 u_s below ħ. Whether the route takes the printed values (b, c) or their unrounded antecedents is the route's definition: a decision for the controlling session.
- **d. The 300** is QS-14's open question. The 1913 conversion inside Table XX is not printed on file, so whether it cancels in ΔS/300 is not known; not evaluated.
- **e. `Historical.propagated_uncertainties`** (patterns root, lines 203–212) computes from the displays 0.02816, 61.131710, 4.77576295 and 1.04587872. Its brackets still hold at full precision (u_Δ = 0.0101056679… inside (0.01005, 0.01015); u_s = 0.0056784176… inside (0.005675, 0.005685)). For its Lean writer, the full-precision form takes `seA2`, `A` and Δ from `oil_step` and `training_sQ`, not their displays.

### What was written

- `library\SOURCE_FILE_ERRATA.md`: E19 is filled in (its number had been reserved). It holds the printed text, what is wrong, the full-precision values with uncertainties, **the corrected passage of line 85 for the file's next version** (E5 and E14 applied as those entries give them), the evidence, the note on b to d, and the places. Backup: `SOURCE_FILE_ERRATA.before_data1.md`.
- `library\ANCHORS_candidate2.md`: an [E19] row in the corrections table; an [E19] bullet at AN-1; [E19] notes on section 5's four rows for line 85; and section 7's ratio corrected. Backup: `ANCHORS_candidate2.before_data1.md`. Its JSON companion does not carry E18 either; both wait for its next build.

### Every place that carries a wrong E19 figure (to change when each file is next written)

| Place | What it carries |
|---|---|
| `LEAN\patterns\reports\unified\axioms_premises\ANCHORS_v0.2.md`:85 (live; the author's yes) | all four, and 0.824324858743 % |
| `docs\units-distance-velocity\SPEC.md`:66 (its PORT, flagged E19) | 0.82432485874311616493 % → 0.8243245775970487338507102018266414001414 % ± 0.5384571761062842730520944555965618514269 % |
| `docs\lib-anchors\SPEC.md`:64 | the ratio against the display (finding a); its E19 sentence can now point to the entry |
| `library\ANCHORS_candidate2.json`:177, 215 | the line quoted (no E-marks in the JSON) |
| `library\ANCHORS_candidate.md`, `.json`, `_build.py` (the first candidate, kept as it is) | the four, in quotations and display checks |
| `library\objects_candidate\OBJECT_GRANULARITY_v0.3_candidate.md`:889, 901, 1005 (and v0.2 at the same lines) | 0.82432485874311616493 %, 1.5304749377035900110 (in its own voice at 901 and 1005) |
| `library\objects_candidate\OBJECT_GEOMETRY_v0.3_candidate.md`:979, 1115 (and v0.2) | 0.82432485874311616493 % |
| `library\objects_candidate\OBJECT_COLLAPSE_v0.3_candidate.md`:687, 802 (and v0.2) | 0.82432485874311616493 % |
| `library\edition1_candidate\PRINCIPLES_DRAFT_v0.7_candidate.md`:76 | 0.82432485874311616493 % |
| `plan\DOCUMENTS.json`:8319; `surveys\SURVEY_B.md`:163; `plan\QVET_2.md`:91; `codex\draft_general_batch_1\MESSAGE.md`:1057 | 0.82432485874311616493 % |
| `docs\attr-standing-waves\reviews\CHECK-DRAFT-ATTR-STANDING-WAVES.md`:61 and `check_draft_attr_standing_waves_scripts\recompute_an1.py` | they check the display figures; they should test the route's |
| `catalog\statements_prose.jsonl`, `statements_reports.jsonl`, `gaps.jsonl` | generated; regenerate |
| Axioms folder (live, read only): `OBJECT_GRANULARITY_v0.1.md`:886, 898, 1002; `OBJECT_GEOMETRY_v0.1.md`:977, 1113; `OBJECT_COLLAPSE_v0.1.md`:687, 802; `PRINCIPLES_DRAFT_v0.6.md`:81; `CONSISTENCY_GEOMETRY_v0.2.md`:10, 152; `CONSISTENCY_GRANULARITY_v0.1.md`:9, 120; `CONSISTENCY_THREE_OBJECTS_v0.1.md`:39 | the same figures (the consistency files are records) |
| Patterns root, the electric page drafts: `wf\pages\electric\article\ARTICLE_NOTES.md`, `ARTICLE_NOTES_v0.2.md`:61, 97–98; `Electric_Charge_Article_v0.1.html`, `_v0.2.html`:724; `parts\p05_s3.html`, `parts_v02\p05_s3.html`:201; `wf\specs\electric\Electric_Charge_TECHNICAL_SPEC_v0.1.html`:408 (and the two copies in `broken\`) | the four, in page prose |

The `.before_*` backups also carry the figures; they are records and stay as they are. A `git grep` of the published repositories (general-relativity, the two lean-proofs repositories, A-Theory…) found none of the four.

## Error 2 · particle-tau H4: `Numerics.lepton_ratio` and `held_out_values`

**The file:** `LEAN\patterns\Patterns\Finite\Numerics.lean`. Its data block (lines 24 to 47) is generated by `reports\scripts\gen_numerics.py` from `evidence/III-pat/particles_summary.md`, which is **not on file**. Line 33 has `def mTau : ℚ := 177693/100` (the printed 1776.93) and line 34 has `def mTauErr : ℚ := 9/100`. The theorems are at lines 300–380. A copy is published in `particle-reconstruction-lean-proofs` (`Patterns/Finite/Numerics.lean`; `internal-spaces/Inertia/README.md`:40, 43).

### Inputs

| Input | Value, every digit | Uncertainties | Source on file |
|---|---|---|---|
| D_τ (CEN-0013, node S035M, AC, OUR AVERAGE) | 1776.93246513409 MeV | +0.08491495391323055, −0.08758019173411406 MeV | census ed. 5 `census.csv` (SHA-256 equals its MANIFEST); the PDG 2026 database's value. The listing PDF prints “1776.93± 0.09 OUR AVERAGE” (`rpp2026-list-tau.pdf.txt`:17) |
| D_e (CEN-0009, S003M) | 0.51099895069 MeV | ± 0.00000000016 MeV | same; the Lean's value equals it |
| D_μ (CEN-0011, S004M) | 105.6583755 MeV | ± 0.0000023 MeV | same; the Lean's value equals it |

Labels: OBSERVED as evaluated through the PDG's reduction (IMPORT), with “mν = 0” inside D_τ's hadronic-endpoint readings (IMPORT; particle-tau 3.4). The relation K = 2/3 is the comparison literature's choice: IMPORT and a red flag. Nothing rests on it (pattern-inertia 2.9; particle-tau list 2).

### Results (the computation of `Numerics` lines 300–380, which `pattern-inertia`'s Lean table sends to Section 7)

| Quantity | Full precision, database D_τ | Uncertainty: exact image of each band, joined in quadrature | “At most”: exact image of the box of all three bands | On file now (1776.93) |
|---|---|---|---|---|
| K = ΣD/(Σ√D)² | **0.6666646025718950826253302864740157938852** | +0.000004793755328017462109629739, −0.000004944467443246194869293235 | +0.000004795750132165309328718383, −0.000004946462264395585790311271 | 0.6666644634 (full: 0.6666644634026367029382786248892424584933) |
| K − 2/3 | **−0.000002064094771584041336380192650872781510122** | as K | as K; 0.4304008162852492971291929 of the box's + side | page: −0.0000022033, at most 0.0000050830 (first order, symmetric 0.09) |
| lower root (2u − d)² [MeV] | **3.317356544420549906236497020768922007097** | ± 0.0000001052214801156913408880301 (from D_e, D_μ) | ± 0.0000001056951820195416437590300 | 3.31736 (a display; correct) |
| upper root (2u + d)² [MeV] | **1776.969027293157345404408108067437954142** | ± 0.00003529382522828174530930414 | ± 0.00003534252056923574692483852 | 1776.969027 (a display; correct); page: at most 0.000036 |
| residual D_τ − upper root [MeV] | **−0.03656215906734540440810806743795414181689** | +0.08491496124794599493460010, −0.08758019884561966421632632 | +0.08495029643383419280687361, −0.08761553425468329574692484 | −0.039027 (full: −0.03902729315734540440810806743795414181689); page: at most 0.090036 |

The roots use only D_e and D_μ (u = 10.99386790565931325832578012414304094430, b = 106.16937445069 exactly, d = 20.16637463230427465008081375366815265240), so their values do not change: only their displays do. With the database's D_τ, K and the residual move: the residual goes from −0.039027 to −0.0365621591, and K − 2/3 from −0.0000022033 to −0.0000020641. The residual is 0.4305738179705028742652586 of its uncertainty on the side toward zero. K's partial derivatives at the database values are −0.017193432264379141143 (e), −0.00086629105628234896446 (μ) and 0.000056455005202045954543 (τ). The page's first-order sum, recomputed at these values, is +0.000004795869385281534888096242 / −0.000004946335400324203069169534; the exact box above replaces it (pattern-inertia L7: first-order bounds fail G3).

### The exact change for the patterns root's Lean writer (do not apply here)

Every certificate below was checked in exact rational arithmetic (`h4_tau_numerics_output.txt`, last section).

1. `reports\scripts\gen_numerics.py`: read D_τ from census ed. 5 (`rest_energy_value`, `rest_energy_error_plus`, `rest_energy_error_minus` of S035; the e and μ rows give the same digits as now). The generated comment should read `-- census-ed5 CEN-0013: 1776.93246513409 +0.08491495391323055 -0.08758019173411406 MeV [S035M; AC] (listing prints 1776.93+-0.09)`.
2. `Numerics.lean`:33–34: `def mTau : ℚ := 177693246513409/100000000000`. Replace `def mTauErr : ℚ := 9/100` (used nowhere else in the root) with `def mTauErrPlus : ℚ := 1698299078264611/20000000000000000` and `def mTauErrMinus : ℚ := 4379009586705703/50000000000000000`.
3. `lepton_ratio` (300–334): the docstring reads K = 0.6666646025718950826253302864740157938852 (40 shown) on the database values. The bracket becomes `(0.6666646025718945 : ℝ) < … < 0.6666646025718955`, and the 15-decimal bracket follows from the certificates. `hc` becomes `sqrt_between (mTau : ℝ) 42.153676768866674982 42.153676768866674983`. `hN` becomes `= 1883.10183958478` (exact 94155091979239/50000000000). In `hS1`, `hS2`, `q1`, `q2` and the two inner `have`s, put the new τ certificate in place of 42.1536475290098709/…710, the new sum in place of 1883.09937445069, and the new bracket in place of 0.66666446335/0.66666446345.
4. `held_out_values` (351–380): the e, μ and d certificates stay. The brackets become `|(2 * u - d)^2 - 3.317356544421| < 5e-13`, `|(2 * u + d)^2 - 1776.969027293157| < 5e-13` and `|(mTau : ℝ) - (2 * u + d)^2 - (-0.036562159067)| < 5e-13`, all three implied by the existing certificates. `hτ` becomes `(mTau : ℝ) = 1776.93246513409`. The docstring gives the roots and residual at the 40 digits above and says how many are shown.
5. After the change: the published copy (`particle-reconstruction-lean-proofs`, its Numerics and the README rows I.TEST.lepton and I.TEST.heldout.values), `reports\LEAN-3_claims.json`, `plan\PROOFS.json`:4611, 4613 and the catalog's generated rows. Each regenerates from the docstrings.

### Other places that carry the printed 1776.93 or its consequences

- `docs\particle-tau\SPEC.md`:95 and H4 (122): replace “take the printed 1776.93” with these values, and close H4.
- The published page `general-relativity\Internal-Spaces\Inertia\Patterns.md`:273, 280, 609 (and `.html`:57, 211): K, −0.0000022033, 0.0000050830, 0.000036, 0.090036. These are the author's published pages: listed, not edited.
- `LEAN\patterns\internal-wave-speed\reports\review_recompute.py`:25 (`"tau": 1776.93`); `Patterns\Finite\Census.lean`:52–53, 173–174 and `Pilot\MF\DataClosures.lean`:2579–2580, 3154–3155, 3493–3494 hold the census row's printed text with `177693/100`, for the census's owner (outside H4).

## Premise table and law list

| Premise or step | Label |
|---|---|
| Table XX's columns; Millikan's slopes and his uncertainties | OBSERVED as printed; the uncertainties are his estimates of maxima |
| The Stokes reduction inside Table XX (L6), the photoelectric relation (L5), the volt conversion (L8, QS-14), e ∝ η^(3/2) | IMPORT |
| h, e of the SI | DEFINITION (IMPORT) |
| Joining u_A, 0.2 % and 0.5 % in quadrature; joining three independent listings in quadrature | stated choices, named where used |
| The PDG values and their reduction, “mν = 0” | OBSERVED as evaluated, through IMPORT |
| K = 2/3 | IMPORT (comparison literature); a red flag, nothing rests on it |
| Every evaluation | DERIVED (arithmetic) |

**Laws added:** none. **Unreviewed laws and imports under these numbers:** L5, L6, L8, the SI definitions, the PDG reduction, the relation K = 2/3. **General relativity (rule 8):** neither computation touches its premises. Which premise carries the sodium-slope route's distance below ħ (1.530900903871207845446124282280989936453 u_s) is not yet understood (`lib-anchors` T.4.1); the observation that could decide is DO-16, a primary charge reading whose reduction does not use the drag law. **Watering down:** none. No result was weakened. The displays 1.04587872, 0.00568, 3.31736 and 1776.969027 stand, and only the figures built on displays change. **No rule** is offered (rule 10). Findings b and c are rounded numbers inside the sources, for a decision on the route's definition.
