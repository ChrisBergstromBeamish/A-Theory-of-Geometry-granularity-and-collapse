What this folder is: the programs that build and check the working page space-inertia.html ("The inertia space (K_I)"). Adapted on 6 December 2026 (BUILD-space-inertia) from collapse-velocity's copy of GR-Dec 3\doc3\tools; neither is changed. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ into ..\space-inertia.html; reads every cited Lean declaration from its own file (the local clones of the public repositories lean-proofs and particle-reconstruction-lean-proofs, the patterns root, or a working copy in the index repository) and copies its statement into Appendix C; checks that each particle-reconstruction statement is the same as the patterns root's; writes Section 5's tables; draws pictures 2, 3 (first frame) and 4; fills the placeholders ({{L:}}, {{LS:}}, {{S:}}, {{C:}}, {{T:}}, {{D6:}}, {{R:path#anchor|}}). A name it cannot resolve stops the build.
check.py: the page's checks (Lean links against the public clones, working-copy links, placeholders, ids and links, E1 to E5, word counts, hypotheses tables in 3.1 to 3.11, message numbers, the words of the brief; the author's approved prose of Section 1 reported apart); output ..\reviews\CHECKS_check.txt; PROBLEMS must be 0.
check_quotes.py: the author's quotations against his two archives; his approved prose against the published summary page; output ..\reviews\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\.
make_open_proofs.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json from the rows written in it.
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The pictures draw chosen cases and carry nothing. Picture 1 is the published summary's drawing; pictures 2 and 3 are rebuilt from it; pictures 4 and 5 are new.

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py, check_L.py; their outputs are in ..\reviews\CHECKS_*.

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
