# build.py: joins ..\parts\ into ..\unit-electric-charge.html.
# Written on 6 December 2026 (BUILD wave 4, unit-electric-charge), adapted from
# docs\space-charge\tools\build.py (itself from docs\force-electrostatic-overlap\tools\ and GR-Dec 3\doc3\tools\);
# none of those is changed.
#
# What it copies by program (so that nothing copied is retyped):
#   {{V02STYLE}}        the style block of the electric article v0.2 (parts_v02\p01_style.html), unchanged;
#   @APPXC              Appendix C: the statements of this document's two cards in scratch (the draft
#                       docs\general-batch-1\codex_draft\GeneralBatch1.lean, namespace Charge) and of the general
#                       statements of attr-standing-waves' draft that the page calls, each copied from its file
#                       from the declaration line to the symbol that opens the proof.
# Placeholders for Lean references (each line found by program and checked by check.py):
#   {{PUB:path:Name}}   a public file of particle-reconstruction-lean-proofs at the release tag v1.2.0;
#   {{ROOT:path:Name}}  a file of the Lean root LEAN\patterns (not public: no link, the line named);
#   {{TRL:path:Name}}   a working copy in the index repository, path relative to this document's folder.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)                      # theory_repo\docs\unit-electric-charge
TR = os.path.dirname(os.path.dirname(DOC))       # theory_repo
DOC_ID = "unit-electric-charge"
PAGE = os.path.join(DOC, DOC_ID + ".html")
V02 = r"LEAN\patterns\wf\pages\electric\article\parts_v02"
ROOT = r"LEAN\patterns"
PUBCLONE = r"SITES\particle-reconstruction-lean-proofs"
PUBTAG = "v1.2.0"
PUBURL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/%s/%s#L%d"
PARTS = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "@APPXC", "p13_tail.html"]
GB1 = "../general-batch-1/codex_draft/GeneralBatch1.lean"
ASW = "../attr-standing-waves/codex_draft/AttrStandingWaves.lean"
# (path relative to this folder, display name, card)
DRAFT_STATEMENTS = [
    (GB1, "Charge.fixed_action_every_circulation", "C-U1, main clause (3.4 (ii))"),
    (GB1, "Charge.different_turns", "C-U1 (a)"),
    (GB1, "Charge.lattice", "C-U1 (b); 3.6 (iii)"),
    (GB1, "Charge.normalized", "C-U1 (c), corrected at zero action"),
    (GB1, "Charge.zero_action", "C-U1, the endpoint at zero action"),
    (GB1, "Charge.closed_height", "C-U1 (c), on both closings as hypotheses"),
    (GB1, "Charge.registered_angle_not_charge", "C-U2 (3.7 (i))"),
    (GB1, "Charge.thirds_test", "instance of C-U1 (a)"),
    (GB1, "Charge.three_senses_test", "instance of C-U1 (b)"),
    (GB1, "Charge.fourfold", "instance of C-U2"),
]
CALLED_STATEMENTS = [
    (ASW, "AttrStandingWaves.turn_action_general", "3.1 (ii)"),
    (ASW, "AttrStandingWaves.tripPhase_not_implied_general", "3.1 (iv)"),
    (ASW, "AttrStandingWaves.shared_action_unit", "3.2 (iii), 3.3 (i)"),
    (ASW, "AttrStandingWaves.domain_tests_general", "3.5 (ii)"),
    (ASW, "AttrStandingWaves.opposite_phase", "3.5 (ii)"),
    (ASW, "AttrStandingWaves.change_requires_collapse", "3.6 (ii)"),
    (ASW, "AttrStandingWaves.existing_readings_carry_iff", "3.7 (iv)"),
    (ASW, "AttrStandingWaves.separating_pair_iff", "3.7 (iv)"),
]
DECL = r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*(?:%s)\s+%s(?=[\s:({\[]|$)"


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


_cache = {}


def pub_lines(path):
    if path not in _cache:
        r = subprocess.run(["git", "-C", PUBCLONE, "show", "%s:%s" % (PUBTAG, path)], capture_output=True)
        if r.returncode != 0:
            raise SystemExit("not at %s: %s" % (PUBTAG, path))
        _cache[path] = r.stdout.decode("utf-8").split("\n")
    return _cache[path]


def find_decl(lines, display, kinds="theorem|lemma|def|abbrev|structure"):
    """The line of the declaration whose full name ends with `display` (namespaces tracked)."""
    short = display.split(".")[-1]
    pat = re.compile(DECL % (kinds, re.escape(short)))
    stack = []
    hits = []
    for i, ln in enumerate(lines, 1):
        m = re.match(r"^namespace\s+(\S+)", ln)
        if m:
            stack.append(m.group(1))
            continue
        m = re.match(r"^end\s+(\S+)\s*$", ln)
        if m and stack and stack[-1] == m.group(1):
            stack.pop()
            continue
        if pat.match(ln):
            full = ".".join(stack + [short])
            if full == display or full.endswith("." + display) or display == short:
                hits.append(i)
    if len(hits) != 1:
        raise SystemExit("%d declarations for %s" % (len(hits), display))
    return hits[0]


def link_pub(path, name):
    n = find_decl(pub_lines(path), name)
    return '<a class="ll" href="%s"><code>%s</code></a>' % (PUBURL % (PUBTAG, path, n), html.escape(name.split(".")[-1]))


def root_lines(path):
    return read(os.path.join(ROOT, *path.split("/"))).split("\n")


def ref_root(path, name):
    n = find_decl(root_lines(path), name)
    short = name.split(".")[-1]
    return ('<code>%s</code> <span class="where" data-root="%s" data-line="%d" data-name="%s">(Lean root, '
            '<code>%s</code>, line %d; not public)</span>' % (html.escape(short), path, n, short, path, n))


def trl_lines(path):
    return read(os.path.normpath(os.path.join(DOC, *path.split("/")))).split("\n")


def link_trl(path, name):
    n = find_decl(trl_lines(path), name)
    short = name.split(".")[-1]
    return '<code>%s</code> <a class="lw" href="%s" data-name="%s">(draft, %s, line %d)</a>' % (
        html.escape(short), path, short, os.path.basename(path), n)


def statement_text(lines, start):
    """From the declaration line to the symbol that opens the proof: the first line that ends with ':=' or
    ':= by' (a ':=' inside a 'let' of the statement does not end its line), cut there."""
    out = []
    for ln in lines[start - 1:]:
        s = ln.rstrip()
        m = re.search(r"\s*:=(\s*by)?$", s)
        if m:
            out.append(s[:m.start()])
            break
        out.append(s)
    return "\n".join(out).rstrip()


def appendix_c():
    out = ['<h2 class="art-h" id="appxC"><span class="sn">C</span>This document\'s Lean statements, in scratch, '
           'and the draft statements it calls</h2>',
           '<p class="art-lb">Copied by program from the drafts, from the declaration line to the symbol that opens '
           'the proof. Load bearing as Section 4. Not frozen, not placed, not public.</p>',
           '<h3 id="appxC-1">C.1 C-U1 and C-U2 (the draft of the general batch 1, namespace <code>Charge</code>)</h3>',
           '<p class="note">Drafted by Codex on 5 December 2026; checked independently (CHECK-DRAFT-GENERAL-BATCH-1: '
           'compiled in a copy, standard axioms only; the ten declarations below: 6 AGREE, 4 AGREE AFTER CORRECTION; '
           'the corrections, to their words, applied to the draft). C-U1\'s main clause is the public '
           '<code>single_mode_realizable</code> (its reverse direction) with <span class="m">E = ω𝓘</span> written for '
           '<span class="m">E/ω = 𝓘</span>; C-U2\'s scaling clause is <code>Forces.Projection.scaled_mode</code>. '
           'They wait for the one batch after every document is built (the author\'s word of 6 December 2026).</p>']
    n = 0
    for path, name, card in DRAFT_STATEMENTS:
        lines = trl_lines(path)
        ln = find_decl(lines, name)
        txt = statement_text(lines, ln)
        short = name.split(".")[-1]
        out.append('<div class="card" id="cd-%s">' % short)
        out.append('<h3><code>%s</code></h3>' % html.escape(name))
        out.append('<p class="gl">%s · %s</p>' % (html.escape(card), link_trl(path, name)))
        out.append('<pre class="src" data-draft="%s" data-path="%s">%s</pre>' % (name, path, html.escape(txt)))
        out.append("</div>")
        n += 1
    out.append('<h3 id="appxC-2">C.2 The general statements of <code>attr-standing-waves</code>\' draft that this page '
               'calls</h3>')
    out.append('<p class="note">Held by <code>attr-standing-waves</code>; checked independently '
               '(CHECK-DRAFT-ATTR-STANDING-WAVES: 22 AGREE, 3 AGREE AFTER CORRECTION, none disagrees). Called here, '
               'never proved again.</p>')
    for path, name, card in CALLED_STATEMENTS:
        lines = trl_lines(path)
        ln = find_decl(lines, name)
        txt = statement_text(lines, ln)
        short = name.split(".")[-1]
        out.append('<div class="card" id="ca-%s">' % short)
        out.append('<h3><code>%s</code></h3>' % html.escape(name))
        out.append('<p class="gl">used in %s · %s</p>' % (html.escape(card), link_trl(path, name)))
        out.append('<pre class="src" data-draft="%s" data-path="%s">%s</pre>' % (name, path, html.escape(txt)))
        out.append("</div>")
        n += 1
    return "\n".join(out) + "\n", n


def v02_style():
    return read(os.path.join(V02, "p01_style.html")).rstrip("\n")


def main():
    chunks = []
    counts = {}
    for p in PARTS:
        if p == "@APPXC":
            txt, counts["appendix C statements"] = appendix_c()
            chunks.append(txt)
        else:
            chunks.append(read(os.path.join(DOC, "parts", p)))
    page = "".join(chunks)
    page = page.replace("{{V02STYLE}}", v02_style())

    def fill(m):
        kind, path, name = m.group(1), m.group(2), m.group(3)
        if kind == "PUB":
            return link_pub(path, name)
        if kind == "ROOT":
            return ref_root(path, name)
        if kind == "TRL":
            return link_trl(path, name)
        raise SystemExit("unknown placeholder " + m.group(0))

    page = re.sub(r"\{\{(PUB|ROOT|TRL):([^:}]+):([^}]+)\}\}", fill, page)
    if re.search(r"msg_\d+", page):
        raise SystemExit("a message number on the page: %s" % re.findall(r"msg_\d+", page)[:3])
    left = re.findall(r"\{\{[^}]*\}\}", page)
    with open(PAGE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    print("wrote", PAGE, len(page.encode("utf-8")), "bytes")
    print("counts:", counts)
    print("placeholders left:", len(left), left[:5])
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main())
