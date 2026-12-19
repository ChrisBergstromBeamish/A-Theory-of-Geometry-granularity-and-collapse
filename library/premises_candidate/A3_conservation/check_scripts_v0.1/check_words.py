"""Scan a markdown file for the words the brief bars from the writer's own sentences.

Usage: python -I -B -X utf8 check_words.py <file> [--raw]
Without --raw, it first removes what is not the writer's own: block quotations (lines that
start with ">"), code spans in backticks, and text between straight double quotes (paired left
to right on each line). It prints every remaining hit with its line, for reading by hand.
With --raw it removes nothing and prints the hits whose line has no quotation mark, so that a
wrong pairing of quotes cannot hide a hit.
"""
import re
import sys

SUBSTRINGS = ["field", "operator", "flux", "gravitational coupling", "charge coupling",
              "process", "event horizon", "light cone", "pull", "weight", "matter",
              "histor", "store", "merge", "count", "stage", "shape", "bookkeeping", "record"]
WORDS = [r"\blaws?\b", r"\blate\b", r"\barrives?\b", r"\barriving\b", r"\bpropagat\w*",
         r"\btravel\w*", r"\blaw\w*"]

path = sys.argv[1]
raw = "--raw" in sys.argv
hits = 0
with open(path, encoding="utf-8") as h:
    for no, line in enumerate(h, 1):
        text = line
        if raw:
            if '"' in text or text.startswith(">") or "`" in text:
                continue
        else:
            if text.startswith(">"):
                continue
            text = re.sub(r"`[^`]*`", " ", text)
            text = re.sub(r'"[^"]*"', " ", text)
        low = text.lower()
        found = [w for w in SUBSTRINGS if w in low]
        found += [w for w in WORDS if re.search(w, low)]
        if found:
            hits += 1
            print(f"line {no}: {sorted(set(found))}: {text.strip()[:220]}")
print(f"done; {hits} lines with hits")
