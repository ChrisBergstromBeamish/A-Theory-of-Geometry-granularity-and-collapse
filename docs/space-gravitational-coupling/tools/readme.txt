docs/space-gravitational-coupling/tools

What this folder is: the programs that build and check the working page space-gravitational-coupling.html ("The Gravitational-Coupling Space (K_G)"). Adapted on 6 December 2026 (BUILD-space-gravitational-coupling) from docs\force-gravity-overlap\tools, which was adapted from GR-Dec 3\doc3\tools; neither is changed. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ into ..\space-gravitational-coupling.html; reads every cited Lean declaration at its public release tag (particle-reconstruction-lean-proofs v1.2.0; lean-proofs gr-site-v2.26.0, folder general-relativity) with git show, read only, or from the patterns root for a statement that is not public; copies its statement into Appendix C; writes Section 5's tables; fills the placeholders ({{L:}}, {{LS:}}, {{S:}}, {{C:}}, {{T:}}, {{D6:}}, {{R:}}). A name it cannot resolve stops the build.
check.py: the page's checks (Lean links at release tags, index-repository links, placeholders, ids and links, E1 to E5, word counts, the word orthogonal, hypotheses tables in 3.1 to 3.12, message numbers, the words of the brief, and the approved summary carried word for word against the published page); output ..\reviews\CHECKS_check.txt; PROBLEMS must be 0.
check_quotes.py: the author's quotations against his two archives, and the quotations of files against their files; output ..\reviews\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\ (the three carried pictures draw from one script that needs all three, so they are looked at inside the block "s1").
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py, check_L.py; their outputs are in ..\reviews\CHECKS_*.txt.

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
