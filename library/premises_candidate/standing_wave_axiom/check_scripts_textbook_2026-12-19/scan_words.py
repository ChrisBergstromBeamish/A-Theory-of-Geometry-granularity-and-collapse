# Scan the two output files for the words and phrases this work does not use.
# Usage: python -I -B -X utf8 scan_words.py <file> [<file> ...]
import re
import sys

WORDS = [
    r"fields?", r"fielding", r"operators?", r"operatorname", r"flux(es)?",
    r"laws?", r"process(es|ed|ing)?", r"weights?", r"weighted", r"weighting",
    r"matters?", r"mattered", r"history", r"histories", r"stores?", r"stored", r"storing",
    r"merges?", r"merged", r"merging", r"counts?", r"counted", r"counting",
    r"stages?", r"shapes?", r"shaped", r"bookkeeping", r"pulls?", r"pulled", r"pulling",
    r"records?", r"recorded", r"recording",
    # changes are at once: words to look at by hand
    r"arrives?", r"arrived", r"arriving", r"late", r"propagat\w*", r"travel\w*",
]
PHRASES = [r"gravitational\s+coupling", r"charge\s+coupling", r"event\s+horizons?", r"light\s+cones?",
           r"\\operatorname"]

bad = 0
for path in sys.argv[1:]:
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    for i, line in enumerate(lines, 1):
        for w in WORDS:
            for m in re.finditer(r"\b" + w + r"\b", line, flags=re.IGNORECASE):
                bad += 1
                print(f"{path.split(chr(92))[-1]}:{i}: '{m.group(0)}' :: {line[max(0, m.start()-60):m.end()+60]}")
        for p in PHRASES:
            for m in re.finditer(p, line, flags=re.IGNORECASE):
                bad += 1
                print(f"{path.split(chr(92))[-1]}:{i}: '{m.group(0)}' :: {line[max(0, m.start()-60):m.end()+60]}")
print("hits:", bad)
