docs/build-particle-overview/tools

What this folder is: the programs that build and check the working page build-particle-overview.html ("An overview of how we build a particle"). Adapted on 6 December 2026 (build wave 5) from particle-standing-waves' copies, themselves from GR-Dec 3\doc3\tools; none of them is changed. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ into ..\build-particle-overview.html; draws Picture 2 (the seven working Forms; drawing constants only); copies the statements of the checked draft ..\codex_draft\BuildParticleOverview.lean into Appendix C at the lines it names (a name not at its line stops the build). edition_details' statement is not copied (it names the roles that ran the units, which stay off a page).
check.py: the page's checks: public Lean links at their release tags and lines; placeholders; ids and in-page links; message numbers; the brief's words and the words never on a page; worked-example boxes; the author's quotations against his two archives; local Lean names at their lines, the draft's GAP lines, the five flavours' case-file imports and the absence of Quarks/All; no approved prose marked; quotations of files. Output ..\reviews\BUILD-build-particle-overview_work\CHECKS_check.txt; PROBLEMS must be 0.
render.py: screenshots in light and dark with headless Edge into ..\reviews\BUILD-build-particle-overview_work\renders\.
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py, check_L.py; their outputs are in ..\reviews\BUILD-build-particle-overview_work\CHECKS_*.

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
