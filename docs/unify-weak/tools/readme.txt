unify-weak\tools

What this folder is: the programs that build and check the index document unify-weak ("The complete quantum theory of the weak nuclear force."), its page ..\unify-weak.html. Each is run as python -I -B -X utf8 <program> from this folder. Written 6 December 2026 by BUILD-unify-weak, from docs\force-weak-overlap\tools\ (itself adapted from GR-Dec 3\doc3\tools\; neither is changed).

build.py: joins ..\parts\*.html in the order of their names into ..\unify-weak.html and fills the placeholders: public Lean links to their lines at the release tags (read from the local clones with git show), names not public, cards to state, statements proved in scratch at their holders, links to collapse-decay's checked draft (a working copy) at the declaring line, links to the other documents' SPEC.md. Run with --built "<the time, from date>". Writes ..\CHECKS_build.txt.
check.py: the checks (a) to (o) of the built page (Lean links at their tags, working copies at their lines, the "not public" marks, placeholders, ids, the block on established physics with its seven entries and the GR entry, word counts, the eight hypotheses tables, message numbers, words, figures, no worked example or toy box). Writes ..\CHECKS_check.txt. PROBLEMS 0 is the pass.
check_quotes.py: every quotation after "The author (" against his two archives, word for word. Writes ..\page_visible.txt and ..\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\.
pagetext.py: not a program; the visible text of a page with the elements around each character (doc3's, unchanged).

The word, number, L and link checks are the project's: GR-Dec 3\project\tools\check_words.py, check_numbers.py, check_L.py, check_local_links.py, run on ..\unify-weak.html; their outputs are in ..\reviews\.
