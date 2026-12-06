docs/space-spin/tools

What this folder is: the programs that build and check the page of `space-spin`, "The spin space (K_S)" (BUILD wave 3 of the full sequence: Part III, 6 December 2026). Adapted from GR-Dec 3/doc3/tools by way of docs/object-granularity/tools, with this document's names. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ../parts/ into ../space-spin.html; fills the title, the Lean links (each line read from its file at its release tag, or in the clone of the index repository; a name may carry its namespace), the figures (1, 2 and 4; Figure 3 is drawn by the page's script), and Appendix C (the Lean statements, copied from their files); writes ../reviews/BUILD-space-spin_work/build_log.txt.
check.py: the checks (a) to (l) of the built page (listed in its header); output also ../reviews/BUILD-space-spin_work/CHECKS_check.txt. Prints PROBLEMS n.
check_quotes.py: the author's quotations against his archives and the register of his earlier words; writes page_visible.txt and CHECKS_quotes.txt beside the other checks.
render.py: screenshots in light and dark with headless Edge into ../reviews/BUILD-space-spin_work/renders/ (the page's script is appended to each shot, so Figure 3 draws); "render.py fig2 p3-2" shoots only the blocks named.
pagetext.py: not a program; the visible text of a page with the elements around each character (copied unchanged from doc3/tools; imported by render.py).

The project's word, number and link checks are GR-Dec 3/project/tools/check_words.py, check_numbers.py and check_local_links.py, run on ../space-spin.html.

THE REQUIREMENTS OF THE PROOFS: every result on the page is carried by mathematics in the general case, and so is every step that leads to it; a particular case is never proved on its own, it is an instance of a general result. The full text: The_Requirements_of_the_Proofs.html, and the readme.txt at the top of GR-Dec 3.
