What this folder is: the programs that build and check the index document unify-strong ("The complete quantum theory of the strong nuclear force"; page ..\unify-strong.html). Written by BUILD-unify-strong on 6 December 2026 (wave 5), adapted from TR\docs\geometry-baryon-constraints\tools\ (itself from quark-attributes' and force-gravity-overlap's copies of GR-Dec 3\doc3\tools\); no source was changed. Each is run as python -I -B -X utf8 <program> from this folder.

build.py: joins ..\parts\p00 ... p11 (with the figures fig_*.html) into ..\unify-strong.html; reads every cited Lean declaration from its file (the public clone at v1.2.0, the patterns root, or the index repository), copies each statement into Appendix C, writes Section 5's tables (status, and the Lean audit's verdicts), and fills the placeholders. Stops when a name cannot be resolved or a placeholder is left.
check.py: the page's checks (links, ids, E1 to E4 in the bridge-first form, hypothesis tables in 3.1 to 3.8, no message number, the words of the brief in our own sentences, the two JSON files' fields). Output ..\reviews\CHECKS_check.txt.
check_quotes.py: every quotation of the author against his two archives, and the quoted file phrases against their files. Output ..\reviews\CHECKS_quotes.txt.
render.py: screenshots in light and dark with headless Edge into ..\renders\.
pagetext.py: not a program; the visible text of a page (unchanged from doc3).

The project's own checks are run from GR-Dec 3\project\tools\: check_words.py, check_numbers.py, check_local_links.py, check_L.py (outputs in ..\reviews\).

THE REQUIREMENTS OF THE PROOFS: every result here is carried by mathematics in the general sense, and so is every step that leads to it. A particular case is never proved on its own; it is an instance of a general result. Worked examples carry nothing and are expected only once the theory is complete. There is no difference between inside and outside L. THE NUMBER TEST (the author, 3 December 2026): "We CANNOT use a number. If we are using a number, then the work is not in the general sense." The full text: The_Requirements_of_the_Proofs.html at the top of GR-Dec 3.
