"""aar4_quotes.py -- DERIVE-ACTION-AT-ONCE-RULERS: every quotation of the author, found word for word in the archive.

Run: python -I -B -X utf8 aar4_quotes.py   (writes aar4_quotes_output.txt beside itself)

Each line of the derivation that begins with 'The author (' carries one quotation, between the first '"' after
'): ' and the last '"' of the line. Each is searched, as a fixed string with runs of white space made one space, in
the file of the archive GR-Dec 3\\chris_words whose name starts with its message number.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.join(HERE, "..", "DERIVE-ACTION-AT-ONCE-RULERS.md")
ARCH = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "..", "chris_words"))
OUT = os.path.join(HERE, "aar4_quotes_output.txt")


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


lines, results = [], []
names = sorted(os.listdir(ARCH))
for ln in open(DOC, encoding="utf-8"):
    if not ln.startswith("The author ("):
        continue
    mnum = re.search(r"msg_(\d+)", ln)
    q = ln[ln.index('): "') + 4: ln.rindex('"')]
    files = [n for n in names if mnum and (n.startswith(f"msg_{mnum.group(1)}_") or re.match(rf"msg_\d+_{mnum.group(1)}_", n))]
    text = " ".join(norm(open(os.path.join(ARCH, f), encoding="utf-8").read()) for f in files)
    ok = bool(files) and norm(q) in text
    results.append(ok)
    lines.append(f"msg_{mnum.group(1) if mnum else '?'} in {files[0] if files else 'NO FILE'}: {ok}  [{norm(q)[:70]}...]")

lines.append("")
lines.append(f"SUMMARY: {sum(results)} of {len(results)} found word for word; all found: {all(results)}")
with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
