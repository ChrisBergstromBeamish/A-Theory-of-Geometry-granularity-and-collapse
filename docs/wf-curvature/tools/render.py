# render.py: screenshots of the page wf-curvature with headless Microsoft Edge, in light and in dark.
# Adapted from GR-Dec 3\doc3\tools\render.py; doc3 is not changed. For each block a small copy of the page is
# written (the head and the style, then the block alone); for the dark pass the root element gets
# data-theme="dark", which the style reads. Out: ..\renders\<theme>_<block>.png (and the .html copies).
# Run: python -I -B -X utf8 render.py
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
OUT = os.path.join(ART, "renders")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PAGE = os.path.join(ART, "wf-curvature.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

BLOCKS = [
    ("top", ("<main>", ['<h2 class="dep"']), 3000),
    ("against", ('<h2 class="dep" id="against"', ['<section id="s1">']), 3200),
    ("fig1", "#fig1", 760),
    ("fig4", "#fig4", 760),
    ("fig2", "#fig2", 800),
    ("fig3", "#fig3", 820),
    ("s2", "#s2", 1500),
    ("p3-1", "#p3-1", 1900),
    ("p3-2", "#p3-2", 2300),
    ("p3-3", "#p3-3", 2500),
    ("p3-4", "#p3-4", 2500),
    ("p3-5", "#p3-5", 2300),
    ("s4", "#s4", 4200),
    ("s5", "#s5", 2400),
    ("s7", "#s7", 6200),
    ("appxC", "#appxC", 3000),
]


def shot(html_path, png, w, h):
    url = "file:///" + html_path.replace("\\", "/").replace(" ", "%20")
    cmd = [EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--window-size=%d,%d" % (w, h),
           "--virtual-time-budget=2500", "--screenshot=" + png.replace("\\", "/"), url]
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
    stops = [s for s in (page.find(e, a + 1) for e in ends) if s > a]
    return page[a:min(stops)] if stops else None


def main():
    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        if old.endswith((".png", ".html")):
            os.remove(os.path.join(OUT, old))
    with open(PAGE, encoding="utf-8") as fh:
        page = fh.read()
    head = page[:page.index("<main>") + len("<main>")]
    tail = "\n</main></body></html>\n"
    only = set(sys.argv[1:])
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
            shot(q, os.path.join(OUT, "%s_%s.png" % (theme, name)), 1000, hh)


if __name__ == "__main__":
    main()
