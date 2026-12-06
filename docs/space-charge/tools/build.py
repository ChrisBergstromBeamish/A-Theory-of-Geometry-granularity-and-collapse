# build.py: joins ..\parts\ into ..\space-charge.html.
# Written on 6 December 2026 (BUILD wave 3, space-charge), adapted from
# docs\force-electrostatic-overlap\tools\build.py (itself from GR-Dec 3\doc3\tools\build.py); neither is changed.
#
# What it copies by program (so that nothing copied is retyped):
#   {{V02STYLE}}        the style block of the electric article v0.2 (parts_v02\p01_style.html), unchanged;
#   {{INTRO}}           Section 1: the published summary as brought up to today's files in v0.2
#                       (parts_v02\p03_intro.html), byte for byte, with one change of a cross-reference only:
#                       its two links "3.12" (the constants, in v0.2's numbering) point to 3.11 here;
#   {{V02FIG:id}}       the drawing of a v0.2 figure (its controls and svg, between its title and its caption);
#   {{V02SCRIPTS}}      the scripts of the intro's figures and of Figure B (parts_v02\p10_intro_script.html and the
#                       script of p11_tail.html), unchanged;
#   @APPXC              Appendix C: this document's Lean statements, the four frozen ones from plan\FROZEN.json
#                       character for character, and those placed in the Lean root, copied from their files;
#   @APPXD              Appendix D: the intro's changed sentences, from ARTICLE_NOTES_v0.2.md section 3, with each
#                       message number written as the date of the author's message.
# Placeholders for Lean references (each line found by program and checked by check.py):
#   {{PUB:path:Name}}   a public file of particle-reconstruction-lean-proofs at the release tag v1.2.0;
#   {{ROOT:path:Name}}  a file of the Lean root LEAN\patterns (not public: no link, the line named);
#   {{TRL:path:Name}}   a working copy in this document's folder (a link, class "lw").
# Run: python -I -B -X utf8 build.py
import html
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)                      # theory_repo\docs\space-charge
TR = os.path.dirname(os.path.dirname(DOC))       # theory_repo
DOC_ID = "space-charge"
PAGE = os.path.join(DOC, DOC_ID + ".html")
V02 = r"LEAN\patterns\wf\pages\electric\article\parts_v02"
NOTES = r"LEAN\patterns\wf\pages\electric\article\ARTICLE_NOTES_v0.2.md"
ROOT = r"LEAN\patterns"
PUBCLONE = r"SITES\particle-reconstruction-lean-proofs"
PUBTAG = "v1.2.0"
PUBURL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/%s/%s#L%d"
ARCH = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"
PARTS = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "@APPXC", "@APPXD",
         "p13_tail.html"]
# the statements placed in the Lean root that Appendix C copies (file, name, kind)
ROOT_STATEMENTS = [
    ("Patterns/Spaces/Common.lean", "turning_const_of_whole", "theorem", "c4"),
    ("Patterns/Spaces/Charge.lean", "mirror_modal", "theorem", "c3"),
    ("Patterns/Spaces/Charge.lean", "clockChange_modal", "theorem", "c1 (the K_Q instance)"),
    ("Patterns/Spaces/Charge.lean", "FormTargets", "def", "c2 (the targets)"),
    ("Patterns/Spaces/Charge.lean", "formTargets_of_spectrum", "theorem", "c2 (every spectrum)"),
    ("Patterns/Spaces/Charge.lean", "select_form_electric", "theorem", "c2"),
    ("Patterns/Spaces/Charge.lean", "restSpectrum", "def", "c2 (candidate 5)"),
    ("Patterns/Spaces/Charge.lean", "electric_form_not_unique", "theorem", "c2"),
    ("Patterns/Spaces/Charge.lean", "energy_controls_modes", "theorem", "added by the review (RLP1-S1)"),
    ("Patterns/Spaces/Common.lean", "fixed_of_rowspan", "theorem", "c5 (a citation is enough: DUPLICATE)"),
    ("Patterns/Spaces/Common.lean", "needed_of_dual", "theorem", "c5 (a citation is enough: DUPLICATE)"),
]
DECL = r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*(?:%s)\s+%s(?=[\s:({\[]|$)"
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]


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
    return '<a class="ll" href="%s"><code>%s</code></a>' % (PUBURL % (PUBTAG, path, n), html.escape(name))


def root_lines(path):
    return read(os.path.join(ROOT, *path.split("/"))).split("\n")


def ref_root(path, name):
    n = find_decl(root_lines(path), name)
    return ('<code>%s</code> <span class="where" data-root="%s" data-line="%d" data-name="%s">(Lean root, '
            '<code>%s</code>, line %d; not public)</span>' % (html.escape(name), path, n, name.split(".")[-1], path, n))


def link_trl(path, name):
    lines = read(os.path.join(DOC, *path.split("/"))).split("\n")
    n = find_decl(lines, name)
    return '<a class="lw" href="%s" data-name="%s">%s, line %d</a>' % (path, name.split(".")[-1],
                                                                    os.path.basename(path), n)


def statement_text(lines, start):
    """From the declaration line to the first ':=' (the statement, without its proof)."""
    out = []
    for ln in lines[start - 1:]:
        k = ln.find(":=")
        if k >= 0:
            out.append(ln[:k].rstrip())
            break
        out.append(ln)
    return "\n".join(out).rstrip()


def def_text(lines, start):
    """A definition: its first line and its indented continuation lines."""
    out = [lines[start - 1]]
    j = start
    while j < len(lines) and lines[j].strip() and lines[j][:1] in (" ", "\t"):
        out.append(lines[j])
        j += 1
    return "\n".join(out)


def msg_date(n):
    for f in os.listdir(ARCH):
        m = re.match(r"msg_(\d+)(?:_to_(\d+)|_(\d+))?_(\d{4})-(\d{2})-(\d{2})_", f)
        if not m:
            continue
        a = int(m.group(1))
        b = int(m.group(2) or m.group(3) or a)
        if a <= n <= b:
            return "%d %s %s" % (int(m.group(6)), MONTHS[int(m.group(5)) - 1], m.group(4))
    return None


def no_msgs(s):
    def rep(m):
        d = msg_date(int(m.group(1)))
        if d is None:
            raise SystemExit("no date for msg_" + m.group(1))
        return "the author's message of " + d
    s = re.sub(r"msg_(\d+)", rep, s)
    return s


def md_cell(s):
    s = html.escape(s.strip())
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = s.replace("**", "")
    return s


def appendix_c():
    out = ['<h2 class="art-h" id="appxC"><span class="sn">C</span>This document\'s Lean statements</h2>',
           '<p class="art-lb">Copied by program: the four frozen statements from <code>plan/FROZEN.json</code>, '
           'character for character; the statements placed in the Lean root from their files, up to the '
           'symbol that opens the proof. Load bearing as Section 4.</p>']
    rows = [r for r in json.load(open(os.path.join(TR, "plan", "FROZEN.json"), encoding="utf-8"))["rows"]
            if r.get("doc") == DOC_ID]
    out.append('<h3 id="appxC-frozen">C.1 The frozen statements of pure mathematics (cards c4 and c5)</h3>')
    out.append('<p class="note">Frozen 4 December 2026, 13:04 PST; proved by machine from the frozen statements; verified '
               '(statement hash equal to the freeze; Lean\'s three standard axioms only); '
               'placed in the Lean root as <code>Patterns/Math/SpaceChargeMath.lean</code>, namespace '
               '<code>PureMath</code> (built and kernel-checked). Not public.</p>')
    for r in rows:
        out.append('<div class="card" id="cg-%s">' % r["name"])
        out.append('<h3><code>%s</code></h3>' % r["name"])
        out.append('<p class="gl">%s · %s · %s, frozen %s</p>' % (
            html.escape(r.get("card") or ""), html.escape(r.get("division") or ""),
            html.escape(r.get("state") or ""), html.escape(r.get("frozen_at") or "")))
        out.append('<pre class="src" data-frozen="%s">%s</pre>' % (r["name"], html.escape(r["statement"])))
        out.append('<p class="cp">Frozen statement: %s. Proof as Codex wrote it: %s. Placed: %s.</p>' % (
            link_trl("freeze/SpaceChargeMath.lean", r["name"]),
            link_trl("lean/SpaceChargeMath_codex.lean", r["name"]),
            ref_root("Patterns/Math/SpaceChargeMath.lean", r["name"])))
        out.append("</div>")
    out.append('<h3 id="appxC-root">C.2 The statements placed in the Lean root (cards c1 to c5)</h3>')
    out.append('<p class="note">Written by the Lean writer of 4 December 2026 (LEAN-P1); reviewed independently '
               '(REV-LEAN-P1: 23 declarations, 14 agree, 9 agree after a correction to their words, none '
               'disagrees; every one general); the eleven corrections and the added theorem applied and checked '
               '(LEAN-P1-FIX, 4 December 2026, 23:17 PST); built by module name and replayed in the kernel checker '
               'the same night. Modules <code>Patterns.Spaces.Common</code> and <code>Patterns.Spaces.Charge</code>; '
               'not imported by the root file <code>Patterns.lean</code>; not public.</p>')
    for path, name, kind, card in ROOT_STATEMENTS:
        lines = root_lines(path)
        n = find_decl(lines, name, "theorem|lemma" if kind == "theorem" else "def|abbrev|noncomputable def")
        txt = statement_text(lines, n) if kind == "theorem" else def_text(lines, n)
        out.append('<div class="card" id="cr-%s">' % name)
        out.append('<h3><code>%s</code></h3>' % name)
        out.append('<p class="gl">%s · %s</p>' % (html.escape(card), ref_root(path, name)))
        out.append('<pre class="src" data-root-stmt="%s">%s</pre>' % (name, html.escape(txt)))
        out.append("</div>")
    return "\n".join(out) + "\n", len(rows)


def first_sentence(s):
    """The note's first sentence: its strength word and the reason, up to the first full stop that ends a
    sentence (a stop followed by a space and a capital or a backtick, or the end of the cell)."""
    m = re.search(r"\.(?=\s+[A-Z`]|\s*$)", s)
    return s[:m.end()] if m else s


def appendix_d():
    t = read(NOTES)
    a = t.index("## 3. Section 1: every changed sentence")
    b = t.index("**Against version 0.1's list of ten**")
    rows = []
    for ln in t[a:b].split("\n"):
        if not ln.startswith("| ") or ln.startswith("| Summary line") or ln.startswith("|---"):
            continue
        cells = [c for c in ln.strip().strip("|").split(" | ")]
        if len(cells) != 5:
            raise SystemExit("a row of the notes' table with %d cells" % len(cells))
        rows.append(cells)
    out = ['<h2 class="art-h" id="appxD"><span class="sn">D</span>The introduction\'s changed sentences '
           '(for the author\'s decision D2)</h2>',
           '<p class="art-lb">Copied by program from the notes of the electric article v0.2 (section 3, '
           '"every changed sentence"); each message number is written as the date of the author\'s message. '
           'Not load bearing.</p>',
           '<p>Section 1 is the published summary "Electric Charge at a Glance" (dated 29 November 2026 there) '
           'as the v0.2 article brought it up to the files of 2 December 2026, on the author\'s "yes" of that day '
           'to "Should the intro be brought up to today\'s files". Three changes are his by name (the list he '
           'adopted on 2 December 2026, items 13, 14 and 16: <span class="fq">"orthogonal"</span> out, "tiny" stays, the date line). The '
           'other rows below are the sentences that v0.2 changed so that each says what today\'s files carry, '
           'neither more nor less. The specification of this page asks the author (D2) whether these go in or '
           'whether the published wording stays with them listed beside it; until he answers, this page shows '
           'today\'s wording, because the published wording says less than its carriers in some rows and more '
           'in others (column 4), and every statement on this page is held at its carrier\'s strength.</p>',
           '<div class="wrap"><table class="art-t" id="appxD-table"><tr><th>Summary line</th><th>Published sentence'
           '</th><th>Sentence in Section 1</th><th>Strength (the first sentence of v0.2\'s note)</th></tr>']
    for line, old, new, _src, why in rows:
        # the same change of a cross-reference only as in Section 1: v0.2's 3.12 (the constants) is 3.11 here
        new = new.replace('"3.12"', '"3.11"').replace("in 3.12", "in 3.11")
        out.append("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (
            md_cell(line), md_cell(no_msgs(old)), md_cell(no_msgs(new)), md_cell(no_msgs(first_sentence(why)))))
    out.append('<tr><td>104</td><td>The internal space at a glance, 29 November 2026</td><td>The internal space at '
               'a glance, 2 December 2026</td><td>item 16 of the list the author adopted on 2 December 2026 '
               '(<span class="au">"I\'m happy to adopt all 16 items above."</span>): the date line changes to the '
               'date of the version.</td></tr>')
    out.append("</table></div>")
    out.append('<p class="note">Rows: %d from the notes\' table, and the date line. Of the notes\' last column only the first '
               'sentence is copied; that column in full, and the column "File and entry" (the file and entry that '
               'carries each new sentence), are in '
               '<code>wf/pages/electric/article/ARTICLE_NOTES_v0.2.md</code>, section 3, in the Lean root.</p>'
               % len(rows))
    return "\n".join(out) + "\n", len(rows)


def v02_figure(fid):
    t = read(os.path.join(V02, "p04_s2.html"))
    a = t.index('<figure class="art-fig" id="%s">' % fid)
    b = t.index("</figure>", a)
    block = t[a:b]
    s = block.index("</p>") + len("</p>")          # after the figure's title line
    e = block.index("<figcaption>")
    out = block[s:e].strip("\n")
    if fid == "fig-floor":
        # the three-mode example is a worked example that awaits the author's yes (proof gate, point 5):
        # its three marks and the sentence of the label that names it are left out; nothing else changes
        drop = ['; a ringed dot at turning 1 and energy 3 marks the three-mode example.',
                '<circle cx="430" cy="74" r="8" fill="var(--surface)" stroke="var(--accent)" stroke-width="2">'
                '<title>Three-mode example: J_Q = s, E_Q = 3ω₁s (three_mode_example)</title></circle>\n',
                '<circle class="f-plus" cx="430" cy="74" r="3.5"/>\n']
        for d in drop:
            if out.count(d) != 1:
                raise SystemExit("Figure A: a mark of the three-mode example not found once")
            out = out.replace(d, "." if d.startswith(";") else "")
        out = re.sub(r'<text class="t-s" x="418" y="94" text-anchor="end">three-mode example:.*?</text>\n', "",
                     out, count=1, flags=re.S)
        if "three-mode" in out:
            raise SystemExit("Figure A: the three-mode example is still drawn")
    return out


def v02_scripts():
    s1 = read(os.path.join(V02, "p10_intro_script.html"))
    t = read(os.path.join(V02, "p11_tail.html"))
    a = t.index("<script>")
    b = t.index("</script>", a) + len("</script>")
    return s1.rstrip("\n") + "\n" + t[a:b] + "\n"


def v02_style():
    return read(os.path.join(V02, "p01_style.html")).rstrip("\n")


def intro():
    t = read(os.path.join(V02, "p03_intro.html"))
    n = t.count('<a href="#p3-12">3.12</a>')
    if n != 2:
        raise SystemExit("the intro's cross-references to 3.12: %d, expected 2" % n)
    return t.replace('<a href="#p3-12">3.12</a>', '<a href="#p3-11">3.11</a>').rstrip("\n")


def main():
    chunks = []
    counts = {}
    for p in PARTS:
        if p == "@APPXC":
            txt, counts["frozen"] = appendix_c()
            chunks.append(txt)
        elif p == "@APPXD":
            txt, counts["intro rows"] = appendix_d()
            chunks.append(txt)
        else:
            chunks.append(read(os.path.join(DOC, "parts", p)))
    page = "".join(chunks)
    page = page.replace("{{V02STYLE}}", v02_style())
    page = page.replace("{{INTRO}}", intro())
    page = page.replace("{{V02SCRIPTS}}", v02_scripts())
    page = re.sub(r"\{\{V02FIG:([a-z-]+)\}\}", lambda m: v02_figure(m.group(1)), page)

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
    print("wrote", PAGE)
    print("counts:", counts)
    print("placeholders left:", len(left), left[:5])
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main())
