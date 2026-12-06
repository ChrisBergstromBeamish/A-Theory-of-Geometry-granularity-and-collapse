# render.py: screenshots of the page of `force-carrying-excitation` with headless Microsoft Edge, in light
# and in dark. Adapted 6 December 2026 from GR-Dec 3\doc3\tools\render.py (doc3 is not changed): only
# this page's path and its list of blocks changed.
# For each block a small copy of the page is written (the head and the style block, then the block
# alone); for the dark pass the root element gets data-theme="dark", which the style block reads.
# Out: ..\renders\<theme>_<block>.png (and the small .html copies beside them).
# Run: python -I -B -X utf8 render.py
# A second mode shoots only the figures of a test file: python -I -B -X utf8 render.py figs PATH
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
OUT = os.path.join(ART, "renders")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PAGE = os.path.join(ART, "force-carrying-excitation.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

# (name, how to find it, height in pixels); a range is (start marker, [end markers]), an id is "#id"
BLOCKS = [
    ("top", ("<main>", ['<div class="time"', 'id="time"']), 3000),
    ("header", ('<div class="time"', ['<h2 class="dep"']), 2600),
    ("against", ('<h2 class="dep" id="against"', ['<nav class="art-toc"']), 3200),
    ("fig1", "#fig1", 900),
    ("fig2", "#fig2", 600),
    ("fig3", "#fig3", 800),
    ("fig4", "#fig4", 700),
    ("p3-1", "#p3-1", 2600),
    ("p3-2", "#p3-2", 3600),
    ("p3-3", "#p3-3", 4200),
    ("p3-5", "#p3-5", 3400),
    ("s4", "#s4", 3200),
    ("s5", "#s5", 3000),
    ("appxB", "#appxB", 1600),
]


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
    return head[:m.start()] + tag + head[m.end():]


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
    b = min(stops)
    # a marker inside a tag ('id="against"') ends the block at the start of that tag
    lt = page.rfind("<", a, b + 1)
    if lt > a and ">" not in page[lt:b]:
        b = lt
    return page[a:b]


def main_page():
    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        if old.endswith((".png", ".html")) and not old.startswith("figs_"):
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


def figs(path):
    os.makedirs(OUT, exist_ok=True)
    with open(path, encoding="utf-8") as fh:
        page = fh.read()
    head, tail = head_of(page)
    found = [(i, element_by_id(page, i)) for i in ("fig1", "fig2", "fig3", "fig4")]
    found = [(i, b) for i, b in found if b]
    if not found:
        found = [("whole", page[len(head):])]
    for theme in ("light", "dark"):
        for i, body in found:
            q = os.path.join(OUT, "figs_%s_%s.html" % (theme, i))
            with open(q, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(themed(head, theme) + "\n" + body + tail)
            shot(q, os.path.join(OUT, "figs_%s_%s.png" % (theme, i)), 1100, 1500)


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "figs":
        figs(os.path.abspath(sys.argv[2]))
    elif len(sys.argv) == 1:
        main_page()
    else:
        raise SystemExit("usage: render.py   or   render.py figs PATH")
