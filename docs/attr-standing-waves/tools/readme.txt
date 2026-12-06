docs/attr-standing-waves/tools

What this folder is: the programs that build and check the working page attr-standing-waves.html ("How attributes can be explained by standing waves"). Adapted on 6 December 2026 (BUILD-attr-standing-waves) from collapse-velocity's copy, itself from force-gravity-overlap's copy of GR-Dec 3\doc3\tools; none of them is changed. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ into ..\attr-standing-waves.html; reads every cited Lean declaration from its own file (the local clones of the public repositories lean-proofs and particle-reconstruction-lean-proofs, the patterns root, or the draft of 4 December 2026 in ..\codex_draft\) and copies its statement into Appendix C; checks that every cited statement of particle-reconstruction-lean-proofs is the same, at the same line, as the patterns root's (TripsWholeTurn.lean differs only in docstrings since 2 December 2026, and the build says so); writes Section 5's table; fills the placeholders ({{L:}}, {{LS:}}, {{S:}}, {{C:}}, {{D6:}}, {{R:}}). A name it cannot resolve stops the build.
check.py: the page's checks (Lean links against the public clones, working-copy links, placeholders, ids and links, E1 to E3, word counts, hypotheses tables in 3.1 to 3.8, message numbers, the words of the brief; the author's approved prose, his words and quotations of files are set apart and counted); output ..\reviews\CHECKS_check.txt; PROBLEMS must be 0.
check_quotes.py: the author's quotations against his two archives, the quotations of files against their files, and the approved table row by row against ATTRIBUTES_BY_SPACE_v0.1.md; output ..\reviews\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\.
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The pictures are written by hand in ..\parts\fig_p1.html to fig_p5.html; each draws a chosen case and carries nothing.

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py, check_L.py; their outputs are in ..\reviews\CHECKS_*.txt (CHECKS_L.md).

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
