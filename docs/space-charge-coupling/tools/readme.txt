docs/space-charge-coupling/tools

What this folder is: the programs that build and check the page space-charge-coupling.html ("The charge-coupling space (K_E)"), written on 6 December 2026 (BUILD, wave 3) from the tools of docs\force-electrostatic-overlap\tools\, which were adapted from GR-Dec 3\doc3\tools\. Each is run as python -I -B -X utf8 <program> from this folder, in this order: make_figs.py, make_open_proofs.py, build.py, check.py, render.py.

make_figs.py: draws the five figures as inline SVG from their formulas into ..\parts\svg_fig1.html to svg_fig5.html.
make_open_proofs.py: writes ..\OPEN_PROOFS.json (what the page waits on) and ..\OBJECT_PROPERTIES.json (what it needs of the Collapse, Granularity and the Geometry).
build.py: joins ..\parts\ into ..\space-charge-coupling.html; fills {{SVG:figN}}, {{PR:key}} (a statement in the patterns root LEAN\patterns, given as file:line, its line found by reading the file) and {{WC:key}} (a statement in a working copy of this repository, linked); writes Appendix D, the Lean statements cited, copied character for character from their files. This document has no frozen statements (plan\FROZEN.json has none for it).
check.py: the checks (a) to (n) of the built page (public Lean links at the release tag, working-copy links, placeholders, ids and local links, the blocks E1 to E4, word counts, FROZEN rows and Appendix D against the files, message numbers, the words of the brief's list, points and their mathematics, figures, the author's quotations against his archives, the approved prose against the published summary, the patterns-root citations); prints PROBLEMS n; output also ..\reviews\BUILD-space-charge-coupling_work\CHECKS_check.txt.
render.py: screenshots in light and dark with headless Edge into ..\reviews\BUILD-space-charge-coupling_work\renders\.
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged but for its header).

The checks of GR-Dec 3\project\tools run on the built page: check_words.py, check_numbers.py, check_local_links.py, check_L.py; their outputs are in ..\reviews\BUILD-space-charge-coupling_work\CHECKS_*.txt.

THE REQUIREMENTS OF THE PROOFS: every result is carried by mathematics in the general sense (N bodies, N places, N clocks; no estimate in place of the exact calculation; no place singled out; there is no difference between inside and outside L). Worked examples carry nothing and are expected only once the theory is complete. The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
