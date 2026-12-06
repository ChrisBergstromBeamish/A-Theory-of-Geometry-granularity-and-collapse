docs/object-collapse/tools

What this folder is: the programs that build and check the working page object-collapse.html ("The Complete Collapse"). Adapted on Sunday 6 December 2026 (BUILD-object-collapse) from GR-Dec 3\doc3\tools, by way of the wave-1 adaptations in docs\force-gravity-overlap\tools and docs\wf-born-rule\tools; none of those is changed. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ (in the order ORDER) into ..\object-collapse.html; reads every cited Lean declaration from its own file (the public repositories at their tags with git show: lean-proofs at gr-site-v2.26.0, particle-reconstruction-lean-proofs at v1.2.0; a working copy in the index repository; the patterns root or a scratch folder, local only) and copies its statement into Appendix C; writes Section 5's table; fills the placeholders ({{L:}}, {{LS:}}, {{S:}}, {{C:}}, {{R:}}, {{G:}}, <!--FIG name-->). A name it cannot resolve stops the build. Log: ..\reviews\BUILD-object-collapse_work\build_log.txt.
check.py: the page's checks (public Lean links at their tags, working-copy links, placeholders, ids and links, the entries E1 to E7, word counts, hypotheses tables in 3.2 to 3.8, message numbers, the words of the brief); output ..\reviews\CHECKS_check.txt; PROBLEMS must be 0.
check_quotes.py: the author's quotations against his two archives; output ..\reviews\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\ (animations stopped in the copies, so each figure shows its final state).
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py, check_L.py; their outputs are in ..\reviews\CHECKS_*.txt.

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; nothing replaced by an estimate; no place singled out; there is no difference between inside and outside L). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
