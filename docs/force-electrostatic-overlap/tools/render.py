# render.py: screenshots of ..\force-electrostatic-overlap.html with headless Microsoft Edge, in light and dark.
# Adapted on 6 December 2026 (BUILD WAVE 1) from GR-Dec 3\doc3\tools\render.py; doc3 is not changed.
# For each block a small copy of the page is written (the head and the style block, then the block alone); for
# the dark pass the root element gets data-theme="dark", which the style reads.
# Out: ..\reviews\BUILD-force-electrostatic-overlap_work\renders\<theme>_<block>.png (and the .html copies).
# Run: python -I -B -X utf8 render.py
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
OUT = os.path.join(DOC, "reviews", "BUILD-force-electrostatic-overlap_work", "renders")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PAGE = os.path.join(DOC, "force-electrostatic-overlap.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

# (name, how to find it, height in pixels); a range is (start marker, [end markers]), an id is "#id"
BLOCKS = [
    ("top", ("<main>", ['<dl class="scope"']), 2600),
    ("header", ('<dl class="scope"', ['<h2 class="dep"']), 1500),
    ("against", ('<h2 class="dep"', ['<h2 class="art-h" id="s1"']), 5200),
    ("fig1", "#fig1", 760),
    ("fig2", "#fig2", 700),
    ("fig3", "#fig3", 700),
    ("fig4", "#fig4", 700),
    ("fig5", "#fig5", 680),
    ("s2", ('<h2 class="art-h" id="s2"', ['<h2 class="art-h" id="s3"']), 3400),
    ("p3-4", "#p3-4", 9800),
    ("p3-5", "#p3-5", 4200),
    ("s4", ('<h2 class="art-h" id="s4"', ['<h2 class="art-h" id="s5"']), 5600),
    ("s5", ('<h2 class="art-h" id="s5"', ['<h2 class="art-h" id="s6"']), 4600),
    ("s7", ('<h2 class="art-h" id="s7"', ['<h3 id="p7-5"']), 6000),
    ("appxC", ('<h2 class="art-h" id="appxC"', ['<h3 id="appxC-LF-4"']), 2400),
]


def shot(html_path, png, w, h):
    url = "file:///" + html_path.replace("\\", "/").replace(" ", "%20")
    cmd = [EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--window-size=%d,%d" % (w, h),
           "--screenshot=" + png.replace("\\", "/"), url]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    print(os.path.basename(png), "exit", r.returncode, os.path.exists(png))


def themed(head, theme):
    m = re.search(r"<html\b[^>]*>", head)
    tag = re.sub(r'\sdata-theme="[^"]*"', "", m.group(0))
    tag = tag[:-1] + ' data-theme="%s">' % theme
    return head[:m.start()] + tag + head[m.end():]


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
    return page[a:min(stops)] if stops else None


def main():
    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        if old.endswith((".png", ".html")):
            os.remove(os.path.join(OUT, old))
    page = open(PAGE, encoding="utf-8").read()
    head = page[:page.index("<main>") + len("<main>")]
    tail = "\n</main></body></html>\n"
    for theme in ("light", "dark"):
        for name, how, hh in BLOCKS:
            body = block(page, how)
            if not body:
                print("no block", name)
                continue
            q = os.path.join(OUT, "%s_%s.html" % (theme, name))
            with open(q, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(themed(head, theme) + "\n" + body + tail)
            shot(q, os.path.join(OUT, "%s_%s.png" % (theme, name)), 900, hh)


if __name__ == "__main__":
    main()
