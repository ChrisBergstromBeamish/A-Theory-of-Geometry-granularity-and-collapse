docs/attr-handedness/tools

What this folder is: the programs that build and check the working page attr-handedness.html ("Handedness in the weak interaction"). Adapted on 6 December 2026 (BUILD-attr-handedness) from attr-standing-waves' copy, itself from collapse-velocity's, force-gravity-overlap's and GR-Dec 3\doc3\tools; none of them is changed. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ into ..\attr-handedness.html; reads every cited Lean declaration from its own file (the local clones of the public repositories lean-proofs and particle-reconstruction-lean-proofs; the patterns root; working copies in the index repository: the draft of the general cards docs\general-batch-3\codex_draft\GeneralBatch3.lean, the proof of frozen row 50 in ..\reviews\PROVE-ROW-50_work\lean_copy\, the C4 check's C4Proofs.lean, collapse-decay's draft; or a check's local scratch, LEAN\patterns_codex2, printed as code and never linked) and copies its statement into Appendix C; writes Section 5's table; fills the placeholders ({{L:}}, {{LS:}}, {{S:}}, {{C:}}, {{D6:}}, {{R:}}). A name it cannot resolve stops the build. Added here: the ":=" of a "let" inside a statement does not cut the statement.
check.py: the page's checks (Lean links against the public clones, working-copy links, placeholders, ids and links, E1 to E4, word counts, hypotheses tables in 3.1 to 3.8, message numbers, the words of the brief); output ..\reviews\CHECKS_check.txt; PROBLEMS must be 0.
check_quotes.py: the author's quotations against his two archives, and the quotations of files against their files; output ..\reviews\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\.
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The pictures are written by hand in ..\parts\fig_p1.html to fig_p5.html; each draws a sketch and carries nothing. Figure 2 is animated with CSS and holds still where the reader asks for less motion.

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py, check_L.py; their outputs are in ..\reviews\CHECKS_*.txt (CHECKS_L.md).

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
