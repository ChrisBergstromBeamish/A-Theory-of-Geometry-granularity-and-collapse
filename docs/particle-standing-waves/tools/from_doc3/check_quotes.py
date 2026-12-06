# check_quotes.py: the quotations on Document 3 against their sources, word for word. Read only (it
# writes doc3\page_visible.txt and its own output, doc3\CHECKS_quotes.txt).
# Adapted from doc6\tools\check_quotes.py (3 December 2026); doc6 is not changed.
#   1. The author's words, as Document 6's program: writes the text a reader sees (as
#      project\tools\check_words.py reads it) to doc3\page_visible.txt; finds every stretch of the
#      visible text led by "The author (" and takes each quotation in double quotation marks there;
#      looks each one up in the two archives of his messages (GR-Dec 3\chris_words\ and
#      PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\) and in the register of his earlier
#      words (root\IDEA_HINTS_v0.1.md), with runs of white space read as one space; a quotation with
#      "..." or "…" in it is looked up piece by piece.
#   2. His printed lines (Einstein, Schwarzschild, Bose): the text of every <span class="pr">, with one
#      pair of surrounding quotation marks („“, "", “”) taken off, is split on " … " and on "; " into
#      pieces; every piece of at least 12 characters must be found in doc3\EXHIBIT.md or
#      doc2\EXHIBIT.md. Both sides are read the same way: white space as one space, the Markdown
#      marks ** and ` taken out. The exhibits are also read with the line numbers of their
#      line-by-line blocks taken out and the lines joined, once with a line-end hyphen joined
#      ("Relativitäts-" + "theorie") and once with it kept ("space-" + "time").
# It prints every quotation and whether it was found, and the number not found; exit 1 if any is
# not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
ROOT = os.path.dirname(ART)
PAGE = os.path.join(ROOT, "Document_3_The_Two_Circumstances_in_Which_Einsteins_Definition_of_Conservation_Holds.html")
ARCHIVES = [os.path.join(ROOT, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
# His words from before the archives begin (12 November 2026) are kept word for word in the register of
# hints (Document 6's program, kept).
REGISTERS = [r"RULES\PHYSICS_SPRINT_ONE_v0.1\root\IDEA_HINTS_v0.1.md"]
EXHIBITS = [os.path.join(ART, "EXHIBIT.md"), os.path.join(ROOT, "doc2", "EXHIBIT.md")]
MIN_PIECE = 12
sys.path.insert(0, os.path.join(ROOT, "project", "tools"))
sys.path.insert(0, HERE)
from check_words import visible_text  # noqa: E402  (read only)
from pagetext import Page  # noqa: E402

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip()


def norm_pr(s):
    """For the printed lines: white space as one space and the Markdown marks out; every other
    character as it stands (the printed quotation marks „ “ ’ are kept)."""
    return re.sub(r"\s+", " ", s.replace("**", "").replace("`", "")).strip()


def exhibit_readings(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read().replace("\r", "")
    readings = [norm_pr(text)]

    def blocks(joiner):
        def one(m):
            lines = m.group(1).split("\n")
            lines = [re.sub(r"^ ?\d{1,2}  ", "", ln) for ln in lines]
            body = "\n".join(lines)
            body = re.sub(r"-\n\s*", joiner, body)
            return " " + body.replace("\n", " ") + " "
        return re.sub(r"```text\n(.*?)\n```", one, text, flags=re.S)
    readings.append(norm_pr(blocks("")))
    readings.append(norm_pr(blocks("-")))
    return readings


def longpath(p):
    """A path longer than Windows' 260 characters is opened with the \\\\?\\ prefix."""
    p = os.path.abspath(p)
    if os.name == "nt" and len(p) >= 250 and not p.startswith("\\\\?\\"):
        return "\\\\?\\" + p
    return p


def strip_pair(s):
    s = s.strip()
    for a, b in (("„", "“"), ('"', '"'), ("“", "”"), ("»", "«")):
        if len(s) >= 2 and s.startswith(a) and s.endswith(b):
            return s[len(a):-len(b)]
    return s


def main():
    lines = visible_text(PAGE)
    with open(os.path.join(ART, "page_visible.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))

    # 1. the author's words
    say("1. The author's words")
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

    # 2. his printed lines
    say("\n2. His printed lines (span.pr) against doc3\\EXHIBIT.md and doc2\\EXHIBIT.md")
    readings = []
    for p in EXHIBITS:
        readings.extend(exhibit_readings(p))
    with open(PAGE, encoding="utf-8") as fh:
        pg = Page(fh.read())
    spans = pg.groups(lambda e: e.tag == "span" and "pr" in e.cls)
    n_pieces = n_short = n_miss = 0
    for k, s in enumerate(spans, 1):
        body = strip_pair(norm_pr(s))
        pieces = [p.strip() for p in re.split(r" … |; ", body) if p.strip()]
        for piece in pieces:
            piece_n = norm_pr(piece).strip('"„“”»«').strip()
            if len(piece_n) < MIN_PIECE:
                n_short += 1
                continue
            n_pieces += 1
            ok = any(piece_n in r for r in readings)
            if not ok:
                n_miss += 1
            say("%s  span %d  %s" % ("FOUND    " if ok else "NOT FOUND", k, piece_n[:140]))
    say("span.pr: %d; pieces of at least %d characters checked: %d; shorter pieces not checked: %d; "
        "not found in the exhibits: %d" % (len(spans), MIN_PIECE, n_pieces, n_short, n_miss))
    say("\nNOT FOUND, in all: %d" % (missing + n_miss))
    with open(os.path.join(ART, "CHECKS_quotes.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 1 if (missing or n_miss) else 0


if __name__ == "__main__":
    sys.exit(main())
