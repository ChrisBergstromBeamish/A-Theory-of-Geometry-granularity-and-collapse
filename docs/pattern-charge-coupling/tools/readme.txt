docs\pattern-charge-coupling\tools

What this folder is: the programs that build and check the first-pass page pattern-charge-coupling.html (6 December 2026, wave 6). Run each as python -I -B -X utf8 <name>.py from this folder.

- make_figs.py  draws the four figures into ..\parts\svg_fig1.html to svg_fig4.html (the census numbers read from census edition 5).
- carry.py      not a program: cuts the published page's blocks from its Markdown file and writes them in HTML, words unchanged.
- build.py      joins ..\parts\ into ..\pattern-charge-coupling.html; fills {{SVG}}, {{PR}}, {{WC}}, {{CARRY}}; writes Appendix D.
- check.py      the page's own checks (a) to (o); output in ..\reviews\BUILD-pattern-charge-coupling_work\CHECKS_check.txt.
- render.py     light and dark screenshots with headless Edge, into ..\reviews\BUILD-pattern-charge-coupling_work\renders\.
- pagetext.py   copied unchanged from docs\space-charge-coupling\tools\.

Adapted from docs\space-charge-coupling\tools\ (itself from GR-Dec 3\doc3\tools\); neither is changed.

THE REQUIREMENTS OF THE PROOFS: these programs carry no result. Every result of the page is carried by mathematics in the general case (N bodies, N places, N clocks; no estimate in place of the exact calculation; no place singled out; there is no difference between inside and outside L).
