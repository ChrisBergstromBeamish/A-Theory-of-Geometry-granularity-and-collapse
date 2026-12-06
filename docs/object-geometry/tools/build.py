# build.py: joins ..\parts\ into ..\object-geometry.html and fills the placeholders of
# Picture 2 (its starting drawing, so that the page shows it with scripts off; the same formulas
# as the page's script) and Picture 5 (one tile per constant item, from constants_rows.json, which
# make_constants_rows.py writes from the Geometry's library file). Adapted from doc3\tools\build.py
# by way of geometry-where-when-what's build.py (6 December 2026): no Lean cards are generated here
# (Section 4 and Appendix C are written by the builder from the draft and the frozen definitions),
# and no stubs file is read.
# Run: python -I -B -X utf8 build.py
import html as H
import json
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "object-geometry.html")
ROWS = os.path.join(HERE, "constants_rows.json")
ORDER = ["p00_head.html", "p01_style.html", "p02a_style.html", "p02b_style.html", "p03_open.html",
         "p04_s1.html", "p05_s2.html", "p06_s3.html", "p07_s4.html", "p08_s5.html", "p09_s6.html",
         "p10_s7.html", "p11_appx.html", "p12_tail.html"]

# Picture 2: drawing constants only (pixels and the drawing's own profile); nothing on the page
# uses them as a result. The same numbers are in the page's script (p12_tail.html).
PX, PY, BX, BY, K, BAR, BASE, S0 = 90, 250, 420, 236, 0.9, 60, 250, 45

# Picture 5: words in the library's item texts that the page does not write in its own voice.
REWORD = [("power n in the count 𝓜/fⁿ", "power n in 𝓜/fⁿ"), ("far normalization", "normalization at infinite distance"),
          ("a moving frame's clocks", "a moving observer's clocks")]
TERMS = [("M³", "M³, space"), ("M¹", "M¹, time"), ("K_Q", "K_Q, charge"), ("K_S", "K_S, spin"),
         ("K_C", "K_C, colour"), ("K_F", "K_F, flavour"), ("K_I", "K_I, inertia"),
         ("K_G", "K_G, grav. coupling"), ("K_E", "K_E, charge coupling"),
         ("across the spaces", "across the spaces")]
CLS = {"FIXED": "tile-fixed", "FREE BY RESULT": "tile-free", "NOT FIXED": "tile-open"}


def p2_fills():
    t = S0 / 100.0
    qx, qy = PX + 0.82 * t * (BX - PX), PY + 0.82 * t * (BY - PY)
    w = -K * t * t
    fq, gam = math.exp(w), math.exp(-w)
    mx = (PX + qx) / 2
    cx = max(230.0, min(470.0, qx))
    g = gam
    return {
        "P2_QX": "%.1f" % qx, "P2_QY": "%.1f" % qy, "P2_QLX": "%.1f" % (qx + 6), "P2_QLY": "%.1f" % (qy + 22),
        "P2_PATH": "M%d %d Q %.1f %.1f %.1f %.1f" % (PX, PY, mx, min(PY, qy) - 40, qx, qy),
        "P2_PATH2": "M%d %d Q %.1f %.1f %.1f %.1f" % (PX, PY, mx, max(PY, qy) + 32, qx, qy),
        "P2_CQX": "%.1f" % cx, "P2_CQLX": "%.1f" % (cx - 32),
        "P2_TIE": "M90 154 L90 245 M%.1f 154 L%.1f %.1f" % (cx, qx, qy - 5),
        "P2_B2Y": "%.1f" % (BASE - BAR * fq), "P2_B2H": "%.1f" % (BAR * fq),
        "P2_B3Y": "%.1f" % (BASE - BAR * g), "P2_B3H": "%.1f" % (BAR * g),
    }


def p5_fills():
    with open(ROWS, encoding="utf-8") as fh:
        data = json.load(fh)
    rows, tally, total = data["rows"], data["tally"], data["total"]
    out, y0, dy, x0, step, side = [], 22, 30, 186, 30, 24
    for i, (term, label) in enumerate(TERMS):
        y = y0 + i * dy
        out.append('<text class="t-l" x="8" y="%d">%s</text>' % (y + 17, H.escape(label)))
        k = 0
        for r in rows:
            if r["term"] != term or r["state"] == "POINTER":
                continue
            item = r["item"]
            for a, b in REWORD:
                item = item.replace(a, b)
            tip = "%s · %s · %s" % (r["row"], item, r["state"])
            if r.get("applied"):
                tip += " (on file: %s; %s)" % (r["state_on_file"], r["applied"])
            out.append('<rect class="%s" x="%d" y="%d" width="%d" height="%d" rx="3"><title>%s</title></rect>'
                       % (CLS[r["state"]], x0 + k * step, y, side, side, H.escape(tip)))
            k += 1
        t = tally[term]
        out.append('<text class="t-s" x="%d" y="%d">%d · %d · %d · %d</text>'
                   % (x0 + 11 * step + 14, y + 17, t["items"], t["FIXED"], t["NOT FIXED"], t["FREE BY RESULT"]))
    ly = y0 + len(TERMS) * dy + 16
    out.append('<text class="t-s" x="%d" y="%d">items · fixed · not fixed · free</text>' % (x0 + 11 * step + 14, y0 - 6))
    out.append('<rect class="tile-fixed" x="8" y="%d" width="18" height="18" rx="3"/><text class="t-s" x="32" y="%d">FIXED</text>' % (ly, ly + 14))
    out.append('<rect class="tile-free" x="110" y="%d" width="18" height="18" rx="3"/><text class="t-s" x="134" y="%d">FREE BY RESULT</text>' % (ly, ly + 14))
    out.append('<rect class="tile-open" x="262" y="%d" width="18" height="18" rx="3"/><text class="t-s" x="286" y="%d">NOT FIXED (its deciding observation: 3.10, or the space document)</text>' % (ly, ly + 14))
    height = ly + 34
    tot = "%d items · %d FIXED · %d NOT FIXED · %d FREE BY RESULT" % (
        total["items"], total["FIXED"], total["NOT FIXED"], total["FREE BY RESULT"])
    return {"P5_TILES": "\n".join(out), "P5_H": "%d" % height, "P5_TOTAL": tot}


def main():
    page = []
    for name in ORDER:
        with open(os.path.join(PARTS, name), encoding="utf-8") as fh:
            page.append(fh.read())
    html = "".join(page)
    fills = p2_fills()
    fills.update(p5_fills())
    for k, v in fills.items():
        html = html.replace("{{%s}}" % k, v)
    left = re.findall(r"\{\{[A-Z0-9_:]+\}\}", html)
    if left:
        raise SystemExit("placeholders left: %s" % sorted(set(left)))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html)
    print("wrote", OUT, len(html), "characters")


if __name__ == "__main__":
    main()
