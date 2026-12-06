# check_quotes.py: the author's quotations on the page of `collapse-minimum-step` against his archives, word for word.
# Read only (it writes ..\reviews\BUILD-collapse-minimum-step_work\page_visible.txt and CHECKS_quotes.txt).
# Adapted from docs\object-granularity\tools\check_quotes.py: the text a reader sees (as project\tools\check_words.py
# reads it); every stretch led by "The author (" and each quotation in double quotation marks there, looked up in the
# two archives of his messages, in the register of his earlier words, and (for this rebuild) in the text of his
# published page, Bridge/Minimum-Collapse-Step version 1.0, with runs of white space read as one space; a quotation
# with "…" or "..." in it is looked up piece by piece.
# Exit 1 if any quotation is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
GRDEC3 = os.path.dirname(os.path.dirname(os.path.dirname(DOC)))
PAGE = os.path.join(DOC, "collapse-minimum-step.html")
WORK = os.path.join(DOC, "reviews", "BUILD-collapse-minimum-step_work")
ARCHIVES = [os.path.join(GRDEC3, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
REGISTERS = [r"RULES\PHYSICS_SPRINT_ONE_v0.1\root\IDEA_HINTS_v0.1.md",
             # his published page (the earlier form of this document), the source of his approved prose here
             r"SITES\general-relativity\Bridge\Minimum-Collapse-Step"
             r"\Minimum-Collapse-Step.md"]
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
        else:
            say("register not found:", os.path.basename(r))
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
