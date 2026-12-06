# build.py: assemble the working page hk-verification.html ("Verification") from ..\parts\ and the files the page
# reads. Written by BUILD-hk-verification, 6 December 2026, after the form of TR\docs\particle-z\tools\build.py
# (no source changed); this page cites only three public Lean theorems and holds no Lean, so the Lean part is short.
# What it does:
#   1. reads the data (tools\data.py): the totals of the proof register, the freeze file, the open-proofs register,
#      the pages' blocks on established physics, the public workflows, the pages' Lean audits;
#   2. puts in the figures (<!--FIG name--> from parts\fig_name.html) and the data (<!--DATA-->, Appendix C);
#   3. fills the placeholders of the hand-written parts:
#        {{N:key}}         a number of the data (tools\data.py, summary); never typed by hand;
#        {{R:path|text}}   a link to a file of the index repository, relative to this page (must exist);
#        {{LL:name}}       a public Lean theorem: a link to its line in lean-proofs at the tag gr-site-v2.26.0,
#                          the line read from the local clone of that repository (its HEAD is that tag);
#   4. joins the parts into the one HTML file.
# A placeholder that cannot be filled stops the build.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "hk-verification.html")
sys.path.insert(0, HERE)
import data  # noqa: E402

LP = r"SITES\lean-proofs"
LP_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/gr-site-v2.26.0/"
LEAN = {
    "gr_test_passes_every_metric": "general-relativity/Proofs/BianchiGeneral.lean",
    "gr_test_passes_and_amount_not_conserved": "general-relativity/Proofs/General/DoesNotImply.lean",
    "fixed_amount_conserved_iff_fdr_zero": "general-relativity/Proofs/General/Circumstances.lean",
}
ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]
DATA_HEADS = {
    "C.1": "C.1 The proof register",
    "C.2": "C.2 The freeze file",
    "C.3": "C.3 The checks owed, in the open-proofs register",
    "C.4": "C.4 Every block on established physics, entry by entry",
    "C.5": "C.5 What the public repositories' workflows run",
    "C.6": "C.6 The first-pass pages' audits of their own Lean, waves 3 to 6",
}


def read(p):
    with open(p, encoding="utf-8") as fh:
        return fh.read()


def lean_line(name):
    rel = LEAN[name]
    lines = read(os.path.join(LP, rel.replace("/", os.sep))).split("\n")
    hits = [i + 1 for i, ln in enumerate(lines) if re.match(r"^(?:theorem|lemma)\s+%s\b" % re.escape(name), ln)]
    if len(hits) != 1:
        raise SystemExit("Lean name %s: %d declarations in %s" % (name, len(hits), rel))
    return rel, hits[0]


def main():
    summary, parts = data.summary_and_html()
    page = "".join(read(os.path.join(PARTS, p)) for p in ORDER)

    def fig(m):
        return read(os.path.join(PARTS, "fig_%s.html" % m.group(1)))
    page = re.sub(r"<!--FIG (\w+)-->", fig, page)

    blocks = []
    for name, h in parts:
        blocks.append('<h3 id="appxC-%s">%s</h3>\n%s\n' % (name[2:], DATA_HEADS[name], h))
    page = page.replace("<!--DATA-->", "\n".join(blocks))

    def num(m):
        k = m.group(1)
        if k not in summary or isinstance(summary[k], str):
            raise SystemExit("no number for {{N:%s}}" % k)
        return str(summary[k])
    page = re.sub(r"\{\{N:([a-z0-9_]+)\}\}", num, page)

    def rel(m):
        path, text = m.group(1), m.group(2)
        if not os.path.exists(os.path.normpath(os.path.join(ART, path))):
            raise SystemExit("no file for {{R:%s}}" % path)
        return '<a class="wc" href="%s">%s</a>' % (path, text)
    page = re.sub(r"\{\{R:([^|}]+)\|([^}]*)\}\}", rel, page)

    resolved = {}

    def ll(m):
        name = m.group(1)
        relp, line = lean_line(name)
        resolved[name] = (relp, line)
        return '<a class="ll" href="%s%s#L%d"><code>%s</code></a>' % (LP_URL, relp, line, html.escape(name))
    page = re.sub(r"\{\{LL:([A-Za-z0-9_.']+)\}\}", ll, page)

    left = re.findall(r"\{\{[^}]*\}\}|<!--(?:FIG|DATA)[^>]*-->", page)
    if left:
        raise SystemExit("placeholders left: %s" % left[:5])
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    print("wrote", os.path.basename(OUT), len(page), "characters")
    for k, (relp, line) in sorted(resolved.items()):
        print("Lean %s: %s line %d" % (k, relp, line))
    print("numbers used:", len(set(re.findall(r"\{\{N:([a-z0-9_]+)\}\}", "".join(read(os.path.join(PARTS, p))
                                                                               for p in ORDER)))))


if __name__ == "__main__":
    main()
