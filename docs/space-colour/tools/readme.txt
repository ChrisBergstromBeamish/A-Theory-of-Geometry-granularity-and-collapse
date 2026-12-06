docs/space-colour/tools

What this folder is: the programs that build and check the working page space-colour.html ("The Colour Space (K_C)"). Adapted on 6 December 2026 from GR-Dec 3\doc3\tools through its adaptation in docs\force-gravity-overlap\tools (BUILD-space-colour); neither is changed. Each is run as python -I -B -X utf8 <program> from this folder.

make_figs.py: writes the three new pictures, ..\parts\fig_cone.html, fig_closings.html, fig_lines.html. Each draws a chosen case and carries nothing.
build.py: joins ..\parts\ into ..\space-colour.html; reads every cited Lean declaration from its own file (the patterns root, local only, or a working copy in the index repository) and copies its statement into Appendix C; writes Section 5's tables; fills the placeholders ({{L:}}, {{LS:}}, {{S:}}, {{C:}}, {{T:}}, {{R:}}); writes the audit of this document's own Lean to ..\reviews\BUILD-space-colour_work\lean_audit.md. A name it cannot resolve stops the build.
check.py: the page's checks (links, working copies, placeholders, ids, E1 to E4, hypotheses tables in 3.1 to 3.14, message numbers, the words of the brief, the open-proofs list and the object properties); output ..\reviews\CHECKS_check.txt; PROBLEMS must be 0.
check_quotes.py: the author's quotations against his two archives, and the approved prose of Section 1 against the published colour summary; output ..\reviews\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\ (the page's script is appended to each block copy, so Pictures 1 to 3 are drawn).
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py; their outputs are in ..\reviews\CHECKS_*.txt.

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
