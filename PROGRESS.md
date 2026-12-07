# Progress, document by document

Working files, not releases. Published documents link from the index (README). Each row: the document's specification (SPEC), its derivations with the state each one's own state line gives (UNCHECKED; CHECKED AND FIXED; DONE), and the checks on file.

**In all:** 97 documents; 25 published; 94 with a SPEC; 64 derivations (32 checked and fixed, 8 unchecked, the rest done or other); 79 checks.

Made 7 December 2026, 05:44 PST, from the working files.


## Part 0: Housekeeping, and how to read these documents

| Document | Published | SPEC | Derivations | Checks |
|---|---|---|---|---|
| **How this project is set up. The software development metaphor, and how it is used. To be…** (`hk-setup`) | yes | [SPEC](docs/hk-setup/SPEC.md) |  |  |
| **How to test. Why it is hard to use AI to test this work, and how we used AI. To be writte…** (`hk-testing`) |  | [SPEC](docs/hk-testing/SPEC.md) |  |  |
| **Gaps. The list of the gaps, and the path to closing each one where we have one. Written a…** (`hk-gaps`) |  | [SPEC](docs/hk-gaps/SPEC.md) |  |  |
| **Verification. How to verify the results, where we differ, and how to test. Written after…** (`hk-verification`) |  | [SPEC](docs/hk-verification/SPEC.md) |  |  |

## Part I: General relativity derived by conservation

| Document | Published | SPEC | Derivations | Checks |
|---|---|---|---|---|
| **The definition of conservation used by Einstein, why it fails, and what we use instead.** (`gr-definition`) | yes | [SPEC](docs/gr-definition/SPEC.md) |  |  |
| **The field equations, derived from conservation (f · dr).** (`gr-field-equations`) | yes | [SPEC](docs/gr-field-equations/SPEC.md) | [CLOCK-EXIST](docs/gr-field-equations/derive/DERIVE-CLOCK-EXIST.md) (checked and fixed) |  |
| **Einstein's field equations beside ours, with Einstein's definition of conservation and hi…** (`gr-compared-einsteins-definition`) | yes | [SPEC](docs/gr-compared-einsteins-definition/SPEC.md) |  |  |
| **Einstein's field equations beside ours, with the conservation laws' definition of conserv…** (`gr-compared-our-definition`) |  | [SPEC](docs/gr-compared-our-definition/SPEC.md) |  |  |
| **Document 5: Conservation Requires That Changes Are Instantaneous** (`gr-doc5-at-once`) | yes | [SPEC](docs/gr-doc5-at-once/SPEC.md) | [FREE-FAMILY](docs/gr-doc5-at-once/derive/DERIVE-FREE-FAMILY.md) (checked and fixed); [MOMENTUM-UNITS](docs/gr-doc5-at-once/derive/DERIVE-MOMENTUM-UNITS.md) (checked and fixed); [ONSET](docs/gr-doc5-at-once/derive/DERIVE-ONSET.md) (checked and fixed); [SPAN](docs/gr-doc5-at-once/derive/DERIVE-SPAN.md) (checked and fixed); [THEOREM-A-N](docs/gr-doc5-at-once/derive/DERIVE-THEOREM-A-N.md) (checked and fixed); [THEOREM-T-FAMILIES](docs/gr-doc5-at-once/derive/DERIVE-THEOREM-T-FAMILIES.md) (checked and fixed) | 5 |
| **Document 9: The Conservation Laws Give the Clock Rate, the Rulers and the Light Paths of…** (`gr-doc9-round-star`) | yes | [SPEC](docs/gr-doc9-round-star/SPEC.md) |  |  |
| **Document 10: One Causal Boundary for Every Observer Holds Exactly Where the Integral of f…** (`gr-doc10-causal-boundary`) | yes | [SPEC](docs/gr-doc10-causal-boundary/SPEC.md) | [JOIN](docs/gr-doc10-causal-boundary/derive/DERIVE-JOIN.md) (unchecked); [OWN-SURFACE-GENERAL](docs/gr-doc10-causal-boundary/derive/DERIVE-OWN-SURFACE-GENERAL.md) (checked and fixed) | 2 |
| **Document 11: A's Time Along a Body Has No Bound Where the Clock Rate Is Zero and Runs the…** (`gr-doc11-beyond`) | yes | [SPEC](docs/gr-doc11-beyond/SPEC.md) | [MEETING-CLASS](docs/gr-doc11-beyond/derive/DERIVE-MEETING-CLASS.md) (?); [RAINBOW-EDGE](docs/gr-doc11-beyond/derive/DERIVE-RAINBOW-EDGE.md) (unchecked) | 2 |
| **Document 12: None of Nine Real Systems Meets the Two Requirements, and with Every Rulers…** (`gr-doc12-real-systems`) | yes | [SPEC](docs/gr-doc12-real-systems/SPEC.md) | [RB-SLOPE](docs/gr-doc12-real-systems/derive/DERIVE-RB-SLOPE.md) (checked and fixed) | 1 |
| **Benchmarking. The field equations of item 2, used in a sample calculation for NICER: how…** (`gr-benchmark`) | yes | [SPEC](docs/gr-benchmark/SPEC.md) |  |  |

## Part II: The link between the wave function, curvature, general relativity and the forces (overlaps)

| Document | Published | SPEC | Derivations | Checks |
|---|---|---|---|---|
| **The curvature, derived from the mathematical definition of curvature on M3,1. To be writt…** (`wf-curvature`) |  | [SPEC](docs/wf-curvature/SPEC.md) |  |  |
| **How the energy of each internal space curves M3,1. The total energy has to show up in cur…** (`curvature-from-each-space`) |  |  |  |  |
| **The probability as the square of the wave function, from the Collapse and M3,1. To be wri…** (`wf-born-rule`) |  | [SPEC](docs/wf-born-rule/SPEC.md) | [PATHS-ODDS](docs/wf-born-rule/derive/DERIVE-PATHS-ODDS.md) (done) | 2 |
| **How gravity flows naturally from the overlap. To be written.** (`force-gravity-overlap`) |  | [SPEC](docs/force-gravity-overlap/SPEC.md) |  |  |
| **How the electrostatic force flows naturally from the overlap. To be written.** (`force-electrostatic-overlap`) |  | [SPEC](docs/force-electrostatic-overlap/SPEC.md) | [LOCAL-FACTOR](docs/force-electrostatic-overlap/derive/DERIVE-LOCAL-FACTOR.md) (checked and fixed); [ROUTE-A](docs/force-electrostatic-overlap/derive/DERIVE-ROUTE-A.md) (checked and fixed) | 2 |
| **The where, when, what Geometry, only as far as the two documents below need it. To be wri…** (`geometry-where-when-what`) |  | [SPEC](docs/geometry-where-when-what/SPEC.md) | [APART](docs/geometry-where-when-what/derive/DERIVE-APART.md) (done); [OVERLAP](docs/geometry-where-when-what/derive/DERIVE-OVERLAP.md) (checked and fixed); [WWW](docs/geometry-where-when-what/derive/DERIVE-WWW.md) (checked and fixed) | 2 |
| **How the weak nuclear force flows naturally from the overlap in the internal dimensions. T…** (`force-weak-overlap`) |  | [SPEC](docs/force-weak-overlap/SPEC.md) |  |  |
| **How the strong nuclear force flows naturally from the overlap in the internal dimensions.…** (`force-strong-overlap`) |  | [SPEC](docs/force-strong-overlap/SPEC.md) |  |  |
| **A force-carrying geometric excitation. To be rebuilt in the new form. (An earlier page: o…** (`force-carrying-excitation`) | yes | [SPEC](docs/force-carrying-excitation/SPEC.md) |  |  |

## Part III: Internal spaces: the "what" in a where, when, what Geometry

| Document | Published | SPEC | Derivations | Checks |
|---|---|---|---|---|
| **What is matter? "Matter" is not one thing: it is a set of attributes lumped together unde…** (`what-is-matter`) |  |  |  |  |
| **How attributes can be explained by standing waves. To be written.** (`attr-standing-waves`) |  | [SPEC](docs/attr-standing-waves/SPEC.md) |  | 1 |
| **How a particle can be described completely by standing waves. To be written.** (`particle-standing-waves`) |  | [SPEC](docs/particle-standing-waves/SPEC.md) |  |  |
| **The fundamental attributes of quarks. To be written.** (`quark-attributes`) |  | [SPEC](docs/quark-attributes/SPEC.md) |  |  |
| **The electric charge space (K_Q). To be written.** (`space-charge`) |  | [SPEC](docs/space-charge/SPEC.md) |  |  |
| **The unit of electric charge. To be rebuilt in the new form. (An earlier page: on the rela…** (`unit-electric-charge`) | yes | [SPEC](docs/unit-electric-charge/SPEC.md) |  |  |
| **The spin space (K_S). To be written.** (`space-spin`) |  | [SPEC](docs/space-spin/SPEC.md) |  | 3 |
| **The colour space (K_C). To be written.** (`space-colour`) |  | [SPEC](docs/space-colour/SPEC.md) | [COLOUR-C6](docs/space-colour/derive/DERIVE-COLOUR-C6.md) (?); [COLOUR-OC-COMPUTE](docs/space-colour/derive/DERIVE-COLOUR-OC-COMPUTE.md) (checked and fixed) | 1 |
| **The flavour space (K_F). To be written.** (`space-flavour`) |  | [SPEC](docs/space-flavour/SPEC.md) |  |  |
| **The inertia space (K_I). To be written.** (`space-inertia`) |  | [SPEC](docs/space-inertia/SPEC.md) | [INERTIA-A1](docs/space-inertia/derive/DERIVE-INERTIA-A1.md) (done) | 1 |
| **The gravitational-coupling space (K_G). To be written.** (`space-gravitational-coupling`) |  | [SPEC](docs/space-gravitational-coupling/SPEC.md) |  |  |
| **The charge-coupling space (K_E). To be written.** (`space-charge-coupling`) |  | [SPEC](docs/space-charge-coupling/SPEC.md) | [RECEIVER-ROWS](docs/space-charge-coupling/derive/DERIVE-RECEIVER-ROWS.md) (checked and fixed); [REGISTERED-SECTOR](docs/space-charge-coupling/derive/DERIVE-REGISTERED-SECTOR.md) (checked and fixed) |  |
| **Exclusion and the complete state of two electrons. To be rebuilt in the new form. (An ear…** (`attr-exclusion`) | yes | [SPEC](docs/attr-exclusion/SPEC.md) | [EXC-THIRD-CENTRE](docs/attr-exclusion/derive/DERIVE-EXC-THIRD-CENTRE.md) (checked and fixed) | 1 |
| **Handedness in the weak interaction. To be rebuilt in the new form. (An earlier page: on t…** (`attr-handedness`) | yes | [SPEC](docs/attr-handedness/SPEC.md) | [HAND-C4](docs/attr-handedness/derive/DERIVE-HAND-C4.md) (?); [MIRROR-LIFT](docs/attr-handedness/derive/DERIVE-MIRROR-LIFT.md) (checked and fixed) | 1 |
| **Magnetism: what turns when a spinning charge passes moving charges. To be rebuilt in the…** (`attr-magnetism`) | yes | [SPEC](docs/attr-magnetism/SPEC.md) | [FORM-KEPT](docs/attr-magnetism/derive/DERIVE-FORM-KEPT.md) (checked and fixed); [GYRO-TURN](docs/attr-magnetism/derive/DERIVE-GYRO-TURN.md) (checked and fixed); [ORBITAL-SLOPE](docs/attr-magnetism/derive/DERIVE-ORBITAL-SLOPE.md) (checked and fixed); [REST-AXES](docs/attr-magnetism/derive/DERIVE-REST-AXES.md) (checked and fixed); [TURNING-BODY](docs/attr-magnetism/derive/DERIVE-TURNING-BODY.md) (done) | 4 |
| **Mixing, oscillation, and the difference between a reaction and its mirror-reversed partne…** (`attr-mixing`) | yes | [SPEC](docs/attr-mixing/SPEC.md) |  |  |
| **What tells a particle from its antiparticle: baryon number, isospin and signed flavour. T…** (`attr-antiparticle`) | yes | [SPEC](docs/attr-antiparticle/SPEC.md) |  |  |
| **What the amount of energy of a particle is made of: its attributes, with the photon as th…** (`attr-amount-of-energy`) | yes | [SPEC](docs/attr-amount-of-energy/SPEC.md) | [ENERGY-C3](docs/attr-amount-of-energy/derive/DERIVE-ENERGY-C3.md) (done); [NONNEG-STORES](docs/attr-amount-of-energy/derive/DERIVE-NONNEG-STORES.md) (unchecked) | 3 |

## Part IV: The three objects: Geometry, Granularity and Collapse

| Document | Published | SPEC | Derivations | Checks |
|---|---|---|---|---|
| **The framework: which object owns what, and how they work together. To be written.** (`objects-framework`) |  | [SPEC](docs/objects-framework/SPEC.md) | [B1A-OVERLAP-REGISTERED](docs/objects-framework/derive/DERIVE-B1A-OVERLAP-REGISTERED.md) (done); [SHARED-TICK-2](docs/objects-framework/derive/DERIVE-SHARED-TICK-2.md) (checked and fixed); [SHARED-TICK](docs/objects-framework/derive/DERIVE-SHARED-TICK.md) (unchecked); [SR-AT-PLACE](docs/objects-framework/derive/DERIVE-SR-AT-PLACE.md) (see file); [T](docs/objects-framework/derive/DERIVE-T.md) (unchecked); [TICK-LENGTH](docs/objects-framework/derive/DERIVE-TICK-LENGTH.md) (checked and fixed) | 4 |
| **The complete Geometry. To be written.** (`object-geometry`) |  | [SPEC](docs/object-geometry/SPEC.md) | [B12-FORMS](docs/object-geometry/derive/DERIVE-B12-FORMS.md) (unchecked) | 1 |
| **The complete Granularity. To be written.** (`object-granularity`) |  | [SPEC](docs/object-granularity/SPEC.md) | [B1B-AXIOM-DOMAIN](docs/object-granularity/derive/DERIVE-B1B-AXIOM-DOMAIN.md) (done); [EPSILON-FLOOR](docs/object-granularity/derive/DERIVE-EPSILON-FLOOR.md) (done); [FOUR-DISTANCE](docs/object-granularity/derive/DERIVE-FOUR-DISTANCE.md) (checked and fixed); [GRAIN-PREMISE](docs/object-granularity/derive/DERIVE-GRAIN-PREMISE.md) (done); [ISPEED](docs/object-granularity/derive/DERIVE-ISPEED.md) (done); [OPT](docs/object-granularity/derive/DERIVE-OPT.md) (see file); [STEP-OBS](docs/object-granularity/derive/DERIVE-STEP-OBS.md) (unchecked); [TICK](docs/object-granularity/derive/DERIVE-TICK.md) (done); [WINDOW-T](docs/object-granularity/derive/DERIVE-WINDOW-T.md) (checked and fixed) | 8 |
| **The complete Collapse. To be written.** (`object-collapse`) |  | [SPEC](docs/object-collapse/SPEC.md) | [ATTACH](docs/object-collapse/derive/DERIVE-ATTACH.md) (checked and fixed); [C2-FDR](docs/object-collapse/derive/DERIVE-C2-FDR.md) (done); [C2](docs/object-collapse/derive/DERIVE-C2.md) (done); [KEPT-READINGS](docs/object-collapse/derive/DERIVE-KEPT-READINGS.md) (done); [S-PREMISES](docs/object-collapse/derive/DERIVE-S-PREMISES.md) (checked and fixed); [SHIFT-OVERLAP](docs/object-collapse/derive/DERIVE-SHIFT-OVERLAP.md) (checked and fixed); [STEP-EVERY-WAVE](docs/object-collapse/derive/DERIVE-STEP-EVERY-WAVE.md) (checked and fixed) | 7 |
| **The odds of the Collapse, from a particle taking all possible paths: when Granularity rem…** (`collapse-odds-paths`) |  | [SPEC](docs/collapse-odds-paths/SPEC.md) |  |  |
| **Decay. The Collapse happens over every internal space, through the permissible outcomes t…** (`collapse-decay`) | yes | [SPEC](docs/collapse-decay/SPEC.md) | [OUTGOING-WHOLES](docs/collapse-decay/derive/DERIVE-OUTGOING-WHOLES.md) (done) | 2 |
| **Fusion. Fusion can happen during a collision, when the internal dimensions of two particl…** (`collapse-fusion`) |  | [SPEC](docs/collapse-fusion/SPEC.md) | [FUSION-A1](docs/collapse-fusion/derive/DERIVE-FUSION-A1.md) (done) | 2 |
| **Velocity. Velocity is encoded when the Collapse happens over every space and time inside…** (`collapse-velocity`) |  | [SPEC](docs/collapse-velocity/SPEC.md) |  |  |
| **The minimum collapse step in an accessible region. To be rebuilt in the new form. (An ear…** (`collapse-minimum-step`) | yes | [SPEC](docs/collapse-minimum-step/SPEC.md) | [GC](docs/collapse-minimum-step/derive/DERIVE-GC.md) (unchecked); [SHARE-M](docs/collapse-minimum-step/derive/DERIVE-SHARE-M.md) (done) | 2 |
| **The grain. The universe is granular, and the mathematics breaks if it is done over a cont…** (`granularity-the-grain`) |  | [SPEC](docs/granularity-the-grain/SPEC.md) | [STEP-TIME](docs/granularity-the-grain/derive/DERIVE-STEP-TIME.md) (checked and fixed) |  |
| **How the Geometry obeys the constraints from baryon numbers. To be rebuilt in the new form…** (`geometry-baryon-constraints`) | yes | [SPEC](docs/geometry-baryon-constraints/SPEC.md) |  |  |
| **The fundamental units of distance and velocity. To be rebuilt in the new form. (An earlie…** (`units-distance-velocity`) | yes | [SPEC](docs/units-distance-velocity/SPEC.md) | [UNITS-A2](docs/units-distance-velocity/derive/DERIVE-UNITS-A2.md) (done) | 1 |
| **Granularity and relativity. How relativity extends to Granularity: the smallest step is e…** (`relativity-granularity`) |  | [SPEC](docs/relativity-granularity/SPEC.md) |  |  |
| **The Collapse and relativity. How relativity extends to the Collapse: a collapse is one ev…** (`relativity-collapse`) |  | [SPEC](docs/relativity-collapse/SPEC.md) |  |  |
| **The grain and relativity. The grain is a least distance in space and time together, not i…** (`relativity-grain`) |  | [SPEC](docs/relativity-grain/SPEC.md) |  |  |
| **What exists and what can be observed. The Collapse and Granularity act on what exists at…** (`exists-and-observed`) |  |  |  |  |

## Part V: Full unification of general relativity and the quantum forces

| Document | Published | SPEC | Derivations | Checks |
|---|---|---|---|---|
| **The complete quantum theory of gravity. To be written.** (`unify-gravity`) |  | [SPEC](docs/unify-gravity/SPEC.md) |  |  |
| **The complete quantum theory of electrostatics. To be written.** (`unify-electrostatics`) |  | [SPEC](docs/unify-electrostatics/SPEC.md) |  |  |
| **The complete quantum theory of the strong nuclear force. To be written.** (`unify-strong`) |  | [SPEC](docs/unify-strong/SPEC.md) |  |  |
| **The complete quantum theory of the weak nuclear force. To be written.** (`unify-weak`) |  | [SPEC](docs/unify-weak/SPEC.md) |  |  |

## Part VI: Particle reconstruction: quarks

| Document | Published | SPEC | Derivations | Checks |
|---|---|---|---|---|
| **An overview of how we build a particle. To be written.** (`build-particle-overview`) |  | [SPEC](docs/build-particle-overview/SPEC.md) |  | 1 |
| **The up quark. To be written.** (`quark-up`) |  | [SPEC](docs/quark-up/SPEC.md) |  | 1 |
| **The down quark. To be written.** (`quark-down`) |  | [SPEC](docs/quark-down/SPEC.md) | [ROUTE-B-COUNTER](docs/quark-down/derive/DERIVE-ROUTE-B-COUNTER.md) (checked and fixed) |  |
| **The strange quark. To be written.** (`quark-strange`) |  | [SPEC](docs/quark-strange/SPEC.md) |  |  |
| **The charm quark. To be written.** (`quark-charm`) |  | [SPEC](docs/quark-charm/SPEC.md) |  |  |
| **The bottom quark. To be written.** (`quark-bottom`) |  | [SPEC](docs/quark-bottom/SPEC.md) |  |  |
| **The top quark. To be written.** (`quark-top`) |  | [SPEC](docs/quark-top/SPEC.md) |  |  |

## Part VII: Particle reconstruction: the Standard Model

| Document | Published | SPEC | Derivations | Checks |
|---|---|---|---|---|
| **The pattern we observed in each space. To be written.** (`pattern-overview`) |  | [SPEC](docs/pattern-overview/SPEC.md) |  |  |
| **The pattern in the electric charge space (K_Q). To be written.** (`pattern-charge`) |  | [SPEC](docs/pattern-charge/SPEC.md) |  | 1 |
| **The pattern in the spin space (K_S). To be written.** (`pattern-spin`) |  | [SPEC](docs/pattern-spin/SPEC.md) |  |  |
| **The pattern in the colour space (K_C). To be written.** (`pattern-colour`) |  | [SPEC](docs/pattern-colour/SPEC.md) |  | 1 |
| **The pattern in the flavour space (K_F). To be written.** (`pattern-flavour`) |  | [SPEC](docs/pattern-flavour/SPEC.md) |  |  |
| **The pattern in the inertia space (K_I). To be written.** (`pattern-inertia`) |  | [SPEC](docs/pattern-inertia/SPEC.md) |  |  |
| **The pattern in the gravitational-coupling space (K_G). To be written.** (`pattern-gravitational-coupling`) |  | [SPEC](docs/pattern-gravitational-coupling/SPEC.md) |  |  |
| **The pattern in the charge-coupling space (K_E). To be written.** (`pattern-charge-coupling`) |  | [SPEC](docs/pattern-charge-coupling/SPEC.md) |  |  |
| **The electron. To be written.** (`particle-electron`) |  | [SPEC](docs/particle-electron/SPEC.md) |  |  |
| **The photon. To be written.** (`particle-photon`) |  | [SPEC](docs/particle-photon/SPEC.md) |  |  |
| **The muon. To be written.** (`particle-muon`) |  | [SPEC](docs/particle-muon/SPEC.md) |  |  |
| **The tau. To be written.** (`particle-tau`) |  | [SPEC](docs/particle-tau/SPEC.md) |  |  |
| **The electron neutrino. To be written.** (`particle-electron-neutrino`) |  | [SPEC](docs/particle-electron-neutrino/SPEC.md) |  |  |
| **The muon neutrino. To be written.** (`particle-muon-neutrino`) |  | [SPEC](docs/particle-muon-neutrino/SPEC.md) |  |  |
| **The tau neutrino. To be written.** (`particle-tau-neutrino`) |  | [SPEC](docs/particle-tau-neutrino/SPEC.md) |  |  |
| **The gluon. To be written.** (`particle-gluon`) |  | [SPEC](docs/particle-gluon/SPEC.md) |  |  |
| **The W boson. To be written.** (`particle-w`) |  | [SPEC](docs/particle-w/SPEC.md) |  |  |
| **The Z boson. To be written.** (`particle-z`) |  | [SPEC](docs/particle-z/SPEC.md) |  |  |
| **The Higgs boson. To be written.** (`particle-higgs`) |  | [SPEC](docs/particle-higgs/SPEC.md) |  |  |

## Part VIII: Particle reconstruction: beyond the Standard Model

| Document | Published | SPEC | Derivations | Checks |
|---|---|---|---|---|
| **The pattern, and how it explains the particles we have observed. To be written.** (`bsm-pattern`) |  | [SPEC](docs/bsm-pattern/SPEC.md) |  |  |
| **New particles: the constraints we can apply to possible new particles. To be written.** (`bsm-new-particles`) |  | [SPEC](docs/bsm-new-particles/SPEC.md) |  |  |

## Part IX: Cosmology

| Document | Published | SPEC | Derivations | Checks |
|---|---|---|---|---|
| **The list of documents is to be decided.** (`cosmology-list`) |  | [SPEC](docs/cosmology-list/SPEC.md) | [TH-AND-SMALL](docs/cosmology-list/derive/DERIVE-TH-AND-SMALL.md) (done) | 1 |

## Part XI: Library functions and reference

| Document | Published | SPEC | Derivations | Checks |
|---|---|---|---|---|
| **The axioms. The premises every document starts from, each with its mathematics: the axiom…** (`lib-axioms`) | yes | [SPEC](docs/lib-axioms/SPEC.md) |  |  |
| **The functions. Each quantity the documents compute, defined once, with the general proof…** (`lib-functions`) | yes | [SPEC](docs/lib-functions/SPEC.md) |  |  |
| **The anchors. The observations that fix each constant of the Geometry, Granularity and the…** (`lib-anchors`) |  | [SPEC](docs/lib-anchors/SPEC.md) |  |  |
| **The requirements of the proofs. What every proof must meet before it is cited: the requir…** (`lib-requirements`) | yes | [SPEC](docs/lib-requirements/SPEC.md) |  |  |
| **The Lean proofs. The machine-checked proofs the documents cite: the lean-proofs repositor…** (`lib-lean`) |  | [SPEC](docs/lib-lean/SPEC.md) |  |  |
| **The physics proofs. A short proof in physics beside each Lean proof: the physics-proofs r…** (`lib-physics-proofs`) |  | [SPEC](docs/lib-physics-proofs/SPEC.md) |  |  |
| **The prompts. The instructions given to the AI assistants that wrote, checked and reviewed…** (`lib-prompts`) |  | [SPEC](docs/lib-prompts/SPEC.md) |  |  |

## Working folders that are not index entries

| Folder | SPEC | Derivations | Checks |
|---|---|---|---|
| `collapse-domain` |  |  | 1 |
| `cosmo-closure` |  |  | 2 |
| `cosmo-earliest-registered` | [SPEC](docs/cosmo-earliest-registered/SPEC.md) |  |  |
| `cosmo-registered-edge` | [SPEC](docs/cosmo-registered-edge/SPEC.md) |  |  |
| `cosmo-shift` | [SPEC](docs/cosmo-shift/SPEC.md) |  |  |
| `cosmo-unregistered-amounts` | [SPEC](docs/cosmo-unregistered-amounts/SPEC.md) |  |  |
| `general-batch-1` |  |  | 1 |
| `general-batch-2` |  |  | 1 |
| `general-batch-3` |  |  | 1 |
| `general-batch-4` |  |  | 1 |
| `momentum` | [SPEC](docs/momentum/SPEC.md) |  | 1 |
| `overlap-edge` |  |  | 1 |
| `past-zero` |  |  | 7 |
