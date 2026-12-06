# render.py: screenshots of ..\objects-framework.html with headless Microsoft Edge, in light and in
# dark. Adapted from doc3\tools\render.py by way of geometry-where-when-what\tools\render.py
# (6 December 2026); neither is changed. For each block a small copy of the page is written (the head
# and its style blocks, then the block alone); for the dark pass the root element gets
# data-theme="dark", which the style part reads. The page has no script; the tail is "</main>" on.
# Picture 3 moves; Edge's virtual time budget stops it at a point of its cycle, and a third pass shoots
# it with reduced motion forced (its last step held still).
# Out: ..\reviews\BUILD-objects-framework_work\renders\<theme>_<block>.png
# Run: python -I -B -X utf8 render.py
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
OUT = os.path.join(ART, "reviews", "BUILD-objects-framework_work", "renders")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PAGE = os.path.join(ART, "objects-framework.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

BLOCKS = [
    ("top", ("<main>", ['<div class="hdr4"']), 2600),
    ("header", "#header", 2000),
    ("against", ('<h2 class="dep" id="against"', ['<nav class="art-toc"']), 3600),
    ("fig1", "#fig1", 560),
    ("fig2", "#fig2", 680),
    ("fig3", "#fig3", 600),
    ("fig4", "#fig4", 600),
    ("fig5", "#fig5", 320),
    ("fig6", "#fig6", 460),
    ("p3-1", "#p3-1", 1500),
    ("p3-2", "#p3-2", 1900),
    ("p3-7", "#p3-7", 3400),
    ("p3-10", "#p3-10", 3600),
    ("s5", "#s5", 5200),
    ("appxC", "#appxC", 3600),
]
REDUCED = "<style>.ch-rm,.ch-x,.ch-bar,.ch-pick,.ch-turn,.ch-cap1,.ch-cap2,.ch-cap3,.ch-cap4,.ch-cap5{animation:none!important}.ch-rm{opacity:.18}.ch-x,.ch-pick,.ch-cap4{opacity:1}.ch-cap1,.ch-cap2,.ch-cap3,.ch-cap5{opacity:0}</style>"


def shot(html_path, png, w, h, budget=2000):
    url = "file:///" + html_path.replace("\\", "/").replace(" ", "%20")
    cmd = [EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--window-size=%d,%d" % (w, h),
           "--virtual-time-budget=%d" % budget, "--screenshot=" + png.replace("\\", "/"), url]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    print(os.path.basename(png), "exit", r.returncode, os.path.exists(png))


def themed(head, theme):
    m = re.search(r"<html\b[^>]*>", head)
    if not m:
        return '<html data-theme="%s">' % theme + head
    tag = re.sub(r'\sdata-theme="[^"]*"', "", m.group(0))
    tag = tag[:-1] + ' data-theme="%s">' % theme
    return head[:m.start()] + tag + head[m.end():]


def head_of(page):
    i = page.index("<main>") + len("<main>")
    j = page.index("</main>")
    return page[:i], page[j:]


def block(page, how):
    if isinstance(how, str):
        return element_by_id(page, how[1:])
    start, ends = how
    a = page.find(start)
    if a < 0:
        return None
    if start == "<main>":
        a += len("<main>")
    stops = [page.find(e, a + 1) for e in ends]
    stops = [s for s in stops if s > a]
    if not stops:
        return None
    return page[a:min(stops)]


def main():
    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        if old.endswith((".png", ".html")):
            os.remove(os.path.join(OUT, old))
    with open(PAGE, encoding="utf-8") as fh:
        page = fh.read()
    head, tail = head_of(page)
    for theme in ("light", "dark"):
        for name, how, hh in BLOCKS:
            body = block(page, how)
            if not body:
                print("no block", name)
                continue
            q = os.path.join(OUT, "%s_%s.html" % (theme, name))
            with open(q, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(themed(head, theme) + "\n" + body + tail)
            shot(q, os.path.join(OUT, "%s_%s.png" % (theme, name)), 1000, hh)
        body = element_by_id(page, "fig3")
        q = os.path.join(OUT, "%s_fig3_still.html" % theme)
        with open(q, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(themed(head, theme).replace("</head>", REDUCED + "</head>") + "\n" + body + tail)
        shot(q, os.path.join(OUT, "%s_fig3_still.png" % theme), 1000, 600)


if __name__ == "__main__":
    main()
