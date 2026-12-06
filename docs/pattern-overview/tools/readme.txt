docs/pattern-overview/tools

What this folder is: the programs that build and check the working page pattern-overview.html ("The pattern we observed in each space"). Adapted on 6 December 2026 (build wave 6) from build-particle-overview's copies, themselves from particle-standing-waves' and GR-Dec 3\doc3\tools; none of them is changed. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ into ..\pattern-overview.html and draws Pictures A to D from the census's edition 3 read-backs and the bases of its report (copied as data; the build checks that they add up to 3,209 / 0 / 5,163 and to 1,196 per space).
check.py: the page's checks: public Lean links at their release tags and lines; placeholders; ids and in-page links; message numbers; the brief's words and the words never on a page; one toy box headed and opened as the proof gate says, no worked example; the author's quotations against his two archives; local Lean names at their lines and the read-backs' values; the approved prose (class "aq") word for word against The Seven Spaces at its release tag; quotations of files. Output ..\reviews\BUILD-pattern-overview_work\CHECKS_check.txt; PROBLEMS must be 0.
render.py: screenshots in light and dark with headless Edge into ..\reviews\BUILD-pattern-overview_work\renders\.
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py, check_L.py; their outputs are in ..\reviews\BUILD-pattern-overview_work\CHECKS_*.

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
