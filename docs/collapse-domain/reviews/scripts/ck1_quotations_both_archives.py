"""CHECK-COLLAPSE-DOMAIN, script ck1: every quotation of the author in the derivation, looked for in
BOTH word archives together (CW and GR\\chris_words), with the extraction rule of
GR\\project\\tools\\check_quotations.py (a stretch between double quotation marks of at least 18
characters within 400 characters after "The author", "the author", "msg_NNN" or "Chris").

Run: python -I -B -X utf8 ck1_quotations_both_archives.py > ck1_quotations_both_archives_output.txt
"""
import os
import re

CW = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"
GW = r"GR\chris_words"
DOC = r"TR\docs\collapse-domain\derive\COLLAPSE_DOMAIN_DERIVATION.md"

MIN = 18
REACH = 400
MARK = re.compile(r"The author|the author|msg_\d+|Chris\b")
QUOTE = re.compile(r'"([^"]{%d,}?)"|\u201c([^\u201d]{%d,}?)\u201d' % (MIN, MIN))


def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", s).strip()


blob = []
for arch in (CW, GW):
    for name in sorted(os.listdir(arch)):
        p = os.path.join(arch, name)
        if os.path.isfile(p):
            with open(p, encoding="utf-8", errors="replace") as fh:
                blob.append(norm(fh.read()))
blob = "\n".join(blob)

with open(DOC, encoding="utf-8") as fh:
    lines = fh.read().split("\n")

found, missing = 0, []
for i, line in enumerate(lines, 1):
    for m in QUOTE.finditer(line):
        start = m.start()
        marks = [mm for mm in MARK.finditer(line) if mm.end() <= start and start - mm.end() <= REACH]
        if not marks:
            continue
        q = norm(m.group(1) or m.group(2))
        if q in blob:
            found += 1
        else:
            missing.append((i, q))

print(f"quotations near an author marker: {found + len(missing)}; found in the two archives: {found}; not found: {len(missing)}")
for i, q in missing:
    print(f"  NOT FOUND line {i}: {q[:160]}")
