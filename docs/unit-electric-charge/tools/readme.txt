docs/unit-electric-charge/tools

What this folder is: the programs that build and check the page unit-electric-charge.html ("The unit of electric charge", first pass), written on 6 December 2026 (BUILD wave 4, a rebuild in the new form) from docs\space-charge\tools\ (itself from docs\force-electrostatic-overlap\tools\ and GR-Dec 3\doc3\tools\) and adapted. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ (p00_head to p13_tail) into ..\unit-electric-charge.html. Copies by program, so that nothing copied is retyped: the style block of the electric article v0.2 (the Lean root's wf\pages\electric\article\parts_v02\p01_style.html); Appendix C, the statements of this document's two cards in scratch (docs\general-batch-1\codex_draft\GeneralBatch1.lean, namespace Charge) and of the general statements of attr-standing-waves' draft that the page calls, each from the declaration line to the symbol that opens the proof. Fills the placeholders {{PUB:path:Name}} (a link to the public release v1.2.0 of particle-reconstruction-lean-proofs, at the declaration's line), {{ROOT:path:Name}} (a statement only in the Lean root: its file and line, marked not public) and {{TRL:path:Name}} (a draft in the index repository, path relative to this document's folder).
check.py: the checks (a) to (l) of the built page; prints PROBLEMS n; output also ..\reviews\BUILD-unit-electric-charge_work\CHECKS_check.txt.
render.py: screenshots in light and dark with headless Edge into ..\reviews\BUILD-unit-electric-charge_work\renders\.
make_open_proofs.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json.
pagetext.py: not a program; the visible text of a page with the elements around each character (copied unchanged from docs\space-charge\tools\).

The checks of GR-Dec 3\project\tools run on the built page: check_words.py, check_numbers.py, check_local_links.py, check_L.py (its first argument is the report it writes).

THE REQUIREMENTS OF THE PROOFS: every result is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). On this page L is the length of the electric line, L_Q, not Part I's L. Worked examples carry nothing and are expected only once the theory is complete. The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
