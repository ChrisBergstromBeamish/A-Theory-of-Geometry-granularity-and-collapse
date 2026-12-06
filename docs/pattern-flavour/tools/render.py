# render.py: screenshots of ..\pattern-flavour.html with headless Microsoft Edge, in light and in dark.
# Adapted from doc3\tools\render.py by way of space-flavour's render.py (6 December 2026, build wave 6);
# neither is changed. For each block a small copy of the page is written (the head and its style blocks,
# then the block alone); for the dark pass the root element gets data-theme="dark", which the style reads.
# Out: ..\reviews\BUILD-pattern-flavour_work\renders\<theme>_<block>.png
# Run: python -I -B -X utf8 render.py [block ...]
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
OUT = os.path.join(ART, "reviews", "BUILD-pattern-flavour_work", "renders")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PAGE = os.path.join(ART, "pattern-flavour.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

BLOCKS = [
    ("top", ("<main>", ['<div class="hdr4"']), 3000),
    ("against", ('<h2 class="dep" id="against"', ['<nav class="art-toc"']), 3600),
    ("earlier", "#earlier", 3400),
    ("figD", "#figD", 560),
    ("figB", "#figB", 520),
    ("figA", "#figA", 720),
    ("figC", "#figC", 560),
    ("p3-5", "#p3-5", 2400),
    ("p3-8", "#p3-8", 2600),
    ("s5", "#s5", 7600),
    ("s7-4", ('<h3 id="s7-4"', ['<h3 id="s7-5"']), 2600),
    ("appxD", "#appxD", 3000),
]


def shot(html_path, png, w, h):
    url = "file:///" + html_path.replace("\\", "/").replace(" ", "%20")
    cmd = [EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--window-size=%d,%d" % (w, h),
           "--virtual-time-budget=2000", "--screenshot=" + png.replace("\\", "/"), url]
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
    with open(PAGE, encoding="utf-8") as fh:
        page = fh.read()
    i = page.index("<main>") + len("<main>")
    head = page[:i]
    tail = "\n</main>\n</body>\n</html>\n"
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
