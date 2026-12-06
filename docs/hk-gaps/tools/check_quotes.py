"""check_quotes.py: the author's quotations on hk-gaps.html (each line "The author (date): "..."" in a p.hint), each
against his archive (the two folders) and, for his decision rows, against DECISIONS.md. Adapted by BUILD-hk-gaps
(build wave 8, 6 December 2026) from ..\\SPEC_work\\check_quotes.py, which reads the SPECs. Reads only; prints, and
writes its output beside the other checks.

    python -I -B -X utf8 check_quotes.py
"""
import html
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "hk-gaps.html")
OUTFILE = os.path.join(ART, "reviews", "BUILD-hk-gaps_work", "CHECKS_quotes.txt")
ARCHIVES = [r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12",
            r"GR\chris_words"]
DECISIONS = r"RULES\DECISIONS.md"


def norm(s):
    return re.sub(r"\s+", " ", s.replace("\u201c", '"').replace("\u201d", '"').replace("\u2019", "'")).strip()


def blob_of(paths):
    out = []
    for a in paths:
        if os.path.isfile(a):
            out.append(norm(io.open(a, encoding="utf-8", errors="replace").read()))
            continue
        for dp, _, fs in os.walk(a):
            for f in sorted(fs):
                out.append(norm(io.open(os.path.join(dp, f), encoding="utf-8", errors="replace").read()))
    return "\n".join(out)


def main():
    arc = blob_of(ARCHIVES) + "\n" + blob_of([DECISIONS])
    page = io.open(PAGE, encoding="utf-8").read()
    hints = [html.unescape(re.sub(r"<[^>]+>", "", h)) for h in re.findall(r'(?s)<p class="hint">(.*?)</p>', page)]
    out = []
    found = missing = 0
    for h in hints:
        m = re.match(r'The author \(([^)]*)\):\s*"(.*)"\s*$', h.strip(), re.S)
        if not m:
            out.append("NOT A QUOTATION LINE: %s" % h[:120])
            missing += 1
            continue
        q = m.group(2)
        pieces = [x.strip().rstrip(".,;:") for x in re.split(r"\s*\u2026\s*|\s*\.\.\.\s*", q)]
        for piece in pieces:
            if len(piece) < 12:
                continue
            if norm(piece) in arc:
                found += 1
                out.append("FOUND      (%s) %s" % (m.group(1), piece[:110]))
            else:
                missing += 1
                out.append("NOT FOUND  (%s) %s" % (m.group(1), piece[:140]))
    out.append("quotations found: %d; not found: %d" % (found, missing))
    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()
