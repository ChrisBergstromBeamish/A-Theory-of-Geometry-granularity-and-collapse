# build.py: assemble the working page lib-prompts.html ("The Prompts") from ..\parts\. Written for
# BUILD-lib-prompts (build wave 8, 6 December 2026), on the model of GR-Dec 3\doc3\tools\build.py and of
# docs\force-gravity-overlap\tools\build.py; neither is changed. This document cites no Lean, so the Lean
# part of those builders is left out. What it does:
#   1. joins the parts in ORDER;
#   2. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   3. fills the placeholders of the hand-written parts:
#        {{R:path|text}}  a link to a file of the index repository, relative to this page; the file must
#                         exist in the working tree;
#        {{U:key|text}}   a link to a public page (URLS below); the page's file must exist in the local
#                         clone of its public repository;
#   4. writes ..\lib-prompts.html.
# A placeholder that cannot be resolved stops the build, and so does one left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\lib-prompts
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "lib-prompts.html")
CLONE = os.path.join(os.path.expanduser("~"), "projects", "github-ChrisBergstromBeamish", "general-relativity")
SITE = "https://chrisbergstrombeamish.github.io/general-relativity/"
# key -> (address, the file in the local clone that serves it)
URLS = {
    "AIREV": (SITE + "Relativity/Textbook-Solution-Does-Not-Conserve-Energy/AI-reviews/index.html",
              os.path.join(CLONE, "Relativity", "Textbook-Solution-Does-Not-Conserve-Energy", "AI-reviews", "index.html")),
    "PAPER2": (SITE + "Reconciling-the-Schwarzschild-Solution-with-Conservation-of-Mass-Energy/",
               os.path.join(CLONE, "Reconciling-the-Schwarzschild-Solution-with-Conservation-of-Mass-Energy", "index.html")),
}
ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def fail(msg):
    print("STOP:", msg)
    sys.exit(1)


def fill(text):
    def rlink(m):
        path, label = m.group(1), m.group(2)
        if not os.path.isfile(os.path.normpath(os.path.join(ART, path.replace("/", os.sep)))):
            fail("{{R:%s}}: no such file" % path)
        return '<a href="%s">%s</a>' % (html.escape(path, quote=True), label)

    def ulink(m):
        key, label = m.group(1), m.group(2)
        if key not in URLS:
            fail("{{U:%s}}: no such key" % key)
        url, local = URLS[key]
        if not os.path.isfile(local):
            fail("{{U:%s}}: the public page's file is not in the local clone: %s" % (key, os.path.basename(local)))
        return '<a class="pub" href="%s">%s</a>' % (html.escape(url, quote=True), label)

    text = re.sub(r"\{\{R:([^|}]+)\|([^}]+)\}\}", rlink, text)
    text = re.sub(r"\{\{U:([^|}]+)\|([^}]+)\}\}", ulink, text)
    return text


def main():
    out = []
    for name in ORDER:
        part = read(os.path.join(PARTS, name))

        def fig(m):
            p = os.path.join(PARTS, "fig_%s.html" % m.group(1))
            if not os.path.isfile(p):
                fail("figure %s: no file" % m.group(1))
            return read(p).strip()

        part = re.sub(r"<!--FIG ([\w-]+)-->", fig, part)
        out.append(fill(part).rstrip("\n"))
    page = "\n".join(out) + "\n"
    left = re.findall(r"\{\{[^}]*\}\}|<!--FIG [^>]*-->", page)
    if left:
        fail("unfilled: %s" % left[:5])
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    print("written %s: %d bytes, %d parts" % (os.path.basename(OUT), len(page.encode("utf-8")), len(ORDER)))


if __name__ == "__main__":
    main()
