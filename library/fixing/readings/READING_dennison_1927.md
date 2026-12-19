# Reading: Dennison 1927, "A Note on the Specific Heat of the Hydrogen Molecule"

18 December 2026. A Claude reader, one pass, under `fixing\BRIEF_source_reading.md`. Inventory row: O-025 (`OBSERVATIONS_ON_FILE_v0.1.md`, section 1B; census row CEN-0477). The fixing map does not name this source.

## The source

- David M. Dennison, Ph.D., University of Michigan, "A Note on the Specific Heat of the Hydrogen Molecule", Proc. R. Soc. Lond. A 115, 483-486 (1927). "(Communicated by R. H. Fowler, F.R.S.—Received June 3, 1927.)" An addendum is dated "[Added June 16, 1927.—".
- DOI 10.1098/rspa.1927.0105. The DOI is not printed on the scan; it is taken from the census source list (`census-ed3\measured_sources.csv`, row S016, proton J).

## How read

- File: `readings\source_dennison_1927_untrusted\S016_dennison1927_ProcRSocA115_volume.pdf`, copied on 2026-12-18 19:53 PST (2026-12-19T03:53:51Z) from `LEAN\patterns\quarks\evidence\census-ed3\raw\` (same name). sha256 `80f1e7b05406ab825d7731f72e43631816c9db3665ee9fa500daf28a258e0f4f`, equal to the census MANIFEST line 51. 42369003 bytes; file time 2026-11-30 11:48:55 -0800. The census source list says it was fetched from `https://archive.org/download/bwb_T5-BCA-112_115/bwb_T5-BCA-112_115.pdf` (the whole of volume 115 A, 756 leaves). Nothing was fetched again.
- The paper is at PDF leaves 505 to 508, printed pp. 483 to 486. It begins below the end of G. A. Tomlinson's paper on p. 483 and is followed by F. W. Aston's Bakerian Lecture on p. 487.
- Text layer of leaves 500 to 512: `derived_pdftotext_layout_leaves500-512.txt` (sha256 `c430ab39345df6e275f57d4266bd1424f7c92cd29cff0ecd5cf8262e01fc2dd1`) and `derived_pdftotext_raw_leaves500-512.txt` (`18c82c1dbf8c8c063100881f7c922c1e35c91714074d13d8e4655c9de2749b4d`). **The text layer is wrong at the numbers that carry the result**: the equations are garbled; Hori's "β ≈ ⅓" comes out "8 ~ 3"; Dennison's best "ρ = ⅓" comes out "p = 3" and, in the next sentence, "p = 4"; the exponents "10⁻⁴¹" come out "107""; the Heisenberg page "239" comes out "289"; the columns of Table I are interleaved.
- **Therefore the paper was read from the page images.** Each leaf is a mixed-raster scan: a JPEG2000 background, a JPEG2000 foreground and a JBIG2 mask that holds the printed text. The Windows built-in renderer drew these leaves blank. I copied each leaf's JBIG2 mask stream, bytes unchanged, into a one-page PDF drawn black on white (`readings\scripts_goldhaber_dennison\pdf_mask_to_page.py`), and rendered those with `render_pdf.ps1` (both read the PDF as data; nothing in it is executed). Files, in the source folder, with sha256:
  - `derived_textmask_leaf0505.pdf` `7571ca4c4a7e714336f2fe1c9dc486ed6f29aaf8d248603298aea7cc9ca61cfa`; `derived_textmask_leaf0505_p0001_r1.png` `1ada84816f57f477601ba56b98e6be93169beb9333eb15aa0d85a6c164378d69`
  - `derived_textmask_leaf0506.pdf` `0dbc08ac486fba12d73506f4b4189bb3c9b7927c97bea3037f81a605e540657a`; `..._leaf0506_p0001_r1.png` `9d8d5b5204fe87f10900949e1948fdc6b1fc1ae8576834e14b156be666496a63`
  - `derived_textmask_leaf0507.pdf` `aa019b477f939ebdb0a01eaa74243c9c0ad7df03b5b9e9e6d0dc537786fd9a2e`; `..._leaf0507_p0001_r1.png` `acdf1e9dab150222fe10889f33157d6412cf77a1181a377a973bca234272ad26`
  - `derived_textmask_leaf0508.pdf` `ba83f06a29b16572cb561bc9c47bc375074aa096a7346f3956f40352f77a9ed8`; `..._leaf0508_p0001_r1.png` `16e8d72e83bba71b0b9dcc0adfd23f422d137470b3e297a720f68368de5798c0`
  - `derived_zoom_leaf0508_footnote_p0001_r1.png` `ffc23b2f39b30f62e84692016526108af4c66b466391409aa87a10dabee01b89` (the Heisenberg footnote, zoomed)
- Read: the whole paper, pp. 483 to 486, every line, the three equations, Table I, the addendum and all footnotes. **Full text.** Nothing else of the volume was read.

## What was done

Dennison made no measurement. The paper is a calculation compared with other authors' measured specific heats and with T. Hori's band-spectrum analysis.

- Hund's treatment (p. 483): "The total number of rotational states are divided due to the homopolar character of the molecule into two groups, to the one of which belong wave functions symmetrical in the two nuclei, and to the other wave functions which are antisymmetrical in the nuclei. Hund has suggested that the presence of both groups in hydrogen may be accounted for by assuming that the nuclei possess a spin". Hund's expression, eq. (1):
  C_r/R = σ² (d²/dσ²) log Q,
  Q = β[1 + 5e^(−6σ) + 9e^(−20σ) + …] + 3e^(−2σ) + 7e^(−12σ) + 11e^(−30σ) + …,   (1)
  "where σ = h²/8π²IkT and β is the ratio of the weights of the symmetrical group of states to the antisymmetrical group." Hund's fit: "a close agreement between (1) and the observed specific heat curve only when β has about the value 2"; "I = 1·54 × 10⁻⁴¹ gm. cm.²".
- Hori's band spectra (p. 484): "Hori finds that the moment of inertia in the normal state has the value I = 4·67 × 10⁻⁴¹, and that the transitions between antisymmetrical terms are about three times as strong as the corresponding transitions between symmetrical terms, that is β ≈ ⅓. He does not find any lines corresponding to transitions between symmetrical and antisymmetrical terms. These values for β and I when set into (1) lead to a specific heat curve having a sharp and high maximum, in no way agreeing with the observed curve."
- The assumption (p. 484): "Let us make the assumption that the time of transition between a state symmetrical in the rotation, and an antisymmetrical state is very long compared with the time in which the observations of the specific heat are made. In this case we have in effect two distinct gases".
- Eq. (2) (p. 484):
  C_s/R = σ² (d²/dσ²) log Q_s,   Q_s = 1 + 5e^(−6σ) + 9e^(−20σ) + …
  C_a/R = σ² (d²/dσ²) log Q_a,   Q_a = 3e^(−2σ) + 7e^(−12σ) + 11e^(−30σ) + …   (2)
- Eq. (3) (p. 484): "The final rotational specific heat of the mixture is C_r/R = (ρC_s + C_a)/((1 + ρ)R), (3) where ρ is the proportion of symmetrical to antisymmetrical molecules."
- The fitting procedure (pp. 484-485): "The observed values for the specific heat of H₂ as given by Eucken,† Scheel and Heuse,* Giacomini,† Brinkworth‡ and Partington and Howe§ were plotted against the temperature. An averaging curve was drawn through these points and this curve was assumed to give the observed variation of the specific heat with temperature. A value of ρ was selected and C_r/R computed from (3) and for every point the value of T exp. was read off the observed curve. A column σT_exp. was then constructed which should consist of constant values if the computed curve agreed exactly with the observed curve."

## What an instrument registered

**Nothing in this paper.** The instrument readings behind it are the specific heats of hydrogen gas measured by five other groups, cited only:

- A. Eucken, 'Preuss. Akad. d. Wiss.,' p. 141 (1912) (p. 484, footnote †)
- K. Scheel and H. Heuse, 'Ann. d. Phys.,' vol. 40, p. 473 (1913) (p. 485, footnote *)
- F. A. Giacomini, 'Phil. Mag.,' vol. 50, p. 146 (1925) (p. 485, footnote †)
- J. H. Brinkworth, 'Roy. Soc. Proc.,' A, vol. 107, p. 510 (1925) (p. 485, footnote ‡)
- J. R. Partington and A. B. Howe, 'Roy. Soc. Proc.,' A, vol. 109, p. 286 (1925) (p. 485, footnote §)

The paper prints none of their values, none of their temperatures, no uncertainty, and not where or how they were measured. It does not print the plot or the averaging curve.

Hori's band-spectrum readings (line intensities of the far ultra-violet bands of H₂) are also not printed; the paper quotes only Hori's results from his manuscript ("'Z. f. Physik' (in print)").

## What came through a model

Table I (p. 485), copied whole, every digit as printed (the source prints the decimal point raised, "·"). No unit is printed for T.

| σ. | C_s/R | C_a/R | (⅓C_s + C_a)/(⁴⁄₃R) | T_exp. | σT_exp. | T_calc. |
|---|---|---|---|---|---|---|
| 1·2 | 0·193 | 0·0021 | 0·050 | 70 | 84·0 | 71·2 |
| 1·0 | 0·436 | 0·0106 | 0·117 | 85 | 85·0 | 85·5 |
| 0·8 | 0·875 | 0·0501 | 0·256 | 104 | 83·2 | 106·9 |
| 0·7 | 1·142 | 0·1038 | 0·363 | 118 | 82·6 | 122 |
| 0·6 | 1·374 | 0·206 | 0·498 | 140 | 84·0 | 142 |
| 0·5 | 1·464 | 0·381 | 0·652 | 176 | 88·0 | 171 |
| 0·4 | 1·341 | 0·635 | 0·811 | 223 | 89·2 | 214 |
| 0·35 | 1·224 | 0·767 | 0·881 | 251 | 87·9 | 244 |
| 0·3 | 1·111 | 0·886 | 0·942 | 286 | 85·8 | 285 |

- Columns 2 and 3: computed from eq. (2) "for the argument σ" (p. 484). Model.
- Column 4: eq. (3) with ρ = ⅓ ("The values for C_r/R for this case are given in the fourth column of the table", p. 485). Model.
- Column 5, T_exp.: the temperature "read off the observed curve" at the computed C_r/R of column 4. It is a reading off a hand-drawn averaging curve through other authors' points, taken at a value fixed by the model and by the chosen ρ. THROUGH A MODEL.
- Column 6: σ × T_exp. Column 7: "Taking the average of σT_exp. to be 85·5, we may find the computed values for the temperature as given in the seventh column of the table." Model.
- ρ (p. 485): "It was found that the best agreement occurred when ρ = ⅓, that is when the antisymmetrical molecules are three times as numerous as the symmetrical ones." "(Although it is not possible to fix the value of ρ exactly from the present data, it can be shown that ρ = ⅓ fits the observed curve distinctly better than ρ = 1/3·5 or ρ = 1/2·7.)" No uncertainty is printed.
- Agreement (p. 485): "The agreement between T_calc. and T_exp. is very satisfactory, the greatest deviation (less than 4 per cent.) is within the limit of the experimental error." The experimental error is not given as a number.
- Moment of inertia (p. 485): "If σT = 85·5 we find the moment of inertia of the hydrogen molecule to be I = 4·64 × 10⁻⁴¹ gm. cm.² in substantial agreement with the moment of inertia found by Hori from band spectra data." Through σ = h²/8π²IkT; the values of h and k used are not printed.
- Conclusion (pp. 485-486): "In conclusion we may say that by assuming that the symmetrical and antisymmetrical rotational states of the hydrogen molecule do not combine during a time long compared with the time of the experiment, we obtain a specific heat curve which follows the observed curve to within the errors of observation, and that moreover the constants ρ and I are in good agreement with the values of these constants as found in the band spectrum of H₂."
- **The spin statement**, only in the addendum (p. 486): "[Added June 16, 1927.—It may be pointed out that the ratio of 3 to 1 of the antisymmetrical and symmetrical modifications of hydrogen, as regards the rotation of the molecule, is just what is to be expected from a consideration of the equilibrium at ordinary temperatures if the nuclear spin is taken equal to that of the electron, and only the complete antisymmetrical solution of the Schrödinger wave equation allowed.*" Footnote *: "W. Heisenberg, 'Z. f. Physik,' vol. 41, p. 239 (1927), in particular see p. 264."
- Proposed, not done (p. 486): "other experiments might be performed which would show the non-combining character of these two sets of rotational states and possibly even allow them to be separated. Indeed, the far ultra-violet absorption spectrum of H₂ at low temperatures would show at once whether the molecules all go into the zero state of rotation or whether they remain in the zero and first rotational states in the ratio of 1 to 3 as is suggested in the present note.]"

The steps to the spin statement, and whether the paper measures each:

| Step | Measured here or taken from elsewhere |
|---|---|
| Specific heats of H₂ (five groups) | elsewhere; values not printed |
| One averaging curve through them | done here, by hand; not printed |
| Rotational partition sums Q_s, Q_a and C = σ² d²/dσ² log Q, with σ = h²/8π²IkT | elsewhere (Hund, eq. 1), split into two by Dennison (eq. 2) |
| No conversion between the two kinds during the measurements | an assumption of this paper ("Let us make the assumption") |
| Mixture rule, eq. (3) | this paper's model |
| ρ = ⅓ by constancy of σT_exp. | done here, on the averaging curve |
| β ≈ ⅓ and I = 4·67 × 10⁻⁴¹ from band intensities | elsewhere (Hori's manuscript); readings not printed |
| 3 to 1 is expected "if the nuclear spin is taken equal to that of the electron" | elsewhere: "a consideration of the equilibrium at ordinary temperatures" and Heisenberg (footnote); no relation printed |

## The numbers the map asks about

The fixing map names no number of this source. The inventory row O-025 gives "p J = 1/2", marked "RAW". The numbers the paper prints:

| Number | Place | Mark |
|---|---|---|
| ρ = ⅓ ("antisymmetrical molecules are three times as numerous") | p. 485 | THROUGH A MODEL (eqs. 2, 3, the non-conversion assumption, the averaging curve) |
| ρ = ⅓ better than 1/3·5 and 1/2·7 | p. 485 | THROUGH A MODEL (same) |
| average σT_exp. = 85·5 | p. 485 | THROUGH A MODEL |
| I = 4·64 × 10⁻⁴¹ gm. cm.² | p. 485 | THROUGH A MODEL (σT = 85·5 and σ = h²/8π²IkT) |
| Table I, T_exp. column | p. 485 | THROUGH A MODEL (read off the averaging curve at computed C_r/R) |
| Hori: β ≈ ⅓, I = 4·67 × 10⁻⁴¹ (no unit printed at that place) | p. 484 | quoted from another author; readings not printed |
| Hund: β about 2, I = 1·54 × 10⁻⁴¹ gm. cm.² | p. 483 | quoted from another author, through eq. (1) |
| the nuclear spin | p. 486 | **no number printed**: "taken equal to that of the electron"; THROUGH A MODEL |

## What is independent of what

- ρ = ⅓ and I = 4·64 × 10⁻⁴¹ come from the same fit to the same averaging curve; one cannot test the other.
- The five specific-heat sets are combined into one averaging curve; the paper does not compare them with each other.
- Hori's β ≈ ⅓ and I = 4·67 × 10⁻⁴¹ come from band spectra, not from specific heats; the paper uses them as the comparison for its ρ and I ("in good agreement"). The paper does not print Hori's readings.
- The spin statement rests on the 3 to 1 ratio, that is on both of the above, and on a relation the paper does not print.

## What the source does not say

- No number for the spin: the paper says "the nuclear spin is taken equal to that of the electron" and prints no value, for the nucleus or for the electron.
- The word "proton" does not appear; the paper says "nuclei" and "nuclear spin".
- The relation between the nuclear spin and the 3 to 1 ratio is not printed; the paper points to "a consideration of the equilibrium at ordinary temperatures" and to Heisenberg (Z. f. Physik vol. 41, p. 239, see p. 264). The sentence runs from the spin taken equal to the electron's to the expected 3 to 1; the paper does not say that 3 to 1 excludes other spin values.
- The measured specific heats, their temperatures, their uncertainties, and where they were measured.
- The averaging curve and the plot.
- An uncertainty for ρ, for σT = 85·5 or for I; the size of "the experimental error".
- The values of h and k used for I.
- A unit for T in Table I.
- A test of the non-conversion assumption: proposed, not done.

## Answers to the questions in the task

1. **What an instrument registered.** In this paper, nothing: Dennison measured nothing. The instrument readings are the specific heats of hydrogen of Eucken (1912), Scheel and Heuse (1913), Giacomini (1925), Brinkworth (1925) and Partington and Howe (1925), cited at pp. 484-485 but not printed; the paper does not say where they were measured. Every printed number of Table I is obtained (columns 2 to 4 and 6 to 7 by eqs. 2 and 3; column 5 read off Dennison's hand-drawn averaging curve at those computed values).
2. **What the paper concludes, and by which steps.** It concludes that if the two kinds of rotational state "do not combine during a time long compared with the time of the experiment", the computed curve "follows the observed curve to within the errors of observation" with ρ = ⅓ and I = 4·64 × 10⁻⁴¹ gm. cm.² (pp. 485-486). On spin, only the addendum: the 3 to 1 ratio "is just what is to be expected ... if the nuclear spin is taken equal to that of the electron" (p. 486). The steps use Hund's partition sums and σ = h²/8π²IkT (from Hund), the non-conversion assumption (this paper's), the mixture rule eq. (3) (this paper's), the other authors' specific heats (measured elsewhere), Hori's band results (elsewhere, unpublished then), and Heisenberg's symmetry argument (elsewhere, not printed).
3. **RAW or through a model.** THROUGH A MODEL, and no spin number is printed at all. The ratio 3 to 1 passes through eqs. (2) and (3), the non-conversion assumption and a hand-drawn curve through other authors' data; the step to the spin passes through an equilibrium relation and Heisenberg's antisymmetry, neither printed.
4. **What the paper does not show that our row says or implies.** See the next section.
5. **Digits.** Every digit was read at the page image. Table I: the text layer gives the same digits in every cell (its columns are interleaved); arithmetic checks (my own): σ × T_exp. gives column 6 in every row (0·35 × 251 = 87·85, printed 87·9); 85·5/σ gives column 7 to the printed digits (71·25 printed 71·2; 142·5 printed 142); (C_s + 3C_a)/4 gives column 4 in every row; the mean of the printed σT_exp. column is 5131/60 = 85·5166…, printed "85·5". One check does not agree with the paper's sentence: the σ = 0·4 row gives (223 − 214)/223 = 0·0404 from the printed digits (0·0415 with 85·5/0·4 = 213·75), where the paper says the greatest deviation is "less than 4 per cent." Text-layer errors corrected from the image: "β ≈ ⅓" (layer "8 ~ 3"), "ρ = ⅓" (layer "p = 3" and "p = 4"), "10⁻⁴¹" (layer "107""), "p. 239" in the Heisenberg footnote (layer "289"; checked at a higher zoom).

### Question 4: the inventory row and the paper, side by side

| Row O-025 says | The paper |
|---|---|
| "p J = 1/2" | No value is printed. "if the nuclear spin is taken equal to that of the electron" (p. 486, addendum). The proton is not named. |
| "RAW: census J_label "OBSERVED"" | Dennison measured nothing; the 3 to 1 ratio comes through eqs. (2), (3), the non-conversion assumption and an averaging curve through others' data; the step to the spin through "a consideration of the equilibrium at ordinary temperatures" and Heisenberg (not printed). THROUGH A MODEL. |
| "The rotational specific heat of H2 gas at low temperature (data of Eucken, Scheel and Heuse, Giacomini, Brinkworth, Partington and Howe) was compared with that of a mixture of two non-interconverting ..." | Matches the procedure (pp. 484-485). The data are not printed; the T_exp. values in Table I run from 70 to 286 with no unit printed; "non-interconverting" is an assumption of the paper ("Let us make the assumption"), not observed in it. |
| "LISTED ONLY: CEN row ... (not opened in this pass)" | Now read at full text from the page images. |
| The census source list (row S016) names among the premises "equilibrium ratio (I+1):I of the ortho to para statistical weights ... so that 3:1 gives I = 1/2" and "Pauli antisymmetry" | Neither the ratio (I+1):I, nor the value 1/2, nor Pauli's name, nor the words ortho and para for hydrogen appear in the paper (ortho- and para-helium appear once, p. 484). |

## Not read

- Everything else of volume 115 A, except that the end of Tomlinson's paper (p. 483 top) and the start of Aston's lecture (p. 487) were seen in the text layer.
- None of the cited papers: Hund, Hori, Heisenberg, and the five specific-heat papers. Hori's companion paper was not reached.
- The Particle Data Group database was not consulted: the row's value is not taken from the Group.
