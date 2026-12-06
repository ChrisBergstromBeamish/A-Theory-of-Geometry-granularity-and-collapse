# build.py: joins ..\parts\ into ..\force-electrostatic-overlap.html, writes Appendix C (the frozen
# statements of this document, character for character from plan\FROZEN.json) and fills the placeholders
# {{FC:name}} (the statement's line in its frozen core, theory_repo\freeze_cores\) and {{SC:name}} (the
# proof's line in the derivation's scratch Lean, ..\derive\scripts_*\).
# Adapted on 6 December 2026 (BUILD WAVE 1) from GR-Dec 3\doc3\tools\build.py; doc3 is not changed.
# Run: python -I -B -X utf8 build.py
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)                      # theory_repo\docs\force-electrostatic-overlap
TR = os.path.dirname(os.path.dirname(DOC))       # theory_repo
DOC_ID = "force-electrostatic-overlap"
PAGE = os.path.join(DOC, DOC_ID + ".html")
PARTS = ["p00_head.html", "p01_open.html", "p02_against.html", "p03_s1.html", "p04_s2.html",
         "p05_s3.html", "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html",
         "@APPXC", "p12_tail.html"]
SCRATCH = [os.path.join(DOC, "derive", "scripts_lf", "DeriveLocalFactor.lean"),
           os.path.join(DOC, "derive", "scripts_route_a", "DeriveRouteA.lean")]
# the order of the cards in Appendix C
CARD_ORDER = ["LF-2", "LF-4", "RA-1", "RA-2", "RA-3", "RA-4"]


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def rel(path):
    return os.path.relpath(path, DOC).replace(os.sep, "/")


def decl_line(path, name, kinds=("theorem", "lemma")):
    pat = re.compile(r"^(?:noncomputable\s+)?(?:%s)\s+%s\b" % ("|".join(kinds), re.escape(name)))
    for i, ln in enumerate(read(path).split("\n"), 1):
        if pat.match(ln):
            return i
    return None


def frozen_rows():
    data = json.load(open(os.path.join(TR, "plan", "FROZEN.json"), encoding="utf-8"))
    rows = [r for r in data["rows"] if r.get("doc") == DOC_ID]
    return rows


def card_key(r):
    card = r.get("card") or ""
    for k in CARD_ORDER:
        if card.startswith(k):
            return k
    return "?"


def core_path(r):
    f = r["file_frozen"]
    assert f.startswith("theory_repo/"), f
    return os.path.join(TR, *f[len("theory_repo/"):].split("/"))


def link_fc(r):
    p = core_path(r)
    n = decl_line(p, r["name"])
    if n is None:
        raise SystemExit("no line for %s in %s" % (r["name"], p))
    return '<a class="lw" href="%s" data-name="%s">%s, line %d</a>' % (
        html.escape(rel(p)), r["name"], os.path.basename(p), n)


def link_sc(name):
    for p in SCRATCH:
        n = decl_line(p, name)
        if n is not None:
            return '<a class="lw" href="%s" data-name="%s">%s, line %d</a>' % (
                html.escape(rel(p)), name, os.path.basename(p), n)
    raise SystemExit("no scratch line for " + name)


def def_text(path, name):
    lines = read(path).split("\n")
    pat = re.compile(r"^(?:noncomputable\s+)?(?:def|abbrev)\s+%s\b" % re.escape(name))
    for i, ln in enumerate(lines):
        if pat.match(ln):
            # the definition's first line and its indented continuation lines; the next top-level item
            # (another def, a docstring, a theorem) or a blank line ends it
            out = [lines[i]]
            j = i + 1
            while j < len(lines) and lines[j].strip() and lines[j][:1] in (" ", "\t"):
                out.append(lines[j])
                j += 1
            return "\n".join(out), i + 1
    return None, None


def appendix_c(rows):
    by = {}
    for r in rows:
        by.setdefault(card_key(r), []).append(r)
    out = ['<h2 class="art-h" id="appxC"><span class="sn">C</span>The frozen statements, in Lean</h2>',
           '<p class="art-lb">Copied by program from <code>plan/FROZEN.json</code>, character for character; '
           'each statement with its line in the frozen core and in the scratch proof. Frozen in round 3, '
           'Sunday 6 December 2026. Not yet in a Lean root; not public.</p>']
    # the definitions the statements rest on, once each
    seen = []
    out.append('<h3 id="appxC-defs">The definitions the statements use</h3>')
    for k in CARD_ORDER:
        for r in by.get(k, []):
            for d in r.get("definitions") or []:
                if d["name"] in seen:
                    continue
                seen.append(d["name"])
                txt, n = def_text(core_path(r), d["name"])
                if txt is None:
                    raise SystemExit("no definition text for " + d["name"])
                out.append('<pre class="src" data-def="%s">%s</pre>' % (d["name"], html.escape(txt)))
    for k in CARD_ORDER:
        rs = by.get(k, [])
        if not rs:
            continue
        out.append('<h3 id="appxC-%s">%s</h3>' % (k, html.escape(k)))
        for r in rs:
            out.append('<div class="card" id="cg-%s">' % r["name"])
            out.append('<h3><code>%s</code></h3>' % r["name"])
            # the card's label as FROZEN.json writes it, with a message number given by its date (the page
            # carries no message numbers; the statement itself is copied unchanged)
            label = (r.get("card") or "").replace("msg_926's cancellation", "the cancellation of 30 November 2026")
            if re.search(r"msg_\d+", label):
                raise SystemExit("a message number in a card label: " + label)
            out.append('<p class="gl">%s · %s · %s, %s</p>' % (
                html.escape(label), html.escape(r.get("general_or_specific") or ""),
                html.escape(r.get("state") or ""), html.escape(r.get("frozen_at") or "")))
            out.append('<pre class="src" data-frozen="%s">%s</pre>' % (r["name"], html.escape(r["statement"])))
            out.append('<p class="cp">Statement: %s. Proof: %s.</p>' % (link_fc(r), link_sc(r["name"])))
            out.append("</div>")
    other = [r["name"] for r in rows if card_key(r) == "?"]
    if other:
        raise SystemExit("rows with no card order: %s" % other)
    return "\n".join(out) + "\n"


def main():
    rows = frozen_rows()
    names = {r["name"]: r for r in rows}
    chunks = []
    for p in PARTS:
        if p == "@APPXC":
            chunks.append(appendix_c(rows))
        else:
            chunks.append(read(os.path.join(DOC, "parts", p)))
    page = "".join(chunks)

    def fill(m):
        kind, name = m.group(1), m.group(2)
        if kind == "FC":
            if name not in names:
                raise SystemExit("FC placeholder for a statement not frozen: " + name)
            return link_fc(names[name])
        if kind == "SC":
            return link_sc(name)
        raise SystemExit("unknown placeholder " + m.group(0))

    page = re.sub(r"\{\{(FC|SC):([A-Za-z0-9_.]+)\}\}", fill, page)
    left = re.findall(r"\{\{[^}]*\}\}", page)
    with open(PAGE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    print("wrote", PAGE)
    print("frozen statements in Appendix C:", len(rows))
    print("placeholders left:", len(left), left[:5])
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main())
