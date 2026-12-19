"""Check the inline quotations of a markdown file against the sources of check_quotes.py.

Usage: python -I -B -X utf8 check_inline_quotes.py <markdown file>
Every text between two straight double quotes on one line, 25 characters or longer, outside
block quotations, is cut at "..." and each piece of 12 or more characters is looked up, with
runs of white space made single. Pairs of quotes are taken left to right, so a quotation that
holds a quotation of its own can be cut wrongly; the lines printed are then read by hand.
"""
import re
import sys

sys.argv_saved = list(sys.argv)
import importlib.util
spec = importlib.util.spec_from_file_location(
    "cq", __file__.replace("check_inline_quotes.py", "check_quotes.py"))
# Build the corpus by running the module's top part with a dummy file.
src = open(spec.origin, encoding="utf-8").read()
top = src.split("md = sys.argv[1]")[0]
ns = {}
exec(compile(top, spec.origin, "exec"), ns)
big = ns["big"]
norm = ns["norm"]

md = sys.argv_saved[1]
bad = 0
with open(md, encoding="utf-8") as h:
    for no, line in enumerate(h, 1):
        if line.startswith(">"):
            continue
        for m in re.finditer(r'"([^"]{25,}?)"', line):
            for piece in m.group(1).split("..."):
                piece = norm(piece)
                if len(piece) < 12:
                    continue
                if piece not in big:
                    bad += 1
                    print(f"line {no}: NOT FOUND: {piece[:150]}")
print(f"done; {bad} pieces not found")
