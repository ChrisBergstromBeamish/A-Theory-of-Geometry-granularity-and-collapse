docs/object-granularity/tools

What this folder is: the programs that build and check the page of `object-granularity`, "The complete Granularity" (BUILD WAVE 1, wave 2: Part IV, 6 December 2026). Adapted from GR-Dec 3/doc3/tools by way of docs/wf-born-rule/tools, with this document's names. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ../parts/ into ../object-granularity.html; fills the title, the Lean links (each line read from its file at its release tag, or in the clone of the index repository), the figures, and Appendix C (the Lean statements, copied from their files); writes ../reviews/BUILD-object-granularity_work/build_log.txt.
check.py: the checks (a) to (l) of the built page (listed in its header); output also ../reviews/BUILD-object-granularity_work/CHECKS_check.txt. Prints PROBLEMS n.
check_quotes.py: the author's quotations against his archives, the register of his earlier words and the decisions file (his words of 7 November 2026); writes page_visible.txt and CHECKS_quotes.txt beside the other checks.
render.py: screenshots in light and dark with headless Edge into ../reviews/BUILD-object-granularity_work/renders/; "render.py fig3 p3-5" shoots only the blocks named.
pagetext.py: not a program; the visible text of a page with the elements around each character (copied unchanged from doc3/tools; imported by render.py).

The project's word, number and link checks are GR-Dec 3/project/tools/check_words.py, check_numbers.py and check_local_links.py, run on ../object-granularity.html.

THE REQUIREMENTS OF THE PROOFS: every result on the page is carried by mathematics in the general case, and so is every step that leads to it; a particular case is never proved on its own, it is an instance of a general result. The full text: The_Requirements_of_the_Proofs.html, and the readme.txt at the top of GR-Dec 3.
