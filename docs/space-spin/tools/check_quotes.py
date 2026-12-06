# check_quotes.py: the author's quotations on the page of `space-spin` against his archives, word for word.
# Read only (it writes ..\reviews\BUILD-space-spin_work\page_visible.txt and CHECKS_quotes.txt).
# Copied from docs\object-granularity\tools\check_quotes.py with this document's names.
# Adapted from GR-Dec 3\doc3\tools\check_quotes.py, part 1 (this page quotes no printed lines of Einstein's):
# the text a reader sees (as project\tools\check_words.py reads it); every stretch led by "The author (" and
# each quotation in double quotation marks there, looked up in the two archives of his messages and in the
# register of his earlier words, with runs of white space read as one space; a quotation with "…" or "..." in
# it is looked up piece by piece.
# Exit 1 if any quotation is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
GRDEC3 = os.path.dirname(os.path.dirname(os.path.dirname(DOC)))
PAGE = os.path.join(DOC, "space-spin.html")
WORK = os.path.join(DOC, "reviews", "BUILD-space-spin_work")
ARCHIVES = [os.path.join(GRDEC3, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
REGISTERS = [r"RULES\PHYSICS_SPRINT_ONE_v0.1\root\IDEA_HINTS_v0.1.md",
             # the decisions file holds the author's words of 7 November 2026 (rows RL-580, RL-593), before the archives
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
    os.makedirs(WORK, exist_ok=True)
    with open(os.path.join(WORK, "page_visible.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))
    blob = []
    for a in ARCHIVES:
        for name in sorted(os.listdir(a)):
            if name.lower().endswith(".txt"):
                with open(longpath(os.path.join(a, name)), encoding="utf-8", errors="replace") as fh:
                    blob.append(norm(fh.read()))
    for r in REGISTERS:
        if os.path.isfile(r):
            with open(r, encoding="utf-8", errors="replace") as fh:
                blob.append(norm(fh.read()))
    blob = "\n".join(blob)
    total = missing = 0
    for n, line in enumerate(lines, 1):
        for seg in line.split("The author (")[1:]:
            for q in re.finditer(r'"([^"]+)"', seg):
                words = norm(q.group(1))
                pieces = [words] if len(words) < 8 else [p.strip() for p in re.split(r"\.\.\.|…", words) if p.strip()]
                for piece in pieces:
                    total += 1
                    ok = piece in blob
                    if not ok:
                        missing += 1
                    say("%s  line %d  %s" % ("FOUND    " if ok else "NOT FOUND", n, piece[:110]))
    say("the author's quotations checked: %d; not found in the archives: %d" % (total, missing))
    with open(os.path.join(WORK, "CHECKS_quotes.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
