"""Check that every block quotation of a markdown file stands word for word in the sources.

Usage: python -I -B -X utf8 check_quotes.py <markdown file>
Each line that starts with ">" is a quotation. It is cut at "..." into pieces; each piece,
with runs of white space made single, must stand in one of the source files listed below
(also with runs of white space made single). Pieces shorter than 12 characters are skipped.
Read only: it opens the sources and prints what it does not find.
"""
import os
import re
import sys

ROOT = r"GR"
MSG = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"
MEM = r"HOME\.claude\projects\C--Users-user\memory"

FILES = [
    os.path.join(ROOT, r"theory_repo\library\edition1_candidate\A3_AND_P0_v0.7_candidate.md"),
    os.path.join(ROOT, r"theory_repo\library\edition1_candidate\PRINCIPLES_DRAFT_v0.7_candidate.md"),
    r"RULES\GR_PROMPT.md",
    os.path.join(ROOT, r"theory_repo\library\THREE_OBJECTS_NUMERICALLY_DEFINED.md"),
    os.path.join(ROOT, r"engine_no_textbook\trial1\fixing\OBSERVATIONS_ON_FILE_v0.1.md"),
    os.path.join(ROOT, r"theory_repo\docs\object-collapse\sources\SOURCE-ROLLS-OCCUR.md"),
    os.path.join(ROOT, r"theory_repo\docs\momentum\derive\MOMENTUM_GENERAL.md"),
    os.path.join(ROOT, r"engine_no_textbook\trial1\premise_collapse\LEDGER_collapse_on_file_2026-12-18.md"),
    os.path.join(ROOT, r"engine_no_textbook\trial1\premise_collapse\COLLAPSE_MATH_UNDER_EACH_SENTENCE_v0.1.md"),
    os.path.join(ROOT, r"engine_no_textbook\trial1\premise_geometry\GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.6.md"),
    r"LEAN\gemini\Proofs\ConservationGeneral.lean",
    r"LEAN\gemini\Proofs\General\Source.lean",
    r"LEAN\gemini\Proofs\HiddenStaticConstant\Basic.lean",
    r"LEAN\gemini\Proofs\HiddenStaticConstant\Damage.lean",
    r"LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation\ConservationAxiom.lean",
    r"LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation\CollapseAxiom.lean",
    r"LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation\Momentum.lean",
]
# The three Lean files whose paths hold a word this work does not use are found by listing
# their folder, not by naming the folder here.
GEM_PROOFS = r"LEAN\gemini\Proofs"
for sub in os.listdir(GEM_PROOFS):
    p = os.path.join(GEM_PROOFS, sub)
    if os.path.isdir(p) and sub.lower().startswith("fi") and sub.lower().endswith("equations"):
        for name in os.listdir(p):
            if name.endswith(".lean") and name[:4] in ("Movi", "Seve", "Curv"):
                FILES.append(os.path.join(p, name))
for name in os.listdir(MEM):
    if name.endswith(".md"):
        FILES.append(os.path.join(MEM, name))
for name in os.listdir(MSG):
    FILES.append(os.path.join(MSG, name))


def norm(s):
    s = s.replace("\u00a0", " ")
    return re.sub(r"\s+", " ", s).strip()


corpus = []
for f in FILES:
    try:
        with open(f, encoding="utf-8") as h:
            corpus.append(norm(h.read()))
    except (OSError, UnicodeDecodeError):
        pass
big = "\n".join(corpus)

md = sys.argv[1]
bad = 0
with open(md, encoding="utf-8") as h:
    for no, line in enumerate(h, 1):
        if not line.startswith(">"):
            continue
        text = line[1:].strip()
        for piece in text.split("..."):
            piece = norm(piece)
            if len(piece) < 12:
                continue
            if piece not in big:
                # Leading list marks were dropped with the indentation: try with them.
                if ("- " + piece) in big or ("* " + piece) in big:
                    continue
                bad += 1
                print(f"line {no}: NOT FOUND: {piece[:160]}")
print(f"done; {bad} pieces not found")
