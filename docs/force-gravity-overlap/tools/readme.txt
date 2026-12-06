docs/force-gravity-overlap/tools

What this folder is: the programs that build and check the working page force-gravity-overlap.html ("How Gravity Flows Naturally From the Overlap"). Adapted on 6 December 2026 from GR-Dec 3\doc3\tools (BUILD-force-gravity-overlap); doc3 is not changed. Each is run as python -I -B -X utf8 <program> from this folder.

make_figs.py: writes the four pictures, ..\parts\fig_p1.html to fig_p4.html. Each draws a chosen case and carries nothing; the centres of the odds it draws are computed exactly from the shares and factors drawn.
build.py: joins ..\parts\ into ..\force-gravity-overlap.html; reads every cited Lean declaration from its own file (the local clone of the public lean-proofs repository, the patterns root, or a working copy in the index repository) and copies its statement into Appendix C; writes Section 5's tables; fills the placeholders ({{L:}}, {{LS:}}, {{S:}}, {{C:}}, {{T:}}, {{D6:}}, {{D5:}}, {{R:}}). A name it cannot resolve stops the build.
check.py: the page's checks (Lean links against the public clone, working-copy links, placeholders, ids and links, E1 to E4, word counts, hypotheses tables, message numbers, the words of the brief); output ..\reviews\CHECKS_check.txt; PROBLEMS must be 0.
check_quotes.py: the author's quotations against his two archives, and the quotations of files against their files; output ..\reviews\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\.
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py, check_L.py; their outputs are in ..\reviews\CHECKS_*.txt.

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
