# Scan the two output files of the second check for the words this work does not use.
# Run: python -I -B -X utf8 scan_words.py <file> [<file> ...]
import re
import sys

PATTERNS = [
    r"\bfields?\b", r"operator", r"\bflux", r"\blaws?\b", r"\bprocess", r"\bweight", r"\bmatters?\b",
    r"\bhistor", r"\bstor(e|es|ed|ing)\b", r"merg", r"\bcount(s|ed|ing|able|ably)?\b", r"\baccount",
    r"\bstages?\b", r"\bshape", r"bookkeeping", r"\bpull", r"\brecord", r"event horizon", r"light[ -]cone",
    r"gravitational coupling", r"charge coupling", r"electric coupling", r"coupling",
    r"\barriv", r"\blate\b", r"propagat", r"\btravel",
]

total = 0
for path in sys.argv[1:]:
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    for no, line in enumerate(lines, 1):
        for pat in PATTERNS:
            for m in re.finditer(pat, line, flags=re.IGNORECASE):
                total += 1
                s = max(0, m.start() - 40)
                print("%s:%d: [%s] ...%s..." % (path.split("\\")[-1].split("/")[-1], no, pat, line[s:m.end() + 40]))
print("hits:", total)
