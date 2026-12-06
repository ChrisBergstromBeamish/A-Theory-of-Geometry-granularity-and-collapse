# render.py: screenshots of quark-charm.html with headless Microsoft Edge, in light and in dark.
# Adapted from TR\docs\quark-attributes\tools\render.py by BUILD-quark-charm, 6 December 2026; the source is not
# changed (only the page and the list of blocks). For each block a small copy of the page is written (the head
# and the style, then the block alone); for the dark pass the root element gets data-theme="dark", which the
# style reads. Out: ..\renders\<theme>_<block>.png (and the small .html copies beside them).
# Run: python -I -B -X utf8 render.py
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
OUT = os.path.join(ART, "renders")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PAGE = os.path.join(ART, "quark-charm.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

BLOCKS = [
    ("top", ("<main>", ['<h2 id="against"']), 3600),
    ("against", ('<h2 id="against"', ['<section id="s1">']), 3600),
    ("fig1", "#fig1", 560),
    ("fig2", "#fig2", 520),
    ("fig3", "#fig3", 520),
    ("fig4", "#fig4", 520),
    ("fig5", "#fig5", 480),
    ("p3-3", "#p3-3", 1700),
    ("p3-5", "#p3-5", 2300),
    ("p3-8", "#p3-8", 2400),
    ("p3-10", "#p3-10", 2100),
    ("s4", "#s4", 4200),
    ("s5", "#s5", 7000),
    ("s7-2", ('<h3 id="s7-2"', ['<h3 id="s7-3"']), 2600),
    ("s7-5", ('<h3 id="s7-5"', ['<h3 id="s7-7"']), 3600),
    ("appxC", "#appxC", 2400),
]


def shot(html_path, png, w, h):
    url = "file:///" + html_path.replace("\\", "/").replace(" ", "%20")
    cmd = [EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--window-size=%d,%d" % (w, h),
           "--screenshot=" + png.replace("\\", "/"), url]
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
    return page[:page.index("<main>") + len("<main>")], "\n</main></body></html>\n"


def block(page, how):
    if isinstance(how, str):
        return element_by_id(page, how[1:])
    start, ends = how
    a = page.find(start)
    if a < 0:
        return None
    if start == "<main>":
        a += len("<main>")
    stops = [s for s in (page.find(e, a + 1) for e in ends) if s > a]
    return page[a:min(stops)] if stops else None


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
