docs/pattern-spin/tools

What this folder is: the programs that build and check the page of `pattern-spin`, "The pattern in the spin space (K_S)" (BUILD wave 6 of the full sequence: Part VII, 6 December 2026). Written on the plan of docs/quark-down/tools (itself from GR-Dec 3/doc3/tools); check_quotes.py, render.py and pagetext.py are copies with this page's names. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ../parts/ into ../pattern-spin.html; reads every cited Lean declaration from its file (the public repository at release v1.2.0 through git show, or the patterns root, not public) and copies its statement into Appendix C and Section 5; recomputes from census edition 5 every census number the page states and stops if one differs; draws Pictures A to D; carries the earlier page's approved prose word for word ({{PORT:a-b}}, TeX shown in Unicode, links kept as text) and marks the listed sentences; writes ../reviews/BUILD-pattern-spin_work/build_log.txt.
check.py: the checks (a) to (i) of the built page (listed in its header); writes ../reviews/CHECKS_check.txt. Prints PROBLEMS n.
check_quotes.py: the author's quotations against his two archives, and the quotations of files against their files; writes ../reviews/CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ../renders/.
pagetext.py: not a program; the visible text of a page with the elements around each character (imported by the others).

The project's word, number and link checks are GR-Dec 3/project/tools/check_words.py, check_numbers.py and check_local_links.py, run on ../pattern-spin.html (outputs in ../reviews/).
