# render.py: screenshots of the page of `object-granularity` with headless Microsoft Edge, in light and in dark.
# Adapted from GR-Dec 3\doc3\tools\render.py: for each block a small copy of the page is written (the head and
# the style, then the block alone); for the dark pass the root element gets data-theme="dark", which the style
# reads. The blocks: the top (the title, the claim, the header), the block on established physics, the four
# figures, the blocks 3.1 to 3.6, Section 4, Section 5 and the start of Appendix C.
# Out: ..\reviews\BUILD-object-granularity_work\renders\<theme>_<block>.png (and the small .html copies beside them).
# Run: python -I -B -X utf8 render.py
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
OUT = os.path.join(DOC, "reviews", "BUILD-object-granularity_work", "renders")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PAGE = os.path.join(DOC, "object-granularity.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

BLOCKS = [
    ("top", ("<main>", ['<h2 class="dep"']), 5200),
    ("against", ('<h2 class="dep" id="against"', ['<nav class="art-toc"']), 3600),
    ("fig1", "#fig1", 520),
    ("fig2", "#fig2", 560),
    ("fig3", "#fig3", 600),
    ("p3-2", "#p3-2", 3200),
    ("p3-4", "#p3-4", 4600),
    ("p3-5", "#p3-5", 6400),
    ("p3-8", "#p3-8", 4200),
    ("s4", ('<h2 class="art-h" id="s4"', ['<h2 class="art-h" id="s5"']), 5200),
    ("s5", ('<h2 class="art-h" id="s5"', ['<h2 class="art-h" id="s6"']), 5200),
    ("s7", ('<h2 class="art-h" id="s7"', ['<h2 class="art-h" id="appxA"']), 6000),
    ("appxC", ('<h2 class="art-h" id="appxC"', ['<footer']), 3000),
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
    # "render.py fig3 p3-3" shoots only the blocks named; with no names, every block (the old shots removed first)
    only = set(sys.argv[1:])
    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        if old.endswith((".png", ".html")) and (not only or old.split("_", 1)[1].rsplit(".", 1)[0] in only):
            os.remove(os.path.join(OUT, old))
    with open(PAGE, encoding="utf-8") as fh:
        page = fh.read()
    head = page[:page.index("<main>") + len("<main>")]
    tail = "\n</main></body></html>\n"
    for theme in ("light", "dark"):
        for name, how, hh in BLOCKS:
            if only and name not in only:
                continue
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
