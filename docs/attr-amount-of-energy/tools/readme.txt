docs/attr-amount-of-energy/tools

What this folder is: the programs that build and check the working page attr-amount-of-energy.html ("What the amount of energy of a particle is made of: its attributes, with the photon as the example"). Adapted on 6 December 2026 (BUILD-attr-amount-of-energy) from space-inertia's copy, itself from collapse-velocity's copy of GR-Dec 3\doc3\tools; none of them is changed. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ into ..\attr-amount-of-energy.html; reads every cited Lean declaration from its own file (the local clones of the public repositories lean-proofs and particle-reconstruction-lean-proofs, the patterns root, or a working copy in the index repository) and copies its statement into Appendix C; checks that every cited statement of particle-reconstruction-lean-proofs is the same as the patterns root's; writes Section 5's tables; fills the placeholders ({{L:}}, {{LS:}}, {{S:}}, {{C:}}, {{T:}}, {{D6:}}, {{R:}}). A name it cannot resolve stops the build.
check.py: the page's checks (Lean links against the public clones, working-copy links, placeholders, ids and links, E1 to E3, word counts, hypotheses tables in 3.1 to 3.9, message numbers, the words of the brief; the author's approved prose, his words and the objectors' words are set apart and counted); output ..\reviews\CHECKS_check.txt; PROBLEMS must be 0.
check_quotes.py: the author's quotations against his two archives, the quotations of files against their files, and the approved table cell by cell against ATTRIBUTES_BY_SPACE_v0.1.md; output ..\reviews\CHECKS_quotes.txt.
make_open_proofs.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json from the rows written in it.
render.py: screenshots in light and dark with headless Edge into ..\renders\.
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The pictures are written by hand in ..\parts\fig_p1.html to fig_p5.html; each draws a chosen case and carries nothing. Picture 2 is animated by CSS, and still under reduced motion.

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py, check_L.py; their outputs are in ..\reviews\CHECKS_*.txt (CHECKS_L.md).

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
