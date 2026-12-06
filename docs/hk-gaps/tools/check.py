# check.py: the checks a program can make on hk-gaps.html and its data file. Read only, except its own output,
# ..\reviews\BUILD-hk-gaps_work\CHECKS_check.txt. Written by BUILD-hk-gaps (build wave 8), 6 December 2026, in the
# form of the model pages' check.py (TR\docs\particle-photon\tools\check.py, GR-Dec 3\doc3\tools\check.py), adapted
# to a housekeeping page that states no physics.
#   (a) no placeholder "{{" left;
#   (b) every id unique; every in-page link (#id) resolves; the required ids exist;
#   (c) every local link (a relative file) resolves;
#   (d) no message number ("msg_" and digits), no local path, no user name, anywhere in the page or the data file;
#   (e) the words of the brief's hard limits and of check_words.py, in the page's OWN sentences: the holders'
#       words (span.held), the author's quoted words (p.hint), the objectors' words (p.obj), code, and <style> are
#       left out and reported apart; "orthogonal" is reported wherever it stands, own or held;
#   (f) the number test (check_numbers.py's APPROX, CHOICE and VALUE) on the own sentences; NUMERAL reported;
#   (g) no row dropped: every row of the register stands once (id reg-R...), every property of the three lists
#       once (prop-...), every question of the Collapse's list once (cq-...), every item of the author's list once
#       (aq-...), every central insight of the list at a glance once (ci-...);
#   (h) the same bytes: build.make() run twice gives the same bytes, and those are the bytes on disk;
#   (i) the data file: every line is JSON, every row has a source and a head state, and every state names where
#       it is read from.
# Prints PROBLEMS n and exits 1 when n > 0.
# Run: python -I -B -X utf8 check.py
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import build  # noqa: E402

GRT = os.path.join(os.path.dirname(build.TR), "project", "tools")
sys.path.insert(0, GRT)
import check_numbers  # noqa: E402

PAGE = build.OUT_PAGE
OUTFILE = os.path.join(ART, "reviews", "BUILD-hk-gaps_work", "CHECKS_check.txt")
REQUIRED = (["worktitle", "pagestate", "claim", "header", "against", "contents", "s1", "s2", "s3", "s4", "s5", "s6",
             "s7", "s7-1", "s7-2", "s7-3", "s7-4", "s7-5", "s7-6", "s7-7", "s7-8", "appxA", "appxB", "partx",
             "x1", "x2", "x3", "x4", "x5", "x6", "x7", "fig1", "fig2", "fig3"]
            + ["p2-%d" % k for k in range(1, 9)] + ["p3-%d" % k for k in range(1, 9)]
            + ["s5-a%d" % k for k in range(1, 9)])
WORDS = [r"\bcount(?:s|ed|ing)?\b", r"\bevent[ -]horizons?\b", r"\bhorizons?\b", r"\bframes? at rest\b",
         r"\bheld frames?\b", r"\bfar away\b", r"\brules?\b", r"\bmass(?:es)?\b", r"\bfields?\b",
         r"\bpull(?:s|ed|ing)?\b", r"\bfirst[ -]order\b", r"\blight[ -]cones?\b", r"\bfit(?:s|ted|ting)?\b",
         r"\btun(?:e|es|ed|ing)\b", r"\bprocess(?:es|ed|ing)?\b", r"\bstages?\b", r"\brecords?\b", r"\bflux(?:es)?\b",
         r"\bweights?\b", r"\bparameters?\b", r"\bwrong\b", r"\bincorrect\b", r"\bdisproves?\b", r"\brefutes?\b",
         r"\bcontradicts?\b", r"\bno finite value\b", r"\bshapes?\b", r"\bledgers?\b", r"\bbookkeeping\b",
         r"\borthogonal\w*", r"\bbuilders?\b", r"\breviewers?\b", r"\bagents?\b", r"\bCodex\b", r"\barriv\w+",
         r"\btravel\w*", r"\blate\b", r"\bapproximat\w*"]
OUT = []
PROBLEMS = []


def say(s=""):
    OUT.append(s)


def problem(s):
    PROBLEMS.append(s)
    say("PROBLEM  " + s)


def own_text(page):
    s = re.sub(r"(?s)<style\b.*?</style>", " ", page)
    s = re.sub(r'(?s)<span class="held">.*?</span>', " ", s)
    s = re.sub(r"(?s)<code>.*?</code>", " ", s)  # code, and a document's id as its link
    s = re.sub(r'(?s)<p class="obj">.*?</p>', " ", s)
    s = re.sub(r'(?s)<p class="hint">.*?</p>', " ", s)
    s = re.sub(r"(?s)<(title|desc)\b[^>]*>.*?</\1>", " ", s)
    s = re.sub(r"<[^>]+>", "\n", s)
    return [ln.strip() for ln in html.unescape(s).split("\n") if ln.strip()]


def held_text(page):
    return [html.unescape(re.sub(r"<[^>]+>", " ", m)) for m in re.findall(r'(?s)<span class="held">(.*?)</span>', page)]


def main():
    with open(PAGE, encoding="utf-8") as fh:
        page = fh.read()
    with open(build.OUT_DATA, encoding="utf-8") as fh:
        data = fh.read()

    say("(a) placeholders")
    if "{{" in page:
        problem("a placeholder is left: %s" % re.findall(r"\{\{[A-Z_]*\}\}", page)[:5])

    say("(b) ids and in-page links")
    ids = re.findall(r'\bid="([^"]+)"', page)
    dup = sorted({i for i in ids if ids.count(i) > 1}) if len(ids) != len(set(ids)) else []
    if dup:
        problem("ids not unique: %s" % dup[:20])
    idset = set(ids)
    for h in sorted(set(re.findall(r'href="#([^"]+)"', page))):
        if h not in idset:
            problem("in-page link to a missing id: #%s" % h)
    for r in REQUIRED:
        if r not in idset:
            problem("required id missing: %s" % r)
    say("ids %d, in-page links %d" % (len(ids), len(set(re.findall(r'href="#([^"]+)"', page)))))

    say("(c) local links")
    nloc = 0
    for h in sorted(set(re.findall(r'href="([^"#][^"]*)"', page))):
        if re.match(r"(?i)(https?:|mailto:)", h):
            continue
        nloc += 1
        target = os.path.normpath(os.path.join(ART, h.split("#")[0]))
        if not os.path.exists(target):
            problem("local link does not resolve: %s" % h)
    say("local links %d" % nloc)

    say("(d) message numbers, local paths, user name")
    for name, text in (("page", page), ("data file", data)):
        for pat in (r"msg_\d+", r"(?i)C:[\\/]+Users", r"/c/Users", r"\buser\b"):
            hits = re.findall(pat, text)
            if hits:
                problem("%s holds %d of %s" % (name, len(hits), pat))

    say("(e) words, in the page's own sentences")
    own = own_text(page)
    nw = 0
    for ln in own:
        for pat in WORDS:
            for m in re.finditer(pat, ln, re.I if pat not in (r"\bCodex\b",) else 0):
                nw += 1
                problem("own sentence: '%s' in: %s" % (m.group(0), ln[:160]))
    say("own-text lines read %d; word hits %d" % (len(own), nw))
    held = held_text(page)
    hw = {}
    for t in held:
        for pat in WORDS:
            for m in re.finditer(pat, t, re.I):
                hw[m.group(0).lower()] = hw.get(m.group(0).lower(), 0) + 1
    say("in the holders' own words (reported, not failed): %s" % json.dumps(dict(sorted(hw.items())), ensure_ascii=False))
    orth_held = [t[:200] for t in held if re.search(r"orthogonal", t, re.I)]
    for t in orth_held:
        say("NOTE  'orthogonal' inside a holder's words (read it): %s" % t)

    say("(f) the number test, own sentences")
    nn = 0
    for ln in own:
        for kind, pat in (("APPROX", check_numbers.APPROX), ("CHOICE", check_numbers.CHOICE), ("VALUE", check_numbers.VALUE)):
            for m in pat.finditer(ln):
                if kind == "CHOICE" and check_numbers.ALLOW.search(ln[max(0, m.start() - 5):m.end() + 5]):
                    continue
                problem("%s '%s' in: %s" % (kind, m.group(0), ln[:160]))
        nn += len(check_numbers.NUMERAL.findall(ln))
    say("NUMERAL in own sentences (reported, not failed): %d" % nn)

    say("(g) no row dropped")
    S = build.load()
    for x in S["reg"]["rows"]:
        c = ids.count("reg-" + x["row"])
        if c != 1:
            problem("register row %s stands %d times" % (x["row"], c))
    for o, _, _, _ in build.OBJECTS:
        for x in S["led"][o]["rows"]:
            c = ids.count("prop-" + x["id"])
            if c != 1:
                problem("property %s stands %d times" % (x["id"], c))
    for q in build.collapse_questions(S):
        if ids.count("cq-" + q["n"]) != 1:
            problem("the Collapse's question %s stands %d times" % (q["n"], ids.count("cq-" + q["n"])))
    for a in build.author_list(S):
        if ids.count("aq-" + a["code"]) != 1:
            problem("the author's item %s stands %d times" % (a["code"], ids.count("aq-" + a["code"])))
    for n in build.glance(S):
        if ids.count("ci-" + n) != 1:
            problem("central insight %s stands %d times" % (n, ids.count("ci-" + n)))
    say("register rows %d; properties %d; the Collapse's questions %d; the author's items %d; insights %d" % (
        len(S["reg"]["rows"]), sum(len(S["led"][o]["rows"]) for o, _, _, _ in build.OBJECTS),
        len(build.collapse_questions(S)), len(build.author_list(S)), len(build.glance(S))))

    say("(h) the same bytes")
    o1, _ = build.make()
    o2, _ = build.make()
    for path in o1:
        if o1[path] != o2[path]:
            problem("two runs differ: %s" % os.path.basename(path))
        with open(path, "rb") as fh:
            if fh.read() != o1[path]:
                problem("the file on disk is not what the program writes from today's files: %s (run build.py)"
                        % os.path.relpath(path, ART))
    say("outputs compared %d" % len(o1))

    say("(i) the data file")
    nrow = 0
    for i, ln in enumerate(data.splitlines(), 1):
        try:
            d = json.loads(ln)
        except ValueError:
            problem("data line %d is not JSON" % i)
            continue
        nrow += 1
        if not d.get("source") or not d.get("head_state"):
            problem("data line %d lacks a source or a head state" % i)
        for st in d.get("states", []):
            if not st.get("from"):
                problem("data line %d: a state without its file and row" % i)
    say("data rows %d" % nrow)

    say()
    say("PROBLEMS %d" % len(PROBLEMS))
    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    print("\n".join(OUT[-40:]) if len(OUT) > 40 else "\n".join(OUT))
    sys.exit(1 if PROBLEMS else 0)


if __name__ == "__main__":
    main()
