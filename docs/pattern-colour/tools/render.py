# render.py: screenshots of pattern-colour.html with headless Microsoft Edge, in light and in dark.
# Adapted from docs\space-colour\tools\render.py (itself from GR-Dec 3\doc3\tools\render.py through
# force-gravity-overlap) for BUILD-pattern-colour, 6 December 2026; none is changed. This page has no script
# (its pictures are inline SVG; Picture 3 moves by a style animation). For each block a small copy of the
# page is written (the head and the style, then the block alone); for the dark pass the root element gets
# data-theme="dark", which the style reads.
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
PAGE = os.path.join(ART, "pattern-colour.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

# (name, how to find it, height in pixels); a range is (start marker, [end markers]), an id is "#id"
BLOCKS = [
    ("top", ("<main>", ['<h2 id="against"']), 3600),
    ("against", ('<h2 id="against"', ['<section id="s1">']), 3400),
    ("s1-open", ('<section id="s1">', ['<figure id="fig1">']), 2200),
    ("fig1", "#fig1", 600),
    ("fig2", "#fig2", 420),
    ("fig4", "#fig4", 520),
    ("fig5", "#fig5", 520),
    ("summaries", "#ap-summaries", 900),
    ("p2-5", "#p2-5", 5200),
    ("p2-8", "#p2-8", 1800),
    ("p3-2", "#p3-2", 2000),
    ("p3-3", "#p3-3", 1200),
    ("p3-6", "#p3-6", 1500),
    ("p3-7", "#p3-7", 1000),
    ("p3-10", "#p3-10", 2000),
    ("s4", "#s4", 1800),
    ("s5", "#s5", 3800),
    ("s7-4to6", ('<h3 id="s7-4"', ['<h3 id="s7-7"']), 3200),
    ("s7-9", ('<h3 id="s7-9"', ['<h3 id="s7-10"']), 4200),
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
