# render.py: screenshots of hk-gaps.html with headless Microsoft Edge, in light and in dark. Adapted by BUILD-hk-gaps
# (build wave 8, 6 December 2026) from TR\docs\particle-photon\tools\render.py; that file is not changed. For each block
# a small copy of the page is written (the head and the style, then the block alone, with every <details> opened);
# for the dark pass the root element gets data-theme="dark", which the style reads.
# Out: ..\reviews\BUILD-hk-gaps_work\renders\<theme>_<block>.png (and the small .html copies beside them).
# Run: python -I -B -X utf8 render.py
import os
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
OUT = os.path.join(ART, "reviews", "BUILD-hk-gaps_work", "renders")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PAGE = os.path.join(ART, "hk-gaps.html")

# (name, start marker, end marker, height)
BLOCKS = [
    ("top", "<main>", '<nav id="contents">', 2300),
    ("fig1", '<figure id="fig1">', "</figure>", 520),
    ("fig2", '<figure id="fig2">', "</figure>", 460),
    ("fig3", '<figure id="fig3">', "</figure>", 420),
    ("s2", '<section id="s2">', "</section>", 3600),
    ("s5", '<section id="s5">', "</section>", 1500),
    ("s7-1", '<h3 id="s7-1">', '<h3 id="s7-3">', 2400),
    ("s7-4", '<h3 id="s7-4">', '<h3 id="s7-6">', 2600),
    ("x1", '<h3 id="x1">', '<h3 id="x2">', 6000),
    ("x2-first", '<details class="grp" id="grp-OVERLAP">', '<div class="gr" id="reg-R004">', 2600),
    ("x4-first", '<h4 id="x4-C">', '<h4 id="x4-G">', 2400),
    ("x5-first", '<h3 id="x5">', '<div class="gr" id="cq-3">', 1300),
    ("x6", '<h3 id="x6">', '<h3 id="x7">', 3200),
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


def main():
    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        if old.endswith((".png", ".html")):
            os.remove(os.path.join(OUT, old))
    with open(PAGE, encoding="utf-8") as fh:
        page = fh.read()
    head = page[:page.index("<main>") + len("<main>")]
    tail = "\n</main></body></html>\n"
    for theme in ("light", "dark"):
        for name, start, end, hh in BLOCKS:
            a = page.find(start)
            if a < 0:
                print("no block", name)
                continue
            if start == "<main>":
                a += len("<main>")
            b = page.find(end, a + 1)
            if b < 0:
                print("no end", name)
                continue
            if end == "</figure>":
                b += len(end)
            body = page[a:b].replace('<details class="grp"', '<details open class="grp"')
            q = os.path.join(OUT, "%s_%s.html" % (theme, name))
            with open(q, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(themed(head, theme) + "\n" + body + tail)
            shot(q, os.path.join(OUT, "%s_%s.png" % (theme, name)), 1000, hh)


if __name__ == "__main__":
    main()
