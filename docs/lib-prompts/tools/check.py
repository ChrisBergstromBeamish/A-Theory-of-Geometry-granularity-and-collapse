# check.py: the checks a program can make on lib-prompts.html. Read only (it writes its own output to
# ..\reviews\CHECKS_check.txt). Written for BUILD-lib-prompts (build wave 8, 6 December 2026), on the model of
# docs\force-gravity-overlap\tools\check.py (not changed). This page cites no Lean, so the Lean checks of
# that program are left out; checks (e) and (f) are added because this page is public and is about the
# cleaning of private detail. The checks:
#   (a) placeholders: no "{{" and no figure insert left;
#   (b) ids unique; every in-page link resolves; the required ids exist; every local link resolves;
#   (c) every link to the web is one of the public pages the builder knows, and its file is in the local
#       clone of its public repository;
#   (d) no message number ("msg_" and digits) anywhere in the page, visible or not;
#   (e) private detail, over the whole page: the patterns of GR\project\tools\stage_index_docs.py (PRIVATE,
#       the scan that runs before the index repository is published), and the private pattern BAD of
#       TR\tools\codex_dispatch.py over the page with its link addresses left out (the floor of the
#       specification's T.2: the page is at least as clean as a message sent to Codex);
#   (f) persons' names in the visible text: the scientists' names of TR\tools\clean_prompts.py, and the two
#       names that program allows everywhere; this page writes none;
#   (g) the words of the brief (BUILD_WAVE_1_MESSAGE, hard limits) and of COMMON_RULES in our own sentences.
#       Left out and reported apart: code, and names with an underscore or a file extension (file and
#       program names); the author's quoted words (after "The author (" on the line); quotations of files
#       (q.fq, each checked against its file by check_quotes.py); the objectors' words (the <dt> of
#       Appendix A); <style>, SVG <title> and <desc>. "Codex, agent, reviewer, session" are reported, not
#       failed: the AI assistants are this page's subject;
#   (h) word counts, reported.
# Prints PROBLEMS n and exits 1 when n > 0.
# Run: python -I -B -X utf8 check.py
import html
import os
import re
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(ART))
GR = os.path.dirname(TR)
sys.path.insert(0, HERE)
from pagetext import Page, words  # noqa: E402
import build  # noqa: E402  (its URLS: the public pages this page may link)

sys.path.insert(0, os.path.join(GR, "project", "tools"))
sys.path.insert(0, os.path.join(TR, "tools"))
import stage_index_docs  # noqa: E402
import codex_dispatch  # noqa: E402
import clean_prompts  # noqa: E402

PAGE = os.path.join(ART, "lib-prompts.html")
OUTFILE = os.path.join(ART, "reviews", "CHECKS_check.txt")
REQUIRED_IDS = (["state", "claim", "header", "against", "contents", "s1", "s2", "s3", "s4", "s5", "s6", "s7",
                 "appxA", "appxB", "fig1", "fig2", "premises", "card-clean", "card-pr1", "card-dispatch"]
                + ["p2-%d" % k for k in range(1, 5)] + ["p3-%d" % k for k in range(1, 5)]
                + ["gap-a%d" % k for k in range(1, 7)])

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


APPROX_PAT = r"\bfirst[ -]order\b|\bsecond[ -]order\b|\bleading[ -]order\b|\bapproximat\w*|\blineari[sz]\w*|\bneglect\w*"
# (name, pattern, fails?)
WORDS_M = [
    ("event horizon, horizon", r"\bevent[ -]horizons?\b|\bhorizons?\b", True),
    ("frame at rest, held frame", r"\bframes? at rest\b|\bheld frames?\b", True),
    ("far away", r"\bfar away\b|\bfar from\b", True),
    ("rule", r"\brul(?:e|es|ed|ing)\b", True),
    ("count", r"\bcount(?:s|ed|ing)?\b", True),
    ("flux", r"\bflux", True),
    ("pull", r"\bpull", True),
    ("mass", r"\bmass(?:es)?\b", True),
    ("field (not field equations)", r"\bfields?\b(?![ -]equations?\b)", True),
    ("light cone, timelike, spacelike", r"\blight[ -]cones?\b|\btimelike\b|\bspacelike\b", True),
    ("ledger, bookkeeping", r"\bledgers?\b|\bbookkeep", True),
    ("process", r"\bprocess", True),
    ("stage", r"\bstage", True),
    ("weight", r"\bweigh", True),
    ("fit, tune", r"\bfit(?:s|ted|ting)?\b|\btun(?:e|es|ed|ing)\b", True),
    ("parameters", r"\bparameters?\b", True),
    ("record", r"\brecord", True),
    ("shape", r"\bshapes?\b", True),
    ("mapping", r"\bmapping", True),
    ("no finite value", r"\bno finite value", True),
    ("verdict words", r"\b(?:wrong|incorrect|refut\w*|disprov\w*|contradict\w*|unphysical|falsified|impossible)\b", True),
    ("approximation words", APPROX_PAT, True),
    ("arrives, travels, late, spreads (a change)", r"\barriv(?:e|es|ed|ing)\b|\btravel\w*|\blate\b|\bspreads\b|\bspreading\b", True),
    ("stored, released, release", r"\bstored\b|\breleas\w*", True),
    ("Born rule, square rule", r"\bBorn\b", True),
    ("orthogonal", r"\borthogonal\w*", True),
    ("Codex, agent, reviewer, session (reported: the page's subject)", r"Codex|\bagents?\b|\breviewers?\b|\bsession", False),
    ("hedges (reported)", r"\b(?:perhaps|might|may be|seems?|arguably|presumably|likely|roughly)\b", False),
    ("agrees, reduces to, matches, confirms (reported)", r"\b(?:agrees?|reduces? to|match(?:es)?|confirms?)\b", False),
]
IDENT = re.compile(r"[A-Za-z0-9_.'\\-]*_[A-Za-z0-9_.'\\-]*|\b[\w-]+\.(?:md|py|lean|html|json|txt)\b")


def place_m(stack, line, rel):
    for e in stack:
        if e.tag == "code":
            return "code"
        if e.tag == "q" and "fq" in e.cls:
            return "a quotation of a file (q.fq)"
    for e in stack:
        if e.id == "appxA":
            for e2 in stack:
                if e2.tag == "dt":
                    return "the objectors' words (Appendix A)"
    if any(m.start() <= rel < m.end() for m in IDENT.finditer(line)):
        return "a file or program name"
    if "The author (" in line[:rel]:
        return "the author's quoted words"
    return None


def main():
    page = read(PAGE)
    pg = Page(page)
    bad = 0
    say("check.py on", os.path.basename(PAGE))

    say("\n(a) placeholders")
    left = re.findall(r"\{\{|<!--FIG", page)
    for m in re.finditer(r"\{\{|<!--FIG", page):
        say("FAIL placeholder left: ...%s..." % page[max(0, m.start() - 40): m.end() + 40])
    bad += len(left)
    say("placeholders left: %d" % len(left))

    say("\n(b) ids and links")
    ids = re.findall(r'\sid="([^"]+)"', page)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    for d_ in dup:
        say("FAIL duplicate id:", d_)
        bad += 1
    idset = set(ids)
    n_in = 0
    for h in re.findall(r'href="(#[^"]*)"', page):
        n_in += 1
        if html.unescape(h[1:]) not in idset:
            say("FAIL in-page link to a missing id:", h)
            bad += 1
    for r in REQUIRED_IDS:
        if r not in idset:
            say("FAIL the id %s is not on the page" % r)
            bad += 1
    say("ids: %d, unique: %s; in-page links: %d; required ids present: %s"
        % (len(ids), not dup, n_in, all(r in idset for r in REQUIRED_IDS)))
    nloc = 0
    for h in re.findall(r'href="([^"#][^"]*)"', page):
        h = html.unescape(h)
        if re.match(r"[A-Za-z][A-Za-z0-9+.-]*:", h):
            continue
        nloc += 1
        path = os.path.normpath(os.path.join(ART, urllib.parse.unquote(h.partition("#")[0]).replace("/", os.sep)))
        if not os.path.isfile(path):
            say("FAIL local link to a missing file:", h)
            bad += 1
    say("local links: %d" % nloc)

    say("\n(c) links to the web")
    known = {url: local for url, local in build.URLS.values()}
    web = [html.unescape(h) for h in re.findall(r'href="([A-Za-z][A-Za-z0-9+.-]*:[^"]*)"', page)]
    for h in web:
        if h not in known:
            say("FAIL a web link the builder does not know:", h)
            bad += 1
        elif not os.path.isfile(known[h]):
            say("FAIL the public page's file is not in the local clone:", h)
            bad += 1
    say("web links: %d, different: %d" % (len(web), len(set(web))))

    say("\n(d) message numbers")
    msgs = list(re.finditer(r"msg_\d+", page))
    for m in msgs:
        say("FAIL message number: ...%s..." % page[max(0, m.start() - 50): m.end() + 50])
    bad += len(msgs)
    say("message numbers in the page: %d" % len(msgs))

    say("\n(e) private detail")
    n_e = 0
    for pat, what in stage_index_docs.PRIVATE:
        for m in re.finditer(pat, page):
            n_e += 1
            say("FAIL %s: ...%s..." % (what, page[max(0, m.start() - 40): m.end() + 40]))
    no_links = re.sub(r'href="[^"]*"', 'href=""', page)
    for m in codex_dispatch.BAD.finditer(no_links):
        n_e += 1
        say("FAIL codex_dispatch.BAD: ...%s..." % no_links[max(0, m.start() - 40): m.end() + 40])
    bad += n_e
    say("private-detail hits: %d (stage_index_docs.PRIVATE over the whole page; codex_dispatch.BAD over the page "
        "with its link addresses left out)" % n_e)

    say("\n(f) persons' names in the visible text")
    names = list(clean_prompts.SCIENTISTS) + ["Einstein", "Schwarzschild"]
    n_f = 0
    for name in names:
        for m in re.finditer(r"\b%s\b" % re.escape(name), pg.text):
            n_f += 1
            say("FAIL a person's name: ...%s..." % pg.text[max(0, m.start() - 40): m.end() + 40])
    bad += n_f
    say("names checked: %d; found: %d" % (len(names), n_f))

    say("\n(g) words in our own sentences")
    lines = pg.lines()
    for name, pat, fails in WORDS_M:
        own, exempt = [], {}
        for s0, _e0, line in lines:
            for m in re.finditer(pat, line, flags=re.I):
                rel = m.start()
                where = place_m(pg.stack_at(s0 + rel), line, rel)
                if where:
                    exempt[where] = exempt.get(where, 0) + 1
                    continue
                own.append(re.sub(r"\s+", " ", line[max(0, rel - 60): m.end() + 60]))
        if own or exempt:
            say("%s %s: %d in our own sentences" % ("WORD" if (own and fails) else "word", name, len(own)))
            for h in own[:12]:
                say("     %s ...%s..." % ("FAIL" if fails else "    ", h))
            if fails:
                bad += len(own)
            if exempt:
                say("     left out: " + "; ".join("%s %d" % (k, v) for k, v in sorted(exempt.items())))

    say("\n(h) word counts (reported)")
    for k in range(1, 5):
        n2 = len(words(pg.text_where(lambda e, k=k: e.id == "p2-%d" % k)))
        n3 = len(words(pg.text_where(lambda e, k=k: e.id == "p3-%d" % k)))
        say("point %d: 2.%d %d words + 3.%d %d words" % (k, k, n2, k, n3))
    say("the whole page: %d visible words" % len(words(pg.text)))

    say("\nPROBLEMS", bad)
    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
