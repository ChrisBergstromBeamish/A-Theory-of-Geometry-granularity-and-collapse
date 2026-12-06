docs/collapse-minimum-step/tools

What this folder is: the programs that build and check the page of `collapse-minimum-step`, "The minimum collapse step in an accessible region" (BUILD wave 4, a rebuild in the new form, 6 December 2026). Adapted from docs/object-granularity/tools (itself from GR-Dec 3/doc3/tools by way of docs/wf-born-rule/tools), with this document's names and figures. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ../parts/ into ../collapse-minimum-step.html; fills the title, the Lean links (each line read from its file at its release tag, or in the clone of the index repository), the four figures (each checked against the statement it pictures), and Appendix C (the Lean statements, copied from their files); writes ../reviews/BUILD-collapse-minimum-step_work/build_log.txt.
check.py: the checks (a) to (l) of the built page (listed in its header; (j) is new here: no link into a freeze file for a statement the round-3 freeze did not freeze); output also ../reviews/BUILD-collapse-minimum-step_work/CHECKS_check.txt. Prints PROBLEMS n.
check_quotes.py: the author's quotations against his archives, the register of his earlier words, and the text of his published page (the earlier form of this document); writes page_visible.txt and CHECKS_quotes.txt beside the other checks.
render.py: screenshots in light and dark with headless Edge into ../reviews/BUILD-collapse-minimum-step_work/renders/; "render.py fig2 p3-3" shoots only the blocks named.
pagetext.py: not a program; the visible text of a page with the elements around each character (copied unchanged; imported by render.py).

The project's word, number and link checks are GR-Dec 3/project/tools/check_words.py, check_numbers.py and check_local_links.py, run on ../collapse-minimum-step.html. The open-proofs list and the object properties are written by ../reviews/BUILD-collapse-minimum-step_work/make_open_proofs.py.

THE REQUIREMENTS OF THE PROOFS: every result on the page is carried by mathematics in the general case, and so is every step that leads to it; a particular case is never proved on its own, it is an instance of a general result. The full text: The_Requirements_of_the_Proofs.html, and the readme.txt at the top of GR-Dec 3.
