# check_quotes.py: the quotations on hk-testing.html against their sources, word for word. Read only (it writes
# ..\reviews\BUILD-hk-testing_work\CHECKS_quotes.txt). Adapted from TR\docs\particle-higgs\tools\check_quotes.py
# (itself from particle-electron's, force-gravity-overlap's, quark-attributes' and quark-up's) by BUILD-hk-testing,
# 6 December 2026; no source is changed. Changes: the page, the output, the list of file quotations; "The author ("
# is read in either case ("the author (" leads a quotation inside a sentence); every other quotation in curly marks
# is listed, so that none is left unread.
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for quotations in
#      curly quotation marks; each is looked up in the two archives of his messages, with runs of white space read
#      as one space and straight and curly quotation marks read alike.
#   2. The quotations of files (FILE_QUOTES below): each must be on the page and in its file, read the same way.
#   3. Every other quotation in curly marks on the page: listed, with the file it was matched in, or UNLISTED.
# Prints every quotation and whether it was found; exit 1 if any is not found or unlisted.
# Run: python -I -B -X utf8 check_quotes.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(ART))
GR = os.path.dirname(TR)
PAGE = os.path.join(ART, "hk-testing.html")
OUTFILE = os.path.join(ART, "reviews", "BUILD-hk-testing_work", "CHECKS_quotes.txt")
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
RULES = r"RULES\PHYSICS_RULES.md"
RUNLOG = (r"RULES\PHYSICS_SPRINT_ONE_v0.1"
          r"\wp52_gr_and_forces_documents_2026-12-02\OVERNIGHT_PLAN_AND_STATE.md")
AIREV = os.path.join(GR, "AI-reviews", "index.html")
AIREV1 = os.path.join(GR, "AI-reviews", "document-1", "readme.txt")
APPXA = os.path.join(GR, "doc6", "parts", "p10_appxA.html")
REGISTER = os.path.join(TR, "register.json")
SPEC = os.path.join(ART, "SPEC.md")
REQ = os.path.join(TR, "docs", "lib-requirements", "SPEC.md")
SERIES = os.path.join(GR, "specs", "SERIES_STAGE_BRIEFS_2026-12-04.md")
COMMON = os.path.join(TR, "specs", "THEORY_COMMON.md")
MISTAKES = r"LEAN\patterns\wf\MISTAKES.md"
GRP = r"RULES\GR_PROMPT.md"
FILE_QUOTES = [
    ("a trained pull toward textbook physics and a habit of caution about new claims", RULES),
    ("Your job is to find exactly where the premises of general relativity stop holding, and to extend past them.",
     RULES),
    ("but", RULES),
    ("trained pull toward textbook physics and a habit of caution about new claims", RULES),
    ("open", RULES),
    ("Here each frame has its own causal boundary", RUNLOG),
    ("not yet defined", RUNLOG),
    ("Conservation does not imply Einstein's equations", RUNLOG),
    ("Conservation is violated in Einstein's equations", RUNLOG),
    ("Objections that rest on established physics, each with its answer", APPXA),
    ("Each objection is put in the objector's words; each answer names the entry that covers it and the Lean "
     "statement or the step that carries it.", APPXA),
    ("The definition of conservation used by Einstein, why it fails, and what we use instead.", REGISTER),
    ("How this project is set up", REGISTER),
    ("One Causal Boundary for Every Observer Holds Exactly Where the Integral of f · dr Between Them Is Zero",
     REGISTER),
    ("The AI Reviews", AIREV),
    ("Why an AI assistant has trouble with these documents", AIREV),
    ("How a review here works", AIREV),
    ("Documents 2, 3 and 4 are added here as each is written.", AIREV),
    ("The first prompt is sent when the document has passed its own checks.", AIREV),
    ("The statement holds for every round, still clock and ruler", AIREV),
    ("It is off wherever there is a redshift between two places", AIREV),
    ("The reviewer can always disagree, and the way to disagree is with mathematics.", AIREV),
    ("the physics, where we had carried established physics back in; the proof, where a step was missing or "
     "wrong; or the argument, where a premise was not said in so many words.", AIREV),
    ("no particular case may carry a step in it", AIREV1),
    ("at infinite distance", SPEC),
    ("exactly where", REQ),
    ("at zero depth", REQ),
    ("does not agree", SERIES),
    ("cannot", SERIES),
    ("one number for the amount of energy carried from one observer to another", SERIES),
    ("zero divergence used as a proof of conservation", SERIES),
    ("general relativity's own description of a region taken as given", SERIES),
    ("straightest paths used as a postulate", SERIES),
    ("a delay in our own description of a change", SERIES),
    ("a place singled out", SERIES),
    ("one fixed number is the amount in every observer's law exactly when the integral of f · dr between every two "
     "observers, the work that changes the motion included, is zero", GRP),
    ("Exactly where this goes against established physics", COMMON),
    ("not derived", MISTAKES),
    ("not on file", MISTAKES),
]
# Quotations that are the page's own proposal or its own objectors (not a source's words): listed, not looked up.
OWN = [
    "This document extends established physics here: . Established physics holds within this domain: . Outside it "
    "the established form does not apply, because , and this document is correct.",
]
sys.path.insert(0, HERE)
from pagetext import Page  # noqa: E402

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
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
    seen = set()
    say("1. The author's words")
    for _s0, _e0, line in pg.lines():
        for m in re.finditer(r"[Tt]he author \(([^)]*)\)", line):
            tail = line[m.end():]
            nxt = re.search(r"[Tt]he author \(", tail)
            if nxt:
                tail = tail[:nxt.start()]
            for q in re.findall(r"\u201c(.*?)\u201d", tail):
                n += 1
                seen.add(norm(q))
                ok = any(norm(q) in t for t in texts)
                if not ok:
                    bad += 1
                say("%s  (%s)  %s" % ("ok  " if ok else "MISSING", m.group(1), q[:150]))
            if "\u201c" not in tail:
                say("NOTE no quotation after: The author (%s)" % m.group(1))
    say("quotations of the author: %d, not found: %d" % (n, bad))

    say("\n2. Quotations of files")
    text = norm(pg.text)
    cache = {}
    for q, path in FILE_QUOTES:
        if path not in cache:
            with open(path, encoding="utf-8", errors="replace") as fh:
                cache[path] = norm(fh.read())
        on_page = norm(q) in text
        in_src = norm(q) in cache[path]
        if not (on_page and in_src):
            bad += 1
        say("%s on the page: %s; in %s: %s  %s" % ("ok  " if on_page and in_src else "FAIL", on_page,
                                                   os.path.basename(path), in_src, q[:100]))

    say("\n3. Every other quotation in curly marks")
    # Appendix A's objections (its headings h3 and its p.obj) are the page's own objectors' words: listed as such.
    own_obj = set()
    for s0, _e0, line in pg.lines():
        for m in re.finditer(r"“(.*?)”", line):
            st = pg.stack_at(s0 + m.start())
            if any(e.id == "appxA" for e in st) and any(e.tag == "h3" or "obj" in e.cls for e in st):
                own_obj.add(norm(m.group(1)))
    listed = {norm(q) for q, _p in FILE_QUOTES} | {norm(q) for q in OWN} | own_obj
    other = 0
    for _s0, _e0, line in pg.lines():
        for q in re.findall(r"\u201c(.*?)\u201d", line):
            nq = norm(q)
            if nq in seen:
                continue
            other += 1
            if nq in listed:
                say("listed    %s" % q[:120])
            else:
                in_arch = any(nq in t for t in texts)
                say("%s %s" % ("archive  " if in_arch else "UNLISTED ", q[:120]))
                if not in_arch:
                    bad += 1
    say("other quotations: %d" % other)
    say("\nNOT FOUND OR UNLISTED", bad)
    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
