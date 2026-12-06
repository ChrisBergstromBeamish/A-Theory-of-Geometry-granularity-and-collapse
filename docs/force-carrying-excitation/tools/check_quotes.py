# check_quotes.py: the author's quotations on the page of `force-carrying-excitation` against his archives,
# word for word. Read only (it writes ..\page_visible.txt and its own output, ..\CHECKS_quotes.txt).
# Adapted for BUILD-force-carrying-excitation (6 December 2026) from GR-Dec 3\doc3\tools\check_quotes.py,
# part 1 only (this page quotes no printed lines of Einstein's, so doc3's part 2 is left out); doc3 is
# not changed. It writes the text a reader sees (as project\tools\check_words.py reads it), finds every
# stretch of a line led by "The author (" and takes each quotation in double quotation marks there;
# looks each one up in the two archives of his messages (GR-Dec 3\chris_words\ and
# PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\) and in the register of his earlier words
# (root\IDEA_HINTS_v0.1.md), with runs of white space read as one space and curly quotation marks read
# as straight ones; a quotation with "..." or "…" in it is looked up piece by piece.
# It prints every quotation and whether it was found, and the number not found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
GR = os.path.normpath(os.path.join(DOC, "..", "..", ".."))
PAGE = os.path.join(DOC, "force-carrying-excitation.html")
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
REGISTERS = [r"RULES\PHYSICS_SPRINT_ONE_v0.1\root\IDEA_HINTS_v0.1.md"]
sys.path.insert(0, os.path.join(GR, "project", "tools"))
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
    with open(os.path.join(DOC, "page_visible.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))
    blob = []
    for a in ARCHIVES:
        for name in sorted(os.listdir(a)):
            if name.lower().endswith(".txt"):
                with open(longpath(os.path.join(a, name)), encoding="utf-8", errors="replace") as fh:
                    blob.append(norm(fh.read()))
    for r in REGISTERS:
        with open(r, encoding="utf-8", errors="replace") as fh:
            blob.append(norm(fh.read()))
    blob = "\n".join(blob)
    total = missing = 0
    for n, line in enumerate(lines, 1):
        if "The author (" not in line:
            continue
        seg = line[line.index("The author ("):]
        for q in re.finditer(r'"([^"]+)"', seg):
            words = norm(q.group(1))
            if len(words) < 8:
                pieces = [words]
            else:
                pieces = [p.strip() for p in re.split(r"\.\.\.|…", words) if p.strip()]
            for piece in pieces:
                total += 1
                ok = piece in blob
                if not ok:
                    missing += 1
                say("%s  line %d  %s" % ("FOUND    " if ok else "NOT FOUND", n, piece[:110]))
    say("the author's quotations checked: %d; not found in the archives: %d" % (total, missing))
    with open(os.path.join(DOC, "CHECKS_quotes.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
