# Reading of Wen and others 2026: the figures, the Supplementary Materials and the data set (wen_2026_supplement)

Read by a reader (Claude Opus 5.5) on 18 December 2026, between 18:51 and 18:59 PST (02:51 to 02:59 UTC on 19 December), for the lead. Not the author's words. Quotations are the source's, word for word; everything outside quotation marks is my wording of what the source says. Eye estimates from pictures are marked as such and are not source numbers.

## 1. The source

- Article: Wen YL, Tian LM, Wang Y, Zhang S, Li C, Li J, Wang E, Yan H, Zhu SL. "Direct experimental test of Feynman's path integral postulates with single photons." Sci. Adv. 12(35), eaeh1011 (2026). doi 10.1126/sciadv.aeh1011; PMID 42647606; PMCID PMC13510607. Licence CC BY-NC.
- Supplementary Materials: one PDF, `sciadv.aeh1011_sm.pdf`, which the PMC page lists as "(5.3MB, pdf)"; its contents as the article names them: "Supplementary Text", "Figs. S1 to S6", "References"; one section is named in the main text: "the “Feynman’s propagator formula and his two postulates in path integrals” section in the Supplementary Materials".
- Data set: "Wen, Yong-Li; Tian, Li-Man; Wang, Yunfei et al. (2026). Direct experimental test of Feynman's path integral postulates with single photons [Dataset]. Dryad. https://doi.org/10.5061/dryad.x0k6djj14" (the Dryad page's citation). "Published Jun 30, 2026 on Dryad." Licence in the page's metadata: "https://spdx.org/licenses/CC0-1.0.html". "Jun 30, 2026 version files 962.14 KB": 19 files (section 9).

## 2. How read

Everything fetched is in `fixing\readings\source_wen_2026_supplement_untrusted\` (untrusted data; nothing in it was run). One plain request per address, generic client name.

| File saved | Address | Time (UTC, 19 Dec 2026) | sha256 | What it is |
|---|---|---|---|---|
| `pmc_article_page.html` (307,946 bytes) | https://pmc.ncbi.nlm.nih.gov/articles/PMC13510607/ | 02:51:42 | 4af4991a9e3da7d28f82670a7f038dd7e47eca3748a4757845ee16f3e9214c44 | The article's PMC page: the same full text as the lead's XML, the figure links and the supplement's link and size |
| `REFUSED_pmc_bin_sciadv.aeh1011_sm_pdf_pow_challenge.html` (1,816 bytes) | https://pmc.ncbi.nlm.nih.gov/articles/instance/13510607/bin/sciadv.aeh1011_sm.pdf (the supplement link on the PMC page) | 02:51:53 | 39693b475d4d5d5cd89b573c69f5e3585717897394b7c0ecc36dd171bb502829 | NOT the supplement: a page "Preparing to download ..." holding a proof-of-work check ("POW_CHALLENGE", "POW_DIFFICULTY"). REFUSED to an automated request. Not pursued. |
| `REFUSED_science_org_suppl_sm_pdf_http403.html` (5,392 bytes) | https://www.science.org/doi/suppl/10.1126/sciadv.aeh1011/suppl_file/sciadv.aeh1011_sm.pdf (the journal's supplement address) | 02:52:14 | d38ef6fb9df90ea52c9cbc21540cd36138b82595610239acc9a2cc0bdd86453a | HTTP 403. REFUSED. Not pursued. |
| `sciadv.aeh1011_f1.webp` (86,950 bytes, 1600×1785) | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/02ce/13510607/1097e8ab3b96/sciadv.aeh1011-f1.webp | 02:51:55 | 1ccfb492c6e707e4985bc59db5c28d27465e4b859a638429450098d799f7b118 | Figure 1 (viewed) |
| `sciadv.aeh1011_f2.webp` (70,824 bytes, 1600×1126) | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/02ce/13510607/49946ce1b16d/sciadv.aeh1011-f2.webp | 02:51:55 | 330c96c2a06e183e915259a3cff39f1e75f18a9817f364007dddf13b10d6ff90 | Figure 2 (viewed) |
| `sciadv.aeh1011_f3.webp` (53,954 bytes, 1600×1307) | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/02ce/13510607/3e80f3751a47/sciadv.aeh1011-f3.webp | 02:51:54 | 202c33d5ddf5f70bfc8474cbd07e8608f4339d9ca70be1ecb54f656b9b72f808 | Figure 3 (viewed in full) |
| `sciadv.aeh1011_f4.webp` (48,138 bytes, 1599×430) | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/02ce/13510607/c292f80bd059/sciadv.aeh1011-f4.webp | 02:51:55 | 5692e597f50df4f947d1e0e42c5a8df197586aa4091c53cf54d44c1991c01516 | Figure 4 (viewed) |
| `dryad_dataset_page.html` (66,703 bytes) | https://doi.org/10.5061/dryad.x0k6djj14, which led to https://datadryad.org/dataset/doi:10.5061/dryad.x0k6djj14 | 02:52:16 | 43d3ab0318d2e717958d266d3beb044ea48d4430fb32ac865f9edaf102adc831 | The data set's page: the file list with sizes, and its README shown in full as text (read in full) |
| `REFUSED_dryad_file_stream_4840526_Fig3xlsx_anubis_challenge.html` (6,978 bytes) | https://datadryad.org/downloads/file_stream/4840526 (the page's link for `Fig3.xlsx`) | 02:52:38 | 6b132114159df84ac3e29f6808f8503ad733df6e11f64c475c098adaf6e2cab4 | NOT the file: an "Anubis" proof-of-work page ("Validating..."). The data set page also says: "You must be logged in to download these files". REFUSED. No other Dryad file was requested. |

What I read: Figures 1 to 4 as images (no number is printed on any of them apart from axis ticks and labels); the Dryad page with its README, in full; and again the main text (the lead's `premise2\source_wen_2026_pmc13510607_untrusted\fulltext.txt`, and the formulas of interest in `fulltext.xml`, read from the MathML structure) for the methods and the definitions of the measures.

What I could NOT read: the Supplementary Materials PDF (refused at PMC and at the journal), and every one of the 19 Dryad files (login and proof-of-work check). So no number from Figure 3, from any supplementary figure or from any data file is available at its printed digits. Section 10 lists the routes not tried.

## 3. What was done (apparatus and procedure)

- Light: "The single photons are generated via spontaneous parametric down conversion (SPDC) (52, 53). The single-photon source exhibited a second-order correlation function gc(2)≈0.234±0.015 with a center wavelength of λ=795 nm." (section "Experiment"). Fig. 2(A) caption: "Single photons with Gaussian transverse mode emerge from a single-mode (SM) fiber 1. A half-wave plate (HWP1) and PBS (PBS1) prepare horizontal polarization ∣0〉. A beam splitter (BS) reflects 10% for photon number normalization."
- Preparing a photon at one place at the start of a step: Fig. 2(B): "PBS2 splits light into ∣0〉 and ∣1〉 polarization branches. The ∣0〉 branch passes through CYL and slit, projecting onto position state ∣xk−1〉; the ∣1〉 branch remains unchanged. Recombination occurs at another PBS3. Piezo-driven prism stabilizes optical path difference. An 852-nm reference laser stabilizes Mach-Zehnder interferometer (MZI), with optical power detector (PD) providing feedback." The slit: "a 15-μm slit".
- Moving the start in time and place: Fig. 2(C): "4f-system1 (equivalents to two convex lenses) maps slit exit wavefront to evolution region (see Materials and Methods). Initial time tk−1 adjusted via slit-to-4f-system1 distance; position xk−1 controlled by slit and CYL translation." Step in time: "ϵ=tk−tk−1=15 mm/c".
- Reading out: Fig. 2(D): "Second 4f-system2 relays wavefront at measurement positions (z=ctk) to ICMOS camera (CISS, 2DSPC). The camera gated by SPDC idler triggers (see Materials and Methods). Longitudinal camera adjustment accesses different tk planes. Q/HWP and PBS4 enable pointer expectation measurements." And: "Camera pixel positions corresponded to projection locations. Before detection, polarization measurements were performed in four bases: two diagonal bases [∣+〉 ... and ∣−〉 ...] and two circular bases [∣R〉 ... and ∣L〉 ...]. Camera readouts in these bases provided the expectation values."
- Figure 2's drawing also labels "SM Fiber 2", "HWP5", "PBS5", "HWP6", "PBS6" and "PD", on a path drawn in a second colour that ends at the PD; the caption names the "852-nm reference laser" and the "PD" but not the fibre (that this drawn path is the reference laser's is my reading of the picture). The beam the BS reflects is drawn running to the camera's side of the table; the Methods name a "single-photon reference beam" for "Real-time normalization".
- The grid: "x∈[−48.72,μm,48.72,μm] (N = 17) and time domain τ=5ϵ=75 mm/c (M = 5). We measured all individual propagators in this region and the spatial distribution Pe(xp5,t5) for initial space-time point (xi=x0=0,ti=t0=0), without disturbing photons at intermediate times."
- Each single step is measured with its own preparation: a photon is placed at x_{pk−1} at t_{k−1} by the slit in the ∣0〉 branch, travels one step of 15 mm/c, and is read at t_k (Fig. 1(C): Û at t2, T̂(t3 − t2), ⟨x_p3∣, "⟹ K(x_p3, t3; x_p2, t2)"). No photon in a single-step measurement came through an earlier step.
- The five-step distribution Pe is a separate measurement: photons from x0 = 0 at t0 = 0, read at t5, "without disturbing photons at intermediate times". The text read does not describe its preparation beyond this sentence.

## 4. What an instrument registered

1. **Camera images.** The ICMOS camera's images, as grayscale values over two coordinates. The Dryad README (file `FigS1B-L.xlsx`, and likewise `-Minus`, `-Plus`, `-R`): "The first column and the first row of the table represent the coordinates x_{p3} and y_{p3}, respectively, in units of δx. The remaining values are the grayscale values of the image acquired by the ICMOS camera when projected onto the polarization basis |L⟩." (`FigS1B-PSI.xlsx`: "... the grayscale values of the image acquired by the ICMOS camera when measuring the probability distribution.") These are the raw readings for one sample propagator measurement at t3. NOT OBTAINED (refused). No other raw camera image is in the data set's file list.
2. **The five-step camera distribution Pe(x_f).** Figure 3 caption: "Triangle symbols (Δ): Measured probability distribution Pe(xf,tf) (ICMOS direct measurement)". In the data set, column "P_e(x_f)-exp. : Experimental results of probabilities P e (x f ), in arbitrary units (a.u.)." of `Fig3.xlsx` (NOT OBTAINED). On Figure 3 no number is printed; my eye estimates are in section 11. The README lists no standard-error column for Pe; on the picture no error bar is visible on the triangles.
3. **The source's correlation number:** "gc(2)≈0.234±0.015" (section "Experiment"). How it was obtained is not printed in the text read.
4. Not printed anywhere in the text read: numbers of detected photons, rates, exposure or gate times, pixel size, how a two-dimensional image is reduced to the 17 values at x_f, and how the four basis images give ⟨σ̂x⟩ and ⟨σ̂y⟩.

## 5. What came through a model

1. **Each single step K.** From camera readings through the pointer method, Materials and Methods, equations (10) to (24). The chain as printed: the coupling "Uˆ=Tˆ(f/c)⊗∣1〉〈1∣+πˆpFˆ⊗∣0〉〈0∣ (12)"; the approximation "Tˆ(f/c)∣ψ(tk−1)〉≈∣ψ(tk−1)〉" when "a≫λ", with "xk∈[−0.0487 mm,0.0487 mm], λ=795 nm, a=0.57 mm, and f=25 mm", "the trace distance ... T=1−∣〈ψ(tk−1)∣Tˆ(f/c)∣ψ(tk−1)〉∣2<3.41×10−6"; the pointer state at x_pk (equation 19); then equation (20): ψ*(x_pk, t_k)·Φ(t_{k−1})·K(x_pk, t_k; x_pk−1, t_{k−1}) = [⟨f_k∣σ̂x∣f_k⟩ + i⟨f_k∣σ̂y∣f_k⟩]. The phase of ψ* is replaced by one common phase: "In our experiment, the Gaussian beam with large waist results in a nearly collimated beam, implying a uniform phase distribution of ψ(xpk,tk) on the x axis. Under this condition, we have an approximation of ∏k=1Mψ∗(xpk,tk)≈eiγ∏k=1M∣ψ∗(xpk,tk)∣"; "The SD of γ across all ϕ is <1.63×10−4rad." Result, equation (23): K(x_pk, t_k; x_pk−1, t_{k−1}) = [⟨f_k∣σ̂x∣f_k⟩ + i⟨f_k∣σ̂y∣f_k⟩] / (Φ(t_{k−1})·∣ψ*(x_pk, t_k)∣), where "∣ψ∗(xpk,tk)∣ can be directly obtained from the ICMOS" and Φ "can be eliminated through normalization". The model's name in the source: "this first quantization approach is a standard and reliable approximation for paraxial propagation", with the photon "described by a nonrelativistic particle of effective mass m=pz/c=2πℏ/(λc)" (equations 6 and 7). (The source also writes, of its own approach: "Although a rigorous treatment of photons requires quantum field theory" [SOURCE TERM].)
2. **Each path's contribution ϕ_j.** Calculated as a product of measured single steps, equations (5), (9), (22), (24): ϕ_j = ∏_{k=1}^{M} [⟨f_k∣σ̂x∣f_k⟩ + i⟨f_k∣σ̂y∣f_k⟩] / (N·∏_{k=1}^{M} ∣ψ*(x_pk, t_k)∣), "where N=∏k=1MΦ(tk−1)". No path is measured; "This decomposition reduces measuring ϕj to successive measurements of individual propagators."
3. **Pq and Pc.** "Pq(xf,tf)=∣∑jϕj∣2 ... and Pc(xf,tf)=∑j∣ϕj∣2 ..., where ϕj can be derived from Eq. 9 after measuring the propagators". Each over "83,521 (174) paths for fixed initial and final space-time points".
4. **The theory curves and theory values.** Pqth, Pcth (Figure 3: "The curves are theoretical predictions (solid = Pqth, dashed = Pcth)"), Kth ("the ideal propagator derived from analytical expressions"), and the action of each path: "the discrete free-particle Lagrangian πℏ(xpk−xpk−1)2/(λcϵ2), summed over all segments as Sj=∑k=1MLkϵ", "with the classical path’s action as reference zero". No reading enters these.
5. **The measures** (definitions read from the MathML; Σ and fraction structure as printed):
   - Single-step fidelity, equation (27): F = ∣∫_{−Δx}^{Δx} Kth*·Ke dx_pk∣² / (∫_{−Δx}^{Δx} ∣Kth∣² dx_pk · ∫_{−Δx}^{Δx} ∣Ke∣² dx_pk), "where Δx=48.72 μm corresponds to the experimental measurement range." Value: "98.5%".
   - Single-step error: R_K = (1/17) Σ_{x_pk} 2∣Ke − Kth∣ / (∣Ke∣ + ∣Kth∣). "The mean value of RK for all 17×5=85 combinations of xpk−1 is R¯K=(8.17±3.50)%."
   - Postulate I: R_q = (1/17) Σ_{x_f} ∣2[Pq(x_f) − Pqth(x_f)] / (Pq(x_f) + Pqth(x_f))∣, "Rq=4.45%"; F_p1 = (1/17) Σ_{x_f} ∣⟨ψq(x_f)∣ψth(x_f)⟩∣² / (∣⟨ψq(x_f)∣ψq(x_f)⟩∣²·∣⟨ψth(x_f)∣ψth(x_f)⟩∣²) (the squares on the norms as printed), with "∣ψ(xf)〉=∑j∈Zxfϕj∣j〉", "Fp1=94.4%" (the Introduction prints "94.9%").
   - Postulate II: R_P = (1/N^M) Σ_{j=1}^{N^M} ∣2(P_j − P̄)/(P_j + P̄)∣, "RP=17.4%"; F_p2 = ∣⟨Φ_P2∣Φ_T⟩∣² / (∣⟨Φ_P2∣Φ_P2⟩∣²·∣⟨Φ_T∣Φ_T⟩∣²) with "∣Φ〉=∑j=1NMϕj∣j〉", "Fp2=94.7%".
6. **Simulation.** "we performed a numerical simulation by constructing noisy path probability amplitudes for all NM paths. The noise level was determined from the measured propagator errors, and the MAPE derived in the simulation was RP=18.0%." Plotted in "fig. S3 (Supplementary Materials)"; data set files `FigS3A.xlsx`, `FigS3B.xlsx` ("Numerical simulation for the test of Postulate II").
7. **Calculated settings of the method:** "M′=(3.00±0.0026)×10−3" and "M=(3.95±0.0024)×10−2" ("Using Eq. 16 with experimental parameters ω=0.57 mm, xk−1∈[−48.72 μm,48.72 μm], tk−tk−1=15 mm/c, and δx=5.73 μm, we calculate ..."; "Momentum-space analysis with resolution δp=0.9061 ℏ⋅mm−1 (determined via δp=πds/(fcλ) for slit width ds=15 μm and CYL fc=25 mm/c)"); "α=M/M′>13"; "λx=2πℏ/(Δpx)≈7.16 mm". All calculated, none read.

## 6. The numbers the map asks about (PTH-005, PTH-015)

| Number | Value as printed | Place | Kind |
|---|---|---|---|
| Wavelength | "λ=795 nm" | "Experiment"; Methods | setting as printed; no uncertainty or bandwidth printed |
| Places | "x∈[−48.72,μm,48.72,μm] (N = 17)" | "Experiment" | setting; no uncertainty printed ("nanometer-level precision" claimed in Methods, no number) |
| Step in time | "ϵ=tk−tk−1=15 mm/c"; "τ=5ϵ=75 mm/c (M = 5)" | "Experiment" | setting; no uncertainty printed |
| Spacing named δx | "δx=5.73 μm" | Methods, "Improvements ..." | setting as printed; see section 8, item 9 |
| Figure axis | "x_f/δx" from −8 to 8 (17 places) | Figure 3 | as printed |
| Single steps K, per place pair | NOT PRINTED in the main text; one sample K(x_p3, t3; x_p2, t2) with standard errors in `FigS1C.xlsx` (not obtained); statistics of phases and sizes by Δ = ∣x_pk − x_pk−1∣ in `FigS2A`–`FigS2D.xlsx` (not obtained) | data set README | THROUGH A MODEL (equations 10 to 24) |
| Single-step fidelity | "98.5%" (from "87.6%" in ref. 44) | "Experiment"; Methods | THROUGH A MODEL, compared with theory Kth |
| Single-step error | "R¯K=(8.17±3.50)%" over "17×5=85 combinations"; ref. 44: "R¯K=24.3%" | "Experiment"; Methods | THROUGH A MODEL, compared with theory Kth |
| Five-step camera distribution Pe(x_f) | NOT PRINTED; plotted in Figure 3 (triangles); column "P_e(x_f)-exp." of `Fig3.xlsx` (not obtained); no standard error listed | Figure 3; README | RAW (camera), in "arbitrary units (a.u.)"; the reduction from image to 17 values and the normalization are not described |
| Pq(x_f), Pc(x_f) | NOT PRINTED; plotted in Figure 3 (circles, squares) with "Error bars are SE of 10 measurements"; columns "P_q(x_f)-exp.", "S.E. of P_q(x_f)-exp.", "P_c(x_f)-exp.", "S.E. of P_c(x_f)-exp." of `Fig3.xlsx` (not obtained) | Figure 3; README | THROUGH A MODEL (products of measured steps) |
| Pe against Pq | "the text prints no number" (confirmed): no measure of Pe against Pq is defined or printed in the main text; Figure 3 shows the three sets together | "Test of postulate 1" | — |
| Postulate I, error | "Rq=4.45%" | "Test of postulate 1"; Introduction | THROUGH A MODEL: Pq against THEORY Pqth, not against Pe |
| Postulate I, fidelity | "Fp1=94.4%" (Results); "94.9%" (Introduction) | as named | THROUGH A MODEL: against THEORY |
| Postulate II, size scatter | "RP=17.4%" | "Test of postulate 2"; Introduction | THROUGH A MODEL |
| Postulate II, simulated scatter | "RP=18.0%" | "Test of postulate 2" | SIMULATION (noise "determined from the measured propagator errors") |
| Postulate II, fidelity | "Fp2=94.7%" | "Test of postulate 2"; Introduction | THROUGH A MODEL: against THEORY |
| Paths | "83,521 (174) paths" to each end place; "1,419,857 (175) total paths" | as named | whole numbers (17⁴ = 83,521 and 17⁵ = 1,419,857) |
| Error bars of Figure 3 | "Error bars are SE of 10 measurements." | Figure 3 caption | as printed; what one "measurement" is, is not stated |

## 7. What is independent of what

- Pq, Pc, R_q, F_p1, R_P, F_p2, Figure 4 (A to C), and the supplementary Figs. S2, S3 and S4 (by the README) all come from the same set of measured single steps (85 starting place and time combinations, 17 end places each: 17 × 5 × 17 = 1,445 complex values, my arithmetic). None of them can test another.
- The simulated R_P = 18.0% takes its noise from "the measured propagator errors", so it too rests on the single-step readings.
- F = 98.5%, R̄_K, R_q, F_p1 and F_p2 each compare a measured quantity with THEORY (Kth, Pqth, or the theory state vectors). None compares two readings.
- Pqth, Pcth, Kth and S_j use no reading.
- Pe is the only reading in the source that does not pass through the single steps: photons undisturbed for all five steps. It shares the apparatus, the camera and (by the Methods) the photon-number normalization with the single-step readings. The one comparison in the source that sets a reading against the product of measured steps is Pe against Pq, and it is shown only as Figure 3, with no number.

## 8. What the source does not say (as far as read)

1. The measured single steps place by place (size and phase of each of the 85 × 17 values, with uncertainties) are not printed in the main text, and by the README they are not among the 19 data set files: the files hold one sample propagator (`FigS1C.xlsx`) and statistics grouped by Δ (`FigS2A`–`FigS2D.xlsx`). Whether the Supplementary PDF prints them is not known (not read).
2. No number compares Pe with Pq (or with Pc). The columns needed are in `Fig3.xlsx` (not obtained).
3. No uncertainty is given for Pe: the README lists standard-error columns only for Pq and Pc, and no error bar is visible on the triangles of Figure 3.
4. No relative normalization of Pe, Pq and Pc is stated; all are "in arbitrary units (a.u.)".
5. No grouping of paths by turns. Paths are grouped only by total length "L=∑∣xk−xk−1∣" (Figure 4A) and by action (Figure 4B, 4C). No comparison of the camera with a sum that leaves turning paths out.
6. How the four basis images give ⟨σ̂x⟩ and ⟨σ̂y⟩, and how a camera image is reduced to 17 values, is not printed in the main text.
7. What "10 measurements" are (repetitions of what) is not stated.
8. No photon numbers, rates, exposure or gate times; no uncertainty for F = 98.5%, R_q, F_p1, R_P or F_p2; what the "±3.50" of R̄_K denotes (spread over the 85 combinations, or something else) is not stated.
9. A difference inside the paper (my arithmetic, exact): 17 places over [−48.72 μm, 48.72 μm] are 97.44/16 = 6.09 μm apart, and Figure 3's axis runs x_f/δx from −8 to 8, so 48.72/8 = 6.09 μm per unit of the axis; the Methods print "δx=5.73 μm", and 8 × 5.73 = 45.84 μm. Both as printed. Other small differences as printed: the waist is "a≈0.57 mm" and "ω=0.57 mm"; the cylindrical lens focal length is "fc=25 mm/c" and "f=25 mm"; Fp1 is "94.4%" and "94.9%".

## 9. The data set, file by file (from the Dryad page's file list and its README; no file obtained)

| File | Size | What the README says it holds |
|---|---|---|
| `Fig3.xlsx` | 50.58 KB | "Experimental result for the test of Postulate I." Columns: "x_f/ δ x-theor.", "P_q(x_f)-theor.", "P_c(x_f)-theor.", "x_f/ δ x-exp.", "P_e(x_f)-exp.", "P_q(x_f)-exp.", "S.E. of P_q(x_f)-exp.", "P_c(x_f)-exp.", "S.E. of P_c(x_f)-exp." |
| `Fig4A.xlsx` | 10.70 KB | "Path probability vs. length 𝐿." Columns "L/ δ x", "P_L(a.u.)", "S.D. of P_L(a.u.)" |
| `Fig4B.xlsx` | 11.62 KB | "Path probability vs. action S." Columns "S(pi/\hbar)", "P_{(l)} (a.u.)", "S.D. of P_{(l)} (a.u.)" |
| `Fig4C.xlsx` | 15.06 KB | "Path phase angle vs. action S." Columns "S(\pi/\hbar)", "\theta(\pi)-exp.", "S.D. of \theta(\pi)", "\theta(\pi)-theor." |
| `FigS1B-L.xlsx`, `FigS1B-Minus.xlsx`, `FigS1B-Plus.xlsx`, `FigS1B-R.xlsx` | 142.42, 142.79, 142.86, 142.74 KB | Camera grayscale images at t3 projected onto ∣L⟩, ∣−⟩, ∣+⟩, ∣R⟩; first column and first row "the coordinates x_{p3} and y_{p3}, respectively, in units of δx" (RAW) |
| `FigS1B-PSI.xlsx` | 144.70 KB | The camera image "when measuring the probability distribution" (RAW) |
| `FigS1C.xlsx` | 20.02 KB | "Sample results from the propagator measurements." Columns "x_{p3}/dx-theor.", "Im[K]-theor.", "Re[K]-theor.", "x_{p3}/dx-exp.", "Im[K]-exp.", "S.E. of Im[K]-exp.", "Re[K]-exp.", "S.E. of Re[K]-exp." for "propagator 𝐾(𝑥 𝑝3 , 𝑡 3 ; 𝑥 𝑝2 , 𝑡 2 )" (which x_p2 is not stated) |
| `FigS2A.xlsx` | 16.30 KB | "Distribution of the phase differences 𝜗 between the measured propagator phases in various position difference Δ = |𝑥 𝑝𝑘 - 𝑥 𝑝𝑘-1 |." "120 bins within the range [-0.2𝜋, 𝜋]"; "The remaining values are the frequency counts of 𝜗 values across 120 bins." |
| `FigS2B.xlsx` | 14 KB | "Statistical analysis of the measured phase of the propagators." Columns "Δ/δx-exp.", "ϑ(π)-exp.", "S.D. of ϑ(π)-exp.", "Δ/δx-theor.", "ϑ(π)-theor." |
| `FigS2C.xlsx` | 15.94 KB | "Distribution of the amplitude 𝜂 in unit of mean amplitude \bar{𝜂}." "100 bins within the range [0.5, 1.5]", by Δ; "frequency counts" |
| `FigS2D.xlsx` | 13.78 KB | "Statistical analysis of measured amplitudes of propagator." Columns "Δ/δx-exp.", "η/(\bar{η})-exp.", "S.D. of η/(\bar{η})-exp.", "Δ/δx-theor.", "η/(\bar{η})-theor." |
| `FigS3A.xlsx`, `FigS3B.xlsx` | 11.68, 16.79 KB | "Numerical simulation for the test of Postulate II" (by L; by action, with "\theta(\pi)-sim." and "\theta(\pi)-theor.") |
| `FigS4A.xlsx`, `FigS4B.xlsx` | 13.50, 25.20 KB | "Experimental results for both fixed and varying final positions" (by L; by action, Sheet1 varying, Sheet2 fixed) |
| `README.md` | 11.48 KB | The text shown on the page (read there in full) |

Total as printed: "962.14 KB". No file is larger than 50 MB. Every file was refused to an automated request (section 2). Figs. S5 and S6 have no data file.

## 10. Answers to the questions in the task

1. **The measured single steps.** The main text prints no single step's size or phase; it prints only summaries: "98.5%" fidelity and "R¯K=(8.17±3.50)%" over "17×5=85 combinations" (section "Experiment"; Methods). By the data set's README, the per-step values are not among its files: there is one sample step K(x_p3, t3; x_p2, t2) with standard errors (`FigS1C.xlsx`) and statistics of phases and sizes by step length Δ (`FigS2A`–`FigS2D.xlsx`); none was obtained, and the Supplementary PDF was refused. Each step comes from camera readings in four polarization bases plus the plain camera distribution, through equation (23): K = [⟨σ̂x⟩ + i⟨σ̂y⟩]/(Φ·∣ψ*∣), with ∣ψ*∣ from the camera and Φ removed by normalization (THROUGH A MODEL).
2. **A dependence on turning, separate from the product.** In this source the contribution of a whole path is never measured: it is defined as the product of the separately measured single steps (equations 5, 9, 24), so the source holds no measured whole-path contribution to set against the product, for paths with turns or without. The postulate tests (R_q = 4.45 %, F_p1 = 94.4 % / 94.9 %, R_P = 17.4 %, F_p2 = 94.7 %) are all built from those products and compared with theory; paths are grouped by length L and by action, never by turns, and no path-by-path table is printed. The only place where a factor outside the product could show is the camera's five-step Pe against Pq (Figure 3), for which no number is printed; the numbers are in `Fig3.xlsx` (not obtained).
3. **Readings and calculated numbers.** The camera registered grayscale images in the four bases and without polarization projection (README, FigS1B), and the five-step distribution Pe (RAW, "ICMOS direct measurement"). Calculated from the readings through the pointer model: every single step K, F = 98.5 %, R̄_K, Pq, Pc, R_q, F_p1, R_P = 17.4 %, F_p2 and Figure 4; R_P = 18.0 % and Fig. S3 are simulation; Pqth, Pcth, Kth, S_j, M′, M, T and the SD of γ are calculated from theory or the apparatus parameters (table in section 6).
4. **The data set.** 19 files, 962.14 KB, all `.xlsx` apart from `README.md`; their contents are listed in section 9. The ones that would answer questions 1 and 2 are `Fig3.xlsx` (Pe, Pq with S.E., Pc with S.E.) and, for one step only, `FigS1C.xlsx`; Dryad refused both to an automated request ("You must be logged in to download these files"; a proof-of-work page), so no number was copied.
5. **Uncertainties.** Printed: "Error bars are SE of 10 measurements" (Figure 3, Pq and Pc); "gc(2)≈0.234±0.015"; "R¯K=(8.17±3.50)%"; "M′=(3.00±0.0026)×10−3", "M=(3.95±0.0024)×10−2" (calculated); Figure 4's "shaded bands ... indicate SDs" (spread over the paths in a group); "The SD of γ across all ϕ is <1.63×10−4rad". No photon statistics, no uncertainty for the fidelities, R_q or R_P, and none for Pe are printed in the text read.

## 11. Eye estimates from Figure 3 (NOT SOURCE NUMBERS)

What is printed on Figure 3: the vertical axis "Probabilities (a.u.)" from 0.0 to 1.4 in ticks of 0.2; the horizontal axis "x_f/δx" from −8 to 8; the legend Pe(x_f) (triangles), Pq(x_f) (circles), Pc(x_f) (squares); a green solid curve (Pqth) and a red dashed line (Pcth). No value is printed at any point.

The values below are my estimates by eye from the 1600 × 1307 picture, about ±0.02 a.u. each. They are given only to say what the picture shows; they must not be used as data. The numbers at their printed digits are in `Fig3.xlsx`.

| x_f/δx | −8 | −7 | −6 | −5 | −4 | −3 | −2 | −1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pe (eye) | 0.73 | 0.83 | 0.88 | 0.97 | 1.04 | 1.13 | 1.12 | 1.14 | 1.19 | 1.18 | 1.16 | 1.12 | 1.07 | 0.98 | 0.92 | 0.89 | 0.78 |
| Pq (eye) | 0.66 | 0.87 | 0.85 | 1.01 | 0.99 | 1.10 | 1.16 | 1.12 | 1.30 | 1.18 | 1.21 | 1.22 | 1.09 | 1.14 | 0.93 | 0.90 | 0.79 |
| Pc (eye) | 0.95 | 1.12 | 0.96 | 1.06 | 0.99 | 1.03 | 1.05 | 0.98 | 1.09 | 1.02 | 1.04 | 1.08 | 0.99 | 1.12 | 0.98 | 1.02 | 1.01 |

What the picture shows: the triangles (Pe) lie on or very near the green Pqth curve at all 17 places. The circles (Pq) scatter about the curve; their error bars (about ±0.02 to ±0.04 a.u. by eye) do not reach the triangles at several places, the largest gaps by eye at x_f/δx = 0 (about 1.30 against 1.19), 5 (about 1.14 against 0.98), 3 (about 1.22 against 1.12) and −8 (about 0.66 against 0.73). The squares (Pc) scatter about the dashed line near 1.03. The source prints no number for any of this.

Figure 4, by eye only: (A) the group means of path probability lie between about 0.84 and 1.12 a.u. over L/δx from 0 to about 71, with the shaded SD band roughly from 0.75 to 1.25; (B) the means lie near 1.0 over S from 0 to 2πℏ, about 1.09 near S = 0, band roughly 0.75 to 1.25; (C) the mean phase θ̄_(l) lies on the line "Thr. S_j/ℏ" from 0 to 2π over S from 0 to 2πℏ.

## 12. Not read

- The Supplementary Materials PDF `sciadv.aeh1011_sm.pdf` (5.3 MB): the Supplementary Text (including "Feynman’s propagator formula and his two postulates in path integrals") and Figs. S1 to S6. Refused at PMC (proof-of-work page) and at the journal (HTTP 403).
- All 19 Dryad files, including `Fig3.xlsx` and `FigS1C.xlsx`: refused (login notice; proof-of-work page).
- Routes NOT tried, because they are outside the addresses the task allows or would get round a refusal; for the lead to decide: the PMC open-access package service (NCBI's `oa.fcgi`, which names a package of the article with its supplementary files); Europe PMC's copy of the supplementary files; the Dryad page's own metadata link to a zip of the whole data set, "http://datadryad.org/api/v2/datasets/doi%253A10.5061%252Fdryad.x0k6djj14/download" (as printed in the page's metadata); or a download by a person in a browser, logged in to Dryad.
- The main text was read again only for the methods and the measures; the lead's reading of it stands for the rest.
