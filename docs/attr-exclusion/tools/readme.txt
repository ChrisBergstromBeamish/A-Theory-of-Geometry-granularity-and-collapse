docs/attr-exclusion/tools

What this folder is: the programs that build and check the working page attr-exclusion.html ("Exclusion and the complete state of two electrons", rebuilt in the new form). Adapted on 6 December 2026 (BUILD-attr-exclusion) from attr-standing-waves's copy, itself from collapse-velocity's and force-gravity-overlap's copies of GR-Dec 3\doc3\tools; none of them is changed. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ into ..\attr-exclusion.html; reads every cited Lean declaration from its own file (the local clones of the public repositories lean-proofs and particle-reconstruction-lean-proofs, the patterns root, the draft of 5 December 2026 in ..\codex_draft\, or attr-standing-waves's draft for E5) and copies its statement into Appendix C; checks that every cited statement of particle-reconstruction-lean-proofs is the same, at the same line, as the patterns root's; writes Section 5's table; fills the placeholders ({{L:}}, {{LS:}}, {{S:}}, {{C:}}, {{R:}}). A name it cannot resolve stops the build.
check.py: the page's checks (Lean links against the public clones, working-copy links, placeholders, ids and links, E1 to E3, word counts, hypotheses tables in 3.1 to 3.9, message numbers, the words of the brief; the author's words and quotations of files are set apart and counted); output ..\reviews\CHECKS_check.txt; PROBLEMS must be 0. Two changes from the model: a public link's text is compared with the last part of a dotted declaration name (Mode.factor), and a private definition of the draft counts as declared.
check_quotes.py: the author's quotations against his two archives, and the quotations of files against their files; output ..\reviews\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\.
toy_recompute.py: the six toy calculations of 7.4 recomputed (exact arithmetic; 60 digits for the channel); output ..\reviews\TOY_RECOMPUTE.txt.
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The pictures are written by hand in ..\parts\fig_p1.html to fig_p4.html; each draws a chosen case and carries nothing.

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py, check_L.py; their outputs are in ..\reviews\CHECKS_*.txt (CHECKS_L.md).

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
