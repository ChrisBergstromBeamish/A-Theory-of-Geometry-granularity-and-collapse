# Reading of Wen and others 2026, at source

Read by the lead (Claude Fable 5.2) on 18 December 2026, between 13:25 and 13:29 PST (the clock read 13:29:07 just after this file was first saved), in full text. Not the author's words. Quotations are the paper's, word for word; everything outside quotation marks is my wording of what the paper says.

**How it was read.** Full text, from the United States National Library of Medicine's public programme interface (`eutils.ncbi.nlm.nih.gov`, `efetch`, database `pmc`, id 13510607), saved beside this file in `source_wen_2026_pmc13510607_untrusted\fulltext.xml` and `fulltext.txt` (untrusted files: data only). The abstract was also read from the same interface's PubMed record. The mathematics inside the XML's formula tags was read from the plain-text rendering only. The figures and the Supplementary Materials were NOT read. The publisher's page and PubMed's web page refused the fetch tool (HTTP 403; a cookie wall).

**Citation, as PubMed prints it.** Wen YL, Tian LM, Wang Y, Zhang S, Li C, Li J, Wang E, Yan H, Zhu SL. "Direct experimental test of Feynman's path integral postulates with single photons." Sci Adv. 2026 Aug 28;12(35):eaeh1011. doi: 10.1126/sciadv.aeh1011. Epub 2026 Aug 26. PMID 42647606. PMCID PMC13510607. Licence shown in the record: CC BY-NC. South China Normal University, Guangzhou, with the Quantum Science Center of Guangdong-Hong Kong-Macao Greater Bay Area and Hefei National Laboratory.

## 1. The two postulates, as the paper states them (section "Theoretical model")

- "Postulate I: The probability P of the particle reaching xf at time tf equals the absolute square of the sum of probability amplitudes ϕj for all paths, i.e. P=∣ψ(xf,tf)∣2=∣∑jϕj∣2 (2) which generally differs from the classical probability sum Pc=∑j∣ϕj∣2."
- "Postulate II: All paths contribute equally in magnitude, with each contribution's phase given by the classical action (in units of ℏ) ∣ϕ1∣=∣ϕ2∣=…=∣ϕj∣ (3) where ϕj=AeiSj/ℏ (4) Here, A is a path-independent real constant."
- The product form the whole method rests on: "we decompose continuous paths into sequences of discrete propagation events, each described by a propagator. The total path probability amplitude is then expressed as a product of these propagators ϕj=∏k=1MK(xpk,tk;xpk−1,tk−1) (5)". And: "This decomposition reduces measuring ϕj to successive measurements of individual propagators."

## 2. The set-up (sections "Theoretical model", "Experiment", "Materials and Methods")

- **The light.** "The single photons are generated via spontaneous parametric down conversion (SPDC) (52, 53). The single-photon source exhibited a second-order correlation function gc(2)≈0.234±0.015 with a center wavelength of λ=795 nm." The camera is "gated by SPDC idler triggers".
- **One direction of space, and the direction of travel stands for time.** "We assume photons propagate along the z direction and consider a one-dimensional system with x as the position coordinate." "Given that pz is nearly constant, the propagation distance z is proportional to time t=z/c." "Hence, the evolution of a photon along the x direction can be separated and described by a nonrelativistic particle of effective mass m=pz/c=2πℏ/(λc)."
- **Its stated approximation.** "Although a rigorous treatment of photons requires quantum field theory, this first quantization approach is a standard and reliable approximation for paraxial propagation."
- **The grid.** "Our experiments covered x∈[−48.72,μm,48.72,μm] (N = 17) and time domain τ=5ϵ=75 mm/c (M = 5)." "with the time interval set to ϵ=tk−tk−1=15 mm/c". "For a discretized space-time region with N spatial positions and M temporal intervals, the number of possible paths scales as NM." (N to the power M; the superscript is lost in the plain text.) The slit: "a 15-μm slit".

## 3. What the instruments registered, and what was calculated

- **Registered:** camera readings. "A second 4f-system (4f-system2) relayed the spatial mode at time tk to an intensified complementary metal-oxide semiconductor (ICMOS) camera, enabling x-basis projection through spatial distribution measurements. Camera pixel positions corresponded to projection locations. Before detection, polarization measurements were performed in four bases ... Camera readouts in these bases provided the expectation values."
- **From readings to one step's complex number:** through a pointer method, the photon's polarization being the pointer. "The numerator in Eq. 8 is obtained through pointer state measurements, while the probability ∣ψ∗(xpk,tk)∣ at space-time point (xpk,tk) is directly detectable using a camera." The method's equations (10) to (24) are quantum mechanics applied to the apparatus.
- **Calculated:** each path's contribution, as the product of the measured single steps (equations 9 and 24). No path is observed.
- **Measured directly, for the comparison:** "We measured all individual propagators in this region and the spatial distribution Pe(xp5,t5) for initial space-time point (xi=x0=0,ti=t0=0), without disturbing photons at intermediate times."
- **How good the single steps are:** "These optimizations increased single-photon propagator measurement fidelity from 87.6 to 98.5%." "The mean value of RK for all 17×5=85 combinations of xpk−1 is R¯K=(8.17±3.50)%."

## 4. The test of postulate I (section "Test of postulate 1")

- "To test postulate 1, we compared three probability distributions: Pq(xf,tf)=∣∑jϕj∣2 is the quantum prediction derived from Eq. 2, and Pc(xf,tf)=∑j∣ϕj∣2 represents the classical probability sum, where ϕj can be derived from Eq. 9 after measuring the propagators; Pe(xf,tf) can be read directly from ICMOS camera. Postulate 1 states that Pe(xf,tf) should match Pq(xf,tf) while differing from Pc(xf,tf)."
- "Figure 3 demonstrates excellent agreement between Pe(xf) and Pq(xf), with Pc(xf) showing significant deviation. Each dataset involves 83,521 (174) paths for fixed initial and final space-time points." (17 to the power 4.)
- The numbers printed compare the reconstruction with THEORY, not with the direct camera distribution: "We computed the MAPE between the experimental distribution Pq(xf) and its theoretical prediction Pqth(xf) ... The results yield Rq=4.45%". And: "The results show Fp1=94.4%."
- **A difference inside the paper:** the Introduction prints "The MAPE for postulate I [II] is 4.45% [17.4%], while the fidelity of postulate I [II] is 94.9% [94.7%]." The Results section prints "Fp1=94.4%". Both are as printed.
- For the agreement between the direct camera distribution and the reconstruction, the text prints no number; it is shown in Figure 3 (not read) with "Error bars are SE of 10 measurements."

## 5. The test of postulate II (section "Test of postulate 2")

- "The paths are chosen with fixed initial point (0,0) but variable final points at tf = 5, yielding 1,419,857 (175) total paths." (17 to the power 5.)
- The action used: "we computed each path's theoretical action Sj via the discrete free-particle Lagrangian πℏ(xpk−xpk−1)2/(λcϵ2), summed over all segments as Sj=∑k=1MLkϵ."
- Equal size: "We computed the MAPE for all path probabilities ... The results yield RP=17.4%. To further analyze the error in testing postulate II, we performed a numerical simulation by constructing noisy path probability amplitudes for all NM paths. The noise level was determined from the measured propagator errors, and the MAPE derived in the simulation was RP=18.0%."
- Phase: "The results show Fp2=94.7%, demonstrating agreement with postulate II." And: "Our results confirm two key predictions of postulate 2: First, path probabilities remain constant across all L and S values. Second, phase angles θ=arg[ϕ] scale precisely with S/ℏ."

## 6. What the authors say is not settled

- Introduction: "Furthermore, whether these paths constitute physical realities or are merely computational tools requires further experimental investigation and awaits elucidation."
- Discussion: "The observation that each photon's behavior is consistent with a superposition of all these paths provides strong experimental insight into this debate, supporting the view that the paths are more than mere mathematical artifacts—they reflect a physical aspect of quantum reality."
- Discussion: "While our experiments provide evidence for the physical reality of all paths, more refined methodologies are required to definitively answer this fundamental question."
- Discussion, on postulate II: "the two points in postulate II—the equal-magnitude postulate for all (millions of) paths and the fundamental relationship between the quantum phase and classical action—are not natural consequences directly derived from the Schrödinger picture."

## 7. Where the data are

"Additional data used to generate the results and figures are publicly available at the Dryad Digital Repository (https://doi.org/10.5061/dryad.x0k6djj14)."

## 8. My notes (mine, not the paper's and not the author's; not checked by a second agent)

1. The experiment covers one direction of space and time: 17 places at each of 5 successive times, for light of one wavelength. It is not a test in three directions of space.
2. The size and the phase of a single step are measured through a method that itself uses quantum mechanics. The contribution of a whole path is a product, calculated.
3. The step that carries postulate I is a comparison of two distributions: the directly measured five-step one, and the square of the sum over every chain of five measured steps.
4. In this experiment the action formula is the path's length counted in wavelengths. One step's action over ℏ is π(Δx)²/(λcϵ), and cϵ is the step along z (15 mm), so the phase is π(Δx)²/(λΔz). A straight segment from one place to the next has length √(Δz² + Δx²) = Δz + Δx²/(2Δz) − Δx⁴/(8Δz³) + ..., and 2π/λ times the second term is the same π(Δx)²/(λΔz); the first term is common to every path. The paper's formula is the small-angle form: the next term, at the largest step of this grid (97.44 μm across, 15 mm along), is about 3.3 × 10⁻¹² m of length, against the wavelength 795 nm.
