**State: DONE, Sat 5 December 2026, 23:39 PST (by `date`; work from 23:26).** LEAN-WRITER-1, the one Lean writer of `LEAN\patterns` for two tasks: L7 (rule 11, the tau's rest energy at full precision, DATA-1 H4) and C9 (CHECK-LIB-ROLLS-OCCUR-AT, wording only). The root was broken at no point: both edits were compiled first as scratch copies against the root's built files (`lake env lean`, exit 0). After that, the time from the first write in the root (23:35:33) to the end of the successful build (23:37:00) was 87 seconds. Work files: `reviews\LEAN-WRITER-1_work\`.

# LEAN-WRITER-1 · hand-back

## Files written in the root (each backed up beside itself first, byte-identical, checked with `cmp`)

| File | Backup | SHA-256 before | SHA-256 after |
|---|---|---|---|
| `Patterns\Finite\Numerics.lean` | `Numerics.lean.before_lw1` | `1452e4198a3553aa3f982d2c9d2d7b7b93e84fba98a49de2bcf5de7bb1544dc3` (equals the SHA-256 DATA-1 read) | `1e5c976a69f15ac8fb812baa3f2ffbfba94ac029d46ae2cec4672fabe235ea62` |
| `particle-patterns\ParticlePatterns\Handedness.lean` | `Handedness.lean.before_lw1` | `dd45e47e53bbaf918f0474aa89d1592a39aabe5379e867166d413909f5537609` | `94deff0c573eb3793d04423e24ad3eb334c68b580bc7840efe3ce4f5322da0ca` |
| `reports\scripts\gen_numerics.py` (DATA-1 H4 item 1) | `gen_numerics.py.before_lw1` | `d42c60f72609313e6e787eb407e263cf287c249e151e83ae6b9bf1851fa2041a` | `633a974e5b217f0d9e57b4ccbe905a9e21e7b4377d1999e01ccda5a4de8d0b9c` |

The backups end in `.before_lw1`, not `.lean`, so no build picks them up. Full diffs: `LEAN-WRITER-1_work\numerics.diff`, `handedness.diff`, `gen_numerics.diff`. Handedness keeps its CRLF line ends (505 before, 505 after).

## 1. L7: `Numerics.lean`, DATA-1 H4 items 1 to 4 applied

Every stored value is exact (ℚ). Displayed values are rounded only in comments and docstrings, and each one says how many digits it shows.

**Data block (lines 32 to 35; item 2, with item 1's comment).** Old:
```
-- line 13: 1776.93+-0.09 MeV [S035M; AC]
def mTau : ℚ := 177693/100
def mTauErr : ℚ := 9/100
```
New:
```
-- census-ed5 CEN-0013: 1776.93246513409 +0.08491495391323055 -0.08758019173411406 MeV [S035M; AC] (listing prints 1776.93+-0.09)
def mTau : ℚ := 177693246513409/100000000000
def mTauErrPlus : ℚ := 1698299078264611/20000000000000000
def mTauErrMinus : ℚ := 4379009586705703/50000000000000000
```
`mTauErr` was used nowhere else in the root (searched with Grep over every `.lean` file). In Lean, `mTau = 177693246513409 / 100000000000` holds by `rfl`, `mTauErrPlus = 8491495391323055 / 10^17` and `mTauErrMinus = 8758019173411406 / 10^17` hold by `norm_num`, and `#eval` prints the three rationals (`check_lw1.lean`).

**`lepton_ratio` (item 3).**
- Statement, old: `(0.66666446335 : ℝ) < … < 0.66666446345`. New: `(0.6666646025718945 : ℝ) < … < 0.6666646025718955`.
- Proof: `hc` changed from `42.1536475290098709 42.1536475290098710` to `42.153676768866674982 42.153676768866674983`. `hN` changed from `1883.09937445069` to `1883.10183958478`. The new τ certificate and the new sum replace the old ones in `hS1`, `hS2`, `q1`, `q2` and the two inner `have`s, and the new bracket replaces the old one in the two inner `have`s. The e and μ certificates are unchanged.
- Docstring, old: "I270, I278: the lepton ratio `K = (D_e + D_μ + D_τ)/(√D_e + √D_μ + √D_τ)² = 0.6666644634` to ten places, on the listing values."
- Docstring, new: "I270, I278: the lepton ratio `K = (D_e + D_μ + D_τ)/(√D_e + √D_μ + √D_τ)²` on the database values (census edition 5; `D_τ = 1776.93246513409` MeV, CEN-0013, where the listing prints `1776.93 ± 0.09`) is `K = 0.6666646025718950826253302864740157938852`, 40 significant digits shown (DATA-1, H4: mpmath at 120 digits), with uncertainty `+0.000004793755328017462109629739`, `-0.000004944467443246194869293235` (each listed band mapped exactly, the three joined in quadrature: DATA-1's stated choice). The bracket below proves `K` to fifteen decimals, `0.666664602571895`."

**`held_out_values` (item 4).**
- Statement, old: `|(2 * u - d)^2 - 3.31736| < 5e-6 ∧ |(2 * u + d)^2 - 1776.969027| < 5e-7 ∧ |(mTau : ℝ) - (2 * u + d)^2 - (-0.039027)| < 5e-7`.
- Statement, new: `|(2 * u - d)^2 - 3.317356544421| < 5e-13 ∧ |(2 * u + d)^2 - 1776.969027293157| < 5e-13 ∧ |(mTau : ℝ) - (2 * u + d)^2 - (-0.036562159067)| < 5e-13`.
- Proof: `hτ` changed from `(mTau : ℝ) = 1776.93` to `(mTau : ℝ) = 1776.93246513409`. The e, μ and d certificates and every other proof line are unchanged, and the existing `nlinarith` steps close the tighter brackets.
- Docstring, old: "I278: the two roots on the listing values of `D_e, D_μ`: the lower `3.31736` MeV and the higher `1776.969027` MeV, to their printed places; the held-out `1776.93` leaves the residual `-0.039027` MeV."
- Docstring, new: "I278: the two roots on the listing values of `D_e, D_μ` (they use only these two, so they do not depend on `D_τ`), and the residual of the database's held-out `D_τ = 1776.93246513409` MeV (census edition 5, CEN-0013; the listing prints `1776.93 ± 0.09`). At full precision, 40 significant digits shown (DATA-1, H4: mpmath at 120 digits): the lower root `(2u - d)² = 3.317356544420549906236497020768922007097` MeV, uncertainty `+0.0000001052214801156913408880301`, `-0.0000001052214795155276915008398` MeV; the upper root `(2u + d)² = 1776.969027293157345404408108067437954142` MeV, uncertainty `+0.00003529382522828174530930414`, `-0.00003529382526370036881898521` MeV; the residual `D_τ - (2u + d)² = -0.03656215906734540440810806743795414181689` MeV, uncertainty `+0.08491496124794599493460010`, `-0.08758019884561966421632632` MeV (each listed band mapped exactly, the three joined in quadrature: DATA-1's stated choice). The theorem proves the three to twelve decimals: `3.317356544421`, `1776.969027293157` and `-0.036562159067` MeV."

**Two additions beyond DATA-1's text, for the controlling session to keep or drop.**
- The uncertainties in the two docstrings are added under rule 11 ("with its uncertainty"). Every digit is copied from `DATA-1_work\h4_tau_numerics_output.txt`.
- One clause in the module header. Old: "… (evaluated listing values, **IMPORT**). Inputs that a". New: "… (evaluated listing values, **IMPORT**); the tau's rest energy is the database value of census edition 5 (`quarks/evidence/census-ed5/census.csv`, CEN-0013), every digit with its asymmetric uncertainty (DATA-1, H4). Inputs that a". Without it, the header would name only `particles_summary.md` as the source.

**`gen_numerics.py` (item 1).** The tau row is now read from census edition 5 (row CEN-0013, with node, name and unit asserted) and written as `mTau`, `mTauErrPlus` and `mTauErrMinus`, with item 1's comment line. Every other row is read as before. Its input `evidence/III-pat/particles_summary.md` is not on file (DATA-1), so the generator was tested on a stub rebuilt from the backup's own generated comments (`LEAN-WRITER-1_work\make_stub.py`; output in `generator_tests_output.txt`):
- TEST1: the old generator on the stub rewrites the backup byte-identically, so the stub is valid.
- TEST2: the new generator rewrites the new `Numerics.lean` byte-identically.
- TEST3: on the backup, the new generator changes only the tau lines.

**Numbers check (`check_numbers.py`, output `check_numbers_output.txt`, exit 0).**
- 29 of the 31 numbers of 12 or more digits on the changed lines appear verbatim in DATA-1's saved outputs. The other two, `0.7148419060813377` and `10.2790259995779756`, are the existing e and μ certificates, unchanged and only moved onto reformatted lines.
- Each 40-digit value has 40 significant digits.
- Checked exactly with `Fraction`: the rationals equal the census decimals, `lo² < mTau < hi²` holds, `0.6666646025718945 < K < 0.6666646025718955`, and each 12-decimal display is the correct rounding of its 40-digit value.

**The roots do not change: confirmed in Lean** (`LEAN-WRITER-1_work\check_lw1.lean`, run with `lake env lean` from the root, exit 0; output `check_lw1_output.txt`):
- A meta check on the built `held_out_values`, with its `let`s substituted, prints: `lower root conjunct mentions mTau: false; upper root conjunct mentions mTau: false; residual conjunct mentions mTau: true`.
- `LW1Check.roots_unchanged` derives the previous edition's two root conjuncts, `|(2u − d)² − 3.31736| < 5e-6` and `|(2u + d)² − 1776.969027| < 5e-7`, from the new `held_out_values`.
- The certificate lines for e, μ, b, u and d in `held_out_values` are byte-identical to the backup.

## 2. C9: `Handedness.lean`, docstring of `separation_test`, wording only

Line 484. Old: "conservation, `ConservationAxiom.rollsOccur_degenerate`), supplies the face". New: "conservation once one option passes, `ConservationAxiom.rollsOccur_degenerate`), supplies the face". The sentence now reads "…over every input vector it is degenerate with conservation once one option passes…", which is C9's exact text. The new line is 98 characters. No statement or proof changed; this is the only changed line in the file.

## Builds and exit codes (from `LEAN\patterns`, the folder with `lakefile.toml`; `particle-patterns` has no lakefile of its own)

- Before the edits, `lake build <t> --no-build` returned exit 0 for all five targets below. They were up to date, so only these edits caused rebuilds.
- Scratch compiles, run against the root before any edit, both with exit 0 and no errors:
  - `lake env lean NumericsNew.lean` (42 s). Its warnings all sit in unchanged theorems (`q_scaling_family`, `resolution_instances`, `tide_reading`, `impulse_residual`) and were there before.
  - `lake env lean HandednessNew.lean`, with no warnings.
- `lake build Patterns.Finite.Numerics ParticlePatterns.Handedness Patterns ParticlePatterns Pilot.Pages.InternalSpaces.Electric.E1.Main --log-level=error` gave **exit 0** ("Build completed successfully (18663 jobs)"; log in `LEAN-WRITER-1_work\build_run.txt`). It rebuilt:
  - ParticlePatterns.Handedness, ParticlePatterns, Patterns.Finite.Numerics and Patterns;
  - Pilot.Pages.InternalSpaces.Electric.E1.Targets, Proofs, Witnesses and Main. These are every module that imports `Numerics` or `Handedness`, directly or through another module.
- After the build, `--no-build` returned exit 0 for all five targets.
- Not built: `Pilot.ReadFinite`. It also imports `Numerics`, but it is a read driver that writes JSON, it is not in the `Pilot` aggregate, and it had no `.olean` before, so building it would have run its writes.

## Axioms (`#print axioms`, `check_lw1_output.txt`)

```
'Patterns.Finite.Numerics.lepton_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Numerics.held_out_values' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Numerics.mTau' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Numerics.mTauErrPlus' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patterns.Finite.Numerics.mTauErrMinus' depends on axioms: [propext, Classical.choice, Quot.sound]
'ParticlePatterns.Handedness.separation_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'LW1Check.roots_unchanged' depends on axioms: [propext, Classical.choice, Quot.sound]
```
A search of both files for `sorry`, `admit`, `native_decide` and `axiom` declarations found none.

## Not done here (DATA-1 H4 item 5 and its "other places"; for their owners)

- The published copy in `particle-reconstruction-lean-proofs` (its Numerics, and the README rows I.TEST.lepton and I.TEST.heldout.values).
- `reports\LEAN-3_claims.json`, `plan\PROOFS.json`:4611 and 4613, and the catalog's generated rows: each is regenerated from the docstrings.
- `docs\particle-tau\SPEC.md`:95 and H4: close H4.
- The published `Patterns.md` and `.html` pages: the author's.
- `internal-wave-speed\reports\review_recompute.py`:25.
- `Census.lean` and `Pilot\MF\DataClosures.lean`: the census row's printed text, for the census's owner.
- The other C-corrections of CHECK-LIB-ROLLS-OCCUR-AT (C1 to C7) were not in this brief and were not touched.

## Rules

- Rule 11: every value is stored exact, and every display says how many digits it shows.
- Rule 9: nothing was weakened. The brackets are tighter: K to fifteen decimals where it was ten, and the roots and residual to twelve decimals where they were six or seven.
- Rule 10: no rule is offered.
- Rule 8: the change touches no premise of general relativity.
- Laws added: none. Imports underneath: the PDG reduction of D_τ ("mν = 0", IMPORT) and the comparison literature's K = 2/3 (IMPORT, a red flag, and nothing here rests on it), as DATA-1 lists them.
- Nothing was written in `patterns_codex`, `patterns_codex2`, `gemini` or any `Drafts\` folder.
