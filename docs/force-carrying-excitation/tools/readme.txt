docs/force-carrying-excitation/tools

What this folder is: The programs that build and check the page of `force-carrying-excitation` (..\force-carrying-excitation.html). Copied on 6 December 2026 from GR-Dec 3\doc3\tools\ and adapted (doc3 is not changed). Each is run as python -I -B -X utf8 <program> from this folder.

build.py: writes ..\force-carrying-excitation.html from ..\parts\page.src.html. Every {{L:name}} becomes the Lean name's link at its release tag (lean-proofs at gr-site-v2.26.0, particle-reconstruction-lean-proofs at v1.2.0) with its status, from the table LEAN in the program; a statement that is not public gets no link and the words "built in the patterns root, not public". {{RING:cx,cy,n}} draws Figure 2's waves. Also writes ..\LEAN_LINKS.txt.
check.py: the checks of the built page: (a) every Lean link read at its tag in the local clone, a declaration of that name at that line; the statements that are not public read in the patterns root; (c) placeholders; (d) ids and links; (e) links to the relativity site resolve in its clone, file and anchor; (f) no worked example, toy calculation or roadmap box; (k) the hypotheses tables of 3.1 to 3.6; (l) no message number; (m) the words of the build brief's hard limits in our own sentences; (g) word counts. Output also ..\CHECKS_check.txt. Prints PROBLEMS n.
check_quotes.py: the author's quotations against his archives, word for word; writes ..\page_visible.txt and ..\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\; "render.py figs PATH" shoots only the figures.
pagetext.py: not a program; the visible text of a page with the elements around each character (imported by check.py and render.py). Copied unchanged.
Not copied from doc3: extract_cards.py, make_exhibit.py, verify_cards.py, object_sentences.txt (Document 3's exhibit and card file; this page has neither).
The project's checks are run on the page as well: GR-Dec 3\project\tools\check_words.py, check_numbers.py, check_local_links.py.

THE REQUIREMENTS OF THE PROOFS, in this folder: They carry no result.

In the general sense: Every result here is carried by mathematics in the general sense, and so is every step that leads to it: it holds for every clock, every metric, N bodies in any arrangement, any places, not for a chosen case. A particular case is never proved on its own; it is an instance of a general result. Worked examples carry nothing, are reported to the author first, and are expected only once the theory is complete. There is no difference between inside and outside L. THE NUMBER TEST (the author, 3 December 2026): "We CANNOT use a number. If we are using a number, then the work is not in the general sense." The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html, and the readme.txt at the top of GR-Dec 3.
