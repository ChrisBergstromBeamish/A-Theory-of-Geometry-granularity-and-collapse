# render.py: screenshots of ..\space-charge.html with headless Microsoft Edge, in light and dark.
# Written on 6 December 2026 (BUILD wave 3, space-charge), adapted from
# docs\force-electrostatic-overlap\tools\render.py; that file is not changed.
# For each block a small copy of the page is written (the head and the style blocks, the block, then the page's
# scripts, so that the drawn figures are drawn); for the dark pass the root element gets data-theme="dark".
# Out: ..\reviews\BUILD-space-charge_work\renders\<theme>_<block>.png (and the .html copies).
# Run: python -I -B -X utf8 render.py
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
OUT = os.path.join(DOC, "reviews", "BUILD-space-charge_work", "renders")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PAGE = os.path.join(DOC, "space-charge.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

# (name, how to find it, height in pixels); a range is (start marker, [end markers]), an id is "#id"
BLOCKS = [
    ("top", ("<main>", ['<dl class="scope"']), 2300),
    ("header", ('<dl class="scope"', ['<h2 class="dep"']), 1500),
    ("against", ('<h2 class="dep"', ['<section id="s1">']), 2000),
    ("s1a", ('<section id="s1">', ['<h2><span class="n">3</span>']), 2600),
    ("s1b", ('<h2><span class="n">3</span>', ['<div class="box" id="s1-note">']), 2400),
    ("figA", "#figA", 760),
    ("figB", "#figB", 820),
    ("p3-6", "#p3-6", 1500),
    ("p3-11", "#p3-11", 2600),
    ("s5", ('<section id="s5">', ['<section id="s6">']), 3600),
    ("p7-4", ('<h3 id="p7-4">', ['<h3 id="p7-5">']), 3600),
    ("appxC", ('<h2 class="art-h" id="appxC">', ['<h3 id="appxC-root">']), 2600),
    ("appxD", ('<h2 class="art-h" id="appxD">', ['<footer id="foot">']), 4200),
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
