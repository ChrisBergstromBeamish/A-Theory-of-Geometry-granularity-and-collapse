docs/attr-magnetism/tools

What this folder is: the programs that build and check the working page attr-magnetism.html ("Magnetism: what turns when a spinning charge passes moving charges"). Adapted on 6 December 2026 (BUILD-attr-magnetism) from attr-standing-waves' copy, itself from collapse-velocity's copy, from force-gravity-overlap's copy of GR-Dec 3\doc3\tools; none of them is changed. Each is run as python -I -B -X utf8 <program> from this folder.

make_figs.py: writes the five pictures into ..\parts\fig_p1.html to fig_p5.html (figure 1 animated, still where reduced motion is asked). Each draws a chosen case and carries nothing.
build.py: joins ..\parts\ into ..\attr-magnetism.html; reads every cited Lean declaration from its own file (the local clones of the public repositories lean-proofs and particle-reconstruction-lean-proofs, the patterns root, or the drafts in the index repository: docs\attr-magnetism\codex_draft\AttrMagnetism.lean of 5 December 2026 and docs\attr-standing-waves\codex_draft\AttrStandingWaves.lean of 4 December 2026) and copies its statement into Appendix C (a statement that holds a let is copied to the := that opens its proof); compares each cited statement of particle-reconstruction-lean-proofs with the patterns root's (a moved line is reported, not fatal); writes Section 5's table; fills the placeholders ({{L:}}, {{LS:}}, {{S:}}, {{C:}}, {{R:}}). A name it cannot resolve stops the build.
check.py: the page's checks (Lean links against the public clones, working-copy links, placeholders, ids and links, E1 to E4, word counts, hypotheses tables in 3.1 to 3.9, message numbers, the words of the brief); output ..\reviews\CHECKS_check.txt; PROBLEMS must be 0.
check_quotes.py: the author's quotations against his two archives and the quotations of files against their files; output ..\reviews\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\.
make_open_proofs.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json.
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py, check_L.py; their outputs are in ..\reviews\CHECKS_*.txt (CHECKS_L.md).

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
