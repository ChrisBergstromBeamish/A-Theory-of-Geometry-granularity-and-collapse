docs/granularity-the-grain/tools

What this folder is: the programs that build and check the working page granularity-the-grain.html ("The Grain"). Adapted on 6 December 2026 (BUILD-granularity-the-grain) from docs\force-gravity-overlap\tools, itself from GR-Dec 3\doc3\tools; neither model is changed. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ into ..\granularity-the-grain.html; reads every cited Lean declaration from its own file (the local clone of the public lean-proofs repository, the local clone of particle-reconstruction-lean-proofs at its tag v1.2.0, the patterns root, or a working copy in the index repository) and copies its statement into Appendix C; writes Section 5's tables; fills the placeholders ({{L:}}, {{LS:}}, {{S:}}, {{C:}}, {{T:}}, {{R:}}). A name it cannot resolve stops the build. The pictures are hand-written SVG in ..\parts\fig_p1.html to fig_p3.html (no generator).
check.py: the page's checks (Lean links against the two public clones, working-copy links, placeholders, ids and links, E1 to E4, word counts, hypotheses tables in 3.1 to 3.9, message numbers, the words of the brief); output ..\reviews\CHECKS_check.txt; PROBLEMS must be 0.
check_quotes.py: the author's quotations against his two archives (his words of 17 October 2026 against the object file that holds them), and the quotations of files against their files (the derivation's section 10, item by item); output ..\reviews\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\.
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py, check_L.py; their outputs are in ..\reviews\CHECKS_*.txt.

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
