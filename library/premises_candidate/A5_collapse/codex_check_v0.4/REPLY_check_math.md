# Mathematical audit of version 0.4

**All 33 items labelled MATHEMATICS are true under their stated mathematical settings. No printed proof has a missing essential step.** The correction to N7a succeeds, including the case in which no collapse takes place.

There are remaining differences between the mathematics and the sentences, including qualifications missing from some DIFFERENCE passages. I identify these separately from the truth of the numbered mathematical statements.

I used only the supplied document. References named without their contents cannot establish additional results in this check. I distinguish those references from premises and proofs actually printed in the document.

## Preliminary audit of the premises

| Premise or construction | Reference | Status in this check |
|---|---|---|
| Finite options, vectors, test and Choice | Section 0, N1a | DEFINITION |
| Nonempty Choice and a single draw at a collapse | N1b | MODEL PREMISE |
| Additivity, nonnegativity and normalization of \(h\) | N1d | UNTRACED hypotheses, explicitly stated |
| Paths and their weights | N1e, N1f | DEFINITION, sufficient parts quoted for step zero |
| Passing successors and NEAREST | N2d | MODEL PREMISE, with SUCC-OPT marked UNTRACED |
| One event time and one label | N3a, N3b | DEFINITION and MODEL PREMISE |
| Shares, positive factors and masks | Section 0, N6a | DEFINITION |
| Proportionality of action and weighted share | N6c, N6d | UNTRACED as a physical identification |
| Geometry \(E\times G/H\) | Section 0 | MODEL PREMISE |
| Chart of \(E\) | N11b | Explicit conditional premise |
| Finite quotient and manifold properties | Section 0, N8b, N11b | Mathematical statements supplied from GEO |
| Particle's frame | N10a | MODEL PREMISE |
| Comparison of successive configurations | N16d | MODEL PREMISE |
| Domain and parts on which collapse acts | N17a, N17b | DEFINITION and MODEL PREMISE |
| Separate dependence of each block | N20a | MODEL PREMISE |
| Weighted totals and rolls | N22a | DEFINITION, with COUNT-FORM marked UNTRACED |
| Keeping totals and occurrence of every roll | N22b | MODEL PREMISE |
| Survival product | N24a | DEFINITION using conditional split chances |
| Existence of a passing successor | N25a | MODEL PREMISE |

No OBSERVED item enters a numbered proof. No premise from the comparisons in section 10 enters a numbered proof.

The mathematical implications below are DERIVED from their specified hypotheses. This designation does not establish the physical identification of a mathematical construction.

### Section 0 — notation and domain checks

There are several notational qualifications worth carrying through the audit.

1. \(E=\mathbb R\times\mathbb R^3\) naturally uses the ordering \((t,\mathbf x)\), while \(X=(x,y,z,s)\) uses the spatial entries first and \(s=ct\). These are interchangeable through the stated positive \(c\) and a permutation. They are different written representations.
2. The letter \(s\) denotes both a time coordinate and a complete step. The local uses distinguish them.
3. The letter \(o\) is also used for a point in N11b, although the list of exceptions in section 0 does not name N11b.
4. The letter \(V\) denotes the value set of the wave in section 0 and a numerical volume factor in N6c. The latter has a separate local meaning.
5. Section 0 gives the form of the finite packet. Its phase calculation uses real wave vectors and frequencies. The ordinary real-coordinate reading supplies these types, although they are not written out individually.
6. The general normalized pairing and the translated-packet pairing have separate domains. N16b proves their equality under its phase hypothesis.
7. A finite empty set of options is allowed. A normalized finite packet cannot have an empty set of modes. A normalized vector in N22a likewise cannot have an empty set of modes.
8. \(F\) is nonempty by section 0. Its members have no mathematical ordering or specified correspondence with real times.
9. Nineteen-lettered references beginning with GEO, P2, OC, REG and the other source names carry only the content actually supplied here. In particular, a named Lean result contributes no independently checked proof.

The numerical dimension accounting is consistent:

\[
\dim SU(2)=2^2-1=3,\qquad
\dim SU(3)=3^2-1=8,\qquad
\dim U(1)=1.
\]

Thus the document's internal dimension \(12\) gives independently

\[
3+8+1=12,
\]

and its total dimension \(16\) gives

\[
4+12=16.
\]

The coordinate count for \(E\) is conditional on the stated chart premise.

---

# 1. A5 as the register has it

## S1 — The collapse occurs

### N1a — DEFINITION

1. **WELL FORMED? YES.** Its domain explicitly requires \(Q_{\rm pass}>0\). The empty set and zero total are excluded from the quotient.
2. **TRUE?** Definition. No truth verdict applies.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** It defines numerical odds. S1 asserts occurrence.
4. **UNCARRIED.** The occurrence of a collapse.

### N1b — MODEL PREMISE

1. **WELL FORMED? YES.** Choice is defined. A drawn label belongs to Choice at every collapse. The common-label condition uses the event structure already given in section 0.
2. **TRUE?** Premise. Its content is conditional on a collapse taking place.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** It adds nonempty Choice, uniqueness of the drawn label and common use across blocks and frames. It does not assert existence of a collapse.
4. **UNCARRIED.** That any collapse takes place.

A setting with no collapse satisfies N1b regardless of whether Choice is empty. A singleton Choice forces the drawn label to be its sole member if a collapse takes place.

### N1c — MATHEMATICS

1. **WELL FORMED? YES.**
2. **TRUE.** Every summand is nonnegative. A finite sum of nonnegative real numbers is positive exactly when one summand is positive. Positive definiteness of the stated norm gives
   \[
   \|B_o\|^2>0\iff \operatorname{passes}(o)\land b_o\ne0.
   \]
   For \(Q_{\rm pass}>0\), each numerator is at most the denominator, and
   \[
   \sum_o\frac{\|B_o\|^2}{Q_{\rm pass}}
   =\frac{Q_{\rm pass}}{Q_{\rm pass}}=1.
   \]
   All three zero cases give exactly \(0\). The printed proof is valid.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** It proves normalization, the exact positive-odds set and the zero cases.
4. **UNCARRIED.** Occurrence itself.

The stronger combined statement is that \(Q_{\rm pass}=0\) exactly when Choice is empty.

### N1d — MATHEMATICS

1. **WELL FORMED? YES.** The addition condition is restricted to sums in the domain.
2. **TRUE.** The printed steps are valid:
   \[
   h(0)=2h(0)\implies h(0)=0,
   \]
   \[
   h(1/n)=1/n,\qquad h(m/n)=m/n
   \]
   for the stated integer ranges. Nonnegativity gives monotonicity. Rational lower and upper bounds then force \(h(p)=p\), including \(p=0,1\). Continuity is unnecessary.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** The identity of the chance function is a conditional uniqueness theorem.
4. **UNCARRIED.** Occurrence and any derivation of the three chance hypotheses from occurrence.

The three hypotheses are explicitly identified as UNTRACED. The theorem does not require a three-port apparatus.

### N1e — DEFINITION

1. **WELL FORMED? YES within the imported P2 setting.** Section 0 names the path sum. N1f supplies the relevant formula afterward. The complete construction of the step table and signed steps is only referenced.
2. **TRUE?** Definition.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** It identifies a collapse with a point and defines a wave from that point.
4. **UNCARRIED.** Occurrence and the connection between this point and the label of N1b.

### N1f — MATHEMATICS

1. **WELL FORMED? YES.** The quoted definitions suffice for step zero.
2. **TRUE.** The v0.2 addition supplies the complete argument.

   There are \(|\Omega|\) maps from \(\{0\}\) to \(\Omega\), exactly one with prescribed start \(o\). That map has prescribed end \(b\) exactly when \(b=o\).

   The step product has zero factors and equals \(1\). For every coordinate \(r=0\), so the set of consecutive changes of sign is empty and the turn count is \(0\).

   \[
   \prod_{i\in\iota}\tau_i^0=1
   \]
   also for \(\tau_i=0\) and for \(\iota=\varnothing\), by the stated convention.

   | Case | Document | Recomputed |
   |---|---:|---:|
   | \(b=o\) | \(1\) | \(1\) |
   | \(b\ne o\) | \(0\) | \(0\) |

   The proof covers singleton \(\Omega\) and every finite coordinate count.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** It proves a step-zero localization identity in the path construction.
4. **UNCARRIED.** Occurrence and identification of step zero with a physical instant of collapse.

### N1g — NOT STATED ON FILE

1. **WELL FORMED? YES.** Two sets of different assigned meanings are involved.
2. **STATUS CHECK — PASSES.** No item specifies an identification or a map joining the two constructions. Ordinary existence of some set map where the cardinalities permit one does not supply the intended identification.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** S1 mentions neither set.
4. **UNCARRIED.** Occurrence.

### N1h — NOT FIXED

1. **WELL FORMED? YES.**
2. **STATUS CHECK — PASSES.** A finite label set is supplied abstractly. No item fixes what its members represent physically.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** The item concerns the meaning of an option.
4. **UNCARRIED.** Occurrence.

**S1 DIFFERENCE — Correct, with one qualification.**

The distinction between occurrence and what holds at a collapse is correct. N2c presupposes successive collapses in its particular setting.

N1d, however, does not itself require a finite \(O\). Its domain is the entire interval \([0,1]\). The sentence saying that N1c and N1d hold for every finite \(O\) is true, though it understates N1d's generality.

The statements about the eight blocks and their physical interpretation rely on OC references whose complete contents are not printed.

---

## S2 — As finely as granularity allows

### N2a — MATHEMATICS

1. **WELL FORMED? YES.** The positive denominator is explicit.
2. **TRUE.** A failing label has \(B_o=0\), so
   \[
   \operatorname{odds}(o)=0/Q_{\rm pass}=0.
   \]
   Where \(Q_{\rm pass}=0\), the numerator statement remains true and the quotient is undefined. The v0.2 correction succeeds.
3. **AGREEMENT — M SAYS LESS.** It expresses exclusion by a test. It defines no measure of fineness.
4. **UNCARRIED.** The connection between the test and Granularity, and the asserted maximum fineness.

### N2b — MATHEMATICS

1. **WELL FORMED? YES.** A probability already excludes empty \(O\), and \(s>0\) excludes empty \(K\).
2. **TRUE.** Since \(0<s\le1\), the common multiplier satisfies \(1/s\ge1\). The normalization calculation gives exactly \(1\).

   For the converse in (ii),
   \[
   Q'_i\sum_{j\in K}P_j
   =P_i\sum_{j\in K}Q'_j
   =P_i.
   \]
   Thus \(Q'_i=P_i/s\), even when \(P_i=0\).

   In (iii), writing \(D=\sum_o\|b_o\|^2\),
   \[
   s=Q_{\rm pass}/D,\qquad
   Q_o=\frac{\|b_o\|^2/D}{Q_{\rm pass}/D}
   =\frac{\|b_o\|^2}{Q_{\rm pass}}
   \]
   on \(K\).

   The stronger exact statement is
   \[
   Q_i>P_i\iff P_i>0\ \land\ s<1,\qquad i\in K.
   \]
   The v0.2 and v0.3 qualifications succeed.
3. **AGREEMENT — M SAYS MORE.** It proves proportional redistribution and its uniqueness under the cross-product condition.
4. **UNCARRIED.** Why Granularity supplies precisely \(K\), and how fineness is measured.

### N2c — DEFINITION

1. **WELL FORMED? YES.** The sequence, successive differences and pairing tests are specified. The pairing at each index is supplied as data.
2. **TRUE?** Definition. It presupposes an infinite sequence of successive collapses.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** It introduces a sequence, steps and tests without selecting the least step.
4. **UNCARRIED.** Maximum fineness and the link of the test to Granularity.

### N2d — MODEL PREMISE

1. **WELL FORMED? YES.** Both membership and minimization are stated.
2. **TRUE?** Premise. An empty passing set cannot satisfy its membership requirement. Tied minima are permitted.
3. **AGREEMENT — M SAYS MORE.** It supplies one precise reading of fineness using the specified \(d_c\), translated pairing and passing set.
4. **UNCARRIED.** The identification of that reading with Granularity in general, including the internal part.

### N2e — MATHEMATICS

1. **WELL FORMED? YES.** The set of lengths is nonempty under N2d and bounded below by zero.
2. **TRUE.** If \(L_k=\{d_c(s):s\in\operatorname{Pass}_k\}\), then
   \[
   \inf L_k\le d_c(s_k)
   \]
   by membership, and
   \[
   d_c(s_k)\le\inf L_k
   \]
   by the lower-bound property. Equality follows. The infimum is attained. Zero and ties cause no failure.
3. **AGREEMENT — M SAYS MORE.** It gives the attained-infimum consequence of the chosen premise.
4. **UNCARRIED.** The physical identification of the passing set and the distance with the sentence's fineness.

### N2f — MATHEMATICS

1. **WELL FORMED? YES.** The domain, continuity, normalization, threshold, norm and nonempty passing set are specified.
2. **TRUE.** The passing set is closed. For a passing \(s_0\), the sublevel set satisfies
   \[
   \|x\|\le d_c(s_0),\qquad
   |t|\le d_c(s_0)/c.
   \]
   It is closed and bounded in finite dimension. The intersection is nonempty and compact. A continuous function attains its minimum there, and no point outside has a smaller value.

   Since \(1>\eta\), the origin cannot pass. Hence the attained length is strictly positive.

   For the finite packet, the document's \(A(0,0)=1\) recomputes as
   \[
   A(0,0)=\sum_jr_j=1.
   \]

   The proof applies to any finite spatial dimension. The normalization at the origin can be weakened to \(|A(0,0)|>\eta\) for the positivity conclusion.
3. **AGREEMENT — M SAYS MORE.** It proves existence of an attained positive minimum under explicit hypotheses.
4. **UNCARRIED.** That an actual collapse uses a minimizer, and a positive floor common to different packets.

### N2g — MATHEMATICS

1. **WELL FORMED? YES.** The passing sets are nonempty and given at each index. The construction treats the supplied pairings as fixed data.
2. **TRUE.** The general equivalence is proved independently of the illustration.

   If two lengths differ at index \(k\), choose a passing step with the larger length there and a passing step at every other index. Finite recursion at each stage gives
   \[
   \operatorname{cfg}_n=\operatorname{cfg}_0+\sum_{j=0}^{n-1}s_j.
   \]
   The selected larger length violates NEAREST.

   Conversely, if the length is constant on each passing set, every passing step is a minimizer. This includes singleton passing sets, zero minimum and arbitrarily many tied minima.

   The choice of a point from every member of a countable family of arbitrary nonempty sets uses ordinary mathematical choice. For the continuous normalized packets of N2f, minimizers also exist independently at every index.

   **Toy calculation**

   Put \(\delta=\omega_2-\omega_1\) and \(\Omega_\Delta=|\delta|>0\). Direct factorization gives
   \[
   A(x,t)=
   e^{i(k\cdot x-(\omega_1+\omega_2)t/2)}
   \cos(\delta t/2).
   \]

   | Quantity | Document | Recomputed |
   |---|---|---|
   | Each share | \(1/2\) | \(1/2\) |
   | Sum of shares | \(1\) | \(1/2+1/2=1\) |
   | Pairing magnitude | \(\left|\cos(\Omega_\Delta t/2)\right|\) | \(\left|\cos(\Omega_\Delta t/2)\right|\) |
   | First positive passing time | \(2\arccos(\eta)/\Omega_\Delta\) | \(2\arccos(\eta)/\Omega_\Delta\) |
   | Minimum length | \(ct_\eta\) | \(2c\arccos(\eta)/\Omega_\Delta\) |
   | Magnitude at \(3\pi/\Omega_\Delta\) | \(0\) | \(\left|\cos(3\pi/2)\right|=0\) |
   | Length there | \(3c\pi/\Omega_\Delta\) | \(3c\pi/\Omega_\Delta\) |

   For \(0\le\eta<1\),
   \[
   0<\arccos\eta\le\frac{\pi}{2},
   \qquad
   0<t_\eta\le\frac{\pi}{\Omega_\Delta}
   <\frac{3\pi}{\Omega_\Delta}.
   \]

   The two minimum points are exactly \((0,t_\eta)\) and \((0,-t_\eta)\). At \(\eta=0\), the minimum time magnitude is \(\pi/\Omega_\Delta\), and both displayed sequences have their claimed properties.

   Multiplication of each coefficient by a unit complex phase preserves every squared magnitude and the total. The qualification about fixed wave vectors and frequencies is sufficient.

   PR's separate values \(3\pi/(2\Omega)\) and \(\pi/(2\Omega)\) have ratio exactly \(3\). The quoted PR packet itself is absent, so their passing and minimality in that separate packet cannot be independently recomputed.

3. **AGREEMENT — M SAYS MORE.** It establishes the exact condition for passing to permit a violation of NEAREST.
4. **UNCARRIED.** The identification of either test with the complete physical meaning of Granularity.

### N2h — NOT STATED ON FILE

1. **WELL FORMED? YES.** The item identifies an absent mathematical comparison.
2. **STATUS CHECK — PASSES.** N8b concerns lifted closed paths. It supplies no comparison of fineness with an internal space.
3. **AGREEMENT — M SAYS LESS.** The intended internal comparison remains unspecified.
4. **UNCARRIED.** Internal fineness.

### N2i — NOT STATED ON FILE

1. **WELL FORMED? YES.** The distinction between a step in four real coordinates and one involving \(G/H\) is clear.
2. **STATUS CHECK — PASSES.** N19d supplies maps of \(G/H\), without specifying an internal contribution to N2c's step or its length. The v0.2 correction avoids asserting that a particular mathematical structure is necessary.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** Fineness of a combined event and internal displacement.

### N2j — NOT FIXED

1. **WELL FORMED? YES as a status entry.** The symbol \(\eta_{\max}\) is named as a threshold, although its mathematical relation to \(\eta\) is absent.
2. **STATUS CHECK — PASSES.** No item selects a general numerical threshold or the specified tie to Granularity. A quoted conditional value \(\eta_{\max}=0\) does not select it for the entire document.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** The numerical fineness and the connection of the test to Granularity.

**S2 DIFFERENCE — Substantially correct.**

The ratio qualification and the distinction between a packet-specific minimum and a common floor are correct.

Three qualifications are missing.

- The redistribution in N2b requires positive retained probability.
- N2f's **positive** minimum requires exclusion of the origin. Continuity and a nonempty passing set alone suffice for attainment.
- N2g establishes that passing does not imply NEAREST throughout the whole class. For a prescribed family of passing sets, the distinction occurs exactly under N2g's two-length condition.

---

## S3 — At all times

### N3a — DEFINITION

1. **WELL FORMED? YES.** The component domain and codomain are defined in section 0.
2. **TRUE?** Definition. The identity on complete configurations has the required type.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** It supplies a map on a complete history. It does not assert occurrence at every instant.
4. **UNCARRIED.** Occurrence at every instant and actual changes at all moments.

### N3b — MODEL PREMISE

1. **WELL FORMED? YES.**
2. **TRUE?** Premise. A single \(T\) and label are shared across the specified blocks and frames.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** It expresses the common-event reading and adds a common label.
4. **UNCARRIED.** Continuous occurrence through time and actual changes at every frame.

### N3c — MATHEMATICS

1. **WELL FORMED? YES.** Finiteness and the distinguishing condition are explicit.
2. **TRUE.** Write \(m=|\mathrm{Choice}|\) and \(n=|F|\).

   The common-label map has image size at most \(m\). Two different assignments of labels to frames differ at some frame and therefore yield different configurations under the stated hypothesis. The number of assignments is exactly \(m^n\).

   | Case | Document | Recomputed |
   |---|---|---|
   | Empty Choice, \(n\ge1\) | At most \(0\), separate count \(0^n\) | \(0,\ 0\) |
   | \(m=1\) | At most \(1\), separate count \(1^n\) | \(1,\ 1\) |
   | \(n=1\), distinguishing hypothesis | Separate count \(m\) | Both counts \(m\) |
   | \(m=n=2\) | \(m^n>m\) | \(4>2\) |
   | \(m,n\ge2\) | \(m^n\ge m^2>m\) | \(m^n\ge m^2>m\) |

   Under the distinguishing hypothesis, the common-label count is exactly \(m\), since \(F\ne\varnothing\).

   If the configuration contains no blocks, the distinguishing hypothesis fails for \(m\ge2\), so it supplies no spurious strict inequality.
3. **AGREEMENT — M SAYS MORE.** It proves a counting distinction under finite and distinguishing hypotheses.
4. **UNCARRIED.** Which interpretation of all times is physically realized.

### N3d — NOT FIXED

1. **WELL FORMED? YES as a status entry.** The notation \(t+1\) belongs to the supplied reading of frames. Section 0 gives no successor on arbitrary \(F\).
2. **STATUS CHECK — PASSES.** N12a defines a spatial centre. N13a calculates particular values. Neither fixes a general next-frame value or tick.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** The time between successive collapses and their next-frame content.

### N3e — NOT STATED ON FILE

1. **WELL FORMED? YES.**
2. **STATUS CHECK — PASSES.** No item gives a general correspondence between \(F\) and the time coordinate of \(E\). The three indexed places of N13a do not establish such a correspondence.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** The identification of every frame with every real time.

**S3 DIFFERENCE — Correct, with two qualifications.**

The v0.2 and v0.3 identity, value-set and label qualifications succeed.

N15a proves change at any specified frame. Simultaneous change at all frames is also permitted by the type when the block has at least two values and a label exists. The quantifiers in N15a itself establish the individual-frame statement directly.

The counting statement inherits finiteness of \(F\) and Choice. Its distinguishing hypothesis alone is not its entire setting.

---

## S4 — How it works is out of scope

### N4a — OUT OF SCOPE BY THE AUTHOR'S WORD

1. **WELL FORMED? YES as a scope entry.**
2. **STATUS CHECK — PASSES.** No item determines which label is drawn.
3. **AGREEMENT — AGREES.** It identifies a particular part of the stated exclusion.
4. **UNCARRIED.** None requiring mathematics under the specified scope.

### N4b — OUT OF SCOPE BY THE AUTHOR'S WORD

1. **WELL FORMED? YES as a scope entry.**
2. **STATUS CHECK — PASSES.** The examples of maps elsewhere are mathematical witnesses or illustrations. None is identified as the actual values of the collapse maps.
3. **AGREEMENT — AGREES.**
4. **UNCARRIED.** None requiring mathematics under the specified scope.

### N4c — OUT OF SCOPE BY THE AUTHOR'S WORD

1. **WELL FORMED? YES as a scope entry.**
2. **STATUS CHECK — PASSES.** N14a concerns a specified pair of compensating changes. It does not give mathematics for the excluded case.
3. **AGREEMENT — AGREES.**
4. **UNCARRIED.** None requiring mathematics under the specified scope.

### N4d — OUT OF SCOPE BY THE AUTHOR'S WORD

1. **WELL FORMED? YES as a scope entry.**
2. **STATUS CHECK — PASSES.** No construction from the named analyser is given. The supplied evidence is REF's quotation of the decision.
3. **AGREEMENT — AGREES.**
4. **UNCARRIED.** None requiring mathematics under the specified scope.

**S4 DIFFERENCE — Correct.** The distinction between a type, a mathematical example and the actual excluded content is maintained throughout these items.

---

# 2. Occurrence and the odds

## S5 — The sum of the odds

### N5a — MATHEMATICS

1. **WELL FORMED? YES.** The phrase “At a collapse” is essential and present.
2. **TRUE.** At a collapse, N1b gives nonempty Choice. By N1c,
   \[
   Q_{\rm pass}>0,\qquad
   \sum_{o\in O}\operatorname{odds}(o)=1.
   \]
   All terms outside Choice vanish. Therefore:

   | Sum | Document | Recomputed |
   |---|---:|---:|
   | Over Choice | \(1\) | \(1\) |
   | Outside Choice | \(0\) | \(0\) |

   An empty complement gives the empty sum \(0\). A singleton Choice has individual odds \(1\). Where there is no collapse, the theorem has no applicable instance. The v0.3 correction succeeds.
3. **AGREEMENT — M SAYS MORE.** It gives the split into the positive-odds set and its complement, conditional on a collapse and the occurrence premise.
4. **UNCARRIED.** The assertion that a collapse is going to happen, as an existence claim.

**S5 DIFFERENCE — Incomplete.**

The arithmetic explanation is correct. The phrase saying that \(Q_{\rm pass}>0\) follows from N1b omits the condition that a collapse takes place. The correction in N5a should also govern the comparison.

The normalization itself follows whenever \(Q_{\rm pass}>0\), whether or not a collapse takes place.

---

## S6 — Weighted options and removal

### N6a — DEFINITION

1. **WELL FORMED? YES.** The positive denominator is explicit.
2. **TRUE?** Definition. If every masked contribution is zero, \(Z=0\) and no probability is defined.
3. **AGREEMENT — M SAYS LESS.** It supplies the numerical weighting and removal structure. It assigns no particular physical source to its inputs.
4. **UNCARRIED.** The physical identification of the weights and mask, occurrence, and the illustrative number of sides.

### N6b — MATHEMATICS

1. **WELL FORMED? YES.**
2. **TRUE.** Each contribution is nonnegative. Since \(Z>0\), division gives a probability with
   \[
   \sum_oP_o=1,\qquad
   P_o>0\iff m_o=1\land p_o>0.
   \]

   For the occupied passing option,
   \[
   \frac{d}{dw_i}\frac{p_iw_i}{p_iw_i+R}
   =\frac{p_iR}{(p_iw_i+R)^2}.
   \]
   This is positive exactly when \(R>0\). At \(R=0\), the result is exactly \(1\).

   The v0.2 fixed-input qualification succeeds.
3. **AGREEMENT — M SAYS MORE.** It proves the exact positivity condition and the strict increase condition.
4. **UNCARRIED.** The physical origin of the weights and mask and the illustrative side count.

### N6c — MATHEMATICS

1. **WELL FORMED? YES for the theorem and its application to the two normalized weights.** The separate OC notation for action and volume relies on the stated identification of action with the squared norm and on a positive numerical volume factor.
2. **TRUE.** Put
   \[
   A_0=\sum_Ka,\qquad V_0=\sum_Kv.
   \]
   Equality of normalized weights gives
   \[
   a_oV_0=v_oA_0
   \implies a_o=\frac{A_0}{V_0}v_o.
   \]
   Conversely, proportionality with \(c>0\) gives equal normalized weights.

   Both sums being positive excludes empty \(K\). Zero individual contributions are permitted and must coincide in both vectors when the normalized weights agree. For singleton \(K\), the proportionality constant exists automatically.

   Taking \(K\) to be the passing options gives exactly the claimed result. Nonpassing options impose no proportionality requirement.

   The v0.2, v0.3 and v0.4 qualifications succeed. If \(\mathrm{vol}_i=Vp_iw_i\) with \(V>0\), its common factor is absorbed into the positive proportionality constant.
3. **AGREEMENT — M SAYS MORE.** It gives a necessary and sufficient condition for two distinct descriptions of the odds to agree.
4. **UNCARRIED.** That physical action actually satisfies this proportionality and that Granularity determines the mask.

The cited Lean statement is described as having additional hypotheses. Its complete statement is absent. The printed algebra independently proves the broader theorem given here.

### N6d — NOT FIXED

1. **WELL FORMED? YES.**
2. **STATUS CHECK — PASSES.** N6c establishes an equivalence. It does not establish that the physical quantities satisfy either side. No item fixes the local factor for the other stated circumstances.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** The physical determination of the weights in the full setting.

### N6e — NOT STATED ON FILE

1. **WELL FORMED? YES.**
2. **STATUS CHECK — PASSES.** No internal-point volume or local factor is specified. Abstract positive option factors in N6a do not assign such a function to \(G/H\).
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** An internal-point interpretation of the weighting.

**S6 DIFFERENCE — Correct on the v0.4 changes, incomplete elsewhere.**

The proportionality statement is correctly restricted to passing options. The qualification concerning an internal factor succeeds.

The two-form comparison also requires:

- A common option set and matching test and mask.
- Both positive normalization totals.
- A common positive volume factor if the OC volume notation is used.

The physical roles assigned to the two factors are attributed to OC. They do not follow from N6a's arithmetic.

The sentence's \(100\) sides and named missing sides \(2,6,7\) give three explicitly named removals. Removing just those would leave \(100-3=97\). Further unnamed removals prevent an exact remaining count. No numbered result depends on that example.

---

## S7 — Choice among passing options

### N7a — MATHEMATICS

1. **WELL FORMED? YES.** The unconditional inclusion and the conditional collapse statement are separated.
2. **TRUE.** By definition,
   \[
   \mathrm{Choice}
   =\{o:\operatorname{passes}(o)\land b_o\ne0\}
   \subseteq\{o:\operatorname{passes}(o)\}.
   \]

   At a collapse, N1b gives a label in Choice. Hence \(Q_{\rm pass}>0\), and every failing label has odds \(0\).

   | Case | Document's consequence | Recomputed |
   |---|---|---|
   | No failing labels | Sum \(0\) | Empty sum \(0\) |
   | One or more failing labels | Sum \(0\) | Sum of zeros \(0\) |
   | Passing label with zero vector | Outside Choice | Outside Choice |
   | Singleton Choice | Draw belongs to Choice | Sole member, odds \(1\) |
   | Empty Choice and no collapse | No conditional draw conclusion | Inclusion still true |
   | No collapse and positive total | No conditional draw conclusion | Odds may still exist |

   The v0.4 correction succeeds in every stated case.
3. **AGREEMENT — M SAYS MORE.** It excludes passing labels with zero vectors and proves zero total odds on failing labels.
4. **UNCARRIED.** The identification of passing options with those actually provided by Granularity.

**S7 DIFFERENCE — Incomplete.**

The comparison correctly identifies the passing restriction and the additional nonzero-vector restriction.

It omits N2j's unresolved tie between the test and Granularity. N7a proves that the drawn label passes. The additional identification with Granularity is not established by that proof.

---

# 3. Fineness and successive steps

## S8 — Internal fineness and standing waves

### N8a — NOT STATED ON FILE

1. **WELL FORMED? YES as an entry identifying missing specifications.**
2. **STATUS CHECK — PASSES.** N8b supplies a property of lifts. No item defines the stated internal fineness comparison or fixes the standing-wave trip domain. The v0.4 qualification succeeds.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** The prohibition on finer changes, the stated standing-wave impossibility and the distinction between present behavior and absolute impossibility.

The GEO and REF entries concerning the trip domain are named. The supplied MAP excerpt states its status.

### N8b — MATHEMATICS

1. **WELL FORMED? YES.** The group, generators and quotient are supplied. The lift endpoint statement is quoted.
2. **TRUE.** Direct multiplication gives
   \[
   h_1^ah_2^b=(\Delta^a,\zeta^{a+b}I_3,\zeta^b).
   \]
   The exponents are considered modulo \(3\). The first and third components identify \(a,b\) separately, so there are exactly \(3^2=9\) distinct elements.

   | \((a,b)\) | Nonidentity factors | Document count | Recomputed count |
   |---|---|---:|---:|
   | \((0,0)\) | None | \(1\) | \(1\) |
   | \((1,0),(2,0)\) | Spin and colour | \(2\) | \(2\) |
   | \((0,1),(0,2)\) | Colour and electric | \(2\) | \(2\) |
   | \((1,2),(2,1)\) | Spin and electric | \(2\) | \(2\) |
   | \((1,1),(2,2)\) | All three | \(2\) | \(2\) |

   Thus there are \(9-1=8\) nonidentity elements, with \(2+2+2+2=8\) in the four classes.

   For a nonclosing lift from \(g\) to \(gh\), \(h\ne e\). Invertibility ensures different endpoints in every component where \(h\) is nonidentity. Each corresponding component path is nonconstant. At least two factors move.

   The v0.2 proof succeeds. It uses the quoted lift endpoint property, whose underlying GEO proof is not supplied here.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** It establishes an exact restriction on nonclosing lifts of closed paths.
4. **UNCARRIED.** The connection with fineness, permitted changes and standing waves.

**S8 DIFFERENCE — Incomplete.**

Its assessment of N8b is correct. It should also distinguish the separate assertion concerning the impossibility of a standing wave at the stated fineness. No numbered item establishes that assertion.

---

## S9 — Status of NEAREST

### N9a — NOT STATED ON FILE

1. **WELL FORMED? YES.**
2. **STATUS CHECK — PASSES.** N2e derives an equality from NEAREST. N2f establishes existence. N2g distinguishes passing from minimization. None derives NEAREST from all the other definitions.
3. **AGREEMENT — M SAYS LESS.** The item records absence of a derivation. N2d supplies the premise status separately.
4. **UNCARRIED.** Absolute unprovability or undecidability.

**S9 DIFFERENCE — Correct in its direct mathematical comparison, with a source limitation.**

N2g establishes the specified failure of implication. The stronger claim attributed to PR depends on `route_not_least` and the two other statements, whose complete mathematical content is absent.

Failure of one implication does not establish unprovability from every possible collection of premises.

---

## S10 — Frame and units

### N10a — MODEL PREMISE

1. **WELL FORMED? YES as a frame convention.** A numerical transformation between frames is not part of the premise.
2. **TRUE?** Premise.
3. **AGREEMENT — M SAYS LESS.** It fixes the frame and units for \(x,t\) in the step.
4. **UNCARRIED.** The asserted general consistency, the reason offered for the choice and the requirement concerning all measured values beyond this step.

### N10b — NOT STATED ON FILE

1. **WELL FORMED? YES.**
2. **STATUS CHECK — PASSES.** No item supplies a joint frame for relatively moving particles or a conversion of the step between observers.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** A general frame prescription and conversion between measurements.

**S10 DIFFERENCE — Substantially correct.**

The v0.2 removal of the additional identification of frames succeeds. The comparison should also record that N10a concerns the particular step variables, while S10 speaks of all measured values.

The quoted observer wording does not establish that the two descriptions always select different frames.

---

## S11 — One place and sixteen dimensions

### N11a — DEFINITION

1. **WELL FORMED? YES.** Both levels are stated as finite sets of the relevant kind. Nonemptiness is inherited from section 0.
2. **TRUE?** Definition.
3. **AGREEMENT — M SAYS LESS.** It supplies two possible point domains for the path construction.
4. **UNCARRIED.** Physical resolution of the wave at every collapse and occurrence across all \(t\).

### N11b — MATHEMATICS

1. **WELL FORMED? YES.** The local meaning of \(o\) is explicit despite the incomplete exception list in section 0.
2. **TRUE.** N1f applies directly to any Level 3 point, including the sole point of a singleton \(\Omega\).

   | Quantity | Document | Recomputed |
   |---|---:|---:|
   | Value at the selected point | \(1\) | \(1\) |
   | Value at every different point of \(\Omega\) | \(0\) | \(0\) |
   | Event coordinates | \(4\) | \(3+1=4\) |
   | Representatives of \(\xi_0\) | \(9\) | \(3^2=9\) |
   | Internal dimension | \(12\) | \(3+8+1=12\) |
   | Product dimension | \(16\) | \(4+12=16\) |

   The right action is free because \(gh=gh'\) implies \(h=h'\).

   For the coordinate claim, a continuous injection from the compact boundaryless \(12\)-manifold into \(\mathbb R^{12}\) has open image by invariance of domain applied in each chart. The image is also compact and therefore closed. It is nonempty. Connectedness forces the image to be all of \(\mathbb R^{12}\), contradicting compactness.

   The manifold property is supplied through the quoted GEO statement. The theorem used about continuous injections is a standard mathematical theorem. The v0.2 proof succeeds.
3. **AGREEMENT — M SAYS MORE.** It proves localization in a finite set at path step zero and adds the representative count and the global coordinate obstruction.
4. **UNCARRIED.** Identification of that path index with the physical collapse time, localization of the separately named \(\Phi\), and occurrence over all values of \(t\).

The same compactness argument excludes continuous injections from any nonempty compact boundaryless manifold of positive dimension into Euclidean space of the same dimension.

### N11c — NOT STATED ON FILE

1. **WELL FORMED? YES.**
2. **STATUS CHECK — PASSES.** The class of finite Level 3 sets and the symbol \(U\) are supplied. No particular physical set or step table is specified.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** The actual Level 3 realization of the wave and collapse.

**S11 DIFFERENCE — Correct, with an additional missing distinction.**

The Level 2 reference is corrected appropriately. The statement concerning a global continuous injection of \(E\times G/H\) into \(\mathbb R^{16}\) is correctly left undecided by this proof.

N11b proves the step-zero result on \(\Omega\). It does not assign values to points of \(E\times G/H\) outside \(\Omega\), or identify P2's wave with the general \(\Phi\) of section 0.

The earlier restatement mentioned at the end is only referenced.

---

# 4. At all times, at once

## S12 — Motion and the next frame

### N12a — DEFINITION

1. **WELL FORMED? YES.** The positive denominator excludes an empty collection and all-zero shares.
2. **TRUE?** Definition.
3. **AGREEMENT — M SAYS LESS.** It defines a weighted spatial centre.
4. **UNCARRIED.** Its assignment to the next frame, its identification with a centre of mass, transmission of motion and the claimed necessity of simultaneous collapse.

### N12b — MATHEMATICS

1. **WELL FORMED? YES.** N12a supplies the required hypotheses.
2. **TRUE.** With
   \[
   \lambda_i=\frac{p_iw_i}{\sum_jp_jw_j},
   \]
   one has \(\lambda_i\ge0\), \(\sum_i\lambda_i=1\), and \(\lambda_i=0\) exactly where \(p_i=0\).

   Thus the centre is a convex combination of the occupied places. A common positive factor on occupied places cancels. Translation gives
   \[
   \sum_i\lambda_i(x_i+D)=\sum_i\lambda_ix_i+D.
   \]

   For one occupied place the centre is exactly that place. Equal places, zero unoccupied shares and \(D=0\) all satisfy the proof.
3. **AGREEMENT — M SAYS MORE.** It proves convexity, common-factor cancellation and translation behavior.
4. **UNCARRIED.** Motion to the next frame and the use of the resulting centre at a collapse.

### N12c — NOT STATED ON FILE

1. **WELL FORMED? YES.**
2. **STATUS CHECK — PASSES.** No item gives a centre on \(G/H\). N19d's maps do not define weighted addition of quotient points. The referenced GEO statement about the natural quotient structure is only named here.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** It records the absence of an internal centre.
4. **UNCARRIED.** The claimed next-frame use and transmission of motion.

**S12 DIFFERENCE — Incomplete.**

Its qualifications concerning possible changes and the spatial nature of the centre are correct.

It misses three distinctions.

- The weighted centre is not identified by the mathematics as a centre of mass.
- The statement about carrying motion to the next frame has no mathematical implication from N3a or N12b.
- An arbitrary \(F\) has no supplied successor or predecessor corresponding to \(t+1\) and \(t-1\).

---

## S13 — The three numerical positions

### N13a — MATHEMATICS

1. **WELL FORMED? YES.** The two readings are explicitly separated and the coordinate interpretation is stated.
2. **TRUE.** All the numerical differences recompute exactly.

   **Changes from before to after**

   | \(t\) | Before | After (i) | Document change (i) | Recomputed change (i) | After (ii) | Document change (ii) | Recomputed change (ii) |
   |---:|---:|---:|---:|---:|---:|---:|---:|
   | \(-1\) | \(-1\) | \(-0.56\) | \(0.44\) | \(11/25=0.44\) | \(-0.56\) | \(0.44\) | \(11/25=0.44\) |
   | \(0\) | \(0\) | \(0.5\) | \(0.5\) | \(1/2=0.5\) | \(0.5\) | \(0.5\) | \(1/2=0.5\) |
   | \(1\) | \(1\) | \(0.52\) | \(-0.48\) | \(-12/25=-0.48\) | \(1.52\) | \(0.52\) | \(13/25=0.52\) |

   **Successive differences**

   | Reading | Interval | Document | Recomputed |
   |---|---|---:|---:|
   | Before | \(-1\) to \(0\) | Linear motion | \(0-(-1)=1\) |
   | Before | \(0\) to \(1\) | Linear motion | \(1-0=1\) |
   | (i) | \(-1\) to \(0\) | \(1.06\) | \(0.5-(-0.56)=53/50=1.06\) |
   | (i) | \(0\) to \(1\) | \(0.02\) | \(0.52-0.5=1/50=0.02\) |
   | (ii) | \(-1\) to \(0\) | \(1.06\) | \(53/50=1.06\) |
   | (ii) | \(0\) to \(1\) | \(1.02\) | \(1.52-0.5=51/50=1.02\) |

   The second differences are exactly
   \[
   0.02-1.06=-1.04=-26/25
   \]
   and
   \[
   1.02-1.06=-0.04=-1/25.
   \]

   Neither is zero. Neither resulting triple lies on one affine line in \(t\). Neither is obtained by one common translation of the original triple.

   The absolute differences of the changes from \(0.5\) are
   \[
   (0.06,0,0.98)\quad\text{and}\quad(0.06,0,0.02).
   \]
   These are exact numerical comparisons. No meaning of closeness is assumed.
3. **AGREEMENT — M SAYS MORE.** It verifies unequal shifts and additionally establishes failure of affine motion for the three resulting places.
4. **UNCARRIED.** Simultaneous physical action, changes to all past and future collapses, and the general prediction concerning closeness to \(0.5\).

### N13b — NOT STATED ON FILE

1. **WELL FORMED? YES if the entry concerns intended meaning.** The intended correction, if any, is distinct from the printed numeral.
2. **STATUS CHECK — PASSES under that distinction.** The supplied words explicitly contain \(0.52\) twice. The alternative \(1.52\) occurs in the memory note's interpretation. No supplied answer resolves intended meaning beyond the printed text.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** It records a textual ambiguity introduced by a later interpretation.
4. **UNCARRIED.** An author-confirmed alternative to \(0.52\).

**S13 DIFFERENCE — Correct on the v0.4 qualification, with one omission.**

One common \(T\) and label do not entail changes at every frame, as the correction says.

The comparison omits N13a's additional conclusion that each resulting triple fails the equal-difference test for straight motion in \(t\). It also supplies no mathematical criterion for “close”.

---

## S14 — Simultaneity

### N14a — MATHEMATICS

1. **WELL FORMED? YES.** The vector, time readings, total and indicators are specified.
2. **TRUE.** The complete case calculation is

   | Condition | Document | Recomputed |
   |---|---|---|
   | \(T_1=T_2\) | \(Y_0\) at every \(T\) | \(Y_0+dI-dI=Y_0\) |
   | \(T_1<T_2\), at \(T_1\) | \(Y_0+d\) | \(Y_0+d\) |
   | \(T_2<T_1\), at \(T_2\) | \(Y_0-d\) | \(Y_0-d\) |

   More fully, the residual is \(d\) throughout \([T_1,T_2)\) in the second case and \(-d\) throughout \([T_2,T_1)\) in the third.

   Nonzero \(d\) is essential. If \(d=0\), every pair of readings gives constant total, and the equivalence would fail. The statement excludes that case.

   For any finite collection of specified jumps, constant total at every reading is equivalent to zero sum of the jumps at each distinct reading. The given theorem is its named two-change case.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** It proves a specific balance implication on one clock.
4. **UNCARRIED.** Everywhere, actual instantaneous collapse at separated places and separateness in each internal dimension.

### N14b — NOT FIXED

1. **WELL FORMED? YES.**
2. **STATUS CHECK — PASSES.** The common \(T\) in N3b does not identify an observer's clock across separated bodies or specify the stated \(T^*\).
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** The relevant common reading across separated places.

**S14 DIFFERENCE — Substantially correct.**

The restriction to the two specified changes is correct. The comparison should retain the nonzero condition on \(d\) and the requirement that these terms exhaust the displayed variation of the total.

The domain in S17 does not establish action at every place. Its sets can be empty or proper subsets.

The cited discussion in 9.14 is named without its mathematical derivation.

---

## S15 — Changes to past, present and future frames

### N15a — MATHEMATICS

1. **WELL FORMED? YES.** The corrected quantifiers include a specified label, input, frame, time and alternative value.
2. **TRUE.** The witness sends every input history to a history with the chosen value \(w\) at \(f\) and unchanged values elsewhere. It has the required type and differs from the chosen input at \(f\).

   The edge cases are covered.

   - For \(O=\varnothing\), there is no specified label and the universal statement over labels is vacuous.
   - For a singleton value set, there is no distinct \(w\).
   - For a singleton frame set with at least two values, the witness changes its sole frame.
   - For infinitely many frames, the same construction is defined pointwise.
   - The identity satisfies the event type.
   - No collapse needs to take place for this statement about types to hold.

   The v0.2 and v0.3 corrections succeed.
3. **AGREEMENT — M SAYS LESS.** It permits an individual frame to change. It does not establish an actual change.
4. **UNCARRIED.** Actual changes at past, present and future moments, the ten-second comparison and a difference in the earlier observation.

### N15b — NOT FIXED

1. **WELL FORMED? YES.**
2. **STATUS CHECK — PASSES.** The quoted equality of readings is an example of a further constraint. No item fixes a set of preserved readings.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** Which earlier observations differ or remain equal.

**S15 DIFFERENCE — Correct, with a qualification.**

A type permitting changes needs no occurrence premise. The actual sentence asserts changes. N3d concerns the next frame specifically, and N15b concerns preserved readings. Neither supplies a general determination of all frame values.

The time interval of \(10\) seconds is illustrative. No mapping of that interval into \(F\) is given.

---

## S16 — Comparisons with past and future configurations

### N16a — DEFINITION

1. **WELL FORMED? YES.** Both squared norms are positive, the index set is shared, and the denominator is positive.
2. **TRUE?** Definition. Empty mode sets and zero vectors are excluded.
3. **AGREEMENT — M SAYS LESS.** It defines a comparison of two coefficient vectors.
4. **UNCARRIED.** The identification of the comparison with physical interference and its relation to actual earlier and later versions.

### N16b — MATHEMATICS

1. **WELL FORMED? YES.** The positive totals are inherited from N16a.
2. **TRUE.** Real phases satisfy
   \[
   |e^{i\theta_j}|^2=1,\qquad Q^+=Q^-.
   \]
   Thus
   \[
   \sqrt{Q^-Q^+}=\sqrt{(Q^-)^2}=Q^-,
   \]
   and
   \[
   A(-,+)=\sum_j\frac{|b_j^-|^2}{Q^-}e^{i\theta_j}.
   \]
   The recomputed shares are nonnegative and sum to \(Q^-/Q^-=1\). Substituting the translated phases gives exactly the pairing of section 0.
3. **AGREEMENT — M SAYS MORE.** It proves a conditional reduction to the translated pairing.
4. **UNCARRIED.** That the actual two configurations have the stated phase relation and that their pairing vanishes.

### N16c — MATHEMATICS

1. **WELL FORMED? YES.** Normalization excludes zero modes in total. Individual zero shares are allowed.
2. **TRUE.** Each of the four assertions is exact.

   | Assertion | Document | Recomputed |
   |---|---|---|
   | Upper bound | \(|A|\le1\) | \(\sum_jr_j=1\) |
   | Whole multiples of \(2\pi\) | \(A=1\) | \(\sum_jr_j=1\) |
   | Lower bound at \(m\) | \(2r_m-1\) | \(r_m-(1-r_m)=2r_m-1\) |
   | Threshold for the stated obstruction | \(r_m>1/2\) | \(2r_m-1>0\iff r_m>1/2\) |
   | Equal phases | \(|A|=1\) | \(|e^{i\theta}|\sum_jr_j=1\) |
   | Two equal shares | \(1/2,\ 1/2\) | Sum \(1\) |
   | Two-mode cancellation | \(e^{i(\theta_1-\theta_2)}=-1\) | Exactly the same condition |

   The reverse triangle inequality gives
   \[
   |A|\ge r_m-\left|\sum_{j\ne m}r_je^{i\theta_j}\right|
   \ge r_m-\sum_{j\ne m}r_j.
   \]

   At \(r_m=1/2\), its lower bound is zero. At \(r_m=0\), the printed lower bound is \(-1\), still valid. At \(r_m=1\), it is \(1\), matching the upper bound.

   Combining the bounds gives the stronger exact inequality
   \[
   \boxed{\max\{0,\,2\max_jr_j-1\}\le |A|\le1.}
   \]

   The equal-phase conclusion also holds when only the positive-share modes have equal phases modulo \(2\pi\).
3. **AGREEMENT — M SAYS MORE.** It proves restrictions on cancellation and an exact two-mode criterion.
4. **UNCARRIED.** General absence of interference between actual past and future versions.

The quoted single-frequency statement concerns waiting. At \(x=0\), equal frequencies give a common phase, so its stated waiting conclusion follows for the translated pairing.

### N16d — MODEL PREMISE

1. **WELL FORMED? YES for the successive-step inequality.** The comparison with a previous and following configuration is an interpretation of that condition.
2. **TRUE?** Premise. Its mathematical content is \(|A_k(s_k)|\le\eta\).
3. **AGREEMENT — M SAYS LESS.** At \(\eta=0\), the inequality forces a zero pairing. Positive thresholds permit nonzero pairings. The forward-indexed sequence does not supply a predecessor to its first member.
4. **UNCARRIED.** Universal exact cancellation and the full two-sided physical interpretation.

### N16e — NOT FIXED

1. **WELL FORMED? YES.**
2. **STATUS CHECK — PASSES.** N16a gives an abstract pairing. N16b establishes a special relation. No item fixes the physical identification in general or chooses the threshold.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** Which actual configurations enter the comparison.

**S16 DIFFERENCE — Incomplete.**

The v0.2 distinction between zero and positive thresholds succeeds. The two obstruction cases are correctly stated.

The comparison misses four points.

- N16d uses the pairing of N2c. Its equality with N16a's pairing requires N16b's phase hypothesis.
- The sequence begins at \(k=0\), with no predecessor specified there.
- The comparison of successive configurations does not extend to every earlier and later configuration.
- N16c also gives an exact two-mode cancellation criterion, which the comparison omits.

---

# 5. Where it acts

## S17 — Observer domains

### N17a — DEFINITION

1. **WELL FORMED? YES.** The sets \(B_P(t)\) are parameters and may be empty.
2. **TRUE?** Definition. The subset claims follow immediately from \(B_P(t)\subseteq\mathbb R^3\).
3. **AGREEMENT — M SAYS MORE.** It introduces an observer-indexed family and a product with the complete internal space.
4. **UNCARRIED.** The actual regions, their physical determination and action on every particle within them.

### N17b — MODEL PREMISE

1. **WELL FORMED? YES as a statement of which parts are involved.** It does not supply a detailed map from the old block description to \(E\times G/H\).
2. **TRUE?** Premise.
3. **AGREEMENT — AGREES** with the clause concerning action on the event and internal parts.
4. **UNCARRIED.** The complete domain, the particle restriction and the necessity of cosmology work.

### N17c — NOT FIXED

1. **WELL FORMED? YES.**
2. **STATUS CHECK — PASSES.** N17a gives a parameterized family without selecting its members. No other item fixes them.
3. **AGREEMENT — AGREES** with the incomplete-definition qualification.
4. **UNCARRIED.** The claim that cosmology work is required.

### N17d — NOT STATED ON FILE

1. **WELL FORMED? YES.**
2. **STATUS CHECK — PASSES.** No equation determines \(B_P(t)\) for all \(t\). The quoted surface interpretation for a particular class supplies no such general equation.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** The actual extent of the past, present and future regions.

**S17 DIFFERENCE — Correct on the v0.4 qualifications.**

An observer index permits different regions. It does not imply that any two regions differ.

For every \(P,t\), the choice \(B_P(t)=\varnothing\) satisfies the definition. The choice \(B_P(t)=\mathbb R^3\) likewise satisfies it. The same assignment may be used for all observers.

The domain alone also supplies no particle-membership specification.

---

## S18 — Common motion, internal attributes and separation

### N18a — MATHEMATICS

1. **WELL FORMED? YES.**
2. **TRUE.** For every pair of parts,
   \[
   (x_a+D)-(x_b+D)=x_a-x_b.
   \]
   Applying any norm preserves the resulting distance exactly.

   With zero parts there are no relevant pairs. With one part the only self-distance is zero. Coincident parts remain coincident, and \(D=0\) is included.

   The proof holds in every real vector space equipped with a norm, without a restriction to three dimensions.
3. **AGREEMENT — M SAYS LESS.** It establishes preservation of spatial differences under one common translation.
4. **UNCARRIED.** The necessity of internal collapse for decay, the assertion of no decay otherwise, and action on every fundamental attribute.

### N18b — NOT FIXED

1. **WELL FORMED? YES.**
2. **STATUS CHECK — PASSES.** No item derives the tie to the stated first pass or specifies the standing-wave trip domain.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** Temporal ordering of the first pass and enumeration of all possible standing waves.

### N18c — NOT STATED ON FILE

1. **WELL FORMED? YES as a statement about the missing correspondence.**
2. **STATUS CHECK — PASSES.** N19d supplies particular quotient maps. It does not specify a general attribute-by-attribute collapse. The tangent-direction result in GEO N26b is only named.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** What every fundamental attribute means in the sixteen-dimensional description.

**S18 DIFFERENCE — Incomplete.**

The v0.2 correction concerning temporal ordering succeeds.

The comparison addresses whether an internal change produces decay. The sentence also asserts the converse necessity, namely that decay cannot occur without the internal action. N18a establishes neither implication. Its result concerns only unchanged spatial differences under a common translation.

The explicit clause concerning every fundamental attribute is also missing from the comparison.

---

## S19 — Per-space and per-dimension dependence

### N19a — DEFINITIONS

1. **WELL FORMED? YES under the ordinary Cartesian-product reading.** The component value sets are implicit in \(x_{a,d}\). Maps act on the full product of the indicated value sets.
2. **TRUE?** Definitions.
3. **AGREEMENT — M SAYS LESS.** These are dependence conditions for maps. They give no count of distinct collapse events.
4. **UNCARRIED.** The proposed count of \(26\), the validity restriction and its attribution to Granularity.

### N19b — MATHEMATICS

1. **WELL FORMED? YES.** The nonempty-value condition in (ii) is present.
2. **TRUE.** Part (i) follows by assembling the coordinate functions into a block function.

   For (ii), if two different coordinates each admit at least two values, the witness changes one according to the other. Two inputs agreeing in the output coordinate's own input value and differing in the other coordinate give different output values there. This contradicts per-dimension dependence.

   Conversely, a block with no varying coordinate has one value. A block with exactly one varying coordinate is determined by that coordinate. Every block function then admits the stated per-dimension representation.

   Edge cases:

   - No blocks give one empty configuration.
   - No dimensions in a block give one empty tuple.
   - All singleton dimensions give a singleton block.
   - Exactly one nonsingleton dimension permits every block function to be per dimension.
   - Two nonsingleton dimensions suffice, even when both have exactly two values.
   - An empty configuration set has only the empty self-map, which has both representations.

   For arbitrary infinite index sets, existence of a configuration from nonempty value sets uses ordinary mathematical choice. Finite products need no additional selection premise.

   The v0.2 converse and the corrected existence qualification succeed.
3. **AGREEMENT — M SAYS MORE.** It establishes the exact condition for the two classes of maps to differ.
4. **UNCARRIED.** Separate collapse events, the proposed number of events and the claimed Granularity restriction.

### N19c — MATHEMATICS

1. **WELL FORMED? YES.** Candidate outcomes and the reachability hypothesis are explicit. The application specifies nonempty input configurations.
2. **TRUE.** Let \(R\) be the set of all outcomes produced by maps in the family. The hypothesis is \(\mathrm{Cand}\subseteq R\). Hence
   \[
   R\cap\mathrm{Cand}=\mathrm{Cand}.
   \]

   The two specified families contain the constant map to each configuration \(y\), and a nonempty input set ensures that such a map has \(y\) in its image.

   For empty \(\mathrm{Cand}\), the first equality holds trivially. When all configurations are candidates, both families reach all configurations. When some are excluded, the unrestricted families also reach those excluded configurations.

   The v0.2 correction succeeds. Its first step no longer assumes that arbitrary families contain constant maps.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** It proves candidate reachability by unrestricted map families. It does not establish an absence of valid independent internal outcomes.
4. **UNCARRIED.** The alleged absence of valid independent solutions and its physical cause.

The DL excerpt displays a constant construction. Its complete types and validity predicate are absent. The printed set argument is independently sufficient.

### N19d — MATHEMATICS

1. **WELL FORMED? YES.** Both quotient actions are specified by representative formulas.
2. **TRUE.**

   **Part (i).** If \(g'=gh\), then
   \[
   kg'=kgh=(kg)h.
   \]
   Thus left multiplication descends to the quotient. At each representative it leaves the second and third entries unchanged. Since
   \[
   k_SS'=S'\iff k_S=I_2,
   \]
   the spin entry changes exactly under the claimed condition.

   The identity case is correctly included in v0.2.

   **Part (ii).** Commutation with \(\Delta\) suffices because it gives commutation with each \(\Delta^a\).

   For necessity, comparison at \(gh_1\) gives
   \[
   \zeta^b=1\implies b=0,
   \]
   \[
   \zeta^{a+b}=\zeta\implies a=1.
   \]
   Hence
   \[
   S\Delta M=SM\Delta\implies \Delta M=M\Delta.
   \]

   Writing \(M=(m_{ij})\), the off-diagonal equations are
   \[
   (\zeta-\zeta^{-1})m_{12}=0,\qquad
   (\zeta^{-1}-\zeta)m_{21}=0.
   \]
   Since \(\zeta\ne\zeta^{-1}\), both off-diagonal entries vanish. Every diagonal \(M\in SU(2)\) commutes with \(\Delta\).

   The result is exact. In part (i), N8b additionally ensures that a change confined to the spin entry with \(k_S\ne I_2\) cannot be absorbed into the same quotient class.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** It proves which specified transformations are well defined on the quotient.
4. **UNCARRIED.** Which transformations are collapse events, their number and physical restrictions on independent solutions.

### N19e — NOT STATED ON FILE

1. **WELL FORMED? YES.**
2. **STATUS CHECK — PASSES with a distinction.** N19d explicitly supplies single-factor mathematical maps. No item specifies that one of them is a collapse map. The v0.3 qualification succeeds.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** A general physical correspondence between the earlier spaces or dimensions and the new internal description.

The nonexistence of twelve continuous global real coordinates follows from N11b. The broader structural description attributed to GEO N9h is only named.

**S19 DIFFERENCE — Incomplete.**

The v0.2 condition distinguishing map classes is correct. The change from unrestricted outcomes to candidate-filtered reachability is also correct.

The omitted distinctions are substantial.

- A per-dimension map is one map. Its existence supplies no count of different collapses.
- The statement that there are no valid independent solutions is not established by N19c.
- N19c actually proves that every candidate can be produced by both unrestricted map families.
- The mathematical dependence conditions do not establish probabilistic independence.
- N19d explicitly permits a class of single-factor transformations.

The earlier \(26\) is a supplied hypothetical dimension count. There is no multiplication or counting argument establishing \(26\) separate events.

---

## S20 — Separate maps and correlations

### N20a — MODEL PREMISE

1. **WELL FORMED? YES.** It is the dependence restriction already present in the event type.
2. **TRUE?** Premise.
3. **AGREEMENT — AGREES** with the premise interpretation supplied by the question to which S20 responds.
4. **UNCARRIED.** The assertion concerning the existence of life.

### N20b — MATHEMATICS

1. **WELL FORMED? YES.** The fixing of \(T,z\), the finite probability setting and the independence qualification are explicit.
2. **TRUE.** For fixed \(T,z\), the joint output is
   \[
   o\longmapsto
   \bigl(\operatorname{component}_i(T,o,z_i)\bigr)_{i\in I}.
   \]
   Hence the label is its only varying input.

   For two independent draws, the joint probability is the product of the marginals by the definition of independence. Equality with \(P\) is therefore equivalent to the displayed product identity.

   For diagonal support and two distinct positive diagonal masses,
   \[
   P_1(y)P_2(y')
   \ge P(y,y)P(y',y')>0=P(y,y').
   \]
   The proof actually needs only a missing cross-pair with two positive corresponding marginals.

   A singleton supported joint outcome gives no such obstruction. Empty outcome products admit no probability with total \(1\).

   **Toy calculation**

   | Outcome | Original joint | Independent draws, recomputed | Alternative dependent draws |
   |---|---:|---:|---:|
   | \(+,+\) | \(3/4\) | \(9/16\) | \(1/2\) |
   | \(+,-\) | \(0\) | \(3/16\) | \(1/4\) |
   | \(-,+\) | \(0\) | \(3/16\) | \(1/4\) |
   | \(-,-\) | \(1/4\) | \(1/16\) | \(0\) |
   | Total | \(1\) | \(16/16=1\) | \(1\) |

   | Quantity | Document | Recomputed |
   |---|---:|---:|
   | Each positive marginal | \(3/4\) | \(9/16+3/16=3/4\) |
   | Each negative marginal | \(1/4\) | \(3/16+1/16=1/4\) |
   | Mixed probability, original | \(0\) | \(0\) |
   | Mixed probability, independent | \(3/8\) | \(3/16+3/16=3/8\) |
   | Mixed probability, alternative | \(1/2\) | \(1/4+1/4=1/2\) |

   The alternative marginals recompute as \(1/2+1/4=3/4\) and \(1/4+0=1/4\). The common-label illustration gives exactly the original diagonal probabilities.

   More generally, with these fixed marginals, writing each mixed entry as \(u\) forces the four entries to be
   \[
   3/4-u,\quad u,\quad u,\quad 1/4-u,
   \qquad 0\le u\le1/4.
   \]
   Thus the exact possible range of the mixed probability is \([0,1/2]\).

   All v0.2 and v0.3 qualifications succeed.
3. **AGREEMENT — M SAYS MORE.** It proves the dependence on a common varying input and the exact product criterion for separate independent draws.
4. **UNCARRIED.** The asserted necessity concerning life.

The first conclusion would hold even if each block read the complete fixed configuration. Consequently, that conclusion does not establish the separate-dependence premise.

### N20c — NOT STATED ON FILE

1. **WELL FORMED? YES.**
2. **STATUS CHECK — PASSES.** The presence of one internal space does not fix a particular block decomposition. N19d supplies some transformations, leaving the block assignment unspecified. The v0.3 qualification succeeds.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** The interpretation of separate dependence in the new internal description.

**S20 DIFFERENCE — Correct, with two qualifications.**

The dependence on a common label does not require N20a once \(T,z\) are fixed. A common label can also produce statistically independent outputs, or constant outputs. The claim concerns the available source of variation.

The two-block theorem does not assert that all possible correlations are generated for a fixed prescribed label set and prescribed label odds.

---

## S21 — Dependence of every wave

### N21a — NOT FIXED

1. **WELL FORMED? YES as a status entry.** The universal nonzero statement quoted from OC lacks complete definitions of its indexed waves and domain in this document.
2. **STATUS CHECK — PASSES.** No item proves a change of odds for every overlapping wave. The quoted descriptions of the status of universal overlap differ.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** Every-wave collapse, universal overlap and universal dependence.

### N21b — MATHEMATICS

1. **WELL FORMED? YES.** Both normalizations are positive. Restriction to occupied passing options ensures that the denominator of the probability ratio is positive.
2. **TRUE.** Direct cancellation gives
   \[
   \frac{P_i^+}{P_i^-}
   =\frac{v_i^+}{v_i^-}\frac{Z^-}{Z^+}.
   \]
   Constant factor ratio \(\rho\) gives \(Z^+=\rho Z^-\) and unchanged odds. Conversely, unchanged odds give
   \[
   \frac{v_i^+}{v_i^-}=\frac{Z^+}{Z^-}
   \]
   for every occupied passing option.

   With one occupied passing option its probability is \(1\) both before and after.

   **Numerical example**

   | Quantity | Document | Recomputed |
   |---|---|---|
   | Before | \((1,2)\) | \((1,2)\) |
   | After | \((2,4)\) | \((2,4)\) |
   | Additive changes | Unequal | \((1,2)\) |
   | Multiplicative ratios | Equal | \((2/1,4/2)=(2,2)\) |
   | Odds | Unchanged | \(Z^+=2Z^-\), hence \(P^+=P^-\) |

   The v0.2 correction succeeds. The result also follows from N6c applied to the two weighted vectors.
3. **AGREEMENT — M SAYS LESS.** It gives a conditional test for a change of odds. It supplies no universal dependence conclusion.
4. **UNCARRIED.** The assertion that every other wave is affected, including all past and future versions.

### N21c — NOT STATED ON FILE

1. **WELL FORMED? Partially.** The missing relation between factors is identifiable. A claim that every general wave \(\Phi\) is nonzero also requires a distinguished zero in \(V\), which section 0 leaves unspecified.
2. **STATUS CHECK — PASSES concerning absence.** No item determines changes of remote local factors or specifies universal nonzero values on \(G/H\).
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** Universal changes to weights and universal internal overlap.

**S21 DIFFERENCE — Incomplete.**

The ratio criterion is correctly stated.

The claim that a configuration holds every wave is more than a choice of spatial domain. It also requires a specification of what wave content the configuration represents. N17a supplies a set of places and times.

The mathematical comparison also needs to distinguish a change of numerical odds from the general meaning of dependence in S21.

---

# 6. What it keeps

## S22 — Conservation

### N22a — DEFINITIONS

1. **WELL FORMED? YES.** The mode test is explicitly distinguished from the option test in section 0. Normalization excludes empty \(J\). The complex coefficient interpretation is consistent with sections 0 and 5.
2. **TRUE?** Definitions. The stated reading of the three named components of `Roll` is supplied directly.
3. **AGREEMENT — M SAYS MORE.** It introduces a specific numerical total and a particular class of outcomes.
4. **UNCARRIED.** That the actual collapse keeps these quantities and that the specified total is the required physical reading.

### N22b — MODEL PREMISE

1. **WELL FORMED? YES with an implicit abstract occurrence relation.** The notation for occurrence is given through the quoted predicate. Its physical realization is not specified.
2. **TRUE?** Premise. It contains two separate assumptions concerning preservation for occurring outcomes and occurrence of every roll.
3. **AGREEMENT — M SAYS MORE.** It adds the weighted representation, the quantified readings and ROLLS-OCCUR.
4. **UNCARRIED.** Absolute unprovability. The second sentence's complete antecedent is absent from the supplied text.

For a normalized input with no passing occupied mode there are no rolls, so ROLLS-OCCUR is vacuously satisfied.

### N22c — MATHEMATICS

1. **WELL FORMED? YES.**
2. **TRUE.** For any qualifying \(j\), the vector \(e_j\) satisfies
   \[
   \sum_l|(e_j)_l|^2=1,\qquad
   |(e_j)_l|^2\in\{0,1\}.
   \]
   Its only occupied mode passes and is occupied in \(b\). Therefore it is a roll and occurs under the premise. Its total is
   \[
   \operatorname{wtotal}(q,e_j)
   =\sum_lq_l|(e_j)_l|^2=q_j.
   \]
   The preservation premise gives the required equality with the input total.

   With no passing occupied modes the conclusion is vacuous. One such mode gives one equality. Arbitrarily many give the common value.
3. **AGREEMENT — M SAYS MORE.** It derives a restriction on the reading of every qualifying mode.
4. **UNCARRIED.** That the actual collapse follows this retired roll description or that the premise is absolutely unprovable.

The named Lean proofs are absent. The printed proof suffices.

### N22d — MATHEMATICS

1. **WELL FORMED? YES.** The statement concerns whether every roll keeps the indicated total.
2. **TRUE.** Exactly one share of a roll is \(1\), because all shares are zero or one and their sum is \(1\). Consequently its total is the reading of its unique occupied mode.

   Every passing occupied mode supplies such a roll. This proves both implications of the equivalence for arbitrary finite \(J\).

   With no qualifying mode, both universal assertions hold vacuously. With one qualifying mode, its reading must still agree with the whole input total. Occupied nonpassing modes can affect that total.

   For two positive shares \(u,1-u\), where \(0<u<1\), and distinct readings \(q_j,q_l\),
   \[
   q_ju+q_l(1-u)-q_j=(1-u)(q_l-q_j)\ne0,
   \]
   \[
   q_ju+q_l(1-u)-q_l=u(q_j-q_l)\ne0.
   \]
   Thus neither of those two rolls keeps the total.

   **Toy calculation**

   | Quantity | Document | Recomputed |
   |---|---:|---:|
   | First input share | \(1/2\) | \(|1/\sqrt2|^2=1/2\) |
   | Second input share | \(1/2\) | \(1/2\) |
   | Total input share | \(1\) | \(1/2+1/2=1\) |
   | Input total | \(1\) | \(0(1/2)+2(1/2)=1\) |
   | First roll total | \(0\) | \(0(1)+2(0)=0\) |
   | Second roll total | \(2\) in the quoted observation about the example | \(0(0)+2(1)=2\) |

   The changes from the input total are exactly \(-1\) and \(+1\).

   The example is the smallest possible number of modes for a failure with both modes passing and carrying the input. The general equivalence is independently proved.
3. **AGREEMENT — M SAYS MORE.** It gives an exact criterion for automatic preservation by every roll and shows that the definitions alone do not force it.
4. **UNCARRIED.** Unprovability from every other premise, and the identification of the omitted antecedent of S22's second sentence.

### N22e — MATHEMATICS

1. **WELL FORMED? YES.** The normalized input, sole occupied index and passing condition are specified.
2. **TRUE.** A roll can be occupied only at \(j\). Its normalization forces \(|c_j|=1\), so the elementary representation of a unit complex number gives \(c_j=e^{i\phi}\) for some real \(\phi\).

   Hence
   \[
   \operatorname{wtotal}(q,c)=q_j
   =\operatorname{wtotal}(q,b).
   \]
   It holds for every permitted phase and every real reading \(q_j\), including zero.

   The v0.2 qualification concerning the continued use of N22a succeeds.
3. **AGREEMENT — M SAYS MORE.** It identifies a class where preservation follows from the definitions alone.
4. **UNCARRIED.** Universal preservation outside the specified class and absolute unprovability.

There is a stronger result. For arbitrary readings \(q\), if at least one roll exists and every roll preserves every real-valued reading, the input must itself have just one occupied mode. Choosing the indicator reading of a qualifying mode proves this immediately.

### N22f — NOT FIXED

1. **WELL FORMED? YES as a collection of status reports.**
2. **STATUS CHECK — MIXED.** The retired status of `Roll` and the absence of a physical reading on each space are clearly recorded. The scope entry explicitly contains competing source statuses. The quoted REF statement gives whole-system scope, while the other quoted entries mark the scope unfixed. The document does not resolve that discrepancy.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** It concerns which interpretation and scope are available.
4. **UNCARRIED.** The transfer of the roll results to the author's physical collapse.

The retirement of `Roll` is itself stated as a definite status. It should not be counted as an additional unfixed mathematical variable.

### N22g — NOT STATED ON FILE

1. **WELL FORMED? YES.** The missing readings are identifiable.
2. **STATUS CHECK — PASSES.** Abstract \(q_j\) in N22a and the list in N22b do not assign the four physical readings to modes of \(E\times G/H\).
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** The numerical interpretation of the conserved totals on the stated geometry.

**S22 DIFFERENCE — Substantially correct.**

The v0.2 qualification requiring both parts of N22b for N22c succeeds.

Four distinctions remain.

- N22d proves failure of automatic preservation by every roll. It does not by itself prove failure of preservation by whichever outcomes actually occur.
- N22e gives a class of automatic preservation omitted from the comparison.
- The second sentence's antecedent is withheld, so its identification with the particular statement being audited cannot be verified from the supplied words.
- The cited angular-momentum result and its scope are only referenced.

---

# 7. What is there afterwards

## S23 — Position and the form of the wave

### N23a — NOT FIXED

1. **WELL FORMED? YES.**
2. **STATUS CHECK — PASSES.** N1e, N1f and N23b distinguish different mathematical constructions. No item selects the physical outcome's form. The five-form inventory is cited, although the complete inventory is absent.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** Actual freezing of position, the reason based on knowledge and the explanation of extension through time.

### N23b — MATHEMATICS

1. **WELL FORMED? YES.** The v0.2 normalization, integrability, positive total and measurable-phase conditions suffice.
2. **TRUE.**

   **(i)** For every mode,
   \[
   |e^{i\theta_j}b_j|^2=|b_j|^2.
   \]
   This includes zero coefficients and arbitrary equal or unequal phases. Every weighted total defined in N22a is consequently unchanged.

   **(ii)** Define \(Q=\int|\psi(y)|^2\,dy>0\). Translation invariance of the stated integral gives
   \[
   \int|\psi'(y)|^2\,dy
   =\int|\psi(y-D)|^2\,dy=Q.
   \]
   The translated first absolute moment is finite because
   \[
   \int|u+D||\psi(u)|^2\,du
   \le \int|u||\psi(u)|^2\,du+|D|Q.
   \]
   The displayed change of variables therefore gives
   \[
   \frac{\int y|\psi'(y)|^2\,dy}{Q}
   =\frac{\int u|\psi(u)|^2\,du}{Q}+D.
   \]
   For \(D=0\), the density and centre are unchanged. The same argument works in every finite spatial dimension.

   **(iii)** The binary shares of a roll sum to \(1\), giving exactly one occupied output index. Its occupancy was already present at a passing input mode.

   The stronger statement in (iii) holds whenever a roll exists and there are at least two occupied input modes, even if only one of them passes.
3. **AGREEMENT — M SAYS SOMETHING ELSE.** These are preservation and support properties of the three displayed constructions.
4. **UNCARRIED.** Freezing of position as actual behavior, knowledge as its cause and the explanation of the wave's temporal extent.

**S23 DIFFERENCE — Correct, with one additional distinction.**

The v0.2 removal of unsupported localization claims succeeds. The centre translation, coefficient preservation and roll support statements are exact.

The point form establishes location at step zero. It gives no persistence of that position over an interval, and hence no separate mathematical statement of freezing if that word means persistence.

---

## S24 — Stability and decay

### N24a — DEFINITION

1. **WELL FORMED? YES.** The conditional interpretation of \(p_k\) is supplied. Values at opportunities reached with probability zero can be assigned arbitrarily without affecting later survival products.
2. **TRUE?** Definition. The empty product is \(S_0=1\).
3. **AGREEMENT — M SAYS SOMETHING ELSE.** It introduces a conditional survival calculation.
4. **UNCARRIED.** Stable output selection, isolation of a parent, formation of a stable particle and physical separation of internal spaces.

### N24b — MATHEMATICS

1. **WELL FORMED? YES.** The constant-probability case restricts \(p\) to \((0,1]\). The first-split index can initially include the possibility of no finite split.
2. **TRUE.**

   **(i)** When every \(p_k=0\), every factor is \(1\) and \(S_n=1\) for every \(n\). If \(p_m>0\), then
   \[
   S_m\le1-p_m<1.
   \]
   This covers \(p_m=1\).

   **(ii)** Put \(q=1-p\). Then \(0\le q<1\) and
   \[
   P(N>n)=S_n=q^n.
   \]
   The limit is zero, so the probability of no finite split is zero.

   The tail-sum identity follows from
   \[
   N=\sum_{n=0}^{\infty}\mathbf1_{\{N>n\}}
   \]
   and summation of nonnegative terms. Thus
   \[
   \mathbb E[N]
   =\sum_{n=0}^{\infty}q^n
   =\frac{1}{1-q}
   =\frac1p.
   \]

   | Quantity | Document | Recomputed |
   |---|---|---|
   | Initial survival | \(1\) | Empty product \(1\) |
   | Survival after \(n\) opportunities | \((1-p)^n\) | \((1-p)^n\) |
   | Probability of finite \(N\) | \(1\) | \(1-\lim_{n\to\infty}(1-p)^n=1\) |
   | Mean | \(1/p\) | \(1/[1-(1-p)]=1/p\) |
   | Mean at \(p=1\) | \(1/p\) | \(1\) |
   | Mean at \(p=1/2\) | \(1/p\) | \(2\) |

   At \(p=1\), \(S_0=1\) and \(S_n=0\) for every \(n\ge1\). The first split is at opportunity \(1\).

   At \(p=0\), part (i) applies and no finite split occurs. Part (ii) correctly excludes division by zero.

   Independent opportunities are unnecessary because the probabilities are conditional on reaching each opportunity whole.

   For general varying \(p_k\), the exact corresponding mean, allowed to be infinite, is
   \[
   \sum_{n=0}^{\infty}\prod_{k=1}^{n}(1-p_k).
   \]
3. **AGREEMENT — M SAYS MORE.** It gives a precise survival criterion and an exact mean for constant conditional split probability.
4. **UNCARRIED.** Selection of stable configurations, actual split chances, isolation and the asserted internal separation.

### N24c — NOT FIXED

1. **WELL FORMED? YES.** The distinct issues are identifiable.
2. **STATUS CHECK — PASSES with a qualification.** N24a supplies an abstract survival product. N24b proves a stability criterion in terms of given split probabilities. It supplies no identification of which physical configurations meet it, no named parent's survival function and no separate rate and share.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** The claimed stable output, the physical circumstances of separation and the probabilities for a named particle.

The quoted phrase concerning an absent stability theorem must refer to the physical classification. N24b already proves an abstract stability theorem.

### N24d — NOT STATED ON FILE

1. **WELL FORMED? YES as a statement of missing internal separation data.**
2. **STATUS CHECK — PASSES.** No item gives the stated distance. N19d gives transformations without a numerical separation. The v0.4 removal of a claimed necessity for a distance succeeds.
3. **AGREEMENT — M SAYS LESS.**
4. **UNCARRIED.** The interpretation of sufficiently separated internal spaces and its relationship to particle separation.

The quoted internal direction count recomputes as

\[
3+8+1=12.
\]

**S24 DIFFERENCE — Incomplete.**

The v0.2 stability reading and the distinction concerning the one-to-two map are correct.

Three omissions remain.

- The constant-probability survival expression, almost-sure finite split and mean are additional mathematical results absent from S24.
- The clause that the remaining particles need to form a stable particle is not established by the survival calculation.
- N24b's criterion concerns survival of a given parent. It does not itself establish stability of a resulting particle.

The earlier-space description cited from OC is not supplied in full.

---

## S25 — Existence of a next step

### N25a — MODEL PREMISE

1. **WELL FORMED? YES within N2c.** It requires a passing step at every sequence index.
2. **TRUE?** Premise. It excludes empty passing sets in its intended application.
3. **AGREEMENT — M SAYS MORE.** It asserts existence of a successor directly. The sentence gives a conditional reason concerning life.
4. **UNCARRIED.** Both assertions about the existence of life.

The abstract nonempty passing-set condition is already implied by the membership clause of N2d wherever N2d applies.

### N25b — MATHEMATICS

1. **WELL FORMED? YES within section 0's threshold domain.** Its phrase “every \(\eta<1\)” inherits \(0\le\eta\) from that definition.
2. **TRUE.**

   **(i)** For every \(k\), N25a gives a nonempty passing set. Continuity and origin normalization give the hypotheses of N2f, so an attained positive minimum exists at that index.

   **(ii)** When every mode has the same wave vector and frequency,
   \[
   A(x,t)
   =e^{i(k\cdot x-\omega t)}\sum_jr_j
   =e^{i(k\cdot x-\omega t)}.
   \]
   Hence
   \[
   |A(x,t)|=1>\eta
   \]
   everywhere. The passing set is empty.

   The one-mode case has share exactly \(1\). A normalized empty packet is excluded. Repetition of identical modes has the same result.

   The stronger necessary condition is that at least two **positive-share** modes differ in wave vector or frequency. Zero-share modes cannot change the pairing.

   Even that stronger condition is insufficient in general. For two shares \(3/4,1/4\), N16c gives
   \[
   |A|\ge2(3/4)-1=1/2.
   \]
   Thus no passing step can exist for \(\eta<1/2\), regardless of how the two phase values differ.

3. **AGREEMENT — M SAYS MORE.** It proves conditional existence of a least step and a necessary restriction on packets.
4. **UNCARRIED.** The assertions concerning life.

**S25 DIFFERENCE — Correct.**

The comparison could additionally record the stronger positive-share restriction and that the existence premise is already implied in N2d's setting.

---

# 8. S26 — Scope

S26 introduces no further numbered N item. Its five referenced entries have been checked above.

**S26 DIFFERENCE — Correct within the requested scope.**

- N4a through N4d maintain the stated exclusions.
- The description of complexity receives no mathematical measure.
- N23a records the specific deferral concerning the outcome's form.
- The complete MAP ordering is referenced without its contents.

The broader phrase concerning everything related to N5 is not equivalent to the single specific status entry N23a. No further scope determination is made here.

---

# 9. Cross-check of the document's inventories and ancillary numbers

## Item counts

The independent count by sentence is:

| Sentence | All items | MATHEMATICS |
|---|---:|---:|
| S1 | 8 | 3 |
| S2 | 10 | 5 |
| S3 | 5 | 1 |
| S4 | 4 | 0 |
| S5 | 1 | 1 |
| S6 | 5 | 2 |
| S7 | 1 | 1 |
| S8 | 2 | 1 |
| S9 | 1 | 0 |
| S10 | 2 | 0 |
| S11 | 3 | 1 |
| S12 | 3 | 1 |
| S13 | 2 | 1 |
| S14 | 2 | 1 |
| S15 | 2 | 1 |
| S16 | 5 | 2 |
| S17 | 4 | 0 |
| S18 | 3 | 1 |
| S19 | 5 | 3 |
| S20 | 3 | 1 |
| S21 | 3 | 1 |
| S22 | 7 | 3 |
| S23 | 2 | 1 |
| S24 | 4 | 1 |
| S25 | 2 | 1 |
| S26 | 0 | 0 |
| **Total** | **89** | **33** |

| Label | Recomputed count |
|---|---:|
| DEFINITION or DEFINITIONS | 12 |
| MATHEMATICS | 33 |
| MODEL PREMISE | 9 |
| NOT FIXED | 13 |
| NOT STATED ON FILE | 18 |
| OUT OF SCOPE BY THE AUTHOR'S WORD | 4 |
| OBSERVED | 0 |
| **Total** | **89** |

The section 9 inventory has sixteen numbered subject entries. Several combine more than one N item, and some subjects share an N item. Its list of thirteen NOT FIXED entries agrees with the count of numbered entries, subject to the mixed status of N22f.

Section 9's statement concerning arbitrary \(F\) is valid for the mathematical type. Section 0 separately restricts the document's frame setting to nonempty \(F\).

## Earlier-version arithmetic

The earlier audit records cannot be independently verified from this message. Their numerical totals can be checked.

| Printed record | Document | Recomputed |
|---|---|---|
| Version 0.3 verdict total | \(33\) | \(32+1+0=33\) |
| Version 0.2 verdict total | \(33\) | \(30+3+0=33\) |
| Version 0.1 verdict total | \(33\) | \(24+4+5=33\) |
| Helper finding total | \(101\) | \(89+9+3=101\) |
| Present item total | \(89\) | \(12+33+9+13+18+4=89\) |

The historical counts of editorial corrections depend on the earlier documents. The present mathematical clauses marked with the version numbers have been checked individually above.

## Section 10 numerical claims

These are outside the numbered theorem count. No observation in section 10 is used to establish a numbered verdict.

| Printed quantity | Independent check |
|---|---|
| One registration per electron | A quoted observation. No underlying registration records are supplied. |
| Three-path bound written `10-2` | If the intended exponent is \(-2\), \(10^{-2}=1/100=0.01\) exactly. The printed plain-text form does not preserve superscript notation. |
| Two deposit strips | The quoted description names two strips. No numerical deposit data are supplied. |
| \(\lambda_\mu=10000000000000/21969803\ {\rm s}^{-1}\) | Its exact reciprocal is \(21969803/10000000000000\ {\rm s}=0.0000021969803\ {\rm s}\). The quoted rate's experimental derivation is absent. |
| Swapped-site sum \(2d/C\) | Two equal terms \(d/C\) add to \(2d/C\) for \(C\ne0\). The timing premises establishing those terms are not supplied. |
| Common-update sum \(0\) | \(0+0=0\). The asserted physical reading is only quoted. |

The publication numbers, dates, line numbers, message identifiers and reference identifiers are bibliographic information. Their source accuracy cannot be established by arithmetic on this document.

---

# A. Hidden premises

## A1. Mathematical background used by proofs

| Item | Additional mathematical content | Audit |
|---|---|---|
| N1d | Density of rational numbers and the order properties of the real numbers | Ordinary mathematics. The squeezing step is valid. |
| N1f | Empty products equal \(1\), including the stated zero-exponent convention | Explicitly supplied. |
| N2f | Equivalence of finite-dimensional norms, compactness and the extreme-value theorem | Ordinary mathematics. The printed proof identifies the needed compactness argument. |
| N2g | Simultaneous selection from a countable family of arbitrary nonempty passing sets | Ordinary mathematical choice in the unrestricted setting. |
| N8b | Endpoint description for a lifted closed path | Quoted from GEO. The subsequent deduction is valid. |
| N11b | Compact boundaryless manifold structure and invariance of domain | Manifold property supplied from GEO. The mathematical theorem is identified. |
| N19b | Existence of a configuration in a product of nonempty value sets | Automatic for finite products. Arbitrary products use ordinary mathematical choice. |
| N22e | Every complex number of modulus \(1\) has the form \(e^{i\phi}\) | Elementary mathematical fact implicit in the proof. |
| N23b | Translation invariance of the Lebesgue integral | Ordinary mathematics, applicable under the stated hypotheses. |
| N24b | Tail-sum identity and the decreasing-event probability limit | Ordinary mathematics. The displayed probability argument is valid. |

None of these introduces an additional physical premise into the numbered theorem proofs.

## A2. Physical identifications that the comparisons sometimes treat as established

These are additional dependencies of the prose interpretation. They are not needed for the correctness of the corresponding abstract theorems.

| Items | Unestablished identification |
|---|---|
| N1b, N5a, N7a | Actual occurrence must be distinguished from a universal condition at collapses. |
| N2a–N2g, N7a | The abstract test and translated passing set represent what Granularity provides. |
| N2c, N3a–N3e | Sequence indices, event times and history frames have a prescribed correspondence. |
| N6a–N6c | The two weighted constructions represent the same physical options, with the action identified with the squared norm. |
| N11a–N11c | P2's finite wave is the general wave \(\Phi\), and path step zero is the physical instant. |
| N12a–N12b | The weighted spatial centre is the required centre of mass. |
| N14a | The displayed two jumps exhaust the relevant changes when applying the theorem to a physical system. |
| N16a–N16e | The physical comparison has the translated phase relation used by N16b. |
| N17a, N21a–N21c | A choice of domain determines which waves a configuration contains. |
| N18a | Absence of internal action would imply a single common translation of every part. |
| N19a–N19c | Abstract dependence restrictions represent counts of events or physical validity of outcomes. |
| N20b | Variation carried by a common label establishes a particular physical statistical dependence. |
| N22a–N22e | The retired roll construction applies to the actual collapse. |
| N24a–N24b | An opportunity and its supplied conditional probability have been identified for a particular physical parent. |

**No numbered MATHEMATICS proof requires an unspoken premise from the comparisons in section 10.**

---

# B. Generality and approximation

## B1. Statements with appropriate restricted domains

| Item | Scope established |
|---|---|
| N1c | Every finite option set, including the empty set. |
| N1d | Every function on the complete unit interval satisfying the three hypotheses. |
| N1f | Every finite nonempty point set and every finite coordinate count, at step zero. |
| N2b | Every finite probability and retained subset with positive mass. |
| N2e | Every index satisfying membership and minimization. |
| N2f | Continuous normalized pairings with nonempty passing set in the specified finite-dimensional space. |
| N2g | Every prescribed sequence of nonempty passing sets under ordinary mathematical choice. |
| N3c | Finite frames and labels, with the distinguishing hypothesis for the separate count. |
| N5a, N7a | At a collapse under N1b. |
| N6b | Positive total and the stated fixed-input comparison. |
| N6c | Every finite common index set with both totals positive. |
| N8b, N19d | The explicitly specified group and quotient. |
| N11b | The specified Level 3 construction and supplied manifold hypotheses. |
| N12b | Every finite collection with positive weighted total. |
| N13a | The three supplied numerical places under the two stated readings. |
| N14a | Two prescribed opposite nonzero jumps, with no other variation in the displayed total. |
| N15a | Any specified frame, label and alternative value under the given input conditions. |
| N16b | A common index set with a phase-only change of coefficients. |
| N16c | Every finite normalized collection of nonnegative shares. Part (iv) explicitly specializes to two equal shares. |
| N18a | Any number of parts undergoing a common translation. |
| N19b | Full products of coordinate value sets, with nonempty configurations for part (ii). |
| N19c | Arbitrary candidate sets under the stated reachability hypothesis. |
| N20b | Fixed \(T,z\), followed by a probability comparison for two blocks. |
| N21b | Fixed mask and shares, positive weights and positive normalizations. |
| N22c–N22e | The explicitly specified roll construction. |
| N23b | The three displayed constructions, each with its own hypotheses. |
| N24b | General conditional chances in part (i), constant positive conditional chance in part (ii). |
| N25b | The stated continuous setting in part (i) and finite translated packets in part (ii). |

## B2. Places where the surrounding wording reads more generally

1. **N1b's occurrence heading.** Its mathematical content permits a setting with no collapse.
2. **S2 DIFFERENCE.** The failure of passing to imply NEAREST is a general failure of implication. For a prescribed family it has exactly N2g's stated condition.
3. **S3 and S12 DIFFERENCE.** All frames belonging to the type need not be all real times. Possible changes do not assert actual changes.
4. **S5 DIFFERENCE.** The positive-total implication requires an actual collapse.
5. **S6 DIFFERENCE.** The two forms agree under compatible options, masks and positive denominators.
6. **S7 DIFFERENCE.** The passing restriction is established. Its identification with Granularity is not supplied.
7. **S11 DIFFERENCE.** Step-zero support is established on the finite point set.
8. **S12 DIFFERENCE.** The weighted centre is established independently of its physical designation.
9. **S14 DIFFERENCE.** The timing implication holds for the specified nonzero two-change total.
10. **S16 DIFFERENCE.** The translated pairing and general configuration pairing coincide under N16b's hypothesis.
11. **S17 DIFFERENCE.** Observer indexing establishes neither nonempty regions nor different regions.
12. **S18 DIFFERENCE.** A common translation preserves separation. Nothing in that calculation gives a general criterion for decay.
13. **S19 DIFFERENCE.** The candidate result concerns reachability, and the map classification concerns functional dependence.
14. **S20 DIFFERENCE.** The two-block product test is exact. General physical dependence does not follow from having a common input.
15. **S21 DIFFERENCE.** The ratio test concerns changes of odds with fixed shares and mask.
16. **S22 DIFFERENCE.** The counterexample concerns automatic preservation by rolls.
17. **S24 DIFFERENCE.** The survival criterion classifies given probability sequences. Stability of resulting particles is a separate assertion.

## B3. Numerical and illustrative calculations

All three explicitly designated toy calculations pass independently of the general proofs.

| Item | Illustration | Result |
|---|---|---|
| N2g | Two equal-share modes with a frequency difference | Exact |
| N20b | Two correlated signs and independent comparison | Exact |
| N22d | Two equally weighted readings \(0,2\) | Exact |

N13a is correctly presented as a calculation on specified numbers. Its arithmetic establishes its stated conclusions for those triples.

N14a is an exact equivalence. N16c gives exact inequalities. N24b gives an exact mean.

**No approximation is used in a numbered mathematical proof.** The phrase concerning closeness in S13 has no mathematical tolerance. The calculations do not silently assign one.

---

# C. Consistency

## C1. Direct contradictions between numbered mathematical results

**None.**

The following apparent conflicts are resolved by the stated domains.

| Items | Resolution |
|---|---|
| N1b and N1c | An empty Choice prevents a collapse under N1b. It is permitted in the abstract odds setting. |
| N1b and N2c | N1b alone permits no collapse. N2c supplies a setting containing successive collapses. |
| N1a and N6a | Distinct probability definitions. N6c specifies their exact agreement condition. |
| N2d and N2g | N2g constructs passing sequences outside the NEAREST restriction. |
| N2f and N25b | Existence of a least passing step is conditional on a nonempty passing set. |
| N3a and N15a | The same type permits identity and changed values. |
| N8b and N19d | N8b restricts endpoints of nonclosing lifts of closed quotient paths. N19d concerns well-defined maps of the quotient. |
| N11b and N12a | One concerns a selected event and internal point. The other defines a spatial weighted centre. |
| N16c and N25a | The premise excludes packets whose passing sets are empty. |
| N17a and N17c | A family of possible domains can be defined while its actual members remain unspecified. |
| N19b and N19c | Distinct map classes can have the same set of reachable candidates. |
| N20a and N20b | Separate reading of input blocks is compatible with a shared varying label. |
| N22c and N22d | N22c assumes preservation and occurrence of every roll. N22d identifies inputs for which those assumptions cannot both hold. |
| N23b(i) and N23b(iii) | These concern different mathematical constructions. |
| N24a and N24c | An abstract survival product does not select a named parent's probability sequence. |

## C2. Status and label tensions

### N13b

The printed value is established in the supplied message. The intended alternative is unresolved. The label is consistent when read as concerning intended meaning. Section 9, item 10 makes this distinction explicitly.

### N21a

The supplied sources describe universal nonzero support differently. One calls it prose only and another calls it settled. The document records that difference without supplying a mathematical proof.

### N21c

A statement concerning zero values of the general wave requires a distinguished zero in its value set. That structure has not been specified.

### N22f

The item combines three different statuses:

- A retired construction.
- Unfixed physical readings.
- Conflicting reports about the scope of a face.

The single NOT FIXED heading does not describe every one of those statuses precisely. The qualification inside the item prevents the source conflict from being concealed.

### N24c

The phrase concerning a missing stability theorem cannot describe all stability mathematics in the document. N24b proves an abstract stability criterion. The unfixed status applies to physical identification and classification.

### N19e and N20c

The revised qualifications correctly distinguish absence of a specified physical collapse decomposition from existence of some mathematical transformations on \(G/H\). There is no remaining contradiction with N19d.

## C3. Other internal wording discrepancies

- Section 0's exception list for the point-valued \(o\) omits N11b.
- The symbol \(V\) has distinct meanings in section 0 and N6c.
- Section 9 says N3a applies to any \(F\), while section 0 restricts the document's frame setting to nonempty \(F\). The type itself extends to empty \(F\).
- The initial assertion that every quoted Lean proof is also printed here is stronger than what can be established from the supplied contents. Several named results have no supplied Lean statement, and several printed arguments establish related mathematical assertions under their own hypotheses.
- Section 10's heading concerning absence of terms beyond pairs is stronger than a quoted measurement giving a finite upper bound. A bound strictly below \(10^{-2}\) does not establish equality to zero.
- S5's DIFFERENCE passage retains the occurrence qualification problem that N5a itself successfully corrects.
- The document's status summaries sometimes combine a known abstract construction with an unfixed physical identification. Their distinction matters particularly in N16e, N17c, N22f and N24c.

## C4. Final check of the v0.4 changes

| Corrected passage | Finding |
|---|---|
| N7a, condition at a collapse | Passes, including no collapse, empty Choice and zero denominator |
| S6 DIFFERENCE, proportionality restricted to passing options | Passes |
| S6 DIFFERENCE, internal-point factor | Passes |
| N8a, standing-wave trip-domain qualification | Passes |
| S13 DIFFERENCE, common time and label versus actual changes | Passes |
| S17 DIFFERENCE, observer equality and empty regions | Passes |
| N24d, internal separation qualification | Passes |
| Section 9, item 10, printed \(0.52\) versus intended \(1.52\) | Passes |

The corrections marked v0.2 and v0.3 also pass their mathematical edge-case checks. The remaining findings concern premise identification, scope, notation and differences between the mathematics and the sentences.

**89 items checked — 33 TRUE, 0 FALSE, 0 TRUE BUT THE PROOF HAS A GAP. The remaining 56 items have other labels.**

**[SOURCE TERM] marks used — 0.**