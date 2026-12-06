collapse-fusion\tools

What this folder is: the programs that build and check the index document collapse-fusion ("Fusion"), its page ..\collapse-fusion.html. Each is run as python -I -B -X utf8 <program> from this folder. Written 6 December 2026 by BUILD-collapse-fusion (wave 2), copied from docs\force-weak-overlap\tools\ (which a wave-1 builder adapted from GR-Dec 3\doc3\tools\) and adapted; neither source folder is changed.

make_fig3.py: writes ..\parts\p23_fig3.html, Figure 3 (the whole-turn curves on the torus of relative phases), tracing the level sets by marching squares in pure Python. A picture: its amplitudes are chosen only to draw it.
build.py: joins ..\parts\*.html in the order of their names into ..\collapse-fusion.html and fills the placeholders: public Lean links to their lines at the release tags (read from the local clones with git show), names not public, cards to state, frozen statements and verified cores in the index repository's working copy ({{K:}}), declarations of drafts and scratch files in the working copy with their lines ({{D:}}), links to the other documents' SPEC.md. Run with --built "<the time, from date>". Writes ..\CHECKS_build.txt.
check.py: the checks (a) to (o) of the built page (Lean links at their tags, working copies, the "not public" marks, (b2) the draft links and their lines, placeholders, ids, the block on established physics, word counts, the hypotheses tables of 3.1 to 3.7, message numbers, words, figures, no worked example or toy box). Writes ..\CHECKS_check.txt. PROBLEMS 0 is the pass.
check_quotes.py: every quotation after "The author (" against his two archives and two registers (IDEA_HINTS and the design-engine DECISIONS.md, which holds his words of 6 November 2026 on what a collision is), word for word. Writes ..\page_visible.txt and ..\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\.
pagetext.py: not a program; the visible text of a page with the elements around each character (doc3's, unchanged).

The word, number and link checks are the project's: GR-Dec 3\project\tools\check_words.py, check_numbers.py, check_local_links.py, run on ..\collapse-fusion.html.
