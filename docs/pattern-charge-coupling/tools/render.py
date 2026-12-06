# render.py: screenshots of ..\pattern-charge-coupling.html with headless Microsoft Edge, in light and dark.
# Adapted on 6 December 2026 (BUILD of pattern-charge-coupling, wave 6) from
# theory_repo\docs\space-charge-coupling\tools\render.py (itself from doc3's); none is changed. For each block a
# small copy of the page is written (the head and the style block, then the block alone); for the dark pass the
# root element gets data-theme="dark", which the style reads.
# Out: ..\reviews\BUILD-pattern-charge-coupling_work\renders\<theme>_<block>.png (and the .html copies).
# Run: python -I -B -X utf8 render.py
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
OUT = os.path.join(DOC, "reviews", "BUILD-pattern-charge-coupling_work", "renders")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PAGE = os.path.join(DOC, "pattern-charge-coupling.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

BLOCKS = [
    ("top", ("<main>", ['<dl class="scope"']), 3600),
    ("against", ('<h2 class="dep"', ['<h2 class="art-h" id="s1"']), 3400),
    ("intro", ('<h2 class="art-h" id="s1"', ['<h3 id="p1-2"']), 2400),
    ("fig1", "#fig1", 560),
    ("fig2", "#fig2", 440),
    ("fig3", "#fig3", 560),
    ("fig4", "#fig4", 440),
    ("p3-4", "#p3-4", 1500),
    ("p3-7", "#p3-7", 1900),
    ("p3-9", "#p3-9", 2600),
    ("s5", ('<h2 class="art-h" id="s5"', ['<h2 class="art-h" id="s6"']), 2600),
    ("p7-6", ('<h3 id="p7-6"', ['<h3 id="p7-7"']), 5200),
    ("appxE", ('<h2 class="art-h" id="appxE"', ['<h3 id="appxE-2"']), 2400),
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
            shot(q, os.path.join(OUT, "%s_%s.png" % (theme, name)), 900, hh)


if __name__ == "__main__":
    main()
