# BUILD-wf-curvature: hand-back

**State:** DONE, Sunday 6 December 2026, 07:16 PST (by `date`; started 06:46). THEORY_COMMON read; GR_PROMPT.md read; PROOF_GATE.md read. First-pass page built: `TR\docs\wf-curvature\wf-curvature.html`, with `parts\`, `tools\`, `cards.json`, `OPEN_PROOFS.json` (added on the coordinator's message of this morning), renders in light and dark. Nothing derived, nothing proved; every result is called from its carrier. Next: the review of the page (T8), and DERIVE-WAVE-READING (T1) for card W1. No other file changed; no sub-agents; no `lake`; no push.

## 1. The title, and why it is that strong

*The Curvature Is the Mathematical Curvature on M3,1 of the Clock Rate and the Rulers: Every Component Wherever They Do Not Change in Time and No Term Joins the Time and a Place, and the Factor Between Places as That Curvature Integrated Along Every Straightest Path of the Rulers from the Slope of the Clock Rate at Its Start*

- It is the SPEC's F.1 title, made exact to its carrier in one place. F.1 ends "…Integrated Along a Path". The carrier (`clock_along_straightest_path`) holds along every straightest path of the rulers, and the integral needs the clock rate's slope at the start as data: f(γ(b)) = f(γ(a)) + (b − a)(f∘γ)′(a) + ∫(b − s)C f ds. "Along a Path", with no start slope, is wider than the carrier by omission; the title now names both. Nothing is weakened: the class and both halves are as F.1 has them.
- "Every Component …": `still_metric_curvature` with the two antisymmetries gives every component for the whole class (REV-9).
- Not in the title: the wave reading. F.1 says it may be added only once W1 is proved and reviewed. The page says so (Section 5, gap W1).

## 2. Each claim with its carriers (5 points)

| Point | Claim (at the carrier's strength) | Carriers | Status |
|---|---|---|---|
| 2.1 | "Curvature" = the Riemann curvature of ĝ = −C²f²dT² + h on M3,1, for every metric with two continuous derivatives; a function of M3,1, not of the internal spaces; the factor between places is this curvature read along a path, not a second definition | `christoffel`, `riemann`, `ricci`, `scalarCurv`, `metricInv`, `pd` (DEFINITION, in a non-general file; LO-17); `arrangementMetric`, `arrangementMetric_det` (REV-8); the author, 3 Dec and 30 Nov (HINT) | carried |
| 2.2 | Every component for every f > 0 and h of the class (C³ on an open V, no time dependence, no time–place term): R₀ᵢ₀ⱼ = C²f∇ᵢ∇ⱼf; R⁰ᵢⱼₖ = Rᵏᵢⱼ₀ = 0; spatial = h's; R₀₀, R₀ᵢ, Rᵢⱼ, R, ĝ⁻¹; C_n; Σ C_n = Δ_h f/f = R₀₀/(C²f²); R(a,b,a,b) = −G_h(u,u) | `still_metric_curvature`, `clock_curv`, `clock_curv_sum`, `space_curv_across` (REV-9); steps `christoffel_blocks`, `covHess_spatial`, `ricci_00` | PROVED |
| 2.3 | Along every straightest path of h in V: (f∘γ)″ = C_γ′(f∘γ), the integral form, and C_γ′(s₀) = the second derivative of f(γ(s))/f(γ(s₀)) = 1/Γ at s₀; with the clock step, f > 0, a continuous integrand and A3.3 at the ends, 1/Γ = exp(W/C²) | `clock_along_straightest_path`, `clock_curv_from_factor` (REV-10); `bridge_between_two_places` (0) (REV-9, REV-10); `clockStep_from_conservation` (REV-10) | PROVED |
| 2.4 | The wave function reads f and h at every place of every member of the class | none yet: card W1 `curvature_read_by_waves`; derived on file for a still, round arrangement only (II-R (R1), U.2), on identical own standards (UNTRACED) | OWED |
| 2.5 | Σ C_n = Δ_h f/f; the divergence form; law (T): conservation through every box ⟺ (C²/4πG)∫_B √det h Δ_h f = M(B), and on every bounded measurable set with closure in V | `clock_curv_sum`; `laplacian_divergence_form`, `conserved_iff_clock_curvature_totals` (REV-10; called from Document 6) | PROVED |

**Where the page says less than its carrier:** none in substance. Two places say a carrier's content in another form: `laplacian_divergence_form`'s third conjunct (Σ ĝ^ab∇_a∇_bF = h^ab∇_a∇_b f) is folded into "R₀₀ = C²f·h^ab∇_a∇_b f" (3.5 (ii)); `bridge_between_two_places` is called for conjunct (0) only, since that is all 2.3 uses (its other conjuncts are Document 6's 3.3 and are linked there). Every Lean statement is printed in full in Appendix C.

**Lean cited:** 32 declarations, read at the release tag `gr-site-v2.26.0` of lean-proofs (commit a58d2f80, identical to `main`; the cited files are unchanged since gr-site-v2.24.0). 15 theorems: 14 PROVED with their review, 1 PROVED, REVIEW PENDING (`ray_frequency_from_crests`, cited only as a result of the G2 search). 17 definitions. Links use the release tag, as the published pages do; physics proofs link physics-proofs at the same tag.

## 3. Owed items, each with its holder

1. **W1** `curvature_read_by_waves` (2.4): DERIVE-WAVE-READING (T1), then its CHECK (T2), FREEZE (T3), the Lean writer of `LEAN\gemini\` after its current writer has finished (T4), REV-LEAN (T5), the physics derivation (T6). Inside it: HW-1 and HW-2, UNTRACED (the derivation tests HW-1 from A3.2 with GRN-26/G36).
2. **WT**, the curvature where f and h change in time or with a time–place term: the line of gr-field-equations and Document 5 (stub A5:12, NU-4, LEAN-OPEN row T). Cannot be frozen now.
3. **The values of the curvature for a given arrangement that is not round**: Document 6's NU-1, carried as Document 6 words it; a derivation on Document 6's line by the author's method (f · dr step by step with point amounts), per THEORY_COMMON 2a. Holder: gr-field-equations.
4. **LO-17** (the definitions into a general file): the Lean library.
5. **The steps of CurvatureAlongPaths** (LEAN-OPEN 4.1): the library's review.
6. **W2**: not written; no claim needs it (G7).

All seven rows are in `OPEN_PROOFS.json` (W1, HW-1, HW-2, WT, the values, LO-17, the steps).

## 4. The checks

- `tools\check.py`: **PROBLEMS 0** (`CHECKS_check.txt`): 141 Lean links, each opening a declaration of the named name at the tag; 13 physics-proof links to 5 files at the tag; 34 links to the relativity site, every page and id found in the published clone; ids unique, 74 in-page links resolve; E1 to E3 in five parts; a hypotheses table in each of 3.1 to 3.5; no message number and no local path; no forbidden word in our own sentences; no version number outside Appendix C; W1 never marked PROVED. Reported, not failed: one "solution" (A6: "no solution of field equations is used").
- `check_words.py`: 0 in our own sentences (2 in code: the ids `wf-born-rule`, set as code). `check_numbers.py`: APPROX 0, CHOICE 0, VALUE 0; quoted 82; numerals 1079, mostly Lean text in Appendix C. I read every number word outside Appendix C: each is a count of the page's own parts, a number of derivatives or coordinates, the number of antisymmetries, a unit, or a description of an older result's scope. None picks a case. `check_local_links.py`: 74 local links, 0 problems.
- Rendered with headless Edge, light and dark, 16 blocks each (`renders\`). I looked at the top, E1 to E3, the four pictures, 3.4 and Section 5. They read in both themes. One label of Picture 3 overlapped its axis and was moved. In a still screenshot the animated curves of Pictures 3 and 4 show part-way.
- The author's quotations: 20 checked character for character against his archives, 0 missing. Two more were checked by hand: msg_697 and msg_493, and msg_58 through its file.

## 5. Premises, labelled as the coordinator asked (DERIVABLE / JUST IS / OBSERVATION / IMPORT), and whether the Granularity or the Collapse could carry each

| # | Premise | Label | Granularity / Collapse |
|---|---|---|---|
| P1 | The definition of curvature (Christoffel, Riemann, Ricci, scalar) | JUST IS: registry 1.0 (Space and time, M3,1); the formulas are mathematics | Neither carries the definition. Granularity could bear on the class's smoothness at the smallest scale, which is not yet examined |
| P2 | "Curvature" names that definition (the author, 3 Dec) | JUST IS, with P1 (the word's meaning; a HINT that points to the definition) | no |
| P3 | Curvature is a function of M3,1, not of the internal spaces (the author, 30 Nov) | DERIVABLE: whether a curvature of the internal spaces enters is a question the mathematics of the Geometry could decide. The author's later words set it aside here | Granularity: the internal spaces' sizes (the strengths tied to sizes, only under P-T8). Collapse: it acts on each internal space on its own (a decay). Both are relevant to the earlier words (7.4), not to this page |
| P4 | The class (C³, f > 0, h positive definite, no time dependence, no time–place term) | DERIVABLE: which f and h a distribution has is Document 6's 6.1 and 6.3; the regularity is not derived | Granularity could carry the smoothness question; the Collapse (registry 2.3, it happens at all times) bears on the time-dependent class WT |
| P5 | The path is a straightest path of h | mathematics, chosen; not a premise of physics | no |
| P6 | The clock step C²∇f = f·w | DERIVABLE, and derived (A3.1, A3.2; REV-10) | Collapse: it obeys conservation (registry 2.1), which A3.1 states |
| P7 | A3.2 (one factor f for every energy at a place; dτ = f dT) | JUST IS candidate: an axiom of the conservation laws, not on the registry (the registry holds the attributes, the Collapse and the fixed values) | Granularity could carry it: if every energy at a place is a whole number of s*·ω (E = n s* ω, GRN-26), one factor f on ω converts every energy. This route is named for DERIVE-WAVE-READING |
| P8 | A3.3 (f·m = 𝓜 at a place and for each box) | JUST IS candidate, with P7 (the definition of conservation each observer writes) | Collapse: it obeys conservation (registry 2.1) |
| P9 | SA-4 (a reading belongs to the observer that makes it) | JUST IS candidate (a definition that adds no law) | Granularity: "rulers of one make" could be made exact by whole units of a standing wave; the Collapse registers a reading. Neither is on file |
| P10 | HW-1 (the same own rate at every place) | DERIVABLE candidate (A3.2 with Granularity's E = n s* ω); UNTRACED until then | Granularity, yes (the route above); Collapse, no |
| P11 | HW-2 (the same own wave number at every place and in every direction) | DERIVABLE candidate, no route on file; UNTRACED | Granularity: whole units of the wave's own wavelength (the standing-wave axiom); Collapse, no |
| P12 | H-P (the amount read through a boundary is the law each observer writes) | DERIVABLE in part (`law_from_point_amount` derives the law from point amounts); HINT for the reading | no |
| P13 | The totals M, a finite signed measure | DERIVABLE (A3.1 for a continuum; mathematics) | Granularity: amounts in whole units are one instance of a measure; Collapse: it keeps the total (registry 2.1) |
| P14 | The older round reading (II-R, U.2) | IMPORT (an assistant's derivation; a roadmap only, 7.3) | — |
| P15 | Identical own standards in that reading (OPL-0295) | IMPORT / UNTRACED, the same as HW-1 | as P10 |
| P16 | E = n s* ω for a complete spin packet of one frequency (GRN-26/G36) | IMPORT (on file as "Imported result") | Granularity carries s* (registry 3.1, anchored by Planck's constant, OBSERVED); the relation itself may be derivable from Q = n s* |
| — | C, the unit of every speed | JUST IS: registry 3.2 | — |
| — | Where a potential energy's rest-energy equivalent sits | not used (the author, 3 Dec: "we don't know how the universe encodes the rest energy") | — |

## 6. Read against the brief, reported

- **The brief's phrase "including the internal spaces as the Geometry has them".** The SPEC's d1 and the author's later words (30 Nov: "curvature is a function of m3,1 not m3,m1,<internal spaces>"; 3 Dec: "It's just the mathematical definition of curvature on m3,1") set the curvature on M3,1 only. The page reads the phrase that way. It names the Geometry whole (M³ + M¹ + seven internal spaces, "+" claiming no product), says the curvature is that of M3,1, and puts the earlier words (27 Nov item 5, 10 Nov "Internal spaces too", 13 Nov "I'm not convinced") in 7.4 as a reported alarm. If the phrase meant that the curvature of the internal spaces should enter this page, that is the author's to say; nothing on file derives it.
- **The SPEC's question b1 is not carried as a question.** THEORY_COMMON 2a, written after the SPEC, says never to ask the author what "this" covered and never to send him "not yet understood" about the rulers. The page carries Document 6's NU-1 in Document 6's own words. It lists the values of the curvature for an arrangement that is not round as a derivation on Document 6's line, by his method.
- Links to the sibling documents (`wf-born-rule`, `force-gravity-overlap`, `force-weak-overlap`, `force-strong-overlap`) name the ids only. Their pages are being built now, so no relative link was written.

## 7. For the author

This page says what "curvature" means everywhere in this part of the index: the plain mathematical curvature of the metric that the clocks and the rulers make, on M3,1. It shows, from proofs already checked, that every piece of that curvature comes straight from the clock rate and the rulers, with no field equations needed. Added up along a straightest path, the curvature gives the same ratio of clock rates that the integral of f · dr gives. One thing is still owed: the proof, for every arrangement, that identical standing waves read the clock rate and the rulers, so that the curvature is the curvature of the wave function's rate of oscillation. It is done today for a round arrangement only, and its plan is on the page. I read "including the internal spaces" in your brief against your later words of 30 November and 3 December. If you meant something more, please say.

## 8. Tokens

About 230 000 tokens in all, by my estimate: reading the brief, the SPEC, the rules, Document 6's 3.3, 3.4, 7.4 and E-blocks, the cited Lean, BRIDGE_PROOF Part G, II-R's wave section, SA-4, v0.6 result 14 and the author's messages (about 2 900 lines), then writing about 1 000 lines of parts and tools. Rendering and looking added about 20 000. No sub-agents.
