# render.py: screenshots of space-colour.html with headless Microsoft Edge, in light and in dark.
# Adapted from GR-Dec 3\doc3\tools\render.py through its adaptation for force-gravity-overlap
# (BUILD-space-colour, 6 December 2026); neither is changed. The page's script (it draws Pictures 1 to 3)
# is appended to every block copy; it skips the pictures a block does not hold. For each block a small copy of the page is written (the head and the style, then the block
# alone); for the dark pass the root element gets data-theme="dark", which the style reads.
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
PAGE = os.path.join(ART, "space-colour.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

# (name, how to find it, height in pixels); a range is (start marker, [end markers]), an id is "#id"
BLOCKS = [
    ("top", ("<main>", ['<h2 id="against"']), 3400),
    ("against", ('<h2 id="against"', ['<section id="s1">']), 2800),
    ("s1-summary", ('<section id="s1">', ['<figure id="fig2">']), 2600),
    ("fig2-3", ('<figure id="fig2">', ['<h4>4 The constants']), 1700),
    ("s1-rest", ('<h4>4 The constants', ['<section id="s2">']), 2200),
    ("fig4", "#fig4", 620),
    ("fig5", "#fig5", 560),
    ("fig6", "#fig6", 480),
    ("p3-1", "#p3-1", 2600),
    ("p3-8", "#p3-8", 3400),
    ("p3-13", "#p3-13", 2000),
    ("s4", "#s4", 4200),
    ("s5", "#s5", 5200),
    ("s7", "#s7", 6400),
    ("appxC", "#appxC", 2400),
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
    return page[a:min(stops)]


def main_page():
    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        if old.endswith((".png", ".html")):
            os.remove(os.path.join(OUT, old))
    with open(PAGE, encoding="utf-8") as fh:
        page = fh.read()
    head, tail = head_of(page)
    scripts = "".join(re.findall(r"(?s)<script[ >].*?</script>", page))
    tail = tail.replace("</main>", "</main>" + scripts, 1)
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
