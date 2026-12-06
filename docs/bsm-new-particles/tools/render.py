# render.py: screenshots of ..\bsm-new-particles.html with headless Microsoft Edge, in light
# and in dark. Adapted (6 December 2026, build wave 8) from pattern-overview\tools\render.py, itself
# from build-particle-overview's, particle-standing-waves', geometry-where-when-what's and doc3's; none of
# them is changed. This page has no script, so the tail starts at </main>.
# For each block a small copy of the page is written (the head and its style blocks, then the block
# alone); for the dark pass the root element gets data-theme="dark", which the style part reads.
# Out: ..\reviews\BUILD-bsm-new-particles_work\renders\<theme>_<block>.png
# Run: python -I -B -X utf8 render.py
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
OUT = os.path.join(ART, "reviews", "BUILD-bsm-new-particles_work", "renders")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PAGE = os.path.join(ART, "bsm-new-particles.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

BLOCKS_ALL = [
    ("top", ("<main>", ['<h2 class="dep" id="against"']), 3200),
    ("against", ('<h2 class="dep" id="against"', ['<nav class="art-toc"']), 3000),
    ("figA", "#figA", 700),
    ("figB", "#figB", 480),
    ("figC", "#figC", 500),
    ("figD", "#figD", 640),
    ("p3-3", "#p3-3", 1500),
    ("p3-7", "#p3-7", 1500),
    ("s5", "#s5", 5200),
    ("appxC", "#appxC", 2000),
]
BLOCKS = [b for b in BLOCKS_ALL if len(__import__("sys").argv) < 2 or b[0] in __import__("sys").argv[1:]]


def shot(html_path, png, w, h):
    url = "file:///" + html_path.replace("\\", "/").replace(" ", "%20")
    cmd = [EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--window-size=%d,%d" % (w, h),
           "--virtual-time-budget=2000", "--screenshot=" + png.replace("\\", "/"), url]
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
    i = page.index("<main>") + len("<main>")
    j = page.index("</main>") + len("</main>")
    return page[:i], "\n</main>" + page[j:]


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
    lt = page.rfind("<", a, b + 1)
    if lt > a and ">" not in page[lt:b]:
        b = lt
    return page[a:b]


def main():
    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        if old.endswith((".png", ".html")) and any(old.endswith("_%s.png" % b[0]) or old.endswith("_%s.html" % b[0]) for b in BLOCKS):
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
            shot(q, os.path.join(OUT, "%s_%s.png" % (theme, name)), 1000, hh)


if __name__ == "__main__":
    main()
