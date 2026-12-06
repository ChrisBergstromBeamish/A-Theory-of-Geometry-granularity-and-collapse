docs/pattern-colour/tools

What this folder is: the programs that build and check the working page pattern-colour.html ("The Pattern in the Colour Space (K_C)"). Adapted on 6 December 2026 from docs\space-colour\tools (itself from GR-Dec 3\doc3\tools through docs\force-gravity-overlap\tools), BUILD-pattern-colour; none of those is changed. Each is run as python -I -B -X utf8 <program> from this folder, in this order.

carry.py: copies the author's approved prose of the published colour pattern page (Internal-Spaces\Color\Patterns.md of the published clone) word for word into ..\parts\carry_*.html, one green-edged box per passage; converts its LaTeX to plain HTML (span.m); marks in place the sentences listed in 7.6 (L1 to L13) and makes the one replacement (L10, a message number). A substring not found once stops it.
make_figs.py: writes the five pictures, ..\parts\fig_plane.html, fig_cells.html, fig_lines.html (animated by style; the toy's picture), fig_evidence.html, fig_lattices.html. Each draws what its point says and carries nothing.
build.py: joins ..\parts\ into ..\pattern-colour.html; reads every cited Lean declaration from its own file (the patterns root, or a working copy in the index repository) and copies its statement into Appendix C; links a patterns-root declaration to the public particle-reconstruction repository at tag v1.2.0 only when that tag holds the same statement at the same line (read with git from the local clone); writes Section 5's table and the audit of this document's own Lean to ..\reviews\BUILD-pattern-colour_work\lean_audit.md. A name it cannot resolve stops the build.
check.py: the page's checks (public links against the tag, working copies, placeholders, ids, E1 to E5, hypotheses tables in 3.1 to 3.10, message numbers, the words of the brief in our own sentences, the open-proofs list and the object properties); output ..\reviews\CHECKS_check.txt; PROBLEMS must be 0.
check_quotes.py: the author's quotations against his two archives; every carried box against the published page's markdown, piece by piece; the census's words against the census README; output ..\reviews\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\.
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py; their outputs are in ..\reviews\CHECKS_*.txt.

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
