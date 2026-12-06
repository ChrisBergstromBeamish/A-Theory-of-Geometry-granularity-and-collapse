# build.py: joins ..\parts\ into ..\particle-standing-waves.html and fills the placeholders of the
# two pictures: Picture 1 (the restrictions, the three events on the history and the 21 dials at
# their starting angles, so that the page shows them with scripts off; the page's script turns the
# same hands) and Picture 2 (the 31 tiles). Adapted from geometry-where-when-what\tools\build.py,
# itself from doc3\tools\build.py (6 December 2026). Every number here is a drawing constant
# (pixels, radians); nothing on the page uses one as a result.
# Run: python -I -B -X utf8 build.py
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "particle-standing-waves.html")
ORDER = ["p00_head.html", "p01_style.html", "p02a_style.html", "p02b_style.html", "p03_open.html",
         "p04_s1.html", "p05_s2.html", "p06_s3.html", "p07_s4.html", "p08_s5.html", "p09_s6.html",
         "p10_s7.html", "p11_appx.html", "p12_tail.html"]

# Picture 1: the history is the path of p04_s1.html, two cubic pieces (the second's first control
# point is the reflection of the first's second control point, as "S" draws it).
SEG = [((110, 360), (210, 330), (300, 362), (380, 340)),
       ((380, 340), (460, 318), (560, 300), (660, 312))]
EVENT_X = [140, 370, 600]
EVENT_NAME = ["earlier", "now", "later"]
COL_DX = 45          # each column stands this far to the right of its event
DIAL_Y = [36 + 34 * k for k in range(7)]
DIAL_R = 12
HAND = 9.5
THETA0 = [math.pi / 2 + 0.7 * k for k in range(7)]
SHIFT = [0.0, 0.9, 1.8]


def bez(seg, t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = seg
    u = 1 - t
    return (u ** 3 * x0 + 3 * u * u * t * x1 + 3 * u * t * t * x2 + t ** 3 * x3,
            u ** 3 * y0 + 3 * u * u * t * y1 + 3 * u * t * t * y2 + t ** 3 * y3)


def point_at_x(x):
    best = None
    for seg in SEG:
        for i in range(2001):
            p = bez(seg, i / 2000)
            if best is None or abs(p[0] - x) < abs(best[0] - x):
                best = p
    return best


def picture1():
    rho, events, dials = [], [], []
    for c, ex in enumerate(EVENT_X):
        px, py = point_at_x(ex)
        cx = ex + COL_DX
        # one dashed line from the event to the foot of a spine beside the column, the spine, and
        # one short branch from the spine to each space: the restriction rho_a to each space
        sx, foot = cx - 2.4 * DIAL_R, DIAL_Y[-1] + DIAL_R + 6
        rho.append('<path class="rho" d="M%.1f %.1f L%.1f %d L%.1f %d"/>' % (px, py, sx, foot, sx, DIAL_Y[0]))
        for k, cy in enumerate(DIAL_Y):
            rho.append('<path class="rho" d="M%.1f %d L%d %d"/>' % (sx, cy, cx - DIAL_R, cy))
        if c == 1:
            rho.append('<text class="t-s" x="%.1f" y="%d" text-anchor="end">ρ_a</text>' % (sx - 4, DIAL_Y[3] + 4))
        events.append('<circle class="node" cx="%.1f" cy="%.1f" r="5"/>' % (px, py))
        events.append('<text class="t-s" x="%.1f" y="%.1f" text-anchor="middle">%s</text>'
                      % (px, py + 20, EVENT_NAME[c]))
        for k, cy in enumerate(DIAL_Y):
            th = THETA0[k] + SHIFT[c]
            x2, y2 = cx + HAND * math.cos(th), cy - HAND * math.sin(th)
            dials.append('<circle class="sp" cx="%d" cy="%d" r="%d"/>' % (cx, cy, DIAL_R))
            dials.append('<line class="ph" id="h%d%d" x1="%d" y1="%d" x2="%.2f" y2="%.2f"/>'
                         % (c, k, cx, cy, x2, y2))
    return {"P1_RHO": "\n".join(rho), "P1_EVENTS": "\n".join(events), "P1_DIALS": "\n".join(dials)}


# Picture 2: the 31 rows of the index's list (the published Attributes page, section 3), by name,
# and the groups (ATTRIBUTES_BY_SPACE section 3 for the 23; the other eight by subtraction).
ROWS = {
    1: "Rest energy and inertia", 2: "The response to gravity",
    3: "Electric charge, its sign and the electric response", 4: "Whole charges of hadrons, and no free thirds",
    5: "Spin, its projection and its rotation sign", 6: "The magnetic moments of the electron and the muon",
    7: "The magnetic moments of the proton and the neutron", 8: "A permanent electric dipole tied to spin",
    9: "Exchange and exclusion of identical particles", 10: "Shells, the periodic table, stability and hardness",
    11: "White dwarfs and neutron stars", 12: "Lasers and Bose-Einstein condensation",
    13: "Parity violation in beta decay", 14: "The handedness of neutrinos",
    15: "Charged weak channels and the W", 16: "Neutral currents and the Z",
    17: "An event and its mirror-reversed partner", 18: "Flavour mixing and neutrino oscillations",
    19: "Baryon number", 20: "Lepton number, total and by flavour", 21: "The Higgs",
    22: "Lifetimes, widths and stability", 23: "Isospin multiplets", 24: "Intrinsic parity and C-parity",
    25: "Colour and resolved hadronic structure", 26: "Ferromagnetism and the Einstein-de Haas ratio",
    27: "Paramagnetism and diamagnetism", 28: "Superconductivity", 29: "Superfluid helium-4 and helium-3",
    30: "Light: polarization, propagation and neutral response", 31: "Size, higher moments and correlations",
}
GROUPS = [
    ("One space at a time (the eight outside the 23)", [1, 2, 3, 4, 5, 18, 25, 26], 40, 140, ""),
    ("An overlap of spaces", [6, 7, 8, 13, 17], 430, 140, ""),
    ("Existing readings taken together", [10, 11, 14, 15, 16, 27, 31], 40, 230, ""),
    ("A joint wave: waits on 3.3 (X-g) and 3.1 (viii)", [9, 12, 29], 430, 230, "wait"),
    ("The collapse", [22], 40, 320, ""),
    ("M3,1 itself: R_W's first component", [30], 200, 320, "m31"),
    ("A preparation", [21], 430, 320, ""),
    ("Room, constraints, or nothing printed", [19, 20, 23, 24, 28], 40, 410, ""),
]
TW, TH, GAP = 36, 30, 6


def picture2():
    out = []
    seen = []
    for label, rows, x0, y0, kind in GROUPS:
        out.append('<text class="grp" x="%d" y="%d">%s</text>' % (x0, y0 - 10, label))
        for i, r in enumerate(rows):
            x = x0 + i * (TW + GAP)
            cls = "tile" + ((" " + kind) if kind else "")
            out.append('<g><title>Row %d: %s</title><rect class="%s" x="%d" y="%d" width="%d" height="%d" rx="5"/>'
                       '<text class="tn" x="%d" y="%d" text-anchor="middle">%d</text></g>'
                       % (r, ROWS[r], cls, x, y0, TW, TH, x + TW // 2, y0 + 20, r))
            seen.append(r)
    if sorted(seen) != list(range(1, 32)):
        raise SystemExit("Picture 2 does not hold each of the 31 rows once: %s" % sorted(seen))
    out.append('<text class="t-s" x="40" y="480">dashed: waits on the restriction a named whole realizes · shaded green: read on M3,1 itself</text>')
    return {"P2_TILES": "\n".join(out)}


def main():
    page = []
    for name in ORDER:
        with open(os.path.join(PARTS, name), encoding="utf-8") as fh:
            page.append(fh.read())
    html = "".join(page)
    fills = {}
    fills.update(picture1())
    fills.update(picture2())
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
