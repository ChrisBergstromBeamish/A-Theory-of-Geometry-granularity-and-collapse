"""Second wording pass for DERIVE-T.md: 'velocity field' (a mathematical object, but the word 'field'
is not ours), 'records', 'record'.

Run: python -I -B -X utf8 fix_words2.py <path to DERIVE-T.md>
"""
import sys

path = sys.argv[1]
text = open(path, encoding="utf-8").read()
reps = [
    ("every velocity field v of a family", "every velocity v(x) at every place of a family"),
    ("every velocity field", "every velocity given at every place"),
    ("A velocity field u", "A velocity u given at every place"),
    ("RL-1408 records how the session checked it", "RL-1408 states how the session checked it"),
    ("the session's record, not the author", "the session's log, not the author"),
]
for old, new in reps:
    n = text.count(old)
    text = text.replace(old, new)
    print(f"{n} x {old[:50]}")
open(path, "w", encoding="utf-8").write(text)
left = [w for w in ("velocity field", " records ", " record,") if w in text]
print("left:", left)
