# build.py: joins ..\parts\ into ..\geometry-where-when-what.html and fills the placeholders of
# Picture 4 (the drawing of two bumps at its starting position, so that the page shows it with
# scripts off; the same formulas as the page's script). Adapted from doc3\tools\build.py
# (6 December 2026): no Lean cards are generated here (Section 4 and Appendix C are written by
# the builder from plan\FROZEN.json and the working copies they name), and no stubs file is read.
# Run: python -I -B -X utf8 build.py
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "geometry-where-when-what.html")
ORDER = ["p00_head.html", "p01_style.html", "p02a_style.html", "p02b_style.html", "p03_open.html",
         "p04_s1.html", "p05_s2.html", "p06_s3.html", "p07_s4.html", "p08_s5.html", "p09_s6.html",
         "p10_s7.html", "p11_appx.html", "p12_tail.html"]

# Picture 4: drawing constants only (pixels); nothing on the page uses them as a result.
A0, SIG, H, Y0, BH, PAIR, D0 = 200, 34, 120, 210, 150, 0.7, 100


def bump(c):
    pts = []
    for i in range(121):
        x = 30 + i * 470 / 120
        y = Y0 - H * math.exp(-(x - c) ** 2 / (2 * SIG * SIG))
        pts.append("%.1f %.1f" % (x, y))
    return "M" + " L".join(pts)


def prod(c1, c2):
    d = "M30 %d" % Y0
    for i in range(121):
        x = 30 + i * 470 / 120
        y = Y0 - H * math.exp(-(x - c1) ** 2 / (2 * SIG * SIG)) * math.exp(-(x - c2) ** 2 / (2 * SIG * SIG))
        d += " L%.1f %.1f" % (x, y)
    return d + " L500 %d Z" % Y0


def fills():
    f = math.exp(-D0 * D0 / (4 * SIG * SIG))
    return {
        "P3_A": bump(A0), "P3_B": bump(A0 + D0), "P3_PROD": prod(A0, A0 + D0),
        "P3_LAX": "%d" % A0, "P3_LBX": "%d" % (A0 + D0),
        "P3_B1Y": "%.1f" % (210 - BH * f), "P3_B1H": "%.1f" % (BH * f),
        "P3_B2Y": "%.1f" % (210 - BH * PAIR), "P3_B2H": "%.1f" % (BH * PAIR),
        "P3_B3Y": "%.1f" % (210 - BH * f * PAIR), "P3_B3H": "%.1f" % (BH * f * PAIR),
        "P3_XA": "%d" % A0, "P3_SIG": "%d" % SIG, "P3_H": "%d" % H, "P3_Y0": "%d" % Y0,
        "P3_BH": "%d" % BH, "P3_PAIR": repr(PAIR),
    }


def main():
    page = []
    for name in ORDER:
        with open(os.path.join(PARTS, name), encoding="utf-8") as fh:
            page.append(fh.read())
    html = "".join(page)
    for k, v in fills().items():
        html = html.replace("{{%s}}" % k, v)
    left = re.findall(r"\{\{[A-Z0-9_:]+\}\}", html)
    if left:
        raise SystemExit("placeholders left: %s" % sorted(set(left)))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html)
    print("wrote", OUT, len(html), "characters")


if __name__ == "__main__":
    main()
