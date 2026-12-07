docs/collapse-odds-paths/tools

What this folder is: the programs that build and check the page of `collapse-odds-paths` (BUILD, 6 December 2026). Copied from ../../wf-born-rule/tools and adapted to this document's names. Each is run as python -I -B -X utf8 <program> from this folder.

worked_example.py: the worked example the author approved by name (W1 exact with sympy; W2 at 160 digits with mpmath); writes ../reviews/BUILD-collapse-odds-paths_work/worked_example_output.txt; ends with ALL CHECKS: True. Imported by build.py.
build.py: joins ../parts/ into ../collapse-odds-paths.html; fills the title, the Lean links (each line read from its file at its release tag, or in the clone of the index repository), the worked example's numbers, Figure 3 and Appendix C; writes ../reviews/BUILD-collapse-odds-paths_work/build_log.txt.
check.py: the checks (a) to (m) of the built page (listed in its header); output also ../reviews/BUILD-collapse-odds-paths_work/CHECKS_check.txt. Prints PROBLEMS n.
check_quotes.py: the author's quotations against his archives; writes page_visible.txt and CHECKS_quotes.txt beside the other checks.
render.py: screenshots in light and dark with headless Edge into ../reviews/BUILD-collapse-odds-paths_work/renders/.
pagetext.py: not a program; the visible text of a page with the elements around each character (copied unchanged).

The project's word, number and link checks are GR-Dec 3/project/tools/check_words.py, check_numbers.py and check_local_links.py, run on ../collapse-odds-paths.html.
