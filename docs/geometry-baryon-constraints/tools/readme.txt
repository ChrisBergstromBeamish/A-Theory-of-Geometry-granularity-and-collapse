docs/geometry-baryon-constraints/tools

What this folder is: the programs that build and check the working page geometry-baryon-constraints.html ("How the Geometry obeys the constraints from baryon numbers"). Adapted on 6 December 2026 (BUILD-geometry-baryon-constraints) from quark-attributes' copy, itself from force-gravity-overlap's copy of GR-Dec 3\doc3\tools; no source is changed. Each is run as python -I -B -X utf8 <program> from this folder.

make_figs.py: writes ..\parts\fig_p1.html (Picture 1) from the roster's data block in the local clone of the public repository particle-reconstruction-lean-proofs (tag v1.2.0); every coordinate an exact integer.
build.py: joins ..\parts\ into ..\geometry-baryon-constraints.html; reads every cited Lean declaration from its own file (the public clone, the patterns root, or the index repository's working copies under docs\<id>\codex_draft\) and copies its statement into Appendix C; checks that the public statements are the same in the patterns root; writes Section 5's table; fills the placeholders ({{L:}}, {{LS:}}, {{S:}}, {{C:}}, {{R:}}). A name it cannot resolve stops the build.
check.py: the page's checks (Lean links against the public clone, working-copy links, placeholders, ids and links, E1 to E4, word counts, hypotheses tables in 3.1 to 3.11, message numbers, the words of the brief; the author's quoted words, the objectors' words and Appendix C are set apart and counted); output ..\reviews\CHECKS_check.txt; PROBLEMS must be 0.
check_quotes.py: the author's quotations against his two archives, and the quotations of files against their files; output ..\reviews\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\.
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

Pictures 2 to 5 are written by hand in ..\parts\fig_p2.html to fig_p5.html; Picture 6 is the table in E3. Each draws a chosen case and carries nothing.

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py; their outputs are in ..\reviews\CHECKS_*.txt.

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
