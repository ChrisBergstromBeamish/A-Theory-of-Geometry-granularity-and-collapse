# render.py: screenshots of space-gravitational-coupling.html with headless Microsoft Edge, in light and in dark.
# Adapted on 6 December 2026 from docs\force-gravity-overlap\tools\render.py (itself from GR-Dec 3\doc3\tools);
# neither is changed. For each block a small copy of the page is written (the head and the style, then the
# block alone, then the page's script, so that the carried pictures draw); for the dark pass the root element
# gets data-theme="dark", which the style reads.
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
PAGE = os.path.join(ART, "space-gravitational-coupling.html")
sys.path.insert(0, HERE)
from pagetext import element_by_id  # noqa: E402

# (name, how to find it, height in pixels); a range is (start marker, [end markers]), an id is "#id"
BLOCKS = [
    ("top", ("<main>", ['<h2 id="against"']), 3400),
    ("against", ('<h2 id="against"', ['<section id="s1">']), 3600),
    ("s1", "#s1", 6200),
    # the carried pictures draw from one script that needs all three: they are looked at inside "s1"
    ("fig1", "#fig1", 620),
    ("s2", "#s2", 2400),
    ("p3-1", "#p3-1", 1500),
    ("p3-4", "#p3-4", 1500),
    ("p3-5", "#p3-5", 1500),
    ("p3-10", "#p3-10", 2400),
    ("p3-12", "#p3-12", 1500),
    ("s4", "#s4", 5200),
    ("s5", "#s5", 7000),
    ("s6", "#s6", 2600),
    ("s7", "#s7", 9000),
    ("figB", "#figB", 560),
    ("figC", "#figC", 540),
    ("appxA", "#appxA", 2000),
    ("appxC", "#appxC", 3000),
]


def shot(html_path, png, w, h):
    url = "file:///" + html_path.replace("\\", "/").replace(" ", "%20")
    cmd = [EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--window-size=%d,%d" % (w, h),
           "--virtual-time-budget=3000", "--screenshot=" + png.replace("\\", "/"), url]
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
    if not stops:
        return None
    return page[a:min(stops)]


def main_page():
    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        if old.endswith((".png", ".html")):
            os.remove(os.path.join(OUT, old))
    with open(PAGE, encoding="utf-8") as fh:
        page = fh.read()
    head = page[:page.index("<main>") + len("<main>")]
    scripts = "\n".join(re.findall(r"<script\b.*?</script>", page, flags=re.S))
    for theme in ("light", "dark"):
        for name, how, hh in BLOCKS:
            body = block(page, how)
            if not body:
                print("no block", name)
                continue
            q = os.path.join(OUT, "%s_%s.html" % (theme, name))
            with open(q, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(themed(head, theme) + "\n" + body + "\n</main>\n" + scripts + "\n</body></html>\n")
            shot(q, os.path.join(OUT, "%s_%s.png" % (theme, name)), 1100, hh)


if __name__ == "__main__":
    main_page()
