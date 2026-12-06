docs/unify-electrostatics/tools

What this folder is: the programs that build and check the page unify-electrostatics.html ("The complete quantum theory of electrostatics"), written on 6 December 2026 (BUILD wave 5) after docs/force-electrostatic-overlap/tools/, which was adapted from GR-Dec 3/doc3/tools/. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ../parts/ (p00_head to p12_tail) into ../unify-electrostatics.html. The document has no frozen statements (plan/FROZEN.json has no row of it), so there is no Appendix C.
check.py: the checks (a) to (l) of the built page: public Lean links at their release tags (lean-proofs gr-site-v2.26.0; particle-reconstruction-lean-proofs v1.2.0) read with git show in the local clones; the Lean-root citations (span class "where") read at their lines in LEAN/patterns (read only); placeholders; ids and local links; the blocks E1 to E5; word counts; FROZEN.json; message numbers; the words of the brief's list; points and their mathematics; figures; the author's quotations against his two archives. Prints PROBLEMS n; output also ../reviews/BUILD-unify-electrostatics_work/CHECKS_check.txt.
render.py: screenshots in light and dark with headless Edge into ../reviews/BUILD-unify-electrostatics_work/renders/ (names of blocks as arguments render only those; every run clears the folder first).
make_open_proofs.py: writes ../OPEN_PROOFS.json and ../OBJECT_PROPERTIES.json.
pagetext.py: not a program; copied unchanged from docs/force-electrostatic-overlap/tools/ (from doc3).

The checks of GR-Dec 3/project/tools run on the built page: check_words.py, check_numbers.py, check_local_links.py, check_L.py (outputs in ../reviews/BUILD-unify-electrostatics_work/).

THE REQUIREMENTS OF THE PROOFS: every result is carried by mathematics in the general sense (N bodies, N places, N clocks; no approximation; no place singled out; there is no difference between inside and outside L). Worked examples carry nothing and are expected only once the theory is complete. The full text: GR-Dec 3/The_Requirements_of_the_Proofs.html.
