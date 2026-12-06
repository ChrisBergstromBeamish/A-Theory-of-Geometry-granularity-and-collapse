# render.py: screenshots of ..\unit-electric-charge.html with headless Microsoft Edge, in light and dark.
# Written on 6 December 2026 (BUILD wave 4, unit-electric-charge), adapted from docs\space-charge\tools\render.py
# (itself from docs\force-electrostatic-overlap\tools\render.py); neither is changed.
# For each block a small copy of the page is written (the head and the style blocks, the block, then the page's
# scripts, so that the animated figure is drawn); for the dark pass the root element gets data-theme="dark".
# Out: ..\reviews\BUILD-unit-electric-charge_work\renders\<theme>_<block>.png (and the .html copies).
# Run: python -I -B -X utf8 render.py
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
OUT = os.path.join(DOC, "reviews", "BUILD-unit-electric-charge_work", "renders")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PAGE = os.path.join(DOC, "unit-electric-charge.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

# (name, how to find it, height in pixels); a range is (start marker, [end markers]), an id is "#id"
BLOCKS = [
    ("top", ("<main>", ['<dl class="scope"']), 2300),
    ("header", ('<dl class="scope"', ['<h2 class="dep"']), 1500),
    ("against", ('<h2 class="dep"', ['<section id="s1">']), 2600),
    ("s1", ('<section id="s1">', ['<figure class="art-fig" id="figP1">']), 2200),
    ("figP1", "#figP1", 560),
    ("figP2", "#figP2", 600),
    ("figP3", "#figP3", 600),
    ("figP4", "#figP4", 560),
    ("p3-4", "#p3-4", 1900),
    ("s5", ('<section id="s5">', ['<section id="s6">']), 2600),
    ("p7-8", ('<h3 id="p7-8">', ['<h3 id="p7-9">']), 3000),
    ("appxC", ('<h2 class="art-h" id="appxC">', ['<h3 id="appxC-2">']), 2600),
]


def shot(html_path, png, w, h):
    url = "file:///" + html_path.replace("\\", "/").replace(" ", "%20")
    cmd = [EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=2500",
           "--window-size=%d,%d" % (w, h), "--screenshot=" + png.replace("\\", "/"), url]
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
    scripts = "\n".join(re.findall(r"<script>.*?</script>", page, flags=re.S))
    tail = "\n</main>\n" + scripts + "\n</body></html>\n"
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
