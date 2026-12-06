docs/space-charge/tools

What this folder is: the programs that build and check the page space-charge.html ("The electric charge space (K_Q)"), written on 6 December 2026 (BUILD wave 3) from docs\force-electrostatic-overlap\tools\ (itself from GR-Dec 3\doc3\tools\) and adapted. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ (p00_head to p13_tail) into ..\space-charge.html. Copies by program, so that nothing copied is retyped: the style block, the introduction (the published summary as the electric article v0.2 brought it up to the files of 2 December 2026), the drawings of Figures A and B and the scripts of the animated figures, all from the Lean root's wf\pages\electric\article\parts_v02\; Appendix C (the four frozen statements from plan\FROZEN.json, character for character, and the statements placed in the Lean root, from their files); Appendix D (the introduction's changed sentences, from ARTICLE_NOTES_v0.2.md section 3, each message number written as the message's date). Fills the placeholders {{PUB:path:Name}} (a link to the public release v1.2.0 of particle-reconstruction-lean-proofs, at the declaration's line), {{ROOT:path:Name}} (a statement only in the Lean root: its file and line, marked not public) and {{TRL:path:Name}} (a working copy in this folder). Two changes to copied material, each said on the page: the intro's two cross-references "3.12" point to 3.11 (this page's number for the constants), and Figure A leaves out the marks of the three-mode example (a worked example that awaits the author's yes).
check.py: the checks (a) to (l) of the built page; prints PROBLEMS n; output also ..\reviews\BUILD-space-charge_work\CHECKS_check.txt.
render.py: screenshots in light and dark with headless Edge into ..\reviews\BUILD-space-charge_work\renders\.
make_open_proofs.py: writes ..\OPEN_PROOFS.json and ..\OBJECT_PROPERTIES.json.
pagetext.py: not a program; the visible text of a page with the elements around each character (copied unchanged).

The checks of GR-Dec 3\project\tools run on the built page: check_words.py, check_numbers.py, check_local_links.py, check_L.py.

THE REQUIREMENTS OF THE PROOFS: every result is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). On this page L is the length of the electric line, L_Q, not Part I's L. Worked examples carry nothing and are expected only once the theory is complete. The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
