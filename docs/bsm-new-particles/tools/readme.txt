docs/bsm-new-particles/tools

What this folder is: the programs that build and check the working page bsm-new-particles.html ("New particles: the constraints we can apply to possible new particles"). Adapted on 6 December 2026 (build wave 8) from pattern-overview's copies, themselves from build-particle-overview's, particle-standing-waves' and GR-Dec 3\doc3\tools; none of them is changed. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\ into ..\bsm-new-particles.html and draws Pictures A to D. It tallies the census numbers the page states (the families, the whole charges, the spin degrees, the rows CEN-1117, CEN-0003, CEN-0008) from census edition 5 and stops if any differs from the page; the tallies go to ..\reviews\BUILD-bsm-new-particles_work\census_numbers.txt. Pictures B and C are schematic and carry no value.
check.py: the page's checks: public Lean links at their release tags and lines; placeholders; ids and in-page links; message numbers; the brief's words and the words never on a page; no worked-example block and no toy box (W = 0, T = 0); the author's quotations against his two archives; local Lean names and checked drafts at their lines; no approved prose carried (it waits on the author's yes); quotations of files. Output ..\reviews\BUILD-bsm-new-particles_work\CHECKS_check.txt; PROBLEMS must be 0.
render.py: screenshots in light and dark with headless Edge into ..\reviews\BUILD-bsm-new-particles_work\renders\ (give block names as arguments to render only those).
pagetext.py: not a program; the visible text of a page with the elements around each character (from doc3, unchanged).

The project's checks run on the built page from GR-Dec 3\project\tools: check_words.py, check_numbers.py, check_local_links.py, check_L.py; their outputs are in ..\reviews\BUILD-bsm-new-particles_work\CHECKS_*.

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). The full text: GR-Dec 3\The_Requirements_of_the_Proofs.html.
