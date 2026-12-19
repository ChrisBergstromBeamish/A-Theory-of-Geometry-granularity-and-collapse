# Mathematical audit of The Collapse, version 0.1

I checked all 89 numbered N-items against the supplied document alone. I used no external files, commands or sources.

Of the **33 items labelled MATHEMATICS**, my findings are:

| Verdict | Count |
|---|---:|
| TRUE | 24 |
| FALSE | 4 |
| TRUE BUT THE PROOF HAS A GAP | 5 |
| **Total** | **33** |

The four FALSE findings are **N2a, N19b, N19d and N20b**. The five proofs with gaps are **N1f, N2g, N8b, N11b and N19c**.

The remaining 56 items have other labels and receive the checks appropriate to those labels.

All numerical calculations below are exact. No values have been rounded.

## Preliminary audit of section 0

### Premises and provenance

| Premise | Status in this check | What depends on it |
|---|---|---|
| \(E=\mathbb R\times\mathbb R^3\), \(s=ct\) | Supplied mathematical setting. GEO unavailable. | Event coordinates and the four-coordinate step |
| The chart premise | NOT STATED ON FILE according to the document | The physical interpretation of those coordinates and dimensions |
| \(G,H,G/H\) | Definitions supplied. Several consequences independently checkable. | Internal points, representatives and possible maps |
| \(E\times G/H\) as the Geometry | MODEL PREMISE. GEO and the named message unavailable. | The interpretation on the 16 |
| \(\Phi:E\times G/H\to V\) | Supplied type. \(V\) NOT FIXED. | Claims about the wave on the Geometry |
| P2's paths, step table and turn factors | Partially specified. P2 unavailable. | N1e, N1f, N11a, N11b |
| The finite option setting | Supplied definitions | N1–N7 |
| The three hypotheses on \(h\) | Explicit hypotheses, reported UNTRACED | N1d |
| NEAREST and SUCC-OPT | MODEL PREMISES. SUCC-OPT reported UNTRACED. | N2d–N2g, N9a |
| One event time and one common label | MODEL PREMISE | N3, N13–N15, N20 |
| SEPARATE | MODEL PREMISE built into the event type | N19–N20 |
| The physical interpretation of the pairing | NOT FIXED | N16 and the interpretation of passing steps |
| Conservation and ROLLS-OCCUR | MODEL PREMISES. The latter's formal reading is reported UNTRACED. | N22c |
| Existence of a passing successor | MODEL PREMISE | N25b(i) |

No instrument registration is used as a premise in any of the 33 mathematical items.

The cited GEO, P2, OC, REG, PR, REF, MAP, DL, Lean statements, site pages, ledger, messages and other named files were not supplied independently. A quotation printed in the document can be checked for its mathematical content. Its agreement with the original source cannot be checked here.

### Section 0 numerical and structural checks

**Dimensions.**

| Quantity | Document | Independent calculation |
|---|---:|---:|
| Event coordinates | 4 | \(1+3=4\) |
| Dimension of \(SU(2)\) | 3 | \(2^2-1=3\) |
| Dimension of \(SU(3)\) | 8 | \(3^2-1=8\) |
| Dimension of \(U(1)\) | 1 | \(1\) |
| Dimension of \(G\) | 12 | \(3+8+1=12\) |
| Dimension of \(G/H\) | 12 | \(12-0=12\), since \(H\) is finite |
| Dimension of the product | 16 | \(4+12=16\) |
| Earlier block count | 8 | \(1+7=8\) |

The dimensions of the stated mathematical spaces check. Their interpretation as the Geometry rests on the stated model premise.

**Representatives.** The supplied generators commute, and

\[
h_1^ah_2^b=(\Delta^a,\zeta^{a+b}I_3,\zeta^b).
\]

Both generators have order three. Equality to the identity requires \(a=0\pmod3\) from the first factor and \(b=0\pmod3\) from the third.

Consequently,

\[
|H|=3\cdot3=9.
\]

Each right coset has exactly nine representatives. The document's number is correct.

**Section 0 notation issues.**

1. \(E\) is written in time-first product order, while \(X=(x,y,z,s)\) is written in space-first order. N17a returns to time-first order and uses \(t\) where the earlier coordinate is \(s=ct\). The identification is straightforward, though it is not written consistently.
2. The letter \(s\) names both a single event coordinate and an entire step.
3. The exception list for the letter \(o\) omits N11a and N11b, where \(o\) is a point.
4. No nonemptiness assumption is given for the sets \(W_i\), or for the individual coordinate sets later used in N19. This affects N19b.
5. \(F\) is merely a nonempty set. No order, successor, predecessor or relation to real time is supplied.
6. The mathematical setting gives arbitrary functions \(A\) as pairings. The finite packet formula is a restricted class of such functions.
7. The numerical relationship between the mask \(m_o\) and the Boolean test is described in words. The common interpretation is \(m_o=1\) exactly when the test passes. Several cross-comparisons require that identification.
8. The symbol \(\tau\) is used for turn factors and subsequently for a tick. No identification between them is supplied.

---

# 1. A5 as the register has it

## S1

### N1a — DEFINITION

1. **WELL FORMED? YES.** The domain restriction \(Q_{\rm pass}>0\) is explicit.
2. **TRUE?** Not applicable to a definition.
3. **SENTENCE — M SAYS SOMETHING ELSE.** It defines odds. It makes no occurrence assertion.
4. **UNCARRIED.** Occurrence itself.

### N1b — MODEL PREMISE

1. **WELL FORMED? YES**, as a conditional statement about each collapse. The common label and the event type are available in section 0.
2. **TRUE?** A premise. REG and OC are unavailable for independent verification.
3. **SENTENCE — M SAYS MORE**, concerning the membership, uniqueness and sharing of a label. There is also a logical shortfall. A statement about every collapse does not by itself assert that any collapse exists.
4. **UNCARRIED.** The unconditional existence of an actual collapse, if N1b is read literally as a universal conditional.

**Smallest instance of the distinction.** A setting with no collapses satisfies every statement beginning “At every collapse” while containing no occurrence.

### N1c — MATHEMATICS

1. **WELL FORMED? YES.**
2. **TRUE.** All three parts and the printed proof hold, including the empty cases.

   Independently,

   \[
   Q_{\rm pass}>0
   \iff\exists o:\|B_o\|^2>0
   \iff\exists o\in\mathrm{Choice}.
   \]

   For a positive denominator,

   \[
   0\leq\frac{\|B_o\|^2}{Q_{\rm pass}}\leq1,
   \qquad
   \sum_o\frac{\|B_o\|^2}{Q_{\rm pass}}
   =\frac{Q_{\rm pass}}{Q_{\rm pass}}=1.
   \]

   | Case | Document | Recomputed |
   |---|---:|---:|
   | Empty option set | 0 | \(\sum_{\varnothing}=0\) |
   | No passing label | 0 | 0 |
   | Every passing vector zero | 0 | 0 |
   | Sum of defined odds | 1 | 1 |

   The Lean references are unavailable and unnecessary for this proof.
3. **SENTENCE — M SAYS MORE.** It proves normalization, support and the exact condition for defined odds.
4. **UNCARRIED.** An actual occurrence.

### N1d — MATHEMATICS

1. **WELL FORMED? YES.** The whole-number induction uses \(u\in[0,1]\) and \(n\) a positive integer, as indicated by the domain and argument.
2. **TRUE.** Every step is valid.

   \[
   h(0)=h(0+0)=2h(0)\implies h(0)=0.
   \]

   For \(0\leq m\leq n\),

   \[
   1=h(1)=nh(1/n),\qquad
   h(1/n)=1/n,\qquad h(m/n)=m/n.
   \]

   Nonnegativity gives monotonicity. Rational numbers approaching any \(p\) from below and above then give \(h(p)=p\).

   The printed \(0,1,2,1/n,m/n\) all recompute exactly. No continuity assumption is needed.

   The three hypotheses remain hypotheses. OC and the Lean proof are unavailable.
3. **SENTENCE — M SAYS MORE.** It determines a chance function under three additional hypotheses.
4. **UNCARRIED.** Occurrence and any assertion that the three hypotheses follow from occurrence.

### N1e — DEFINITION

1. **WELL FORMED? PARTLY.** A point \(o\in\Omega\) is defined, and the displayed equation names a function in terms of \(G_n^\tau\). The full definition of that sum is in the unavailable P2.
2. **TRUE?** Not applicable.
3. **SENTENCE — M SAYS MORE.** It gives a particular point-based representation and introduces step-indexed propagation.
4. **UNCARRIED.** The occurrence of a collapse and the identification of its label with a point.

### N1f — MATHEMATICS

1. **WELL FORMED?** The zero-step path is described. The complete path-weight and turn-count definitions have not been supplied.
2. **TRUE BUT THE PROOF HAS A GAP.** The missing step is the passage from the unique zero-step path to its claimed contribution to \(G_0^\tau\). P2 M3a and M5a are unavailable.

   The arithmetic under the printed path conventions is exact.

   | Quantity | Document | Recomputed |
   |---|---:|---:|
   | Number of zero-step paths ending at \(o\) | 1 | 1 |
   | Number ending at \(b\ne o\) | 0 | 0 |
   | Empty step product | 1 | 1 |
   | Each zero-exponent turn factor | 1 | 1 |
   | Product of those factors | 1 | 1 |
   | Empty path sum | 0 | 0 |

   This includes \(\iota=\varnothing\) and \(\tau_i=0\), using the expressly printed zero-power convention.
3. **SENTENCE — M SAYS MORE.** It gives a point-supported initial value.
4. **UNCARRIED.** Occurrence and the physical identification of that initial value with an event outcome.

### N1g — NOT STATED ON FILE

1. **WELL FORMED? YES.** The two sets and the missing identification are distinguishable.
2. **INTERNAL CHECK.** No other item supplies an identification or map between them.
3. **SENTENCE CHECK.** Restricted to the status check requested. The sentence names neither set.
4. **UNCARRIED.** The displayed association between labels and points remains unstated.

### N1h — NOT FIXED

1. **WELL FORMED? YES.** A distinction exists between an abstract label and its intended physical meaning.
2. **INTERNAL CHECK.** Neither the physical meaning of an option nor the particular test is fixed elsewhere.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** No physical specification of an option follows from S1.

**S1 DIFFERENCE — Partly right.** Its normalization, support, chance-function and missing-identification findings are correct. It misses the distinction between a universal conditional and existence. It also treats the point-based zero-step calculation as fully available despite the missing P2 definitions. Its assertion about finite sets applies to N1c. N1d itself has no finite-set restriction.

---

## S2

### N2a — MATHEMATICS

1. **WELL FORMED? NO.** The hypothesis \(Q_{\rm pass}>0\) is missing.
2. **FALSE.** The proof establishes \(B_o=0\). It does not establish that the quotient defining the odds exists.

   **Counterexample class.** Any finite nonempty option set containing a failing label and having zero vectors at all passing labels. Then \(Q_{\rm pass}=0\).

   **Smallest instance.**

   \[
   O=\{a\},\quad \mathrm{passes}(a)=\mathrm{false},
   \quad b_a=1.
   \]

   Consequently,

   \[
   B_a=0,\qquad Q_{\rm pass}=0.
   \]

   | Quantity | Document | Recomputed |
   |---|---:|---|
   | \(B_a\) | 0 | 0 |
   | \(\mathrm{odds}(a)\) | 0 | Undefined |

   N1c(iii) expressly supplies this counterexample.

   When the odds exist, the claimed zero follows immediately.
3. **SENTENCE — M SAYS LESS.** Excluding a label supplies no comparison of fineness.
4. **UNCARRIED.** Fineness and the identification of the test with Granularity.

### N2b — MATHEMATICS

1. **WELL FORMED? YES.** The positive retained mass is explicit.
2. **TRUE.** All three numbered claims hold.

   Independently,

   \[
   \sum_oQ_o=\frac{s}{s}=1.
   \]

   Summing the cross-product equality over \(j\in K\) gives

   \[
   Q'_is=P_i\sum_{j\in K}Q'_j=P_i.
   \]

   This proof includes zero-probability retained labels. No division by an individual probability occurs.

   In part (iii), writing \(D=\sum_o\|b_o\|^2\),

   \[
   s=\frac{Q_{\rm pass}}D,\qquad
   \frac{\|b_o\|^2/D}{Q_{\rm pass}/D}
   =\frac{\|b_o\|^2}{Q_{\rm pass}}.
   \]

   The use of N2a here is safe because \(Q_{\rm pass}>0\) is explicitly assumed.

   **Heading discrepancy.** Strict increase requires \(s<1\) and a positive retained probability.

   **Instance.** \(P=(1,0)\), \(K=\{1\}\), gives \(s=1\) and \(Q=(1,0)\). The common factor is \(1\), with no increase.

   The exact general factor is \(1/s\geq1\).
3. **SENTENCE — M SAYS MORE.** It establishes proportional renormalization and its uniqueness.
4. **UNCARRIED.** The actual identification of retained options with the finest possibilities.

### N2c — DEFINITION

1. **WELL FORMED? PARTLY.** The sequence and differences are defined, with the natural numbers starting at zero. The relationship between the packet before a step and its configuration is unspecified.
2. **TRUE?** Not applicable.
3. **SENTENCE — M SAYS SOMETHING ELSE.** It supplies the objects needed for a fineness comparison.
4. **UNCARRIED.** Any minimum property and the identification of the step with an entire wave configuration.

### N2d — MODEL PREMISE

1. **WELL FORMED? YES** within the four-coordinate sequence setting.
2. **TRUE?** The two conditions are premises. Neither is established by its registry attribution.
3. **SENTENCE — M SAYS MORE.** It assigns fineness a particular numerical comparison using \(d_c\), a pairing and a threshold.
4. **UNCARRIED.** The identification of that numerical comparison with Granularity, and any corresponding internal comparison.

### N2e — MATHEMATICS

1. **WELL FORMED? YES.**
2. **TRUE.** Membership supplies a nonempty set of distances. Nonnegativity supplies a lower bound. NEAREST supplies the greatest possible lower bound.

   \[
   \inf_{s\in\mathrm{Pass}_k}d_c(s)
   \leq d_c(s_k)
   \leq \inf_{s\in\mathrm{Pass}_k}d_c(s).
   \]

   Equality and attainment follow. The statement includes an attained minimum of zero whenever the setting permits one.
3. **SENTENCE — M SAYS MORE.** It identifies an attained infimum conditional on N2d.
4. **UNCARRIED.** Why the premise holds and its connection to internal fineness.

### N2f — MATHEMATICS

1. **WELL FORMED? YES.** All necessary finite-dimensional, continuity, threshold and nonemptiness hypotheses are present.
2. **TRUE.** The printed compactness proof is valid.

   With \(R=d_c(s_0)\),

   \[
   d_c(x,t)\leq R
   \implies \|x\|\leq R,\quad |t|\leq R/c.
   \]

   Thus the truncated passing set is closed, bounded and nonempty. A minimum exists there and is global.

   The origin calculation is exact.

   \[
   |A(0,0)|=1>\eta,\qquad d_c(0,0)=0.
   \]

   For a finite packet,

   \[
   A(0,0)=\sum_jr_je^0=\sum_jr_j=1.
   \]

   The same proof works in every finite spatial dimension, including dimension zero, with the remaining time coordinate. The printed three-dimensional setting does not exhaust its mathematical generality.
3. **SENTENCE — M SAYS MORE.** It establishes existence and strict positivity under specified conditions.
4. **UNCARRIED.** Selection of a minimum as a model premise, and its identification with Granularity's fineness.

### N2g — MATHEMATICS

1. **WELL FORMED? PARTLY.** The two-mode pairing is defined. The relationship between translation, packet coefficients and the action shares used at successive steps is not established before this item.
2. **TRUE BUT THE PROOF HAS A GAP.** The two-mode calculation and the two sequence constructions are correct with the displayed common pairing. The additional assertion that translation necessarily preserves the stated shares requires their connection to coefficient magnitudes. N16b supplies the relevant later algebra for that interpretation. It does not establish that the successive configurations in N2c are such translations.

   **Independent calculation.**

   \[
   \begin{aligned}
   A(x,t)
   &=\frac{e^{i(k\cdot x-\omega_1t)}
               +e^{i(k\cdot x-\omega_2t)}}2\\
   &=e^{i(k\cdot x-(\omega_1+\omega_2)t/2)}
      \cos\left(\frac{(\omega_2-\omega_1)t}{2}\right).
   \end{aligned}
   \]

   Therefore

   \[
   |A(x,t)|=\left|\cos\left(\frac{\Omega_\Delta t}{2}\right)\right|.
   \]

   The first positive time satisfying the threshold is

   \[
   t_\eta=\frac{2\arccos\eta}{\Omega_\Delta}.
   \]

   | Quantity | Document | Recomputed |
   |---|---|---|
   | Each share | \(1/2\) | \(1/2\) |
   | Sum of shares | 1 | \(1/2+1/2=1\) |
   | First positive passing time | \(2\arccos(\eta)/\Omega_\Delta\) | \(2\arccos(\eta)/\Omega_\Delta\) |
   | First negative passing time | \(-t_\eta\) | \(-2\arccos(\eta)/\Omega_\Delta\) |
   | Minimum distance | \(ct_\eta\) | \(2c\arccos(\eta)/\Omega_\Delta\) |
   | Later passing time | \(3\pi/\Omega_\Delta\) | \(3\pi/\Omega_\Delta\) |
   | Pairing magnitude there | 0 | \(\lvert\cos(3\pi/2)\rvert=0\) |
   | Later distance | \(3c\pi/\Omega_\Delta\) | \(3c\pi/\Omega_\Delta\) |

   Since \(0\leq\eta<1\),

   \[
   0<t_\eta\leq\frac{\pi}{\Omega_\Delta}
   <\frac{3\pi}{\Omega_\Delta}.
   \]

   The excess of the later distance over the minimum is exactly

   \[
   \frac{c(3\pi-2\arccos\eta)}{\Omega_\Delta}
   \geq\frac{2c\pi}{\Omega_\Delta}>0.
   \]

   At \(\eta=0\), the times are \(\pi/\Omega_\Delta\) and \(3\pi/\Omega_\Delta\). The quoted PR values \(\pi/(2\Omega)\) and \(3\pi/(2\Omega)\) coincide with these when \(\Omega_\Delta=2\Omega\). The unavailable PR packet is needed to verify that identification.

   The nonimplication itself is established even without a packet-evolution assertion. N2c permits the displayed same pairing at every index, and the two sequences can be constructed recursively by adding their stated steps.
3. **SENTENCE — M SAYS MORE.** It distinguishes passing from minimizing.
4. **UNCARRIED.** The identification of the modeled threshold with Granularity's physical restriction.

### N2h — NOT STATED ON FILE

1. **WELL FORMED? YES.**
2. **INTERNAL CHECK.** No other item defines internal fineness. N8b concerns changes in factors and supplies no such comparison.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The internal meaning of fineness.

### N2i — NOT STATED ON FILE

1. **WELL FORMED? PARTLY.** The missing internal contribution and combined length are identifiable. The subsidiary assertion that every possible notion of length requires a previously specified metric is stronger than the mathematics given.
2. **INTERNAL CHECK.** No item supplies an internal term in the NEAREST step or a combined length. N19d supplies some internal maps without supplying either.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The internal part of the step and its numerical comparison with the event part.

### N2j — NOT FIXED

1. **WELL FORMED? PARTLY.** \(\eta\) is defined. The mathematical role of \(\eta_{\max}\) and the object \(\mathcal A_a\) is not defined in the supplied text.
2. **INTERNAL CHECK.** No item fixes a universal threshold or the physical tie of the test. The quoted value \(\eta_{\max}=0\) is explicitly conditional on one reading.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** A particular threshold and the physical identification of the test.

**S2 DIFFERENCE — Partly right.** The distinction between passing and minimizing is correct. It misses the undefined-odds case in N2a, the restrictions on strict increase in N2b, the normalization hypothesis needed for a *positive* minimum in N2f and the successive-packet issue in N2g. Its statement that a floor is not taken up here is inaccurate. N2f proves a positive floor for each qualifying pairing. It supplies no uniform positive floor across all packets.

---

## S3

### N3a — DEFINITION

1. **WELL FORMED? YES.**
2. **TRUE?** Not applicable.
3. **SENTENCE — M SAYS LESS.** It permits whole-history input and output. It does not require every frame to change or require events at every moment.
4. **UNCARRIED.** Actual changes at all moments and the occurrence of events at every moment.

### N3b — MODEL PREMISE

1. **WELL FORMED? YES.** A common real parameter and a common label are available.
2. **TRUE?** A premise, with the formal interpretation reported UNTRACED.
3. **SENTENCE — M SAYS MORE** about the common parameters and **less** about occurrence at every moment.
4. **UNCARRIED.** A relation between event times and the entire set of real times, or a requirement that every frame change.

### N3c — MATHEMATICS

1. **WELL FORMED? YES.** Section 0 makes \(F\) nonempty. The finite hypothesis and distinguishability assumption are explicit.
2. **TRUE.**

   Write \(m=|\mathrm{Choice}|\) and \(r=|F|\). A function on \(m\) labels has at most \(m\) distinct outputs. Separate assignments number \(m^r\), and the stated distinguishability condition makes their images distinct.

   | Case | Document | Recomputed |
   |---|---|---|
   | Common-label upper bound | \(m\) | \(m\) |
   | Separate-label count | \(m^r\) | \(m^r\) |
   | Smallest strict case | \(m,r\geq2\) | \(2^2=4>2\) |
   | One frame | No strict claim | \(m^1=m\) |
   | One label | No strict claim | \(1^r=1\) |
   | No labels, \(r>0\) | Covered | \(0^r=0\) |

   The proof is valid. No probability independence is required for a count of possible assignments.
3. **SENTENCE — M SAYS MORE.** It gives an exact combinatorial distinction.
4. **UNCARRIED.** Occurrence at every time and any inference that a whole-history map changes every frame.

### N3d — NOT FIXED

1. **WELL FORMED? PARTLY.** The intended next-frame centre and tick are identifiable. A successor on \(F\) is absent.
2. **INTERNAL CHECK.** No other item fixes the next-frame centre or the tick. N12a is a centre formula without a next-frame identification.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The relationship of successive frame names to elapsed time.

### N3e — NOT STATED ON FILE

1. **WELL FORMED? YES.**
2. **INTERNAL CHECK.** No other item supplies the map or identifies the structure of \(F\) with real time.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The identification of “all times” with all members of \(F\) or all real times.

**S3 DIFFERENCE — Partly right.** Its distinction between the two readings is important. A sequence indexed by the natural numbers does not establish occurrence at every real moment. The comparison between \(m\) and \(m^r\) requires the conditions in N3c for strict inequality. A whole-history map may be the identity. The statement that \(t\) is the fourth coordinate should also account for the earlier \(s=ct\) convention.

---

## S4

### N4a — OUT OF SCOPE BY THE AUTHOR'S WORD

1. **WELL FORMED? YES.**
2. **INTERNAL CHECK.** No item supplies a general construction deciding which label is drawn.
3. **SENTENCE CHECK.** The stated exclusion is respected.
4. **SCOPE CHECK.** N1b and N7a restrict membership. In a singleton Choice the membership premise logically determines the only possible label. This supplies no general draw construction.

### N4b — OUT OF SCOPE BY THE AUTHOR'S WORD

1. **WELL FORMED? YES.**
2. **INTERNAL CHECK.** N15a, N19c, N20b and N23b describe example maps or candidate forms. None identifies those examples as the actual component values of the general event.
3. **SENTENCE CHECK.** The stated exclusion is respected under that distinction.
4. **SCOPE CHECK.** The other named subjects receive no corresponding mathematical construction.

### N4c — OUT OF SCOPE BY THE AUTHOR'S WORD

1. **WELL FORMED? YES** as identification of a named exclusion.
2. **INTERNAL CHECK.** No item gives the named event its own mathematical construction.
3. **SENTENCE CHECK.** The exclusion is respected.
4. **SCOPE CHECK.** No conflict found.

### N4d — OUT OF SCOPE BY THE AUTHOR'S WORD

1. **WELL FORMED? YES.**
2. **INTERNAL CHECK.** No item supplies the named analyser's selection construction.
3. **SENTENCE CHECK.** The exclusion is respected.
4. **SCOPE CHECK.** REF and the acceptance message are unavailable. The stated exclusion is internally consistent.

**S4 DIFFERENCE — Right with one qualification.** The document contains examples of component maps. Its claim that no item gives the excluded matters mathematics is accurate where it means the actual event construction. A literal assertion that no example component map receives mathematics would conflict with N15a and N20b.

---

# 2. Occurrence and the odds

## S5

### N5a — MATHEMATICS

1. **WELL FORMED? YES**, at a collapse satisfying N1b.
2. **TRUE.** N1b supplies nonempty Choice at that occurrence, and N1c gives a positive denominator. Every excluded summand vanishes.

   | Sum | Document | Recomputed |
   |---|---:|---:|
   | Over Choice | 1 | \(Q_{\rm pass}/Q_{\rm pass}=1\) |
   | Outside Choice | 0 | \(\sum 0=0\) |
   | Total | 1 | \(1+0=1\) |

   N1c is sufficient once nonemptiness is given. Uniqueness of the drawn label is unnecessary for this arithmetic.
3. **SENTENCE — AGREES** concerning normalization under the stated occurrence premise.
4. **UNCARRIED.** The assertion that occurrence alone determines this particular normalized formula.

**S5 DIFFERENCE — Mostly right.** It correctly distinguishes the defined quotient from the premise supplying positive total weight. It misses that nonempty Choice is weaker than the full occurrence premise and that normalization alone establishes no actual draw.

---

## S6

### N6a — DEFINITION

1. **WELL FORMED? YES.** The denominator restriction is explicit.
2. **TRUE?** Not applicable.
3. **SENTENCE — M SAYS MORE.** It supplies a precise multiplicative weighting and normalization.
4. **UNCARRIED.** The origins of the factors, the physical identification of the mask, the occurrence of the draw and the particular illustrative die.

### N6b — MATHEMATICS

1. **WELL FORMED? YES.** Strict variation is read with the other factors held fixed.
2. **TRUE.**

   \[
   \sum_oP_o=Z/Z=1.
   \]

   Since \(w_o>0\), positive mass is equivalent to \(m_o=1\) and \(p_o>0\).

   Independently differentiating with respect to \(w_i\),

   \[
   \frac{dP_i}{dw_i}
   =\frac{p_iR}{(p_iw_i+R)^2}.
   \]

   The document's derivative with respect to \(a=p_iw_i\) is

   \[
   \frac{R}{(a+R)^2},
   \]

   which is correct. For \(R=0\) the quotient is exactly \(1\). For \(R>0\) the derivative is strictly positive.
3. **SENTENCE — M SAYS MORE.** It establishes the exact support and strict-increase conditions.
4. **UNCARRIED.** Why the weighting arises from Geometry and why the mask arises from Granularity.

### N6c — MATHEMATICS

1. **WELL FORMED? YES** for the abstract theorem. Its application requires a common passing set and a common interpretation of the option indices.
2. **TRUE.** Let \(A=\sum_Ka\) and \(V_0=\sum_Kv\). Both are positive.

   \[
   \frac{a_o}{A}=\frac{v_o}{V_0}
   \iff a_o=\frac{A}{V_0}v_o.
   \]

   The factor is uniquely \(A/V_0>0\). Zero entries are covered on both sides.

   In the application, a separate positive multiplier \(V\) in the volume can be absorbed into the proportionality constant. The unavailable Lean statement cannot independently be verified.
3. **SENTENCE — M SAYS MORE.** It supplies an exact equivalence between two descriptions of the odds.
4. **UNCARRIED.** That the required proportionality actually holds for the physical options.

### N6d — NOT FIXED

1. **WELL FORMED? YES.**
2. **INTERNAL CHECK.** N6c gives a necessary and sufficient condition. No item establishes that condition from the Geometry or fixes the several-body factor.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The physical origin of the proportionality and the additional local factors.

### N6e — NOT STATED ON FILE

1. **WELL FORMED? YES.**
2. **INTERNAL CHECK.** Neither an internal local factor nor an internal physical-volume assignment is supplied elsewhere.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The internal weighting.

**S6 DIFFERENCE — Mostly right.** It correctly distinguishes the example from the general theorem. The numerical example has 100 sides, with three explicitly named exclusions \(2,6,7\). Removing exactly those three leaves \(100-3=97\). The additional unnamed exclusions prevent an exact retained count. The line also misses the common-mask requirement in applying N6c and overstates the establishment of Geometry's role, which rests on unavailable sources.

---

## S7

### N7a — MATHEMATICS

1. **WELL FORMED? YES.** At an N1b occurrence, N1c supplies the missing denominator condition of N2a.
2. **TRUE.**

   \[
   o_{\rm drawn}\in\mathrm{Choice}
   \subseteq\{o:\mathrm{passes}(o)\}.
   \]

   Every failing label has \(B_o=0\) and defined odds zero. Consequently the printed sum \(0\) recomputes as \(0\), including an empty set of failing labels.
3. **SENTENCE — M SAYS MORE** about the exclusion of passing zero-vector labels, and **less** about the identification of the supplied options with Granularity.
4. **UNCARRIED.** The physical link between the test and Granularity. The introductory comment about what Codex remembered is outside the mathematical claim.

**S7 DIFFERENCE — Mostly right.** It misses the unresolved test identification in N2j and the dependence of the zero-odds calculation on N1b and N1c.

---

# 3. Fineness

## S8

### N8a — NOT STATED ON FILE

1. **WELL FORMED? PARTLY.** The missing comparison is identifiable. The trip domain and the asserted closed-path requirement have no mathematical specification here.
2. **INTERNAL CHECK.** No other item supplies the missing fineness comparison or standing-wave domain.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** Both the comparison and the asserted absence of standing waves at that fineness.

### N8b — MATHEMATICS

1. **WELL FORMED? YES** using the supplied quotient and the ordinary meaning of a lifted closed path. The three factors are those of the supplied \(G\).
2. **TRUE BUT THE PROOF HAS A GAP.** The document gives only a reference to GEO N11d. That proof was not supplied.

   An independent verification is possible.

   For \(a,b\in\{0,1,2\}\), the three component exponents are \(a,a+b,b\), calculated modulo three.

   | \(a\) | \(b\) | Exponents | Number of changed factors |
   |---:|---:|---|---:|
   | 0 | 0 | \((0,0,0)\) | 0 |
   | 0 | 1 | \((0,1,1)\) | 2 |
   | 0 | 2 | \((0,2,2)\) | 2 |
   | 1 | 0 | \((1,1,0)\) | 2 |
   | 1 | 1 | \((1,2,1)\) | 3 |
   | 1 | 2 | \((1,0,2)\) | 2 |
   | 2 | 0 | \((2,2,0)\) | 2 |
   | 2 | 1 | \((2,0,1)\) | 2 |
   | 2 | 2 | \((2,1,2)\) | 3 |

   The eight nonidentity elements comprise exactly six changing two factors and two changing three.

   A lift beginning at \(g\) and ending above the same quotient point ends at \(gh\). If it does not close, \(h\ne e\). The table proves the endpoint difference in at least two factors and hence movement in at least two.

   | Quantity | Document | Recomputed |
   |---|---:|---:|
   | Representatives | 9 | 9 |
   | Factors | 3 | 3 |
   | Minimum number changed by a nonidentity element | 2 | 2 |
3. **SENTENCE — M SAYS SOMETHING ELSE.** It concerns endpoints of certain lifted closed paths.
4. **UNCARRIED.** The fineness comparison, the standing-wave assertion, and the distinction between what does happen and what can ever happen.

**S8 DIFFERENCE — Right.** It correctly states that the link from N8b to the sentence is absent. It could additionally distinguish the endpoint restriction proved here from an unrestricted movement within one factor, which N19d permits.

---

## S9

### N9a — NOT STATED ON FILE

1. **WELL FORMED? YES.** NEAREST is explicit in N2d.
2. **INTERNAL CHECK.** No other item derives NEAREST from the other definitions. N2e assumes it. N2f proves existence. N2g distinguishes passing from minimizing.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** A claim of absolute unprovability. Absence of a derivation in the supplied material does not establish that stronger assertion.

**S9 DIFFERENCE — Partly right.** N2g establishes the stated nonimplication. The stronger claim involving two other statements depends on unavailable PR material. The difference line misses the logical distinction between an adopted premise, a currently absent proof and a proof of unprovability.

---

## S10

### N10a — MODEL PREMISE

1. **WELL FORMED? PARTLY.** The intended frame is named in prose. No mathematical object associates a moving particle with that frame or specifies its units.
2. **TRUE?** A premise. The cited REG version is unavailable.
3. **SENTENCE — M SAYS LESS.** It attaches the frame convention to the step alone.
4. **UNCARRIED.** The requirement concerning all measured values, the stated consistency requirement and the historical justification.

### N10b — NOT STATED ON FILE

1. **WELL FORMED? YES** as identification of two missing specifications.
2. **INTERNAL CHECK.** No item supplies a common frame for relatively moving participants or a conversion between the named frames.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** Those two frame specifications.

**S10 DIFFERENCE — Mostly right.** It correctly identifies the missing conversion and the restricted frame premise. Its assertion that a particle at rest and the observer necessarily use one frame is not established by the supplied definition of a frame of reference. Coincident motion alone has no mathematical identification with every feature of that definition here.

---

## S11

### N11a — DEFINITION

1. **WELL FORMED? PARTLY.** The Level 2 and Level 3 sets are specified abstractly. The full P2 path sum is unavailable.
2. **TRUE?** Not applicable.
3. **SENTENCE — M SAYS LESS.** It defines point-based finite settings without establishing what happens at an actual collapse.
4. **UNCARRIED.** Universal localization at every collapse and the all-time assertion.

### N11b — MATHEMATICS

1. **WELL FORMED? PARTLY.** The phrase about twelve real numbers needs the chart interpretation, including a one-to-one continuous coordinate assignment. Mere continuous parametrization is a different assertion.
2. **TRUE BUT THE PROOF HAS A GAP.** The printed proof consists of references. N1f has the missing path-weight verification already identified. GEO N3b, N9e and N5c are unavailable.

   The numerical consequences of the displayed Geometry can be independently checked.

   | Quantity | Document | Recomputed |
   |---|---:|---:|
   | Value at the initial point | 1 | 1 under the zero-step convention |
   | Value elsewhere in \(\Omega\) | 0 | 0 under that convention |
   | Event dimensions | 4 | \(3+1=4\) |
   | Internal dimensions | 12 | \(3+8+1=12\) |
   | Total dimensions | 16 | \(4+12=16\) |
   | Internal representatives | 9 | \(3^2=9\) |

   The chart claim follows mathematically from the supplied compact, nonempty, boundaryless 12-dimensional manifold setting. A continuous injective assignment of twelve real coordinates would, by invariance of domain in local charts, have open image in \(\mathbb R^{12}\). Compactness would make the same image compact. No nonempty subset of \(\mathbb R^{12}\) has both properties.

   That proves the coordinate obstruction. If “name” allows repeated names, the assertion fails. Continuous surjective parametrizations need not be charts. For instance, the product of the exponential maps of the three stated compact matrix groups, followed by \(\pi\), supplies a continuous surjection from twelve real parameters.
3. **SENTENCE — M SAYS MORE** about local coordinates and representatives, and **less** about physical collapse and all times.
4. **UNCARRIED.** The identification of the step-zero value with every actual collapse, and the assertion about all values of \(t\).

### N11c — NOT STATED ON FILE

1. **WELL FORMED? YES**, where a particular Level 3 choice is intended.
2. **INTERNAL CHECK.** N11a supplies a class of finite sets. It supplies neither a particular \(\Omega\) nor its step table.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The particular finite realization and its step values.

**S11 DIFFERENCE — Partly right.** N11b expressly treats Level 3. The Level 2 conclusion is obtained from N1f and N11a. The distinction between the step index and real time is correct. The coordinate obstruction for the internal space alone does not establish a global sixteen-coordinate obstruction for the entire product without a further argument. The line also misses the difference between coordinates and a many-to-one parametrization.

---

# 4. All times and simultaneity

## S12

### N12a — DEFINITION

1. **WELL FORMED? YES.** The denominator is positive, so at least one contribution is present.
2. **TRUE?** Not applicable.
3. **SENTENCE — M SAYS LESS.** It supplies a weighted centre in \(\mathbb R^3\).
4. **UNCARRIED.** Its identification with the next-frame centre of mass, the carrying of motion and the asserted need for the all-frame event.

### N12b — MATHEMATICS

1. **WELL FORMED? YES.**
2. **TRUE.** All three arguments are valid.

   With \(D_0=\sum_jp_jw_j>0\),

   \[
   \lambda_i=\frac{p_iw_i}{D_0},\qquad
   \sum_i\lambda_i=1,\qquad
   \lambda_i=0\iff p_i=0.
   \]

   A common positive factor on the occupied indices cancels. For translation,

   \[
   \sum_i\lambda_i(x_i+D)
   =\sum_i\lambda_ix_i+D\sum_i\lambda_i
   =\mathrm{centre}+D.
   \]

   The printed coefficients \(0\) and \(1\) agree exactly.

   The argument holds in every real vector space where the finite weighted sum is defined. The three-coordinate restriction is unnecessary for these conclusions.
3. **SENTENCE — M SAYS MORE** about convexity and translation, and **less** about the event's temporal effect.
4. **UNCARRIED.** Motion from one frame to the next, necessity, and the characterization of the event's size.

### N12c — NOT STATED ON FILE

1. **WELL FORMED? YES.**
2. **INTERNAL CHECK.** No item defines an internal centre. N19d's maps do not supply the vector addition and scalar multiplication used in N12a.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** An internal centre.

**S12 DIFFERENCE — Partly right.** The centre and the missing next-frame identification are correctly distinguished. N12a produces a spatial vector, not a complete event of \(E\) without a time coordinate. The line also misses the distinction between permitting whole-history outputs and requiring changes at \(t+1,t-1\). A common \(T\) and label alone establish neither.

---

## S13

### N13a — MATHEMATICS

1. **WELL FORMED? YES** as two explicitly distinguished numerical readings. MEM-3 is unavailable as evidence for the second reading.
2. **TRUE.** Every subtraction and the conclusion about straightness check exactly.

   **Positions and changes**

   | \(t\) | Before | After (i) | Change, document | Change, recomputed |
   |---:|---:|---:|---:|---:|
   | \(-1\) | \(-1\) | \(-0.56\) | \(0.44\) | \(0.44=11/25\) |
   | \(0\) | \(0\) | \(0.5\) | \(0.5\) | \(0.5=1/2\) |
   | \(1\) | \(1\) | \(0.52\) | \(-0.48\) | \(-0.48=-12/25\) |

   | \(t\) | Before | After (ii) | Change, document | Change, recomputed |
   |---:|---:|---:|---:|---:|
   | \(-1\) | \(-1\) | \(-0.56\) | \(0.44\) | \(0.44=11/25\) |
   | \(0\) | \(0\) | \(0.5\) | \(0.5\) | \(0.5=1/2\) |
   | \(1\) | \(1\) | \(1.52\) | \(0.52\) | \(0.52=13/25\) |

   **Successive differences**

   | Reading | Interval | Document | Recomputed |
   |---|---|---:|---:|
   | Before | \(-1\) to \(0\) | Linear motion | \(0-(-1)=1\) |
   | Before | \(0\) to \(1\) | Linear motion | \(1-0=1\) |
   | (i) | \(-1\) to \(0\) | \(1.06\) | \(0.5-(-0.56)=1.06=53/50\) |
   | (i) | \(0\) to \(1\) | \(0.02\) | \(0.52-0.5=0.02=1/50\) |
   | (ii) | \(-1\) to \(0\) | \(1.06\) | \(1.06=53/50\) |
   | (ii) | \(0\) to \(1\) | \(1.02\) | \(1.52-0.5=1.02=51/50\) |

   The second differences are

   \[
   \begin{aligned}
   \text{(i)}&:\quad 0.02-1.06=-1.04=-26/25,\\
   \text{(ii)}&:\quad 1.02-1.06=-0.04=-1/25.
   \end{aligned}
   \]

   Both are nonzero. Neither new triple is affine in \(t\).

   **Exact deviations of the changes from \(0.5\)**

   | Reading | \(t=-1\) | \(t=0\) | \(t=1\) |
   |---|---:|---:|---:|
   | (i) | \(-0.06\) | 0 | \(-0.98\) |
   | (ii) | \(-0.06\) | 0 | \(0.02\) |

   The maximum absolute deviations are \(0.98\) and \(0.06\), respectively. No approximation is needed.
3. **SENTENCE — M SAYS MORE** about straightness and **less** about the universal temporal claim and probability.
4. **UNCARRIED.** Deliberate intent, the general effect on every earlier and later event, simultaneity, “probably” and a numerical meaning for closeness.

### N13b — NOT STATED ON FILE

1. **WELL FORMED? PARTLY.** The printed value is unambiguous in the supplied message quotation. Its intended correction or alternative interpretation is a separate question.
2. **INTERNAL CHECK.** The displayed third position is \(0.52\), and the accompanying centre is also \(0.52\). No supplied author quotation gives \(1.52\). The alternative is attributed to unavailable MEM-3.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** Confirmation that \(1.52\) was intended.

**S13 DIFFERENCE — Partly right.** Both readings give unequal shifts. The line reports the closeness calculation only for reading (ii) and omits the exact \(0.98\) deviation under reading (i). It also misses the repeated printed \(0.52\) in the author's accompanying centre statement. The example demonstrates changes at three specified times. It establishes no universal result about all past and future collapses.

---

## S14

### N14a — MATHEMATICS

1. **WELL FORMED? YES.** The two changes, their sign, their clock parameters and the nonzero-vector condition are explicit.
2. **TRUE.** The proof covers the three possible orderings of the two real times.

   | Condition | Document | Recomputed |
   |---|---|---|
   | \(T_1=T_2\) | \(Y_0\) | \(Y_0+d-d=Y_0\) |
   | \(T_1<T_2\), at \(T_1\) | \(Y_0+d\) | \(Y_0+1d-0d=Y_0+d\) |
   | \(T_2<T_1\), at \(T_2\) | \(Y_0-d\) | \(Y_0+0d-1d=Y_0-d\) |

   More precisely, the residual is \(d\) throughout \([T_1,T_2)\) in the first unequal-time case, and \(-d\) throughout \([T_2,T_1)\) in the second.

   The premise \(d\ne0\) is essential. The vector space may have any dimension in which such a vector exists.

   For a finite family of changes, the general mathematical condition is that the sum of all changes at each distinct reading vanish. Pairwise matching does not follow in that general setting.
3. **SENTENCE — M SAYS LESS.** It proves a condition on one preselected clock for two exactly opposite changes.
4. **UNCARRIED.** Everywhere, separated-place time identification, the internal-dimensional assertion and the occurrence of the modeled changes.

### N14b — NOT FIXED

1. **WELL FORMED? YES.** The distinction between one named clock and a physically identified common reading across participants is clear.
2. **INTERNAL CHECK.** N14a assumes one time parameter. It does not fix whose clock supplies that parameter. No other item resolves either named issue.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The cross-place identification and the common reading for a correlated configuration.

**S14 DIFFERENCE — Mostly right.** The balance argument and the clock distinction are correct. It should restrict the necessity of the particular compensating change to the two-change setting. The domain in S17 is a family of possible sets and does not establish that every place belongs to the event. The cross-file comparison is unavailable for verification.

---

## S15

### N15a — MATHEMATICS

1. **WELL FORMED? YES** for \(w\in W_i\) distinct from the current value. A frame's temporal position relative to \(T\) is not defined.
2. **TRUE.** The stated possibility follows directly from the function type.

   For fixed \(f\) and \(w\), the value at \(f\) can be replaced while every other argument retains its input value. The resulting function still has domain \(F\) and values in \(W_i\). A component of the full event type can ignore its first two arguments.

   Two distinct values are sufficient and necessary for the existence of a change at a specified frame. An empty or singleton value set gives no pair of distinct values.

   This is a possibility result at every individual frame. It holds for infinite \(F\) too.
3. **SENTENCE — M SAYS LESS.** Permission to change a value supplies no assertion that it actually changes.
4. **UNCARRIED.** Actual changes to the past, future and present, the ten-second comparison and the proposed difference from a recorded observation.

### N15b — NOT FIXED

1. **WELL FORMED? PARTLY.** Earlier readings are identifiable as the subject. No reading function or temporal order is supplied. The quoted \(R(H^+)=R(H^-)\) is presented as an example.
2. **INTERNAL CHECK.** No item fixes a particular class of preserved earlier readings.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The asserted difference between an earlier observation and the later comparison.

**S15 DIFFERENCE — Mostly right.** It recognizes the difference between possibility and actuality. It misses the earlier absence of a time ordering on \(F\). Ten seconds is an exact duration in the sentence. The mathematics supplies no conversion from that duration to a frame index.

---

## S16

### N16a — DEFINITION

1. **WELL FORMED? YES.** Both squared norms are positive and finite, and the modes share an index set.
2. **TRUE?** Not applicable.
3. **SENTENCE — M SAYS LESS.** It defines a normalized complex pairing.
4. **UNCARRIED.** Its physical identification with interference and the assertion that interference cannot occur.

### N16b — MATHEMATICS

1. **WELL FORMED? YES.** The real phases and coefficient connection are explicit.
2. **TRUE.**

   \[
   Q^+=\sum_j|e^{i\theta_j}|^2|b^-_j|^2
      =Q^-.
   \]

   Since \(Q^->0\),

   \[
   \sqrt{Q^-Q^+}=\sqrt{(Q^-)^2}=Q^-.
   \]

   Hence

   \[
   A(-,+)=\sum_j\frac{|b^-_j|^2}{Q^-}e^{i\theta_j},
   \qquad \sum_jr_j=1.
   \]

   The printed unit magnitude and normalization recompute as \(1\). Zero individual coefficients are covered.
3. **SENTENCE — M SAYS MORE** about the algebra of a particular translation and **less** about absence of interference.
4. **UNCARRIED.** That a physical transition is such a translate, and the claimed absence of interference.

### N16c — MATHEMATICS

1. **WELL FORMED? YES.** The total-share assumption excludes the empty mode set.
2. **TRUE.** Every printed inequality and equivalence is valid.

   **Upper bound**

   \[
   |A|\leq\sum_jr_j|e^{i\theta_j}|=\sum_jr_j=1.
   \]

   For \(\theta_j=2\pi n_j\), every exponential is \(1\), so \(A=1\).

   **Lower bound**

   \[
   \begin{aligned}
   |A|
   &\geq r_m-\left|\sum_{j\ne m}r_je^{i\theta_j}\right|\\
   &\geq r_m-\sum_{j\ne m}r_j\\
   &=r_m-(1-r_m)=2r_m-1.
   \end{aligned}
   \]

   | Quantity | Document | Recomputed |
   |---|---|---|
   | Upper bound | 1 | 1 |
   | Lower bound for mode \(m\) | \(2r_m-1\) | \(2r_m-1\) |
   | Lower bound at \(r_m=1/2\) | Threshold \(1/2\) | 0 |
   | Lower bound at \(r_m=1\) | Implied | 1 |
   | Equal-phase magnitude | 1 | 1 |
   | Two equal shares | \(1/2,1/2\) | \(1/2+1/2=1\) |
   | Cancellation phase ratio | \(-1\) | \(-1\) |

   With two equal shares,

   \[
   A=\frac{e^{i\theta_2}}2
   \left(e^{i(\theta_1-\theta_2)}+1\right),
   \]

   so cancellation occurs exactly for

   \[
   \theta_1-\theta_2=(2n+1)\pi,\qquad n\in\mathbb Z.
   \]

   A stronger exact general result for freely varying phases is

   \[
   \min_{\theta_1,\ldots,\theta_n}|A|
   =\max(0,2\max_jr_j-1).
   \]

   When the largest share exceeds one half, alignment of every other contribution in the opposite direction attains the lower bound. Otherwise the segment lengths satisfy the polygon closure condition and can sum to zero.

   This general result concerns free phases. A step constrained to produce phases of the form \(k_j\cdot x-\omega_jt\) need not realize every phase assignment.
3. **SENTENCE — M SAYS MORE** about exact cancellation conditions and **less** about physical noninterference.
4. **UNCARRIED.** The identification of these phase relations with actual earlier and later configurations.

### N16d — MODEL PREMISE

1. **WELL FORMED? YES** for the displayed forward-step inequality. A comparison with both neighboring configurations requires additional identifications.
2. **TRUE?** A premise. The cited physical interpretation is unavailable independently.
3. **SENTENCE — M SAYS LESS.** A bound by \(\eta\) permits a nonzero pairing when \(\eta>0\). The formula explicitly tests a forward step.
4. **UNCARRIED.** Exact absence of interference at positive threshold, the physical cross-term identification and a separately specified backward comparison.

For the same finite packet, \(A(-x,-t)=\overline{A(x,t)}\), giving equal magnitudes in opposite directions. That identity alone does not identify a previous packet with the opposite translation of the current one.

### N16e — NOT FIXED

1. **WELL FORMED? YES.**
2. **INTERNAL CHECK.** N16a fixes an abstract pairing formula. N16b fixes its algebra for a specified relation between coefficients. Neither fixes the physical identification reported here, and no other item fixes \(\eta\).
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The intended physical comparison and threshold.

**S16 DIFFERENCE — Partly right.** The exact zero-threshold statement is correct. The phrase concerning when cancellation is possible overstates N16c's printed result for arbitrary numbers of modes and step-constrained phases. The line also misses the distinction between a forward-step test and the two neighboring comparisons, and between a nonzero tolerance and exact vanishing. A share above one half prevents exact cancellation, while a positive threshold may still admit the step.

---

# 5. Where it acts

## S17

### N17a — DEFINITION

1. **WELL FORMED? PARTLY.** The displayed set is mathematically defined for every supplied family \(B_P(t)\). The conversion between \(t\) and the earlier coordinate \(s=ct\) is implicit.
2. **TRUE?** Not applicable.
3. **SENTENCE — M SAYS MORE.** It specifies an observer-indexed family, a real-time parameter and the full internal product.
4. **UNCARRIED.** Which regions are inside the intended boundary, which particles are present and whether the event actually acts throughout this set.

For example, \(B_P(t)=\varnothing\) for every \(t\) is admitted by the definition and gives an empty domain. Taking \(B_P(t)=\mathbb R^3\) gives the full event space after the coordinate identification. Neither possibility is excluded by N17a alone.

### N17b — MODEL PREMISE

1. **WELL FORMED? PARTLY.** The two parts of the product are named. No mathematical relation joins the earlier block configuration to both parts of this product.
2. **TRUE?** A premise.
3. **SENTENCE — M SAYS LESS.** It states both parts are involved. It does not express the particle or boundary restriction.
4. **UNCARRIED.** The exact domain and the relationship to each particle and each time.

### N17c — NOT FIXED

1. **WELL FORMED? YES.**
2. **INTERNAL CHECK.** N17a defines a family of possible domains. No item fixes the actual member of that family. The reported source disagreement is internally recorded.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The claim that cosmology is required to complete the definition.

### N17d — NOT STATED ON FILE

1. **WELL FORMED? YES.**
2. **INTERNAL CHECK.** No equation determines \(B_P(t)\) throughout the time domain. The quoted restricted observation about a surface supplies no such equation here.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The actual past and future regions.

**S17 DIFFERENCE — Partly right.** Indexing sets by observers does not establish different sets for different observers. Every \(B_P(t)\) could coincide. Allowing every real \(t\) also does not establish a nonempty region at each \(t\). The line misses the absence of the actual particle restriction and the link between the event maps and the domain.

---

## S18

### N18a — MATHEMATICS

1. **WELL FORMED? YES.**
2. **TRUE.**

   \[
   (x_a+D)-(x_b+D)=x_a-x_b+D-D=x_a-x_b.
   \]

   Consequently,

   \[
   \|(x_a+D)-(x_b+D)\|=\|x_a-x_b\|.
   \]

   There is no requirement on the number of parts. For zero parts there are no pairs. For one part every self-difference is zero. The proof holds in every real normed vector space.
3. **SENTENCE — M SAYS LESS.** It proves invariance of relative positions under a common translation.
4. **UNCARRIED.** The asserted impossibility of decay, the necessity of internal action, the individual attributes and the standing-wave enumeration.

### N18b — NOT FIXED

1. **WELL FORMED? YES** as a description of the two unidentified relationships.
2. **INTERNAL CHECK.** No other item fixes the physical tie of the test to the first pass or the trip domain.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The claim that the first pass identifies every possible standing wave.

### N18c — NOT STATED ON FILE

1. **WELL FORMED? PARTLY.** The missing attribute-by-attribute interpretation is identifiable. GEO N9h and N26b are unavailable for the subsidiary assertions.
2. **INTERNAL CHECK.** N19d supplies particular factor maps. It does not supply a general identification of physical attributes with independently acting components.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The physical meaning of “every single fundamental attribute” on the stated product.

**S18 DIFFERENCE — Partly right.** It correctly limits the translation proof. The sentence makes a necessity assertion. N18a supplies neither that necessity nor the converse sufficiency assertion discussed in the difference line. The mathematical ordering of masking and normalization supplies no enumeration of standing waves or temporal description of a first pass.

---

## S19

### N19a — DEFINITIONS

1. **WELL FORMED? PARTLY.** The products and functional dependencies are clear. The individual value sets, their possible emptiness and their relationship to the earlier histories are not explicitly specified.
2. **TRUE?** Not applicable.
3. **SENTENCE — M SAYS LESS.** It defines two functional dependence properties of maps. It assigns no number of collapse events.
4. **UNCARRIED.** The asserted event count, physical independence, the meaning of valid solutions and the physical role of Granularity.

### N19b — MATHEMATICS

1. **WELL FORMED?** The statement lacks a nonempty configuration assumption for part (ii).
2. **FALSE.** Part (i) is true in complete generality. Part (ii) fails on an empty configuration product.

   **Counterexample class.** Take a block containing two dimensions with at least two values each, and allow another coordinate anywhere in the full product to have an empty value set. Then the full configuration set is empty.

   Every self-map of the empty configuration set is the unique empty map. It admits a per-dimension representation using identity maps on every individual value set, including the empty one.

   **Smallest instance.** One block with three coordinate sets

   \[
   X_1=\{0,1\},\qquad X_2=\{0,1\},\qquad X_3=\varnothing.
   \]

   The document's part (ii) hypothesis holds, yet

   \[
   |X_1\times X_2\times X_3|=2\cdot2\cdot0=0.
   \]

   | Quantity | Document's implication | Recomputed |
   |---|---|---|
   | Two coordinate sets of size at least two | Present | Present |
   | Number of configurations | Unrestricted | 0 |
   | Number of self-maps | At least one separating the classes | 1 |
   | Per-space maps outside the per-dimension class | At least 1 | 0 |

   The printed proof assumes that two full configurations differing in the selected input coordinate can be exhibited. The hypotheses do not guarantee this.

   With a nonempty configuration product, the printed construction works. A stronger characterization in that setting is that the two classes differ exactly when some block has at least two nonsingleton coordinates.
3. **SENTENCE — M SAYS MORE** about map containment and **less** about physical validity and event counts.
4. **UNCARRIED.** The assertion that no valid independent-dimensional solutions exist and the claim involving 26 collapses.

### N19c — MATHEMATICS

1. **WELL FORMED? PARTLY.** The abstract outcome relation is described informally. For the application, candidate outcomes must be compatible with the configuration space and there must be an input at which an outcome is produced.
2. **TRUE BUT THE PROOF HAS A GAP.** The abstract result restricted to outcomes in Cand is immediate from the stated coverage hypothesis. The printed proof invokes constant maps for an arbitrary family whose hypothesis does not require those maps.

   **Instance of the invalid proof step.** On \(X=\{0,1\}\), take only the identity map, permit both inputs, and take \(\mathrm{Cand}=X\). Every candidate is produced, yet the family contains neither constant map.

   For the application to the two unrestricted map classes, constant maps do belong to both classes whenever the candidate is a compatible configuration. That part of the argument works.

   The distinction between restricted and unrestricted reachability is essential.

   \[
   \mathrm{Reachable}\cap\mathrm{Cand}=\mathrm{Cand}
   \]

   follows from the hypothesis. The unrestricted equality \(\mathrm{Reachable}=\mathrm{Cand}\) does not follow.

   **Smallest instance for the unrestricted reading.** One possible configuration and \(\mathrm{Cand}=\varnothing\). The coverage hypothesis is vacuous. The identity map still produces a configuration, so the reachable set is nonempty.

   With \(X=\{0,1\}\) and \(\mathrm{Cand}=\{0\}\), the unrestricted constant maps reach both \(0\) and \(1\).

   The DL excerpt exhibits a constant construction for its own setting. The unavailable surrounding declarations prevent a full type check.
3. **SENTENCE — M SAYS SOMETHING ELSE.** It concerns reachability after allowing unrestricted maps, rather than the asserted absence of valid solutions.
4. **UNCARRIED.** Which outcomes are valid physically, which restrictions Granularity supplies and why apparent per-space action would follow.

### N19d — MATHEMATICS

1. **WELL FORMED? YES.** Both group actions and the quotient are specified.
2. **FALSE as written in part (i).** The descent claim is true. The universal assertion of a change in the spin factor includes the identity, which changes nothing. Part (ii) is true.

   **Counterexample class.** Every representative \(g\in G\) with \(k_S=I_2\).

   **Smallest instance.**

   \[
   g=(I_2,I_3,1),\qquad k=(I_2,I_3,1).
   \]

   Then \(kg=g\) and \(k\cdot\pi(g)=\pi(g)\). The number of changed factors is \(0\), whereas the assertion of a spin change requires \(1\).

   If “changes the spin factor alone” is intended as a restriction on which factors *may* change, that weaker reading is true. For every \(k_S\ne I_2\), the actual spin coordinate changes on every representative.

   **Independent verification of descent.**

   \[
   k(gh)=(kg)h
   \]

   proves that left multiplication is well defined for all such \(k\).

   For right multiplication in the spin factor, the equality of representatives in the proof forces

   \[
   \zeta^b=1\implies b=0,\qquad
   \zeta^{a+b}=\zeta\implies a=1.
   \]

   Cancelling \(S\) then gives \(\Delta M=M\Delta\).

   Writing

   \[
   M=\begin{pmatrix}\alpha&\beta\\\gamma&\delta\end{pmatrix},
   \]

   commutation gives

   \[
   (\zeta-\zeta^{-1})\beta=0,\qquad
   (\zeta^{-1}-\zeta)\gamma=0.
   \]

   Since \(\zeta\ne\zeta^{-1}\), both off-diagonal entries vanish. Conversely every diagonal \(M\in SU(2)\) commutes with \(\Delta\).

   | Quantity | Document | Recomputed |
   |---|---:|---:|
   | Exponent \(b\) | 0 | 0 |
   | Exponent \(a\) | 1 | 1 |
   | Distinct diagonal eigenvalues | 2 | 2 |
   | Matrix dimensions | \(2\times2\) | \(2\times2\) |
   | Changed factors for identity | Implied 1 | 0 |

   The group-theoretic result is otherwise established directly by the displayed generators.
3. **SENTENCE — M SAYS SOMETHING ELSE.** It examines particular quotient maps and representative independence.
4. **UNCARRIED.** Physical independence, validity of candidate configurations and the number of collapse events.

### N19e — NOT STATED ON FILE

1. **WELL FORMED? YES** as an identification of missing physical meanings.
2. **INTERNAL CHECK.** N19d supplies a family of single-factor maps. It does not identify an independently acting map for every physical dimension or attribute. The distinction between these statements matters.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The intended physical interpretation of the earlier spaces and dimensions.

**S19 DIFFERENCE — Partly right.** It misses the empty-product counterexample to N19b, the distinction between candidate-restricted and unrestricted reachability in N19c, and the identity case in N19d. Availability of unrestricted constant maps does not establish physical validity under additional restrictions. The number 26 is supplied by the illustrative sentence. No calculation produces it. The mathematical dimension calculation \(4+3+8+1=16\) supplies no count of collapse events.

---

## S20

### N20a — MODEL PREMISE

1. **WELL FORMED? YES** on the given block types.
2. **TRUE?** A premise already encoded in section 0's component type.
3. **SENTENCE — AGREES** with treating the cited separate action as given. It also supplies a specific mathematical interpretation of separation.
4. **UNCARRIED.** The asserted necessity for life.

### N20b — MATHEMATICS

1. **WELL FORMED? PARTLY.** Fixed \(T,z\) give a deterministic label-to-output function. A joint probability assumption for the comparison between two separate draws is missing.
2. **FALSE as written.** The fixed-input function assertion is true. The marginal probabilities alone do not imply the multiplication used in the example.

   Write \(x=P(+,+)\). All joint distributions with the two printed marginals have the form

   \[
   \begin{array}{c|cc}
      &+&-\\ \hline
   +&x&3/4-x\\
   -&3/4-x&x-1/2
   \end{array}
   \]

   where

   \[
   \frac12\leq x\leq\frac34.
   \]

   Consequently,

   \[
   P(\text{mixed})=\frac32-2x,
   \]

   taking every value from \(0\) to \(1/2\).

   **Counterexample class.** Every joint distribution in this family with \(x\ne9/16\).

   **Smallest instance in the stated two-sign setting.**

   \[
   P(+,+)=\frac12,\quad
   P(+,-)=P(-,+)=\frac14,\quad
   P(-,-)=0.
   \]

   Both marginals are \(3/4,1/4\). The mixed probability is \(1/2\), rather than \(3/8\).

   **Independent-draw arithmetic.** With independence expressly imposed, every printed calculation checks.

   | Outcome | Document | Recomputed independently |
   |---|---|---|
   | \(+,+\) | Implied | \(9/16\) |
   | \(+,-\) | Implied | \(3/16\) |
   | \(-,+\) | Implied | \(3/16\) |
   | \(-,-\) | Implied | \(1/16\) |
   | Mixed | \(3/8\) | \(3/16+3/16=6/16=3/8\) |
   | Total | 1 | \(16/16=1\) |
   | Original joint mixed probability | 0 | 0 |

   For the original shared-label distribution,

   \[
   P(+,+)=3/4,\qquad P(-,-)=1/4,
   \]

   and both marginal probabilities are exactly as printed.

   The fixed-\(T,z\) result is also stronger in one respect. Once all other inputs are fixed, dependence on the varying label alone follows even for joint deterministic maps that read more than one block. The SEPARATE premise is unnecessary for that particular conclusion.
3. **SENTENCE — M SAYS MORE.** It introduces a correlation comparison and particular probabilities.
4. **UNCARRIED.** The asserted connection to life, independence of separate draws and any unconditional assertion about all sources of correlation.

### N20c — NOT STATED ON FILE

1. **WELL FORMED? YES.**
2. **INTERNAL CHECK.** Neither the earlier block list nor the particular quotient maps selects a physical split of the internal directions for SEPARATE.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The identification of each independently read internal block.

**S20 DIFFERENCE — Partly right.** The arithmetic \(3/8\) is exact under independence. The line misses that assumption and the restriction to fixed \(T,z\). If \(T\) or the incoming configuration varies randomly, common input variation can also carry correlation. Separate deterministic maps and independently drawn labels are different mathematical properties.

---

## S21

### N21a — NOT FIXED

1. **WELL FORMED? PARTLY.** The asserted universal dependence is identifiable. A mathematical definition of overlap and the precise domain of \(\psi_X\) in the quoted assertion are absent.
2. **INTERNAL CHECK.** N21b gives a conditional comparison. It does not prove universal dependence. The source disagreement between the reported statuses is explicit.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** Universal nonvanishing, universal overlap and universal dependence.

### N21b — MATHEMATICS

1. **WELL FORMED? YES.** The mask and shares remain fixed, factors are positive and both normalizations exist.
2. **TRUE.**

   For an occupied passing option,

   \[
   \frac{P_i^+}{P_i^-}
   =\frac{m_ip_iv_i^+/Z^+}{m_ip_iv_i^-/Z^-}
   =\frac{v_i^+}{v_i^-}\frac{Z^-}{Z^+}.
   \]

   If all factor ratios equal \(\rho>0\), then \(Z^+=\rho Z^-\) and every probability is unchanged. Conversely, unchanged occupied probabilities force every factor ratio to equal \(Z^+/Z^-\).

   For one occupied passing option, both normalized probabilities equal \(1\).

   The concluding word “unequally” must refer to multiplicative changes.

   **Instance.** Factors \((1,2)\) changing to \((2,4)\) have unequal additive changes \(1,2\), yet both ratios equal \(2\). With equal positive shares the normalized probabilities remain \((1/3,2/3)\).
3. **SENTENCE — M SAYS LESS.** It supplies a precise conditional test for a second-form odds change in another wave.
4. **UNCARRIED.** That every wave undergoes such a change, that overlapping waves necessarily satisfy the test and that every wave is included in one event.

### N21c — NOT STATED ON FILE

1. **WELL FORMED? YES.**
2. **INTERNAL CHECK.** No other item supplies a several-body change in local factors or universal nonvanishing on \(G/H\). N21a records an assertion about the observable universe whose extension to \(G/H\) is unspecified.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The universal internal nonvanishing and physical change of factors.

**S21 DIFFERENCE — Mostly right.** It recognizes the conditional nature of N21b. The domain alone would not establish that the configuration contains every wave or that every included wave changes. The line should retain the fixed-mask, fixed-share and unequal-ratio conditions. Universal overlap, even if granted, would not by itself guarantee unequal ratios.

---

# 6. What it keeps

## S22

### N22a — DEFINITIONS

1. **WELL FORMED? PARTLY.** The mode index set is introduced separately from the option set \(O\). Section 0 defines `passes` on \(O\), while N22a applies it to mode indices \(j\). A test on those indices or an identification with option labels is required. The normalized-vector conditions themselves are clear.
2. **TRUE?** Not applicable.
3. **SENTENCE — M SAYS MORE.** It chooses a particular numerical total and a restricted class of output vectors.
4. **UNCARRIED.** Actual preservation of the total and the interpretation of the readings as the named conserved quantities.

The normalization condition makes the empty mode set inadmissible for an input \(b\).

### N22b — MODEL PREMISE

1. **WELL FORMED? PARTLY.** The occurrence relation is introduced through its statement. The mode-index test requires the identification noted in N22a. Both weighted totals also require normalized outcomes.
2. **TRUE?** A premise combining two distinct assertions. The second treats every permitted roll as occurring in the stated relation.
3. **SENTENCE — M SAYS MORE.** It adds universal occurrence of rolls and adopts a particular total formula.
4. **UNCARRIED.** Absolute unprovability and the identification of the unnamed statement in the second quotation with the exact conjunction displayed here.

### N22c — MATHEMATICS

1. **WELL FORMED? YES** within N22a's intended mode-test setting and N22b's occurrence relation. The earlier test-domain issue remains.
2. **TRUE.** The inference is valid under the two explicit premises.

   For \(e_j\),

   \[
   \sum_k|(e_j)_k|^2=1,\qquad
   |(e_j)_k|^2\in\{0,1\}.
   \]

   Its unique nonzero component is allowed by the hypotheses. It is therefore a roll, it occurs under ROLLS-OCCUR, and

   \[
   \mathrm{wtotal}(q,e_j)
   =\sum_kq_k|(e_j)_k|^2=q_j.
   \]

   Conservation yields \(q_j=\mathrm{wtotal}(q,b)\).

   The values \(0\) and \(1\) and the unique occupied component all check. With no passing occupied mode, the universal result is vacuous.

   A stronger statement within this same roll setting is available. Every roll preserves a given total exactly when every passing occupied mode has that input total. Necessity uses the unit-vector rolls. Sufficiency follows because any roll has a unique occupied passing component of squared magnitude one.
3. **SENTENCE — M SAYS MORE.** It derives a stringent face condition from the expressly restricted premises.
4. **UNCARRIED.** The general validity of those premises on the intended Geometry and absolute unprovability.

### N22d — MATHEMATICS

1. **WELL FORMED? YES** for two passing modes under N22a's intended test.
2. **TRUE.** The counterexample is exact.

   \[
   \left|\frac1{\sqrt2}\right|^2=\frac12,\qquad
   \frac12+\frac12=1.
   \]

   | Quantity | Document | Recomputed |
   |---|---|---|
   | First input share | \(1/2\) | \(1/2\) |
   | Second input share | \(1/2\) | \(1/2\) |
   | Input total | 1 | \(0(1/2)+2(1/2)=1\) |
   | First roll total | 0 | \(0(1)+2(0)=0\) |
   | Second roll total | 2 in the quotation | \(0(0)+2(1)=2\) |
   | First roll change | Implied | \(-1\) |
   | Second roll change | Implied | \(+1\) |

   Neither roll preserves the input total.

   The general class consists of two positive input shares \(p,1-p\), \(0<p<1\), with distinct readings \(q_1,q_2\). Their weighted average is strictly between the two readings, so neither single-component roll preserves it.

   Two occupied modes are minimal for this counterexample by N22e.
3. **SENTENCE — M SAYS LESS.** It proves nonimplication from a particular set of dice premises.
4. **UNCARRIED.** Absolute unprovability and the assertion that actual collapses preserve every named total.

### N22e — MATHEMATICS

1. **WELL FORMED? YES** with the normalized input convention of N22a.
2. **TRUE.**

   The only possible nonzero component is \(j\). Normalization implies

   \[
   |b_j|^2=|c_j|^2=1.
   \]

   Thus \(c_j=e^{i\phi}\) for some real \(\phi\), and

   \[
   \mathrm{wtotal}(q,c)=q_j=\mathrm{wtotal}(q,b).
   \]

   The printed values of one and zero are exact.

   The heading “needs no premise” must be read as dispensing with N22b. The result still uses the input normalization, support and roll definitions.
3. **SENTENCE — M SAYS LESS.** It establishes preservation for a restricted class of inputs and rolls.
4. **UNCARRIED.** General preservation and unprovability.

### N22f — NOT FIXED

1. **WELL FORMED? YES** as a report of separate statuses, including the retired setting.
2. **INTERNAL CHECK.** No item supplies the physical readings on the intended spaces. The quoted REF passage does state that totals are considered for the whole closed system. Whether this settles every aspect of a face's scope is not established. The disagreement is real within the supplied quotations.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** An unambiguous physical application of the abstract rolls and readings.

### N22g — NOT STATED ON FILE

1. **WELL FORMED? YES.**
2. **INTERNAL CHECK.** The four types of reading are named. No numerical assignments to modes of the stated product are supplied. The cited electric winding does not establish those four assignments.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The particular readings on the 16.

**S22 DIFFERENCE — Mostly right.** The restricted independence conclusion of N22d and the retired setting are correctly reported. N22c depends on ROLLS-OCCUR as well as conservation. That additional premise is indispensable to the inference about every passing occupied mode. The second author quotation has an omitted antecedent, so its exact identification cannot be verified. The angular-momentum comparison is external to the proof and its named ledger entry is unavailable.

---

# 7. What is there afterwards

## S23

### N23a — NOT FIXED

1. **WELL FORMED? YES.**
2. **INTERNAL CHECK.** The document presents multiple forms without identifying any one as the actual general outcome form. No item overrides this status.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** A determination that the point form, or any other listed form, is the actual one.

### N23b — MATHEMATICS

1. **WELL FORMED? PARTLY.** The phase notation has its ordinary real-valued meaning, consistent with N16b. The use of `wtotal` requires normalized \(b\) under N22a. For the continuous formula, \(D\in\mathbb R^3\) and real phase values are implicit. Measurability of the phase-modified function is needed if it is itself asserted to belong to the square-integrable function space.
2. **TRUE** for the stated phase transformations and defined totals.

   **Part (i).**

   \[
   |e^{i\theta_j}b_j|^2=|e^{i\theta_j}|^2|b_j|^2=|b_j|^2.
   \]

   Every occupied component remains occupied and every defined weighted total is unchanged.

   **Part (ii).** Let

   \[
   M=\int_{\mathbb R^3}|\psi(y)|^2\,dy>0.
   \]

   Translation invariance gives

   \[
   \int|\psi'(y)|^2dy
   =\int|\psi(y-D)|^2dy=M.
   \]

   The first absolute moment remains finite because

   \[
   \int|u+D||\psi(u)|^2du
   \leq\int|u||\psi(u)|^2du+|D|M.
   \]

   The centre calculation is

   \[
   \frac{\int (u+D)|\psi(u)|^2du}{M}
   =\frac{\int u|\psi(u)|^2du}{M}+D.
   \]

   The same proof holds on \(\mathbb R^d\) for every finite positive \(d\).

   **Part (iii).** A sum of zeros and ones equal to one contains exactly one one. Any roll from an input with \(m\geq2\) occupied modes therefore empties exactly \(m-1\) occupied modes. The support condition ensures the retained mode was initially occupied.

   | Quantity | Document | Recomputed |
   |---|---|---|
   | Phase magnitude | 1 | 1 |
   | Continuous total after translation | Original total | \(M\) |
   | Centre change | \(D\) | \(D\) |
   | Occupied roll components | 1 | 1 |
   | Emptied occupied components | All except one | \(m-1\) |

   The three conclusions are mathematically distinct. Preservation of component magnitudes by itself gives no general statement about spatial narrowing in an unspecified representation.
3. **SENTENCE — M SAYS SOMETHING ELSE.** It compares properties of three candidate transformations.
4. **UNCARRIED.** Freezing a physical position, acquiring knowledge as the reason for collapse and the proposed reason for temporal extension.

**S23 DIFFERENCE — Partly right.** Part (ii) preserves the shape of the spatial magnitude up to translation. Part (i) preserves magnitudes in the stated mode representation. It does not establish absence of spatial narrowing without a relation between modes and places. Similarly, part (iii) proves mode-support reduction, which alone need not imply spatial narrowing. The distinction between the point form and an actual physical outcome is correctly recorded.

---

## S24

### N24a — DEFINITION

1. **WELL FORMED? YES** as a discrete survival sequence. The interpretation of \(p_k\) as a conditional probability applies where the parent has a positive probability of reaching that opportunity whole.
2. **TRUE?** Not applicable.
3. **SENTENCE — M SAYS SOMETHING ELSE.** It defines survival across indexed opportunities.
4. **UNCARRIED.** Which configurations are stable, the isolated surroundings and the internal separation assertion.

If an earlier factor is zero, the survival product remains zero. Later conditional probabilities on unreachable opportunities have no effect on that product.

### N24b — MATHEMATICS

1. **WELL FORMED? YES** with the discrete first-split interpretation of N24a and the empty-product convention.
2. **TRUE.** Both parts and the printed proof are correct.

   **Part (i).** Since each factor lies in \([0,1]\),

   \[
   p_m>0\implies S_m
   =\prod_{k=1}^{m}(1-p_k)
   \leq1-p_m<1.
   \]

   Conversely, every \(p_k=0\) gives \(S_n=1\) for every \(n\), including \(S_0=1\).

   **Part (ii).** For fixed \(0<p\leq1\),

   \[
   P(N>n)=(1-p)^n.
   \]

   The probability of never splitting is

   \[
   \lim_{n\to\infty}(1-p)^n=0.
   \]

   The mean follows from summing the nonnegative tail probabilities,

   \[
   \begin{aligned}
   E[N]
   &=\sum_{n=0}^{\infty}P(N>n)\\
   &=\sum_{n=0}^{\infty}(1-p)^n\\
   &=\frac1{1-(1-p)}=\frac1p.
   \end{aligned}
   \]

   | Quantity | Document | Recomputed |
   |---|---|---|
   | \(S_0\) | 1 | Empty product \(=1\) |
   | \(S_n\), constant \(p\) | \((1-p)^n\) | \((1-p)^n\) |
   | Probability of eventual split for \(p>0\) | 1 | \(1-0=1\) |
   | Mean opportunity | \(1/p\) | \(1/p\) |
   | Mean at \(p=1\) | Implied 1 | \(1+0+0+\cdots=1\) |
   | Mean at \(p=1/2\) | Implied 2 | \(1+1/2+1/4+\cdots=2\) |
   | Mean at \(p=1/4\) | Implied 4 | \(1+3/4+9/16+\cdots=4\) |

   At \(p=0\), outside part (ii), \(S_n=1\) forever and the first-split time is infinite with probability one.

   The exact general tail expression for varying chances is

   \[
   E[N]=\sum_{n=0}^{\infty}\prod_{k=1}^{n}(1-p_k),
   \]

   allowing an infinite value. The constant-chance calculation makes no claim that this general sum is always \(1/p\).

   No independence assumption beyond the stated conditional chances is needed.
3. **SENTENCE — M SAYS MORE** about survival probabilities and mean opportunity, and **less** about stable configurations or separation.
4. **UNCARRIED.** The asserted preference for stable solutions, the absence of nearby particles, the formation of a stable particle and the physical separation claim.

### N24c — NOT FIXED

1. **WELL FORMED? PARTLY.** The named quantities are identifiable. A continuous opportunity rate and its symbol are not defined in the preceding mathematics.
2. **INTERNAL CHECK.** No item determines the physical one-to-two assignment, the stable configurations, the actual \(p_k\), a physical opportunity rate or a separation distance. N24a does fix a discrete survival product in terms of prescribed chances. N24b fixes its constant-chance specialization.
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** The physical specification of the survival behavior and the stable configurations.

### N24d — NOT STATED ON FILE

1. **WELL FORMED? YES** as identification of the missing numerical interpretation of separation.
2. **INTERNAL CHECK.** No item supplies the stated internal distance or its required threshold. The internal dimension count checks as \(3+8+1=12\).
3. **SENTENCE CHECK.** Restricted to the stated status.
4. **UNCARRIED.** A quantitative meaning for sufficient internal separation.

**S24 DIFFERENCE — Partly right.** N24b gives a criterion for zero split chance at every opportunity within the survival model. It does not establish that this is the author's complete meaning of a stable solution. The statement that the split chances necessarily require the particular one-to-two assignment is not derived. The difference line also misses the exact mean calculation and the distinction between opportunity number and elapsed time.

---

## S25

### N25a — MODEL PREMISE

1. **WELL FORMED? YES** in N2c's sequence setting.
2. **TRUE?** A premise. Moreover, N2d's SUCC-OPT already implies it at every indexed step.
3. **SENTENCE — M SAYS MORE.** It takes existence of a passing successor as given without the sentence's conditional discussion of life.
4. **UNCARRIED.** The assertion about life and its dependence on the existence of a next step.

### N25b — MATHEMATICS

1. **WELL FORMED? YES** within section 0's threshold and finite-packet setting. The final necessary condition concerns the packet formula, not arbitrary continuous pairings.
2. **TRUE.**

   **Part (i).** N25a gives nonemptiness. The other stated hypotheses supply exactly those of N2f. The minimum therefore exists and is strictly positive.

   **Part (ii).** Where every occupied mode has the same wave vector and frequency,

   \[
   \begin{aligned}
   A(x,t)
   &=\sum_jr_je^{i(k\cdot x-\omega t)}\\
   &=e^{i(k\cdot x-\omega t)}\sum_jr_j\\
   &=e^{i(k\cdot x-\omega t)}.
   \end{aligned}
   \]

   Thus

   \[
   |A|=1>\eta
   \]

   for every allowed threshold \(0\leq\eta<1\).

   | Quantity | Document | Recomputed |
   |---|---|---|
   | One-mode share | Implied 1 | 1 |
   | Common-phase magnitude | 1 | 1 |
   | Number of passing steps | 0 | 0 |
   | Necessary number of distinct occupied wave-vector/frequency pairs | At least 2 | At least 2 |

   The stronger necessary condition is that at least two **positive-share** modes differ in wave vector or frequency. Arbitrarily many zero-share modes do not change \(A\).

   This condition is not sufficient. For example, shares \(3/4,1/4\) give

   \[
   |A|\geq2(3/4)-1=1/2.
   \]

   Therefore every threshold \(0\leq\eta<1/2\) has an empty passing set even if the two occupied modes differ. This agrees with N16c.
3. **SENTENCE — M SAYS MORE.** It gives existence and restrictions on qualifying packets.
4. **UNCARRIED.** The asserted consequence for life.

**S25 DIFFERENCE — Mostly right.** It misses that N25a is already entailed by the membership part of N2d at indexed steps. It also misses the stronger occupied-mode requirement and the precise limitation on which packets can satisfy the premise. The sentence's stated reason is correctly identified as mathematically unsupported here.

---

# 8. Scope statements

## S26

There are no new numbered N-items in S26. N4a–N4d and N23a have already been checked and are counted once.

**S26 DIFFERENCE — Mostly right.** The first passage supplies the stated scope boundary. The assertion of complexity has no numerical or mathematical characterization in the document. N23a records the stated treatment of the outcome form. Its cited MAP ordering is unavailable for independent verification.

No excluded subject is included among the mathematical issues below.

---

# 9. Audit of the document's closing inventories

## Section 9 — What no file states

The supplied message permits an internal consistency check only.

| Entry | Internal finding |
|---|---|
| 1. Options and vectors on the 16 | No particular realization supplied |
| 2. Label-to-point association | Absent |
| 3. Level 3 finite set and table | Particular set and table absent |
| 4. Internal fineness | Absent |
| 5. Internal step and combined length | Absent |
| 6. Frame-to-time relationship | Absent |
| 7. Internal centre | Absent |
| 8. Internal factor and changes elsewhere | Absent |
| 9. Several-particle frame and conversion | Absent |
| 10. Third numerical reading | Printed value \(0.52\) supplied twice. Intended alternative unconfirmed. |
| 11. Equation determining \(B_P(t)\) | Absent |
| 12. Attribute and dimension identification | General physical identification absent. Particular factor maps present. |
| 13. Four numerical conserved readings | Absent |
| 14. Internal separation distance | Absent |
| 15. Derivation of NEAREST | Absent |
| 16. Universal internal nonvanishing | Absent |

The inventory contains 16 entries. Its cross-referenced NOT FIXED inventory contains 13 numbered items, as independently counted.

The statement in entry 1 that N1a, N3a and N22a hold for any finite sets needs qualifications. N1a requires a positive denominator. N3a does not need finiteness. N22a's normalized input excludes an empty mode set.

## Section 10 — Numerical claims and source limits

The external registrations and their interpretations cannot be re-read from the supplied message. These are the numerical statements that can be checked internally.

| Printed quantity | Independent check |
|---|---|
| One detection at one place | Reported observation. Independent registration data unavailable. |
| Three-route bound printed as `10-2` | If the intended exponent is \(-2\), \(10^{-2}=1/100=0.01\) exactly. The printed plain-text expression is ambiguous. |
| Two deposit strips | Count reported as two. No individual registrations or figures supplied. |
| \(\lambda_\mu=10000000000000/21969803\ \mathrm{s}^{-1}\) | The exact reciprocal is \(21969803/10000000000000\ \mathrm{s}=0.0000021969803\ \mathrm{s}=2.1969803\ \mu\mathrm{s}\). |
| Swapped-site lag sum \(2d/C\) | \(d/C+d/C=2d/C\) if both contributions equal \(d/C\). |
| Common-update lag sum 0 | \(0+0=0\) if both contributions vanish. |
| Angular total change \(\Delta(S+L)=0\) | Algebraically equivalent to \(\Delta S+\Delta L=0\) for additive quantities. No numerical component changes supplied. |

The reciprocal calculation verifies the exact arithmetic of the printed rate. It cannot establish the measured digits, uncertainty, fit or provenance of that rate. No uncertainty is supplied in the document.

The opportunity mean \(1/p\) in N24b has no stated conversion to this dimensional rate. It cannot be equated with a lifetime from the supplied mathematics.

The cited years, message numbers, file versions, line numbers, source identifiers and registry numbers are references. They are not calculated physical quantities.

---

# A. Hidden premises

The following list distinguishes additional mathematical requirements from premises already explicitly stated in the document.

| Item | Additional premise or missing specification | Consequence |
|---|---|---|
| N1f | P2's precise path-weight formula and the definition giving zero turns to a zero-step path | The printed proof cannot be fully verified from this message |
| N2a | \(Q_{\rm pass}>0\) | Without it the odds can be undefined |
| N2b heading | Positive removed mass and positive individual retained mass for strict increase | The theorem gives a common factor of at least one |
| N2g | Action shares identified with normalized coefficient magnitudes, and successive packets related by the stated translations | Needed for the asserted invariance of the packet data |
| N6b | The other quantities are fixed during variation of \(w_i\) | Needed for the stated derivative comparison |
| N6c application | Identical option indices and identical passing set in the two descriptions | Needed to apply the normalization theorem to both forms |
| N8b | The lifted endpoint lies in the same right coset, and the earlier group calculation applies | Independently verified above, absent from the printed proof |
| N11b | A one-to-one continuous coordinate assignment is intended by “name” | Needed for the global coordinate obstruction |
| N11b | The unavailable P2 definitions and GEO chart results | Needed to verify its cited proof |
| N13a | The four printed entries are interpreted as \(x,y,z,t\) | Explicitly chosen in the item, rather than established by the preceding setting |
| N15a | An ordering relating \(F\) to \(T\) for the phrase “earlier than” | Needed only for the temporal interpretation |
| N16d | Identification of actual adjacent configurations with the pairing used in the test | Needed for the physical interference interpretation |
| N19b | Existence of a full configuration | Needed for the two-input witness in part (ii) |
| N19c | Constant maps belong to the arbitrary family used in the printed abstract proof | Not implied by the coverage hypothesis |
| N19c application | Compatible candidates, available inputs and restriction to candidates when describing the reached set | Needed for the claimed application |
| N19d(i) | \(k_S\ne I_2\) for an actual change | Needed to exclude the identity |
| N20b | Independence of the two comparison draws | Needed for \(3/8\) |
| N20b interpretation | Fixed incoming configuration and event time | Needed for exclusive attribution of variation to the common label |
| N21b concluding prose | “Unequally” means unequal multiplicative ratios | Unequal additive increments do not suffice |
| N22a–N22e | A test defined on mode indices or their identification with option labels | Needed to type the roll conditions |
| N22b–N22c | Normalized outcomes within the domain of `wtotal` | Needed for the displayed equality to be defined |
| N23b | Real phases, normalized inputs when using `wtotal`, and the ordinary translation-invariant integration measure | Needed for the claimed invariances |
| N23b spatial interpretation | An identification between mode support and spatial support | Needed for the difference line's narrowing claims |
| N24b | First-split probabilities have the conditional interpretation specified in N24a | Needed to identify the survival product with the tail probability |
| N25b | The finite-packet formula and the allowed threshold range from section 0 | Needed for the mode-count conclusion |

The following are **explicit premises**, so their absence of a derivation does not invalidate the conditional theorems that use them:

- The three chance hypotheses in N1d.
- The occurrence and shared-label premises in N1b and N3b.
- SUCC-OPT and NEAREST in N2d.
- The two-change total prescribed in N14a.
- The fixed shares and mask in N21b.
- Conservation and ROLLS-OCCUR in N22b.
- The existence premise in N25a.

No premise from an external physical theory was needed for the independent calculations in this audit.

---

# B. Generality and precision

## B1. Generality findings

| Item | Finding |
|---|---|
| N1b | Universal quantification over collapses does not imply the existence of a collapse |
| N1c | Fully general for finite option sets, including empty and zero cases |
| N1d | General on the entire real interval \([0,1]\). It is independent of the cited three-port example. |
| N1f | The zero-step result is independent of the number of points and coordinates once the cited path conventions are supplied |
| N2a | Fails in zero-denominator cases |
| N2b | Formal claims general. Strict-increase heading overstates them. |
| N2f | Three spatial dimensions are unnecessary. The compactness argument works in every finite dimension. |
| N2g | Two modes suffice for the stated nonimplication. The example does not classify general packets. |
| N3c | Counting formula general for finite labels and frames. Strict comparison needs at least two of both. |
| N6b | Strict increase applies with another positive competitor and fixed remaining data |
| N6c | General normalization theorem. Physical application requires compatible passing sets. |
| N8b | Specific to the supplied three-factor group and subgroup. The number two is produced by the subgroup calculation. |
| N11b | The localization is on the chosen finite set at step zero. It is not a statement about every point of the continuous product. |
| N12b | General finite convex-combination result in a real vector space |
| N13a | A three-time numerical example. It supplies no universal temporal conclusion. |
| N14a | Exact for two opposite nonzero changes on one common real parameter |
| N15a | General for every individual frame with a value set containing at least two members |
| N16c | Parts (i)–(iii) hold for arbitrary finite mode counts. Part (iv) is a two-mode equivalence. |
| N17a | Allows an empty domain and identical domains for all observers |
| N18a | General in the number of parts and vector-space dimension, conditional on a common translation |
| N19b | Part (ii) fails for empty configuration products |
| N19c | Concerns unrestricted map families with candidate coverage. It does not establish equivalence under additional admissibility restrictions. |
| N19d | Specific to the displayed subgroup. Identity case omitted in the actual-change wording. |
| N20b | Two-sign example requires independence for the mixed-probability calculation |
| N21b | Applies when the mask and shares are fixed. Other changes are beyond its equivalence. |
| N22c | General within the normalized roll setting under both N22b premises |
| N22d | Two occupied modes are the smallest counterexample and suffice to disprove general preservation from the dice conditions |
| N22e | Restricted to a single occupied input component |
| N23b | The three candidate transformations establish different invariances. The continuous translation argument extends to arbitrary finite spatial dimension. |
| N24b | The stability equivalence permits arbitrary \(p_k\). The mean \(1/p\) requires constant positive conditional chance. |
| N25b | At least two distinct positive-share modes are necessary. Their existence alone does not suffice. |

## B2. Exact inequalities and approximations

Every displayed inequality in N2e, N2f, N2g, N3c, N6b, N16c and N24b is exact under its stated hypotheses.

The calculations in N13a are exact finite-decimal arithmetic under both readings. The sentence's qualitative closeness assertion has no supplied numerical tolerance.

The following distinctions are material:

- N2f establishes a positive minimum for each qualifying pairing. It establishes no uniform positive minimum over all pairings. In N2g, with fixed \(c,\eta\), the minimum tends to zero as \(\Omega_\Delta\) increases without bound.
- N16c gives an exact lower bound for arbitrary phases. Attainment under phases tied to a common step is a separate question.
- N20b's \(3/8\) is exact arithmetic under an additional probabilistic assumption.
- N24b's \(1/p\) is exact in opportunity units.
- The quoted three-route experimental bound is an inequality. It cannot establish an exact zero contribution from the supplied quotation.
- The numerical rate in section 10 has no stated uncertainty in the supplied document. Its exact fractional representation preserves the printed digits without establishing their measurement precision.

No intermediate numerical rounding was found in the displayed calculations.

---

# C. Consistency

## C1. Direct conflicts and overstated assertions

| Items | Finding |
|---|---|
| N1c(iii), N2a | Direct conflict. N1c says odds are undefined when the denominator vanishes. N2a asserts a zero value without excluding that case. |
| N1b, S1 DIFFERENCE | The difference line treats a conditional membership premise as an existence assertion |
| N2b heading and N2b(i)–(iii) | The heading suggests strict increase even when the common factor is one or an individual mass is zero |
| N2f, S2 DIFFERENCE(4) | A positive minimum is mathematically considered and proved for each qualifying pairing, although the difference line says the floor is not taken up |
| N3a, S3 and S12 DIFFERENCE | A whole-history map need not change every frame. The identity map satisfies the type. |
| N3e, the temporal readings in N12–N15 | The index expressions \(t+1,t-1\) and “earlier than \(T\)” require temporal structure absent from \(F\) |
| N11b, S11 DIFFERENCE | The numbered item treats Level 3. The difference line attributes its Level 2 conclusion directly to N11b. |
| N12a, S12 DIFFERENCE | A vector in \(\mathbb R^3\) lacks the time coordinate required for a full event in \(E\) |
| N13b, the supplied S13 context | The printed third position and accompanying centre both state \(0.52\). Only the intended alternative reading remains undetermined. |
| N16d, S16 DIFFERENCE | The mathematical comparison allows nonzero pairing at positive threshold. Unqualified absence of interference is stronger. |
| N19b and the unrestricted product setting | Part (ii) fails for an empty configuration product |
| N19c, S19 DIFFERENCE | Candidate coverage does not imply that outputs outside the candidate set cannot be reached |
| N19d(i) and its quantifier on \(k_S\) | The identity changes no factor |
| N20b and S20 DIFFERENCE | Marginal probabilities and separate draws do not establish independence or the calculated mixed probability |
| N21b and its final informal conclusion | Unequal absolute changes in local factors can leave normalized probabilities unchanged |
| N22a and section 0 | The test is defined on option labels and later applied to separately introduced mode indices |
| N23b and S23 DIFFERENCE | Invariance or reduction of mode support does not automatically establish the corresponding spatial statement |
| N24a–N24b, N24c | The discrete functional form is explicitly supplied. Its physical specialization remains unfixed. A blanket assertion that no survival form is fixed is too broad. |
| N25a and N2d | N25a is logically redundant at the indexed steps where SUCC-OPT is already assumed |
| Section 0 and N11a–N11b | The exception list for the use of \(o\) is incomplete |
| Section 9 entry 1 and N1a/N22a | The claim of applicability to any finite sets omits positive-denominator and normalized-input requirements |

## C2. Potential conflicts that the mathematics resolves

**N1b and the empty cases of N1c.** These are compatible. N1c treats arbitrary option data. N1b restricts configurations at an occurrence.

**N2d, N2f and N2g.** These are distinct claims. Membership, existence of a minimum and actual minimization have different logical content.

**N8b and N19d.** There is no contradiction. N8b concerns a nonclosing lift of a closed quotient path. N19d concerns maps that can move a point without requiring that the resulting quotient path close.

**N14a and N14b.** A mathematical necessity conditional on one clock does not determine which clock is shared across different places.

**N19b and N19c.** Different classes of functions can have identical candidate-restricted output sets. The distinction between dependence on inputs and reachability of a fixed output resolves the apparent conflict.

**N20a and the correlated example.** Separate block inputs are compatible with dependence through a common label. The failure in N20b concerns the probabilistic comparison between two draws.

**N22c and N22d.** The premises differ. N22d explicitly removes N22b. Its example demonstrates exactly why the added premise has mathematical content.

**N22d and N22e.** They apply to different supports. The two-mode example and the single-occupied-mode preservation theorem are consistent.

**N23a and N23b.** Several mathematically specified candidate forms can coexist with an unresolved identification of the actual form.

**N25a and N25b.** The existence premise excludes certain packets. If N25a is meant to apply to every normalized finite packet admitted by section 0, the one-mode result contradicts that unrestricted application. If it applies only to packets at actual indexed occurrences, N25b gives a necessary restriction on those packets.

## C3. Label audit

- **N2a** contradicts the document's guarantee that every MATHEMATICS item covers permitted zero cases.
- **N19b** contradicts the corresponding guarantee for empty configuration products.
- **N19d** omits an identity case admitted by its quantifier.
- **N20b** contains a numerical conclusion requiring an unstated probabilistic premise.
- **N1f, N2g, N8b, N11b and N19c** do not meet the document's full printed-proof requirement for the reasons identified above.
- **N2j, N21a and N22f** explicitly report differing external statuses. The supplied document does not independently settle those external disagreements.
- **N13b** needs the distinction between the author's printed number and the intended alternative.
- **N24c** needs the distinction between the specified discrete survival formula and its physical specialization.
- **N4a–N4d** retain the requested scope exclusions. No general construction of the excluded subjects is supplied by another item.
- No N-item is labelled OBSERVED. Section 10 correctly keeps the proposed registrations separate from the numbered mathematical results.

## C4. Final count by label

| Label | Items |
|---|---:|
| DEFINITION or DEFINITIONS | 12 |
| MATHEMATICS | 33 |
| MODEL PREMISE | 9 |
| NOT FIXED | 13 |
| NOT STATED ON FILE | 18 |
| OUT OF SCOPE BY THE AUTHOR'S WORD | 4 |
| **Total** | **89** |

**TRUE — 24 items**

N1c, N1d, N2b, N2e, N2f, N3c, N5a, N6b, N6c, N7a, N12b, N13a, N14a, N15a, N16b, N16c, N18a, N21b, N22c, N22d, N22e, N23b, N24b, N25b.

**FALSE — 4 items**

N2a, N19b, N19d, N20b.

**TRUE BUT THE PROOF HAS A GAP — 5 items**

N1f, N2g, N8b, N11b, N19c.

**89 items checked — 24 TRUE, 4 FALSE, 5 TRUE BUT THE PROOF HAS A GAP, 56 other-labelled items checked.**

**Source-term marks written — 0.**