# Scan the two output files for the brief's word list.
# Run: python -I -B -X utf8 scan_words.py <file> [<file> ...]
import re
import sys

WHOLE = [
    r"fields?", r"operators?", r"flux(es)?", r"gravitational\s+coupling", r"charge\s+coupling",
    r"laws?", r"process(es|ed|ing)?", r"event\s+horizons?", r"light\s+cones?", r"pull(s|ed|ing)?",
    r"weight(s|ed|ing)?", r"matters?", r"histor(y|ies|ical|ically)", r"stor(e|es|ed|ing|age)",
    r"merge(s|d)?", r"merging", r"count(s|ed|ing)?", r"stages?", r"shape(s|d)?", r"bookkeeping",
    r"record(s|ed|ing)?", r"arriv(e|es|ed|ing|al)", r"late", r"propagat(e|es|ed|ing|ion)",
    r"travel(s|ed|led|ing|ling)?",
]
SUB = ["field", "operator", "flux", "weight", "histor", "record", "store", "merge", "count",
       "matter", "process", "stage", "shape", "bookkeep", "operatorname", "pull"]

pat_whole = re.compile(r"\b(" + "|".join(WHOLE) + r")\b", re.IGNORECASE)
for path in sys.argv[1:]:
    text = open(path, encoding="utf-8").read()
    lines = text.splitlines()
    print("==", path)
    n = 0
    for i, line in enumerate(lines, 1):
        for m in pat_whole.finditer(line):
            n += 1
            print(f"WHOLE line {i}: {m.group(0)!r}: ...{line[max(0, m.start() - 60):m.end() + 60]}...")
    for i, line in enumerate(lines, 1):
        low = line.lower()
        for s in SUB:
            j = low.find(s)
            while j != -1:
                word = re.search(r"\w*$", low[:j]).group(0) + re.match(r"\w*", low[j:]).group(0)
                print(f"SUBSTRING line {i}: {s!r} in {word!r}")
                j = low.find(s, j + 1)
    print("whole-word hits:", n)
