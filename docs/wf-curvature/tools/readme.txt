docs\wf-curvature\tools

What this folder is: the programs that build and check the page wf-curvature.html (adapted from GR-Dec 3\doc3\tools, which is not changed). Each is run as python -I -B -X utf8 <program> from this folder, in this order.

extract_cards.py: reads the 32 cited Lean declarations from the public repository lean-proofs at the release tag gr-site-v2.26.0 (git show, so the text is what the links open) and writes ..\cards.json.
make_figs.py: writes the four pictures, ..\parts\fig_one.html to fig_four.html (inline SVG; light and dark through the page's colour variables; motion only in pictures 3 and 4, off under reduced motion).
build.py: joins ..\parts\ into ..\wf-curvature.html, fills the placeholders ({{G:}}, {{GS:}}, {{C:}}, {{PP:}}, {{D6:}}, {{AX:}}), writes Appendix C, Section 5's table and the counts, and ..\DOCSTRINGS_HELD.txt.
check.py: the page's checks (a) Lean links at the tag, (b) physics-proof and relativity-site links, (c) placeholders, (d) ids, (e) E1 to E3, (k) hypotheses tables, (l) message numbers and local paths, (m) words, (n) version numbers, (o) W1 never marked proved, (f) word counts; output also ..\CHECKS_check.txt.
render.py: screenshots of the page's blocks in light and dark with headless Edge into ..\renders\ (render.py NAME ... shoots only those blocks, and clears the folder first).
pagetext.py: not a program; copied unchanged from doc3\tools; the visible text of a page with the elements around each character.
Then, from ..: GR-Dec 3\project\tools\check_words.py, check_numbers.py and check_local_links.py on wf-curvature.html.

THE REQUIREMENTS OF THE PROOFS, in this folder: they carry no result. Every result is carried by mathematics in the general sense, and so is every step that leads to it; a particular case is an instance of a general result; there is no difference between inside and outside L. The full text: The_Requirements_of_the_Proofs.html at the top of GR-Dec 3.
