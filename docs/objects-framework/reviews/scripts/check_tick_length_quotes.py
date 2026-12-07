"""CHECK-TICK-LENGTH: every quotation of the author in DERIVE-TICK-LENGTH against his archive.

For each line of the derivation that names a message (msg_NNNN), every double-quoted string on
that line is searched, whitespace and quotation marks normalised, in the archive files of the
messages the line names (both archives). A string not found there is printed for reading by eye:
it may be the session's words, a registry phrase, or a misquotation.

Run: python -I -B -X utf8 check_tick_length_quotes.py
"""

import pathlib
import re

DERIV = pathlib.Path(r"TR\docs\objects-framework\derive\DERIVE-TICK-LENGTH.md")
ARCH = [pathlib.Path(r"GR\chris_words"),
        pathlib.Path(r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12")]


def norm(s):
    s = s.replace("\u201c", '"').replace("\u201d", '"').replace("\u2018", "'").replace("\u2019", "'")
    s = s.replace("\\(", "(").replace("\\)", ")")
    return re.sub(r"\s+", " ", s).strip()


files = {}
for root in ARCH:
    for p in root.iterdir():
        if p.is_file():
            for m in re.findall(r"msg_(\d+)", p.name):
                files.setdefault(m, []).append(p)

found, missing = 0, []
for ln, line in enumerate(DERIV.read_text(encoding="utf-8").splitlines(), 1):
    ids = set(re.findall(r"msg_(\d+)", line))
    if not ids:
        continue
    quotes = re.findall(r'"([^"]{6,})"', line)
    for q in quotes:
        nq = norm(q).rstrip(".,")
        hit = False
        for i in ids:
            for p in files.get(i, []):
                if nq in norm(p.read_text(encoding="utf-8", errors="replace")):
                    hit = True
                    break
            if hit:
                break
        if hit:
            found += 1
        else:
            missing.append((ln, sorted(ids), q))

print(f"FOUND {found}")
for ln, ids, q in missing:
    print(f"NOT-IN-NAMED-FILES line {ln} msg {','.join(ids)}: \"{q[:160]}\"")
print(f"NOT FOUND {len(missing)}")
