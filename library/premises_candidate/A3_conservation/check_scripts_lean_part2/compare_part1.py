# -*- coding: utf-8 -*-
"""Compare the first part of ConservationPremise.lean with the accepted copy.

Usage: python -I -B -X utf8 compare_part1.py <file.lean> <copy_of_part1.txt>

1. The declarations: the text from the line 'namespace Premise.Conservation' through the line
   'end TotalsAtACollapse' must be byte-identical in both files.
2. The head (module docstring, from the start of the file to the closing '-/' of the copy's head): every line of
   the copy's head must still stand, in order, in the new file's head; lines that changed or were added are printed.
3. The copy's last lines after 'end TotalsAtACollapse' ('end', 'end Premise.Conservation') must close the new file.
"""
import io
import sys
import difflib
import hashlib

path, copy = sys.argv[1], sys.argv[2]
new = io.open(path, encoding="utf-8").read()
old = io.open(copy, encoding="utf-8").read()


def block(text, start, stop):
    i = text.index(start)
    j = text.index(stop, i) + len(stop)
    return text[i:j]


start, stop = "\nnamespace Premise.Conservation\n", "\nend TotalsAtACollapse\n"
b_old, b_new = block(old, start, stop), block(new, start, stop)
print("first part's declarations: %d characters in the copy, %d in the file" % (len(b_old), len(b_new)))
print("sha256 copy:", hashlib.sha256(b_old.encode("utf-8")).hexdigest())
print("sha256 file:", hashlib.sha256(b_new.encode("utf-8")).hexdigest())
print("DECLARATIONS IDENTICAL" if b_old == b_new else "DECLARATIONS DIFFER")

h_old = old[:old.index("\n-/\n") + 4]
h_new = new[:new.index("\n-/\n") + 4]
sm = difflib.SequenceMatcher(a=h_old.splitlines(), b=h_new.splitlines(), autojunk=False)
removed, added = 0, 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag in ("replace", "delete"):
        for k in range(i1, i2):
            print("HEAD LINE OF THE COPY CHANGED OR REMOVED (copy line %d): %s" % (k + 1, h_old.splitlines()[k]))
            removed += 1
    if tag in ("replace", "insert"):
        added += j2 - j1
print("head: %d lines of the copy changed or removed, %d lines added or changed in the file" % (removed, added))

tail_old = old[old.index(stop) + len(stop):]
print("closing lines kept:", new.endswith(tail_old), repr(tail_old))
