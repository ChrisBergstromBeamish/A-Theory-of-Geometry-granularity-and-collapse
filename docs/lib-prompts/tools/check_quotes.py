# check_quotes.py: the quotations on lib-prompts.html against their sources, word for word. Read only (it
# writes ..\reviews\CHECKS_quotes.txt). Written for BUILD-lib-prompts (build wave 8, 6 December 2026), on the
# model of docs\force-gravity-overlap\tools\check_quotes.py (not changed).
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for
#      quotations in curly quotation marks; each is looked up in the two archives of his messages, with
#      runs of white space read as one space and straight and curly quotation marks read alike.
#   2. The quotations of files (FILE_QUOTES below): each must stand on the page and in its file.
#   3. The quoted output of the cleaning program's --check (it writes nothing): the program is run and its
#      last line must equal the words on the page.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(ART))
GR = os.path.dirname(TR)
STANDING = os.path.join(os.path.expanduser("~"), "projects", "design-engine-round-loop")
PAGE = os.path.join(ART, "lib-prompts.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_quotes.txt")
ARCHIVES = [os.path.join(GR, "chris_words"),
            os.path.join(STANDING, "PHYSICS_SPRINT_ONE_v0.1", "wp10_gr", "chris_words_2026-11-12")]
RULES_FILE = os.path.join(STANDING, "PHYSICS_RULES.md")
FILE_QUOTES = [
    ("No smuggling, and every law is a red flag.", RULES_FILE),
    ("Your job is to find exactly where the premises of general relativity stop holding, and to extend past them.",
     RULES_FILE),
    ("No watering down.", RULES_FILE),
    ("Always full precision.", RULES_FILE),
    ("Fewest proofs, general case.", RULES_FILE),
    ("GR work:", RULES_FILE),
    ("We extend established physics", RULES_FILE),
    ("Every AI agent, before any work on general relativity in this project: deriving, checking, writing Lean, "
     "writing or reviewing a page.", os.path.join(STANDING, "GR_PROMPT.md")),
    ("DIVISION TEST: passed", os.path.join(TR, "tools", "codex_dispatch.py")),
    ("Not yet run.", os.path.join(GR, "AI-reviews", "index.html")),
    ("The author's standing protocol, sent with every prompt of this project",
     os.path.join(GR, "AI-reviews", "document-1", "ROUND_1_MESSAGE.md")),
    ("the standing instructions and templates only", os.path.join(TR, "plan", "04_QUESTIONS_FOR_CHRIS.md")),
    ("the published review prompt", os.path.join(TR, "library", "prompts_candidate", "INDEX.md")),
    ("To be written", os.path.join(TR, "README.md")),
]
sys.path.insert(0, HERE)
from pagetext import Page  # noqa: E402

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip().lower()


def corpus():
    texts = []
    for root in ARCHIVES:
        for dp, _dn, fns in os.walk(root):
            for fn in fns:
                if fn.endswith((".txt", ".md")):
                    with open(os.path.join(dp, fn), encoding="utf-8", errors="replace") as fh:
                        texts.append(norm(fh.read()))
    return texts


def main():
    with open(PAGE, encoding="utf-8") as fh:
        pg = Page(fh.read())
    texts = corpus()
    bad = 0
    n = 0
    say("1. The author's words")
    for _s0, _e0, line in pg.lines():
        for m in re.finditer(r"The author \(([^)]*)\)", line):
            tail = line[m.end():]
            nxt = tail.find("The author (")
            if nxt >= 0:
                tail = tail[:nxt]
            found_any = False
            for q in re.findall(r"“(.*?)”", tail):
                found_any = True
                n += 1
                ok = any(norm(q) in t for t in texts)
                if not ok:
                    bad += 1
                say("%s  (%s)  %s" % ("ok  " if ok else "MISSING", m.group(1), q[:150]))
            if not found_any:
                say("NOTE no quotation after: The author (%s)" % m.group(1))
    say("quotations of the author: %d, not found: %d" % (n, bad))

    say("\n2. Quotations of files")
    text = norm(pg.text)
    for q, path in FILE_QUOTES:
        with open(path, encoding="utf-8", errors="replace") as fh:
            src = norm(fh.read())
        on_page = norm(q) in text
        in_src = norm(q) in src
        if not (on_page and in_src):
            bad += 1
        say("%s on the page: %s; in %s: %s  %s" % ("ok  " if on_page and in_src else "FAIL", on_page,
                                                   os.path.basename(path), in_src, q[:100]))

    say("\n3. The cleaning program's --check (writes nothing)")
    r = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", os.path.join(TR, "tools", "clean_prompts.py"),
                        "--check"], capture_output=True, text=True, encoding="utf-8")
    last = (r.stdout.strip().splitlines() or [""])[-1]
    ok = r.returncode == 0 and norm(last) in text
    if not ok:
        bad += 1
    say("%s exit %d; its last line: %r; on the page: %s" % ("ok  " if ok else "FAIL", r.returncode, last,
                                                            norm(last) in text))
    say("\nNOT FOUND", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
