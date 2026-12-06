force-weak-overlap\tools

What this folder is: the programs that build and check the index document force-weak-overlap ("How the weak nuclear force flows naturally from the overlap in the internal dimensions"), its page ..\force-weak-overlap.html. Each is run as python -I -B -X utf8 <program> from this folder. Written 6 December 2026 by BUILD-force-weak-overlap, from GR-Dec 3\doc3\tools\ (copied and adapted; doc3 is not changed).

build.py: joins ..\parts\*.html in the order of their names into ..\force-weak-overlap.html and fills the placeholders: public Lean links to their lines at the release tags (read from the local clones with git show), names not public, cards to state, the frozen cores in the index repository's working copy, links to the other documents' SPEC.md. Run with --built "<the time, from date>". Writes ..\CHECKS_build.txt.
check.py: the checks (a) to (o) of the built page (Lean links at their tags, working copies, the "not public" marks, placeholders, ids, the block on established physics, word counts, the hypotheses tables, message numbers, words, figures, no worked example or toy box). Writes ..\CHECKS_check.txt. PROBLEMS 0 is the pass.
check_quotes.py: every quotation after "The author (" against his two archives, word for word. Writes ..\page_visible.txt and ..\CHECKS_quotes.txt.
a3_check.py: the specification's list (a) item a3, checked once: the substitutions of 3.5 (a) and (c) in exact rational arithmetic. Writes ..\CHECKS_a3.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\.
pagetext.py: not a program; the visible text of a page with the elements around each character (doc3's, unchanged).

Not copied from doc3\tools: extract_cards.py, verify_cards.py, make_exhibit.py, object_sentences.txt. This document writes no Lean card of its own and quotes no printed exhibit.

The word, number and link checks are the project's: GR-Dec 3\project\tools\check_words.py, check_numbers.py, check_local_links.py, run on ..\force-weak-overlap.html.
