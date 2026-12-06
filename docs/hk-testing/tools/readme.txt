docs\hk-testing\tools

What this folder is: the programs that build and check the page hk-testing.html ("How to test"), written after the tools of docs\particle-higgs\tools (themselves from GR-Dec 3\doc3\tools); no source is changed. Each is run as python -I -B -X utf8 <program> from this folder, in this order.

build.py: joins ..\parts\ into ..\hk-testing.html; copies, character for character, the two parts of the published page "The AI Reviews" ({{PUB:trouble}}, {{PUB:how}}); makes the table of roles from the step table of specs\THEORY_STEP_BRIEFS.md ({{ROLES}}); fills the links ({{R:}} index repository files, {{W:}} public pages, {{LP:}} public Lean at the tag gr-site-v2.26.0, read with git show) and the figures.
check.py: the page's checks: (a) Lean links at the tag, (b) index repository links, (c) placeholders, (d) ids and in-page links, (e) the published texts character for character, (f) R1 to R25 named and none stated, (g) the roles table against the step table, (h) word counts, (l) message numbers, local paths, private details, (m) words; output ..\reviews\BUILD-hk-testing_work\CHECKS_check.txt.
check_quotes.py: every quotation of the author against his archive; every quotation of a file against the file; every other quotation listed; output ..\reviews\BUILD-hk-testing_work\CHECKS_quotes.txt.
render.py: screenshots of the page's blocks in light and dark with headless Edge into ..\reviews\BUILD-hk-testing_work\renders\.
pagetext.py: not a program; copied unchanged from docs\particle-higgs\tools (itself from doc3\tools); the visible text of a page with the elements around each character.
Then, from ..: GR-Dec 3\project\tools\check_words.py, check_numbers.py and check_local_links.py on hk-testing.html.

THE REQUIREMENTS OF THE PROOFS, in this folder: they carry no result, and the page they build states none. Every result is carried by mathematics in the general sense, and so is every step that leads to it; a particular case is an instance of a general result; there is no difference between inside and outside L. The full text: R1 to R25 in docs\lib-requirements\SPEC.md; the earlier page The_Requirements_of_the_Proofs.html at the top of GR-Dec 3.
