docs/force-electrostatic-overlap/tools

What this folder is: the programs that build and check the page force-electrostatic-overlap.html ("How the electrostatic force flows naturally from the overlap"), copied on 6 December 2026 (BUILD WAVE 1) from GR-Dec 3\doc3\tools\ and adapted. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ (p00_head to p12_tail) into ..\force-electrostatic-overlap.html; writes Appendix C, the sixteen frozen statements of this document, character for character from plan\FROZEN.json, with the definitions they use; fills the placeholders {{FC:name}} (the statement's line in its frozen core, theory_repo\freeze_cores\) and {{SC:name}} (the proof's line in the derivation's scratch Lean, ..\derive\scripts_lf\ and ..\derive\scripts_route_a\). The one card label in FROZEN.json that carries a message number is written with the message's date instead; no statement is changed.
check.py: the checks (a) to (l) of the built page (public Lean links at the release tag, working-copy Lean links, placeholders, ids and local links, the blocks E1 to E6, word counts, Appendix C against FROZEN.json, message numbers, the words of the brief's list, points and their mathematics, figures, the author's quotations against his archives); prints PROBLEMS n; output also ..\reviews\BUILD-force-electrostatic-overlap_work\CHECKS_check.txt.
render.py: screenshots in light and dark with headless Edge into ..\reviews\BUILD-force-electrostatic-overlap_work\renders\.
make_open_proofs.py: writes ..\OPEN_PROOFS.json, the Lean statements and owed derivations the page waits on (BUILD_WAVE_1_MESSAGE.md, "The open-proofs list").
pagetext.py: not a program; the visible text of a page with the elements around each character, imported by check.py and render.py (copied unchanged from doc3).

Not copied from doc3 (specific to Document 3): extract_cards.py and verify_cards.py (cards from the public clone; this page's cards are frozen statements, checked by check.py (g)), make_exhibit.py (Document 3's exhibit), check_quotes.py (Document 3's printed lines; the author's quotations are check.py (l)), object_sentences.txt.

The checks of GR-Dec 3\project\tools run on the built page: check_words.py, check_numbers.py, check_local_links.py, check_L.py. project\tools\check_quotations.py reads the raw HTML and pairs the quotation marks of the attributes, so its hits on an HTML page are not the author's words; check.py (l) reads the visible text instead.

THE REQUIREMENTS OF THE PROOFS: every result is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). Worked examples carry nothing and are expected only once the theory is complete. The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
