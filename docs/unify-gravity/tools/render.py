# render.py: screenshots of unify-gravity.html with headless Microsoft Edge, in light and in dark.
# Adapted from docs\object-collapse\tools\render.py (BUILD-unify-gravity, 6 December 2026), itself from
# GR-Dec 3\doc3\tools\render.py by way of docs\force-gravity-overlap\tools\render.py; none is changed. For each block a small copy of the page is
# written (the head and the style, then the block alone); for the dark pass the root element gets
# data-theme="dark", which the style reads. The animations are switched off in the copies (an added style
# that matches prefers-reduced-motion), so each figure is shown in its final state.
# Out: ..\renders\<theme>_<block>.png (and the small .html copies beside them).
# Run: python -I -B -X utf8 render.py
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
OUT = os.path.join(ART, "renders")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PAGE = os.path.join(ART, "unify-gravity.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

# (name, how to find it, height in pixels); a range is (start marker, [end markers]), an id is "#id"
BLOCKS = [
    ("top", ("<main>", ['<h2 id="against"']), 3600),
    ("against", ('<h2 id="against"', ['<section id="s1">']), 6000),
    ("fig1", "#fig1", 560),
    ("fig2", "#fig2", 560),
    ("fig3", "#fig3", 600),
    ("fig4", "#fig4", 520),
    ("fig5", "#fig5", 520),
    ("fig6", "#fig6", 560),
    ("s2", "#s2", 3200),
    ("p3-2", "#p3-2", 1500),
    ("p3-6", "#p3-6", 2600),
    ("s4", "#s4", 4200),
    ("s5", "#s5", 7000),
    ("s7", "#s7", 7000),
    ("appxA", "#appxA", 2000),
    ("appxC", "#appxC", 2400),
]
STILL = ("<style>.anim-draw,.anim-draw2,.anim-show,.anim-climb{animation:none!important;stroke-dashoffset:0;"
         "opacity:1;transform:none}</style>")


def shot(html_path, png, w, h):
    url = "file:///" + html_path.replace("\\", "/").replace(" ", "%20")
    cmd = [EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--window-size=%d,%d" % (w, h),
           "--screenshot=" + png.replace("\\", "/"), url]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    print(os.path.basename(png), "exit", r.returncode, os.path.exists(png))


def themed(head, theme):
    """The head with data-theme on the root element."""
    m = re.search(r"<html\b[^>]*>", head)
    if not m:
        return '<html data-theme="%s">' % theme + head
    tag = re.sub(r'\sdata-theme="[^"]*"', "", m.group(0))
    tag = tag[:-1] + ' data-theme="%s">' % theme
    out = head[:m.start()] + tag + head[m.end():]
    return out.replace("</head>", STILL + "</head>", 1)


def head_of(page):
    if "<main>" in page:
        return page[:page.index("<main>") + len("<main>")], "\n</main></body></html>\n"
    m = re.search(r"<body\b[^>]*>", page)
    if m:
        return page[:m.end()], "\n</body></html>\n"
    return page, ""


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


def main_page():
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
            shot(q, os.path.join(OUT, "%s_%s.png" % (theme, name)), 1100, hh)


if __name__ == "__main__":
    main_page()
