"""DERIVE-RAINBOW-EDGE: checks of the report's words and quotations.

Usage: python -I -B -X utf8 check_report.py  (writes check_report_output.txt beside itself)

1. The words the brief lists as never to be written, searched in the report's own sentences: every
   line, with the text inside double quotation marks on lines that carry "The author (" and the
   text inside backticks taken out (quoted words stay as typed; Lean names are code).
   Each hit is printed with its line, to be read; "field" and "shape" are printed for reading only.
2. Every quotation on a line that carries "The author (" is searched, with white space made single,
   in the union of the two archives of the author's words. A quotation not found is printed.
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
REPORT = os.path.join(HERE, "..", "DERIVE-RAINBOW-EDGE.md")
OUT = os.path.join(HERE, "check_report_output.txt")
ARCHIVES = [
    r"RULES/PHYSICS_SPRINT_ONE_v0.1/wp10_gr/chris_words_2026-11-12",
    r"GR/chris_words",
]

NEVER = [
    r"\bcount(s|ed|ing)?\b", r"\bevent[ -]horizons?\b", r"\bhorizons?\b", r"\bframes? at rest\b",
    r"\bheld frames?\b", r"\bfar away\b", r"no finite value", r"\brules?\b", r"\bmass(es)?\b",
    r"\bpull(s|ed|ing)?\b", r"\bfirst[ -]order\b", r"\bsecond[ -]order\b", r"\blight[ -]cones?\b",
    r"\bfit(s|ted|ting)?\b", r"\btun(e|es|ed|ing)\b", r"\bprocess(es)?\b", r"\bstages?\b",
    r"\brecord(s|ed|ing)?\b", r"\bflux(es)?\b", r"\bweights?\b", r"\bparameters?\b",
    r"\bparametr", r"\bwrong\b", r"\bincorrect\b", r"\bdisprov", r"\brefut", r"\bcontradict",
    r"\btimelike\b", r"\bspacelike\b", r"\bbookkeeping\b", r"\bledgers?\b",
    r"\barriv(e|es|ed|ing)\b", r"\btravel(s|led|ling)?\b", r"\blate\b",
]
READ_ONLY = [r"\bfields?\b", r"\bshapes?\b"]


def norm(t):
    return re.sub(r"\s+", " ", t).strip()


def own_text(line):
    t = re.sub(r"`[^`]*`", " ", line)
    if "The author (" in t or "the session's line" in t or "the question as asked" in t:
        t = re.sub(r"\"[^\"]*\"", " ", t)
    # a quotation of a published sentence or of the session's words is marked by double quotes too
    t = re.sub(r"\"[^\"]*\"", " ", t)
    return t


lines_out = []
text = open(REPORT, encoding="utf-8").read().split("\n")

hits = 0
for n, line in enumerate(text, 1):
    t = own_text(line)
    for pat in NEVER:
        for m in re.finditer(pat, t, flags=re.I):
            hits += 1
            lines_out.append(f"WORD line {n}: '{m.group(0)}' in: {t[max(0, m.start() - 60):m.end() + 60].strip()}")
    for pat in READ_ONLY:
        for m in re.finditer(pat, t, flags=re.I):
            lines_out.append(f"READ line {n}: '{m.group(0)}' in: {t[max(0, m.start() - 60):m.end() + 60].strip()}")
lines_out.append(f"WORD hits in own sentences: {hits}")

corpus = []
for d in ARCHIVES:
    for p in glob.glob(os.path.join(d, "*.txt")):
        corpus.append(norm(open(p, encoding="utf-8", errors="replace").read()))
big = "\n".join(corpus)

PAGE = r"GR/doc10/page_visible.txt"
page = norm(open(PAGE, encoding="utf-8").read())

found = in_page = missing = 0
for n, line in enumerate(text, 1):
    if "The author (" not in line:
        continue
    for q in re.findall(r"\"([^\"]+)\"", line):
        qn = norm(q)
        if len(qn) < 6:
            continue
        if qn in big:
            found += 1
        elif qn in page:
            in_page += 1
            lines_out.append(f"QUOTE OF THE PUBLISHED PAGE line {n}: \"{qn[:100]}\"")
        else:
            missing += 1
            lines_out.append(f"QUOTE NOT FOUND line {n}: \"{qn[:160]}\"")
lines_out.append(f"QUOTES on 'The author (' lines: in the archives {found}, "
                 f"in Document 11's visible text {in_page}, not found {missing}")

# 3. The [Z] block of section 9: the published al-7 sentences at Z, word for word, except the two
#    lead-ins listed as changes 5 and 6 (put back before the comparison).
full = open(REPORT, encoding="utf-8").read()
blk = "That a photon" + full.split("[Z] That a photon", 1)[1].split("[/Z]", 1)[0]
blk = blk.replace("At Z, the premise on which the passage of Z turns",
                  "\"The reason is one of our premises.\": the premise on which the passage turns")
blk = blk.replace("At Z, the law on each moment admits",
                  "\"During the journey, the causal boundard keep changing.\": the law on each moment admits")
lines_out.append(f"[Z] block verbatim in Document 11's visible text (after the two listed lead-ins): "
                 f"{norm(blk) in page} ({len(norm(blk))} characters)")

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines_out) + "\n")
print("\n".join(lines_out))
