# check_quotes.py: the quotations on lib-physics-proofs.html against their sources, word for word. Read only (it
# writes ..\reviews\BUILD-lib-physics-proofs_work\CHECKS_quotes.txt). Adapted from TR\docs\particle-higgs\tools\
# check_quotes.py (itself from particle-electron's, force-gravity-overlap's, quark-attributes' and quark-up's) by
# BUILD-lib-physics-proofs, 6 December 2026; no source is changed. Changes: the page, the output and the list of
# file quotations; a file of a public repository is read at the tag with git; in a source, Markdown's bold
# marks, its link targets and Lean's backticks are read as nothing.
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for quotations
#      in curly quotation marks; each is looked up in the two archives of his messages, with runs of white
#      space read as one space and straight and curly quotation marks read alike.
#   2. The quotations of files (FILE_QUOTES below): each must be on the page and in its file, read the same way.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(ART))
PAGE = os.path.join(ART, "lib-physics-proofs.html")
OUTFILE = os.path.join(ART, "reviews", "BUILD-lib-physics-proofs_work", "CHECKS_quotes.txt")
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
GH = r"SITES"
TAG = "gr-site-v2.26.0"
PP_README = ("physics-proofs", "README.md")
GR_README = ("physics-proofs", "general-relativity/README.md")
LP_README = ("lean-proofs", "README.md")
FILE_QUOTES = [
    ("A physics proof is NOT load bearing. The Lean proof carries the result, because a computer has checked it. "
     "The physics proof is there so that people and AI assistants can follow the logic and the physics. Where the "
     "two differ, the Lean proof leads.", PP_README),
    ("A Lean file and its physics proofs have the same path. Only the repository and the ending differ", PP_README),
    ("One physics proof for each Lean proof, one folder for each project.", PP_README),
    ("The state of every page, GENERAL or MOVED, is in the table", PP_README),
    ("The folders here are the folders of the repository lean-proofs", PP_README),
    ("Each Lean proof has a physics proof", LP_README),
    ("A physics proof is written only for a Lean proof in the smallest set of proofs that carries the documents, "
     "and it is as general as its Lean proof.", GR_README),
    ("Each moved page keeps its address and holds a table that links every old result to its general proof, or to "
     "the general proof to come", GR_README),
    ("The links on the moved pages will be fixed for good in an audit after all the pages are built.", GR_README),
    ("163 general physics proofs stand, in 28 pages", GR_README),
    ("This result covered a specific case", ("physics-proofs", "general-relativity/Proofs/HiddenStaticConstant/Basic.md")),
    ("General (algebra at any place where f ≠ 0)",
     ("physics-proofs", "general-relativity/Proofs/HiddenStaticConstant/StaticConstant.md")),
    ("the clock at the place a runs at the rate of the observer at infinite distance, f(a) = 1, exactly when the "
     "integral of f · dr from a out to infinite distance is zero",
     ("lean-proofs", "general-relativity/Proofs/FieldEquations/SameClock.lean")),
    ("A physics proof is written only for a proof in the minimum set. A lemma that serves a proof is a step inside it.",
     r"RULES\PROOF_GATE.md"),
    ("Each Lean proof of the smallest set has one physics proof: bare bones, marked NOT load bearing, in the same "
     "folders; a lemma is a step inside its proof's physics proof", os.path.join(TR, "docs", "lib-requirements", "SPEC.md")),
    ("hints only; no move until you answer", os.path.join(TR, "docs", "lib-physics-proofs", "SPEC.md")),
    ("Not published: the working reports and derivation files", os.path.join(TR, "docs", "lib-physics-proofs", "SPEC.md")),
    ("LEAN-W3's hand-back and REV-14 for the new files", os.path.join(TR, "plan", "LISTS.md")),
    ("109 links", os.path.join(TR, "plan", "DOCUMENTS.json")),
    ("34 pages, 21 GENERAL and 13 MOVED", os.path.join(TR, "plan", "DOCUMENTS.json")),
    ("Every verdict is to be confirmed by reading", os.path.join(GR, "project", "LEAN_GENERALITY_VERDICTS.md")),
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


def clean_source(s):
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)      # Markdown links: their text only
    s = s.replace("**", "").replace("`", "")
    return s


def source(where):
    if isinstance(where, tuple):
        repo, path = where
        r = subprocess.run(["git", "-C", os.path.join(GH, repo), "show", "%s:%s" % (TAG, path)],
                           capture_output=True, encoding="utf-8", errors="replace")
        return r.stdout if r.returncode == 0 else "", "%s/%s@%s" % (repo, path, TAG)
    with open(where, encoding="utf-8", errors="replace") as fh:
        return fh.read(), os.path.basename(where)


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
            for q in re.findall(r"“(.*?)”", tail):
                n += 1
                ok = any(norm(q) in t for t in texts)
                if not ok:
                    bad += 1
                say("%s  (%s)  %s" % ("ok  " if ok else "MISSING", m.group(1), q[:150]))
            if not re.search(r"“", tail):
                say("NOTE no quotation after: The author (%s)" % m.group(1))
    say("quotations of the author: %d, not found: %d" % (n, bad))
    say("\n2. Quotations of files")
    text = norm(pg.text)
    for q, where in FILE_QUOTES:
        src, name = source(where)
        on_page = norm(q) in text
        in_src = norm(q) in norm(clean_source(src))
        if not (on_page and in_src):
            bad += 1
        say("%s on the page: %s; in %s: %s  %s" % ("ok  " if on_page and in_src else "FAIL", on_page, name, in_src,
                                                   q[:90]))
    say("\nNOT FOUND", bad)
    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
