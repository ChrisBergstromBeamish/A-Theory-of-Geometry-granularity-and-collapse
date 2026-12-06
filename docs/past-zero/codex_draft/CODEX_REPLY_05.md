**One fully specified round exterior admits infinitely many smooth continuations, even when the interior must also be round.** For Example II’s own oriented exterior, the falling family is one of those continuations and is the unique one analytic in the given place labels.

[Complete reply, including the entire Lean file in one code block and both command outputs](HOME/AppData/Local/Temp/PastZero5-complete-reply.md) · [PastZero5.lean](LEAN/patterns_codex2/Drafts/PastZero5.lean)

### Verification

I ran `lake env lean Drafts/PastZero5.lean` twice. The first run exited **0** with no output. After appending one `#print axioms` for each of the **76** named theorems and lemmas, the second run exited **0**. All 76 reported exactly `[propext, Classical.choice, Quot.sound]`. The file contains 13 `example` declarations and no admitted proofs. It is the only new project file.

### Q — Round continuations

**Q1–Q3 PROVED** for an explicit family of strictly positive round source densities in every finite dimension \(d\ge2\). The centre, exterior rulers, clock calibration, oriented velocity and whole regional source are fixed. The continuations agree on an **open collar containing the zero sphere**, so every boundary derivative agrees. At one common interior mark, the squared reading of every nonzero rod increases strictly with the family parameter.

The construction has a free function. For any smooth \(B\) vanishing above a negative cutoff, set \(a=e^B\) and \(h(y)=\int_0^y a(s)^{2-d}\,ds\). Rescaling the ruler by \(a(F)^2\) and adjusting the velocity gives share \(h(F)\). The identity \(a^d h'=a^2\) preserves the vector inside **every** regional integral. All the exhibited members are round. This answers Q2 and Q3 with the same witnesses.

**Q4 PROVED** on Example II’s entire three-dimensional domain \(r>0\). For its own exterior \(r>L\), the constructed members agree throughout \(r>2L/3\), have the same regular zero \(r=L\), and give distinct rod readings at \(r=L/2\). The analytic falling member belongs to this set. Its bulk source on the punctured domain is zero. A prescribed positive central amount is common to all members; relating its magnitude to \(L\) requires enclosing data. This distinguishes Example II’s source from the strictly positive bulk density used above.

**GAP beyond the exhibited classes.** Existence and classification for *arbitrary* prescribed round exterior fields and independently prescribed regional totals remain open. The construction also leaves open which nonround interiors can share a given exterior.

### R — Outward passage and own time

**R1–R2 PROVED** under HC’s continued family split, HV’s outward orientation, HP’s future path and relative-speed bound, and the local clock calibration. Registration at A additionally requires transport to the detector and its response. Reversing \(V\) reverses the oriented exterior velocity while preserving the platform rulers, clock rates and source.

In reversed Example II, a comoving observer starting at \(0<p<L\) reaches and passes \(L\). Its elapsed own time to the sphere is exactly
\[
\Delta\tau=\Delta T=\frac{2(L\sqrt L-p\sqrt p)}{3C\sqrt L}.
\]

An outward-relative radial light path also crosses in finite family time. Its proper duration is zero. An inward-relative radial light path moves toward \(L\) at every interior radius and approaches it only as \(T\to\infty\). Lean also verifies a **strictly timelike** path with that behavior: its clock runs throughout the journey and tends to a finite reading while its radius tends to \(L\). Thus finite accumulated own time does not establish an arrival event.

For general stationary radial data, the proof constructs a crossing whenever the radial speed \(S=v+Cu/a\) is continuous and positive through the target. In arbitrary finite dimension, the comoving path crosses locally at any stationary zero with \(dF(V)>0\).

**R3 PROVED for the grid’s share-zero. GAP for an observer’s physical causal boundary.** At a moving radial zero \(P(T,z(T))=0\), the path’s crossing derivative is \(P_r(r'-z')\). One explicitly changing positive source history admits both a stationary zero and a moving zero. In the moving example the zero overtakes an inward comoving observer, whose share passes from negative to positive. Identifying that moving zero with the observer’s causal boundary requires a relation between the observer’s readings, the grid and the source cuts. The slice equations leave that relation undetermined.

### S — Direction at the zero

**PROVED for stationary regular zeros in every finite dimension.** The premises are stationary C² HC fields, a symmetric positive ruler, the contracted equation on the zero set, inward \(dF(V)<0\) at the proposed hit, a continuous future approach from \(F<0\), and HP’s speed bound. Under these premises there is no finite first arrival from \(F<0\). The estimate uses the orientation at the proposed hit alone.

**PROVED counterexample for a moving zero.** The R3 solution has inward \(dF(V)<0\) at the event and an actual comoving crossing there.

### T — Statement corrections

| Correction | Result and class |
|---|---|
| `two_readings_native` | **PROVED** for every positive exterior clock and subluminal passing velocity. The native clock factor comes from evaluating the line element on the member’s tangent. |
| `regional_amounts_general` | **PROVED** for arbitrary integrable signed entries with individual weights and independent regional remainders. For common calibrated weight \(e\), the two proposed exterior conversions hold exactly when \(A_{\rm other}=eN_{\rm other}\). **GAP:** physical transport of those remaining entries between general cuts. |
| `inward_path_sharp` | **PROVED** for every symmetric semidefinite ruler in the original path class, with \(C>0\). The sufficient drift bound is \(k\sqrt{\sigma(V,V)}(\sqrt{\sigma(V,V)}-C)\). |

### Premise table

| Premise | Label and use |
|---|---|
| HC, spatial equation and regional balance on family cuts | **UNTRACED** as physical laws past Z. They define Q’s candidate system. S uses the contraction only on zeros. |
| Common place marks, clock calibration and orientation | **UNTRACED** as physical identifications. They specify which rods, velocities and clocks are compared. |
| Local boost and clock relation | **IMPORT**, BRIDGE C1. The stationary exterior split is **DERIVED** conditional on it. |
| HV, HP and detector registration | **UNTRACED** past Z. Direction and path speed carry the passage results. Detector transport and response would carry reception. |
| Interior roundness and spatial analyticity | Separate **UNTRACED** selection hypotheses. Roundness still permits multiplicity. Analyticity supplies Q4 uniqueness. |
| msg_629 | **HINT**. No theorem depends on it. |

**In words:** For one body with the specified round exterior, the mathematics gives a whole function’s worth of smooth interiors. The falling analytic description is one member. With the family reversed, a comoving clock and an outward-going radial light path pass the zero onto the platforms’ side under HC, outward HV and HP. Other allowed paths approach the same sphere without crossing it.