# -*- coding: utf-8 -*-
"""Word check for ConservationPremise.lean (second part).

Usage: python -I -B -X utf8 check_words_part2.py <file.lean> <copy_of_part1.txt>

1. The three words (field, operator, flux): case-insensitive, anywhere in the whole file. Must find nothing.
2. sorry, native_decide, admit, a line beginning with 'axiom ': anywhere. Must find nothing.
3. The other words of the first brief's list, case-insensitive substrings, in the text that is new against the copy
   of the first part (the appended part and any changed head lines). Every hit is printed for inspection.
"""
import io
import re
import sys
import difflib

path, copy = sys.argv[1], sys.argv[2]
text = io.open(path, encoding="utf-8").read()
old = io.open(copy, encoding="utf-8").read()

bad = 0
for w in ("field", "operator", "flux"):
    for m in re.finditer(w, text, re.IGNORECASE):
        line = text.count("\n", 0, m.start()) + 1
        print("THREE-WORD HIT:", w, "line", line)
        bad += 1
for w in ("sorry", "native_decide", "admit"):
    for m in re.finditer(w, text):
        line = text.count("\n", 0, m.start()) + 1
        print("FORBIDDEN TACTIC HIT:", w, "line", line)
        bad += 1
for i, l in enumerate(text.splitlines(), 1):
    if l.startswith("axiom "):
        print("AXIOM LINE:", i)
        bad += 1

# new lines against the copy
new_lines = []
sm = difflib.SequenceMatcher(a=old.splitlines(), b=text.splitlines(), autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag in ("replace", "insert"):
        for j in range(j1, j2):
            new_lines.append((j + 1, text.splitlines()[j]))
others = ("law", "process", "weight", "matter", "history", "store", "merge", "count", "stage", "shape",
          "bookkeeping", "record")
hits = 0
for n, l in new_lines:
    for w in others:
        if re.search(w, l, re.IGNORECASE):
            print("OTHER-WORD HIT:", w, "line", n, ":", l.strip()[:120])
            hits += 1
print("new lines against the copy:", len(new_lines))
print("three-word/tactic hits:", bad, " other-word hits:", hits)
