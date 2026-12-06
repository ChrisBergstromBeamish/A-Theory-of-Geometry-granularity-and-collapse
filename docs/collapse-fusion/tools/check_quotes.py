# check_quotes.py: the author's quotations on collapse-fusion.html against his archives, word for word.
# Read only (it writes ..\page_visible.txt and its own output, ..\CHECKS_quotes.txt).
# Adapted 6 December 2026 from docs\force-weak-overlap\tools\check_quotes.py (itself from GR-Dec 3\doc3\tools\;
# neither is changed): part 1 only; this page quotes no printed lines of Einstein's. One register is added:
# the design-engine DECISIONS.md, which holds his words of 6 November 2026 on what a collision is (RL-502).
# Writes the text a reader sees (as GR-Dec 3\project\tools\check_words.py reads it) to ..\page_visible.txt;
# finds every stretch of the visible text led by "The author (" and takes each quotation in straight double
# quotation marks there; looks each one up in the two archives of his messages (GR-Dec 3\chris_words\ and
# PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\) and in the register of his earlier words, with runs of
# white space read as one space and curly quotation marks read as straight ones; a quotation with "..." or "…"
# in it is looked up piece by piece.
# Prints every quotation and whether it was found, and the number not found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
GRDEC3 = os.path.dirname(os.path.dirname(os.path.dirname(ART)))
PAGE = os.path.join(ART, "collapse-fusion.html")
ARCHIVES = [os.path.join(GRDEC3, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
REGISTERS = [r"RULES\PHYSICS_SPRINT_ONE_v0.1\root\IDEA_HINTS_v0.1.md",
             r"RULES\DECISIONS.md"]
sys.path.insert(0, os.path.join(GRDEC3, "project", "tools"))
from check_words import visible_text  # noqa: E402  (read only)

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip()


def longpath(p):
    p = os.path.abspath(p)
    if os.name == "nt" and len(p) >= 250 and not p.startswith("\\\\?\\"):
        return "\\\\?\\" + p
    return p


def main():
    lines = visible_text(PAGE)
    with open(os.path.join(ART, "page_visible.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))
    blob = []
    for a in ARCHIVES:
        for name in sorted(os.listdir(a)):
            if name.lower().endswith(".txt"):
                with open(longpath(os.path.join(a, name)), encoding="utf-8", errors="replace") as fh:
                    blob.append(norm(fh.read()))
    for r in REGISTERS:
        if os.path.exists(r):
            with open(r, encoding="utf-8", errors="replace") as fh:
                blob.append(norm(fh.read()))
    blob = "\n".join(blob)
    total = missing = 0
    for n, line in enumerate(lines, 1):
        if "The author (" not in line:
            continue
        seg = line[line.index("The author ("):]
        for q in re.finditer(r'"([^"]+)"', seg):
            text = norm(q.group(1))
            pieces = [p.strip() for p in re.split(r"\.\.\.|…", text) if p.strip()] if len(text) >= 8 else [text]
            for piece in pieces:
                total += 1
                ok = piece in blob
                if not ok:
                    missing += 1
                say("%s  line %d  %s" % ("FOUND    " if ok else "NOT FOUND", n, piece[:120]))
    say("the author's quotations checked: %d; not found in the archives: %d" % (total, missing))
    with open(os.path.join(ART, "CHECKS_quotes.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
