"""CHECK-EDGE-CLOCK, script ce2: the author's words quoted in EDGE_CLOCK.md section 1, and in this
check's report, looked up word for word in the archive (CW) and in ROOT_HINTS (W-0051).

Run with: python -I -B -X utf8 ce2_quotes.py <file.md> [<file.md> ...]
For every line that begins with "The author (" (after optional list markers), it takes the message
label (msg_NNN or W-NNNN) and every double-quoted string on that line, and searches the archive file
of that label for the string as typed. Prints FOUND or NOT FOUND per string.
"""
import glob
import os
import re
import sys

CW = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"
ROOT = r"RULES\PHYSICS_SPRINT_ONE_v0.1\root\ROOT_HINTS_v0.1.md"


def source_text(label):
    if label.startswith("W-"):
        with open(ROOT, encoding="utf-8") as fh:
            return fh.read()
    num = label.split("_")[1]
    hits = glob.glob(os.path.join(CW, f"msg_{num}_*"))
    if not hits:
        return None
    return "\n".join(open(h, encoding="utf-8").read() for h in hits)


def norm(s):
    # the archive keeps straight quotes; compare with curly quotes made straight
    return s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')


total = found = 0
for path in sys.argv[1:]:
    print(f"=== {path}")
    with open(path, encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            if "The author (" not in line:
                continue
            for seg in line.split("The author (")[1:]:
                m = re.search(r"(msg_\d+|W-\d+)", seg[:120])
                if not m:
                    continue
                label = m.group(1)
                src = source_text(label)
                # the quoted strings that belong to this segment
                quotes = re.findall(r'"([^"]{8,})"', seg)
                for q in quotes:
                    total += 1
                    ok = src is not None and norm(q) in norm(src)
                    found += ok
                    print(f"line {n} {label}: {'FOUND' if ok else 'NOT FOUND'}: {q[:70]}")
print(f"\n{found} of {total} quoted strings found word for word")
