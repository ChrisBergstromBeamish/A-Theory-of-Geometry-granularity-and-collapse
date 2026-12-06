docs/unify-gravity/tools

What this folder is: the programs that build and check the working page unify-gravity.html ("The Complete Quantum Theory of Gravity"). Adapted on Sunday 6 December 2026 (BUILD-unify-gravity) from docs\object-collapse\tools, itself from GR-Dec 3\doc3\tools by way of docs\force-gravity-overlap\tools; none of those is changed. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ (in the order ORDER) into ..\unify-gravity.html; reads every cited Lean declaration from its own file (the public repositories at their tags with git show: lean-proofs at gr-site-v2.26.0, particle-reconstruction-lean-proofs at v1.2.0; a working copy in the index repository; the patterns root, local only) and copies its statement into Appendix C; writes Section 5's tables; fills the placeholders ({{L:}}, {{LS:}}, {{S:}}, {{C:}}, {{T:}}, {{R:}}, {{G:}}, <!--FIG name-->). A name it cannot resolve stops the build. Log: ..\reviews\BUILD-unify-gravity_work\build_log.txt.
check.py: the page's checks (public Lean links at their tags, working-copy links with their anchors, placeholders, ids and links, the entries E1 to E9, word counts, hypotheses tables in 3.1 to 3.11, message numbers, the words of the brief); output ..\reviews\CHECKS_check.txt; PROBLEMS must be 0.
check_quotes.py: the author's quotations against his two archives, and the page's quotations of files against their files (an HTML source read as its visible text); output ..\reviews\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\ (animations stopped in the copies, so each figure shows its final state).
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py, check_L.py; their outputs are in ..\reviews\CHECKS_*.txt (CHECKS_L.md).

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; nothing replaced by an estimate; no place singled out; there is no difference between inside and outside L). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
