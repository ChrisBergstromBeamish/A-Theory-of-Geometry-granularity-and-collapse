docs/pattern-gravitational-coupling/tools

What this folder is: the programs that build and check the working page pattern-gravitational-coupling.html ("The Pattern in the Gravitational-Coupling Space (K_G)"). Adapted on 6 December 2026 (BUILD-pattern-gravitational-coupling) from docs\space-gravitational-coupling\tools, itself adapted from docs\force-gravity-overlap\tools and GR-Dec 3\doc3\tools; none of them is changed. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ into ..\pattern-gravitational-coupling.html; reads every cited Lean declaration at its public release tag (particle-reconstruction-lean-proofs v1.2.0; lean-proofs gr-site-v2.26.0, folder general-relativity) with git show, read only, or from the patterns root for a statement that is not public, and copies its statement into Appendix C; carries the author's approved prose of the published page III-pat-gc (Patterns.html in the published clone, read only) word for word, with its inline mathematics set in Unicode and the flags of 7.5; reads the list of 34 comparisons from Gravity.lean at its tag and computes every z exactly (Figure A, the table of 7.2, and comparisons_exact.json beside this file, unrounded). A name or marker it cannot resolve stops the build.
check.py: the page's checks (Lean links at release tags, index-repository links, placeholders, ids and links, E1 to E4, word counts, the word orthogonal, hypotheses tables in 3.1 to 3.10, message numbers, the words of the brief, and every carried block word for word against the published page); output ..\reviews\CHECKS_check.txt; PROBLEMS must be 0.
check_quotes.py: the author's quotations against his two archives, and the quotations of files against their files; output ..\reviews\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\.
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).
comparisons_exact.json: written by build.py; the 34 comparisons with x, r, the width, z exactly and z in double precision.

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py, check_L.py; their outputs are in ..\reviews\CHECKS_*.

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
