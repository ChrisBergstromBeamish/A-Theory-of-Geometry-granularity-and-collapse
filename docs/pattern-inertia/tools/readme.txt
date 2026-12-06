What this folder is: the programs that build and check the working page pattern-inertia.html ("The pattern in the inertia space (K_I)"). Adapted on 6 December 2026 (BUILD-pattern-inertia) from space-inertia's copy of GR-Dec 3\doc3\tools; neither is changed. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ into ..\pattern-inertia.html; reads every cited Lean declaration from its own file (the local clone of the public repository particle-reconstruction-lean-proofs, the patterns root, or a working copy in the index repository) and copies its statement into Appendix C; checks that each public statement is the same as the patterns root's; writes Section 5's tables; draws pictures 1 to 3 (picture 1 from the census report reconcile_ed3.json, checking the counts the page prints); fills the placeholders. A name it cannot resolve stops the build.
check.py: the page's checks (Lean links, working-copy links with their anchors, placeholders, ids and links, E1 to E5, hypotheses tables in 3.1 to 3.12, message numbers, the words of the brief; the approved prose and the published words of the L list reported apart); output ..\reviews\CHECKS_check.txt; PROBLEMS must be 0.
check_quotes.py: the author's quotations against his two archives; the approved prose (class "approved"; cells of class "aq" whole) against the published page's Markdown source, with every formula masked to one mark on both sides (formulas are compared by eye, not by the program); file quotations; output ..\reviews\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\.
make_open_proofs.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json from the rows written in it.
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The pictures draw the census and the printed comparisons and carry nothing.

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py, check_L.py; their outputs are in ..\reviews\CHECKS_*.

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
