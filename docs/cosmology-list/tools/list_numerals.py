# list_numerals.py: prints the hits that project\tools\check_numbers.py sets apart as NUMERAL and QUOTED (it
# reports only their totals), so that each can be read; written 6 December 2026 (BUILD wave 8). Read only.
# Number words are printed whole; digits are grouped by the word they stand in, so that dates, section numbers and
# row names can be read at a glance.
# Run: python -I -B -X utf8 list_numerals.py
import collections
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(os.path.dirname(HERE), "cosmology-list.html")
TOOLS = r"GR\project\tools"
sys.path.insert(0, TOOLS)
from check_numbers import audit  # noqa: E402


def main():
    h = audit(PAGE)
    words = [x for x in h["NUMERAL"] if not x[2][:1].isdigit()]
    digits = [x for x in h["NUMERAL"] if x[2][:1].isdigit()]
    print("NUMERAL words:", len(words))
    for n, kind, w, ctx in words:
        print("  line %d [%s] ...%s..." % (n, w, ctx))
    print("NUMERAL digits:", len(digits), "(by value)")
    c = collections.Counter(x[2] for x in digits)
    print("  " + ", ".join("%s x%d" % kv for kv in sorted(c.items())))
    print("QUOTED:", len(h["QUOTED"]))
    for n, kind, w, ctx in h["QUOTED"]:
        print("  line %d [%s] ...%s..." % (n, w, ctx[:90]))


if __name__ == "__main__":
    main()
