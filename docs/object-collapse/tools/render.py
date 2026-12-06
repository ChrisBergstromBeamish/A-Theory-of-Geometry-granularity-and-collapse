# render.py: screenshots of object-collapse.html with headless Microsoft Edge, in light and in dark.
# Adapted from GR-Dec 3\doc3\tools\render.py by way of docs\force-gravity-overlap\tools\render.py
# (BUILD-object-collapse, 6 December 2026); neither is changed. For each block a small copy of the page is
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
PAGE = os.path.join(ART, "object-collapse.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

# (name, how to find it, height in pixels); a range is (start marker, [end markers]), an id is "#id"
BLOCKS = [
    ("top", ("<main>", ['<h2 id="against"']), 3400),
    ("against", ('<h2 id="against"', ['<section id="s1">']), 4200),
    ("fig1", "#fig1", 620),
    ("fig2", "#fig2", 600),
    ("fig3", "#fig3", 620),
    ("fig4", "#fig4", 640),
    ("fig5", "#fig5", 640),
    ("s2", "#s2", 2600),
    ("p3-4", "#p3-4", 3000),
    ("p3-8", "#p3-8", 9000),
    ("s4", "#s4", 4600),
    ("s5", "#s5", 5200),
    ("s7", "#s7", 7600),
    ("appxC", "#appxC", 2400),
]
STILL = "<style>.anim-flash,.anim-show,.anim-hide,.anim-shiftA{animation:none!important}.anim-hide{opacity:0}</style>"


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
