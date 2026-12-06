# render.py: screenshots of Document 3 with headless Microsoft Edge, in light and in dark.
# Adapted from doc6\tools\render.py (3 December 2026); doc6 is not changed.
# For each block a small copy of the page is written (the head and the style blocks, then the block
# alone); for the dark pass the root element gets data-theme="dark", which the style part reads.
# The blocks: the top (from <main> to the block "Exactly where this goes against established
# physics"), #against (that block, up to the contents line or Section 1), the figures #fig1, #fig2,
# #fig3, the blocks #p3-1 to #p3-6, Section 4 (#s4) and the start of Appendix D (#appxD).
# Out: doc3\renders\<theme>_<block>.png (and the small .html copies beside them).
# Run: python -I -B -X utf8 render.py
# A second mode shoots only the three figures of a test file (for example a page of figures the
# builder writes while drawing them): python -I -B -X utf8 render.py figs PATH
#   the elements #fig1, #fig2, #fig3 of PATH (or, if it has none of them, PATH whole), with PATH's
#   own head; out: doc3\renders\figs_<theme>_<id>.png.
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
OUT = os.path.join(ART, "renders")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PAGE = os.path.join(os.path.dirname(ART), "Document_3_The_Two_Circumstances_in_Which_Einsteins_Definition_of_Conservation_Holds.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

# (name, how to find it, height in pixels); a range is (start marker, [end markers]), an id is "#id"
BLOCKS = [
    ("top", ("<main>", ['<h2 class="dep"', 'id="against"']), 4200),
    ("against", ('<h2 class="dep" id="against"', ['<nav class="art-toc"', '<section id="s1">']), 3600),
    ("fig1", "#fig1", 1500),
    ("fig2", "#fig2", 1500),
    ("fig3", "#fig3", 1500),
    ("p3-1", "#p3-1", 4200),
    ("p3-2", "#p3-2", 9000),
    ("p3-3", "#p3-3", 9000),
    ("p3-4", "#p3-4", 5200),
    ("p3-5", "#p3-5", 9000),
    ("p3-6", "#p3-6", 4200),
    ("s4", "#s4", 4200),
    ("appxD", "#appxD", 2600),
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
    found = [(i, element_by_id(page, i)) for i in ("fig1", "fig2", "fig3")]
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
