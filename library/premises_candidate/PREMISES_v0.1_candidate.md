# Model premises (candidate), version 0.1

18 December 2026. Made on the author's word (msg_2156: "yes" to the question "Shall I make a candidate premises file, the way the axioms have a candidate file, holding premise 2 in the four-part form, and have the register read it?"). Written by Claude (the lead) from the author's words. No axioms file is changed by this file.

A premise is carried by its formal file, never by its sentence (the author, msg_2152: "prose can never be load bearing. We need the formal math beneath each sentence in prose."). Each row names a premise in the author's words and points to its four parts: his words, the mathematics with the definitions Lean accepted, the observed lines, and what is model and not observed.

| No. | The premise, in the author's words | Its four parts |
|---|---|---|
| P1 | **The Geometry.** (msg_2142: "Let's start by providing the initial premises (the geometry, a particle takes all possible paths). I think that's it."; msg_2159: the site's 16, x, y, z, ct and 12 internal directions; the wording of A2 that the author approved on msg_2162, below) | The formal file `engine_no_textbook/trial1/premise_geometry/premise.json`: the mathematics under each sentence (`GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.6.md`), the definitions and proofs Lean accepted (`lean/GeometryPremise.lean`), the observed lines with their sources (two on whole electric charges; two on the splitting of a ray of atoms into two deflected deposits in a magnet; one on the laser frequencies at which fast lithium ions respond; no observation of colour has yet been read at its source), and what is model and not observed. The same note of the author's holds (msg_2149). |
| P2 | **A particle takes all possible paths.** (msg_2142: "Let's start by providing the initial premises (the geometry, a particle takes all possible paths). I think that's it.") | The formal file `engine_no_textbook/trial1/premise2/premise.json`: the mathematics under each sentence (`PREMISE_2_MATH_UNDER_EACH_SENTENCE_v0.9.md`), the definitions Lean accepted (`lean/AllPossiblePaths.lean`), the observed lines with their sources, and what is model and not observed, of which the author says (msg_2149): "We can make a note that this is not scientifally proven even if we have a clear lean proof chain." |
| P3 | **The collapse occurs, as finely as granularity allows, at all times. How it works is out of scope.** (axiom A5, as the axioms file has it; msg_966: "Agreed on the axioms."; the number P3 is this file's own running number, not the author's) | The formal file `engine_no_textbook/trial1/premise_collapse/premise.json`: the mathematics under each sentence (`COLLAPSE_MATH_UNDER_EACH_SENTENCE_v0.4.md`: the four clauses of A5 and 22 of the author's own sentences on the Collapse), the definitions Lean accepted for the four clauses of A5 (`lean/CollapsePremise.lean`), four observed lines with their sources, and what is model and not observed: first of all, that a registration at an instrument is a collapse. How the collapse works, and which outcome is drawn, are out of scope by the author's word (msg_955) and have no mathematics. The author's note for the model parts (msg_2149): "We can make a note that this is not scientifally proven even if we have a clear lean proof chain." |

## The wording of axiom A2 approved by the author on 18 December 2026

The author chose the Geometry of 16 arguments (msg_2159), called this wording good (msg_2160), forbade two phrases it then held (msg_2160), and approved it without those two attributes (msg_2162: "A2 is fine.  I really like it actually."). The axioms files are not changed; this paragraph is where the approved wording stands until the Geometry has its row in the table above.

"A2. What: the internal directions. Electric charge, spin and colour are carried by 12 internal directions: 1 for electric charge, 3 for spin and 8 for colour. Flavour and inertia have no coordinates of their own: flavour uses independent copies and their mixing, and inertia concerns the response of the whole."

## Reference: the three objects, fully numerically defined

Added 18 December 2026 on the author's word (msg_2166): "We need the fully numerically defined three objects as one individual file as a reference in Github. We should have pointers to this file at the end of axoims doc."

- **The one reference file:** [`library/THREE_OBJECTS_NUMERICALLY_DEFINED.md`](../THREE_OBJECTS_NUMERICALLY_DEFINED.md). The Geometry, Granularity and the Collapse, number by number: each number that is fixed, with its full value, its uncertainty, its unit, the observation that fixes it and the observation that tests it; and each number that is not yet fixed, with the observation that would fix it.
- **How the numbers are fixed, and where that work stands:** [`library/fixing/README.md`](../fixing/README.md).
- **The form of a premise, and the state of each:** [`README.md`](README.md) in this folder.
