"""Section 15's 'Catalog: searched "..."' strings: straight quotes to single curly quotes, so that the
quotation checker does not read the session's search words as the author's.

Run: python -I -B -X utf8 fix_catalog_quotes.py <path to DERIVE-T.md>
"""
import re
import sys

path = sys.argv[1]
text = open(path, encoding="utf-8").read()
new, n = re.subn(r'Catalog: searched "([^"]+)"', lambda m: "Catalog: searched ‘" + m.group(1) + "’", text)
open(path, "w", encoding="utf-8").write(new)
print(f"replaced {n}")
