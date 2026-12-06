# render.py: screenshots of pattern-gravitational-coupling.html with headless Microsoft Edge, in light and in dark.
# Adapted on 6 December 2026 (BUILD-pattern-gravitational-coupling) from docs\space-gravitational-coupling\
# tools\render.py; that file is not changed. For each block a small copy of the page is written (the head and
# the style, then the block alone); for the dark pass the root element gets data-theme="dark", which the
# style reads. The page has no script.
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
PAGE = os.path.join(ART, "pattern-gravitational-coupling.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

BLOCKS = [
    ("top", ("<main>", ['<h2 id="against"']), 4200),
    ("against", ('<h2 id="against"', ['<section id="s1">']), 3000),
    ("s1", "#s1", 5600),
    ("figA", "#figA", 520),
    ("figB", "#figB", 420),
    ("figC", "#figC", 480),
    ("s2", "#s2", 5200),
    ("p3-1", "#p3-1", 1300),
    ("p3-3", "#p3-3", 2600),
    ("p3-4", "#p3-4", 6200),
    ("p3-8", "#p3-8", 3200),
    ("s4", "#s4", 3600),
    ("s5", "#s5", 7200),
    ("s6", "#s6", 2400),
    ("s7", "#s7", 9000),
    ("appxA", "#appxA", 2200),
    ("appxE", "#appxE", 9000),
]


def shot(html_path, png, w, h):
    url = "file:///" + html_path.replace("\\", "/").replace(" ", "%20")
    cmd = [EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--window-size=%d,%d" % (w, h),
           "--virtual-time-budget=3000", "--screenshot=" + png.replace("\\", "/"), url]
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


def main_page():
    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        if old.endswith((".png", ".html")):
            os.remove(os.path.join(OUT, old))
    with open(PAGE, encoding="utf-8") as fh:
        page = fh.read()
    head = page[:page.index("<main>") + len("<main>")]
    for theme in ("light", "dark"):
        for name, how, hh in BLOCKS:
            body = block(page, how)
            if not body:
                print("no block", name)
                continue
            q = os.path.join(OUT, "%s_%s.html" % (theme, name))
            with open(q, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(themed(head, theme) + "\n" + body + "\n</main>\n</body></html>\n")
            shot(q, os.path.join(OUT, "%s_%s.png" % (theme, name)), 1100, hh)


if __name__ == "__main__":
    main_page()
