# Scan the two files of the second check for the brief's word lists.
# Run: python -I -B -X utf8 scan_words.py <file> [<file> ...]
import re
import sys

BANNED = [
    r"fields?", r"operators?", r"fluxes", r"flux",
    r"gravitational coupling", r"charge coupling",
    r"laws?", r"process(es|ed|ing)?",
    r"event horizons?", r"light cones?",
    r"pull(s|ed|ing)?",
    r"weight(s|ed|ing)?", r"matters?", r"histor(y|ies)",
    r"stor(e|es|ed|ing|age)", r"merg(e|es|ed|ing)",
    r"count(s|ed|ing)?", r"stages?", r"shap(e|es|ed)",
    r"bookkeeping", r"record(s|ed|ing)?",
]
# words that may stand only where the textbook says so (reviewed by hand)
REVIEW = [r"arriv(e|es|ed|al|ing)", r"late", r"later", r"propagat\w*", r"travel\w*",
          r"\\operatorname", r"\\mathrm", r"count\w*", r"stor\w*", r"field\w*"]

def scan(path):
    text = open(path, encoding="utf-8").read()
    lines = text.splitlines()
    hits = 0
    for n, line in enumerate(lines, 1):
        for pat in BANNED:
            for m in re.finditer(r"(?i)\b" + pat + r"\b", line):
                hits += 1
                print(f"BANNED {path.split(chr(92))[-1]}:{n}: '{m.group(0)}' ... {line[max(0, m.start()-50):m.end()+50]}")
    for n, line in enumerate(lines, 1):
        for pat in REVIEW:
            for m in re.finditer(r"(?i)" + pat, line):
                print(f"REVIEW {path.split(chr(92))[-1]}:{n}: '{m.group(0)}' ... {line[max(0, m.start()-50):m.end()+50]}")
    print(f"{path.split(chr(92))[-1]}: {hits} banned-word hits")

for p in sys.argv[1:]:
    scan(p)
