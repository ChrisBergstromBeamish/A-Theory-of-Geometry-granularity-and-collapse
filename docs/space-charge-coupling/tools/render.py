# render.py: screenshots of ..\space-charge-coupling.html with headless Microsoft Edge, in light and dark.
# Adapted on 6 December 2026 (BUILD of space-charge-coupling, wave 3) from
# theory_repo\docs\force-electrostatic-overlap\tools\render.py (itself from GR-Dec 3\doc3\tools\render.py); neither
# is changed. For each block a small copy of the page is written (the head and the style block, then the block
# alone); for the dark pass the root element gets data-theme="dark", which the style reads.
# Out: ..\reviews\BUILD-space-charge-coupling_work\renders\<theme>_<block>.png (and the .html copies).
# Run: python -I -B -X utf8 render.py
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
OUT = os.path.join(DOC, "reviews", "BUILD-space-charge-coupling_work", "renders")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PAGE = os.path.join(DOC, "space-charge-coupling.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

BLOCKS = [
    ("top", ("<main>", ['<dl class="scope"']), 3000),
    ("against", ('<h2 class="dep"', ['<h2 class="art-h" id="s1"']), 3600),
    ("intro", ('<h2 class="art-h" id="s1"', ['<figure id="fig1">']), 1500),
    ("fig1", "#fig1", 620),
    ("fig2", "#fig2", 760),
    ("fig3", "#fig3", 600),
    ("fig4", "#fig4", 600),
    ("fig5", "#fig5", 620),
    ("p3-4", "#p3-4", 1300),
    ("p3-15", "#p3-15", 2600),
    ("s4", ('<h2 class="art-h" id="s4"', ['<h2 class="art-h" id="s5"']), 3200),
    ("s5", ('<h2 class="art-h" id="s5"', ['<h2 class="art-h" id="s6"']), 4600),
    ("p7-3", ('<h3 id="p7-3"', ['<h3 id="p7-4"']), 2400),
    ("appxD", ('<h2 class="art-h" id="appxD"', ['<div class="card" id="ld-profile_overlap"']), 1600),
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
