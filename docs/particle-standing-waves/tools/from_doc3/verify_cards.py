# verify_cards.py: Appendix C of Document 3 against the Lean source. Read only (it writes its own
# output to doc3\CHECKS_verify_cards.txt).
# Adapted from doc6\tools\verify_cards.py (3 December 2026); doc6 is not changed.
# For every card of the assembled page: the name, the statement and the docstring, with the page's
# tags taken away and its character references read back, have to equal the declaration in
# cards.json and in the local clone of the public repository (what each card's link opens),
# character for character; the statement has to start at the card's line and the docstring to stand
# directly above it. A docstring the build held back (DOCSTRINGS_HELD.txt) must be listed there.
# The working copy is compared too: a difference there is reported (NOTE), not failed.
# Run: python -I -B -X utf8 verify_cards.py
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(os.path.dirname(ART), "Document_3_The_Two_Circumstances_in_Which_Einsteins_Definition_of_Conservation_Holds.html")
GEM = "LEAN/gemini"
PUB = "SITES/lean-proofs/general-relativity"

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def plain(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def main():
    with open(PAGE, encoding="utf-8", newline="") as fh:
        page = fh.read()
    with open(os.path.join(ART, "cards.json"), encoding="utf-8") as fh:
        cards = json.load(fh)["cards"]
    by = {}
    for c in cards:
        by.setdefault(c["name"], []).append(c)
    blocks = re.findall(r'<div class="card" id="c-([^"]+)">(.*?)\n</div>', page, flags=re.S)
    bad = 0
    notes = 0
    files = {}
    for cid, body in blocks:
        name = html.unescape(cid)
        full = plain(re.search(r"<h3>(.*?)</h3>", body, flags=re.S).group(1))
        m = re.search(r'<a class="ll" href="[^"]*#L(\d+)"><code>([^<]+)</code>, line (\d+)</a>', body)
        if not m:
            say("FAIL", name, "has no link to its file and line")
            bad += 1
            continue
        rel, line = html.unescape(m.group(2)), int(m.group(3))
        if int(m.group(1)) != line:
            say("FAIL", name, "the link's line and the printed line differ")
            bad += 1
        cand = [c for c in by.get(name, []) if c["file"] == rel and c["line"] == line]
        if len(cand) != 1:
            say("FAIL", name, "is not one declaration of cards.json at", rel, line)
            bad += 1
            continue
        c = cand[0]
        if full != c["full"]:
            say("FAIL", name, "full name differs")
            bad += 1
        pres = re.findall(r'<pre class="src">(.*?)</pre>', body, flags=re.S)
        st = plain(pres[0])
        if st != c["statement"].replace("\r", ""):
            say("FAIL", name, "statement differs from cards.json")
            bad += 1
        doc = c["doc"]
        if doc and len(pres) == 1 and "It is not printed here" in body:
            # a docstring held back because the number check or the word check flags the library's
            # words in it (build.py, DOCSTRINGS_HELD.txt): the list must hold it
            with open(os.path.join(ART, "DOCSTRINGS_HELD.txt"), encoding="utf-8") as fh:
                held_names = {ln.split("\t")[0] for ln in fh if "\t" in ln}
            if name not in held_names:
                say("FAIL", name, "docstring held back but not listed in DOCSTRINGS_HELD.txt")
                bad += 1
            doc = None
        elif doc:
            if len(pres) != 2 or plain(pres[1]) != doc.replace("\r", ""):
                say("FAIL", name, "docstring differs from cards.json")
                bad += 1
        elif len(pres) != 1:
            say("FAIL", name, "a docstring is printed and the source has none")
            bad += 1
        for tag, root in (("public clone", PUB), ("working copy", GEM)):
            key = (tag, rel)
            if key not in files:
                path = os.path.join(root, rel)
                if not os.path.isfile(path):
                    files[key] = None
                else:
                    with open(path, encoding="utf-8", newline="") as fh:
                        files[key] = fh.read().replace("\r", "")
            src = files[key]
            if src is None:
                say("FAIL" if tag == "public clone" else "NOTE", name, "no", tag, "of", rel)
                bad += tag == "public clone"
                continue
            lines = src.split("\n")
            start = sum(len(x) + 1 for x in lines[:line - 1])
            ok_st = src.startswith(st, start)
            ok_doc = (not doc) or src[:start].rstrip("\n").endswith(plain(pres[1]))
            if tag == "public clone":
                if not ok_st:
                    say("FAIL", name, "statement is not the text of", rel, "from line", line, "in the", tag)
                    bad += 1
                if not ok_doc:
                    say("FAIL", name, "docstring does not stand directly above line", line, "in the", tag)
                    bad += 1
            elif not (ok_st and ok_doc):
                where = src.find(st)
                wline = src[:where].count("\n") + 1 if where >= 0 else None
                say("NOTE", name, "in the working copy of", rel, "stands at line", wline,
                    "(public clone: line %d); the statement text is %s" % (line, "the same" if where >= 0 else "DIFFERENT"))
                notes += 1
    say("cards on the page: %d; compared with cards.json and with the public clone (and the working copy: %d notes)"
        % (len(blocks), notes))
    say("PROBLEMS", bad)
    with open(os.path.join(ART, "CHECKS_verify_cards.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
