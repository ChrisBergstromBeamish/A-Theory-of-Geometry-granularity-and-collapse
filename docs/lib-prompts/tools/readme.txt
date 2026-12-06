docs/lib-prompts/tools

What this folder is: the programs that build and check the working page lib-prompts.html ("The Prompts: The Instructions Given to the AI Assistants That Wrote, Checked and Reviewed the Documents"). Written on 6 December 2026 (BUILD-lib-prompts, build wave 8) on the model of GR-Dec 3\doc3\tools and docs\force-gravity-overlap\tools; neither is changed. This document cites no Lean, so the Lean parts of those programs are left out. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ into ..\lib-prompts.html; puts in the two figures (parts\fig_p1.html, fig_p2.html); fills {{R:path|text}} (a file of the index repository, which must exist) and {{U:key|text}} (a public page, whose file must be in the local clone of its public repository). A placeholder it cannot resolve stops the build.
check.py: the page's checks (placeholders, ids and links, web links, message numbers, private detail by the publication scan's patterns and by the private pattern that guards every message to Codex, persons' names, the words of the brief); output ..\reviews\CHECKS_check.txt; PROBLEMS must be 0.
check_quotes.py: the author's quotations against his two archives; the quotations of files against their files; the quoted output of clean_prompts.py --check (run; it writes nothing); output ..\reviews\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\ (an argument names the blocks to render; with none, all).
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py; their outputs are in ..\reviews\CHECKS_*.txt.

THE REQUIREMENTS OF THE PROOFS: every result of the index is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out). This page states no physics and carries no result; the full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
