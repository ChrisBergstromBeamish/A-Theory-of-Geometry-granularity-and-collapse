# build.py: joins ..\parts\ into ..\bsm-pattern.html and draws Pictures A to D.
# Adapted 6 December 2026 (build wave 8) from pattern-overview\tools\build.py (itself from
# build-particle-overview's and doc3's); none of them is changed.
# Data, each copied or read, never computed as a result:
#   - the family tallies (CensusEd3/Coverage.lean, family_*) and the bases by family (the census's
#     report, particle-patterns\README.md, "ADMITTED by basis and family", edition 3): copied as data;
#     the build checks that they add up (3,134 / 0 / 5,014 of 8,148; each family's bases to its tally);
#   - the hadron roster: read from the public Patterns/Finite/Roster.lean at its release tag (git show
#     in the local clone); the build checks it against the read-backs roster_size (41 names, 27 groups),
#     classified_residual (2Q = the sum on every name), roster_distinct (33 distinct vectors) and
#     shear_roster (15 names moved, 14 distinct vectors, every sum kept);
#   - Picture C's bars: card c2's own formula at the thirds (whole_charge_range, a substitution of
#     u = 2/3, d = -1/3), for p + q <= 5 at whole B; the build checks the statement the page cites
#     from the check of the draft (K7a, K7b): no whole of at most four parts beyond 2 in size, and
#     size 3 at whole B first at (4, 1) and (1, 4).
# Every other number in a drawing is a drawing constant (pixels).
# Run: python -I -B -X utf8 build.py
import os
import re
import subprocess
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "bsm-pattern.html")
ORDER = ["p00_head.html", "p01_style.html", "p02a_style.html", "p02b_style.html", "p03_open.html",
         "p04_s1.html", "p05_s2.html", "p06_s3.html", "p07_s4.html", "p08_s5.html", "p09_s6.html",
         "p10_s7.html", "p11_appx.html", "p12_tail.html"]
CLONE = r"SITES\particle-reconstruction-lean-proofs"
TAG, ROSTER_PATH = "v1.2.0", "Patterns/Finite/Roster.lean"

# (family, rows, ADMITTED, NO-READING): edition 3 read-backs (the same in editions 1 and 2).
FAMILIES = [("light meson", 234, 662, 976), ("heavy meson", 166, 470, 692),
            ("baryon", 708, 1864, 3092), ("exotic or candidate", 56, 138, 254)]
# Bases of the ADMITTED cells by family, edition 3: own tag, named premise, attribution, assignment, no test.
BASES = [("observation on the row's own tag", "b-obs"), ("observation through a named premise", "b-nam"),
         ("attribution", "b-att"), ("assignment of the listing", "b-asg"), ("no test", "b-nt")]
BY_FAMILY = {"light meson": (92, 62, 138, 370, 0), "heavy meson": (112, 69, 83, 206, 0),
             "baryon": (143, 88, 479, 1150, 4), "exotic or candidate": (44, 23, 56, 15, 0)}
NAMES = {"Lambda0": "Λ⁰", "Sigma+": "Σ⁺", "Sigma0": "Σ⁰", "Sigma-": "Σ⁻", "Xi0": "Ξ⁰", "Xi-": "Ξ⁻",
         "Omega-": "Ω⁻", "Xi_c0": "Ξc⁰", "Omega_c0": "Ωc⁰", "K+": "K⁺", "K0": "K⁰", "K-": "K⁻",
         "K0bar": "K̄⁰", "Ds+": "Ds⁺", "Bs0": "Bs⁰"}


def fmt(n):
    return "{:,}".format(n)


def roster():
    src = subprocess.run(["git", "-C", CLONE, "show", "%s:%s" % (TAG, ROSTER_PATH)],
                         capture_output=True).stdout.decode("utf-8")
    block = src[src.index("def roster : List Entry := ["):]
    block = block[:block.index("\n]")]
    rows = []
    for m in re.finditer(r'⟨"([^"]+)", (-?\d+), \[([^\]]*)\], (\d+)⟩', block):
        rows.append((m.group(1), int(m.group(2)), [int(x) for x in m.group(3).split(",")], int(m.group(4))))
    return rows


def shear(r):
    a, b, c, d, e = r
    return [a, b + 2 * c, c, d - 2 * c, e]


def c2_bars(limit=5):
    u, d = Fr(2, 3), Fr(-1, 3)
    out = []
    for n in range(0, limit + 1):
        for p in range(0, n + 1):
            q = n - p
            if (p - q) % 3:
                continue
            lo = p * d - q * u
            out.append((p, q, Fr(p - q, 3), lo, lo + p + q))
    return out


def selfcheck(rows):
    adm = sum(f[2] for f in FAMILIES)
    nr = sum(f[3] for f in FAMILIES)
    assert sum(f[1] for f in FAMILIES) == 1164
    assert (adm, nr, adm + nr) == (3134, 5014, 8148)
    for name, n, a, z in FAMILIES:
        assert a + z == 7 * n, name
        assert sum(BY_FAMILY[name]) == a, name
    tot = [sum(BY_FAMILY[f][k] for f in BY_FAMILY) for k in range(5)]
    assert tot == [391, 242, 756, 1741, 4], tot
    assert len(rows) == 41 and len(set(r[3] for r in rows)) == 27
    assert all(2 * q == sum(r) for _, q, r, _ in rows)
    assert len(set(tuple(r) for _, _, r, _ in rows)) == 33
    moved = [x for x in rows if shear(x[2]) != x[2]]
    assert len(moved) == 15 and len(set(tuple(x[2]) for x in moved)) == 14
    assert all(sum(shear(x[2])) == sum(x[2]) for x in rows)
    # c2 at the thirds, every (p, q) with p + q <= 5 (all B): K7a and K7b of the check.
    u, d = Fr(2, 3), Fr(-1, 3)
    for n in range(0, 6):
        for p in range(0, n + 1):
            q = n - p
            lo = p * d - q * u
            hi = lo + p + q
            if n <= 4:
                assert max(abs(lo), abs(hi)) < 3, (p, q)
            whole = (p - q) % 3 == 0
            if n == 5 and whole:
                assert max(abs(lo), abs(hi)) == 3, (p, q)
    return moved


def figA():
    o = []
    x0, w, y0, h, gap = 220, 400, 30, 26, 20
    big = max(7 * f[1] for f in FAMILIES)
    o.append('<text class="t-s" x="%d" y="18">each bar: the family\'s rows × 7 spaces, to scale</text>' % x0)
    for i, (name, n, a, z) in enumerate(FAMILIES):
        y = y0 + i * (h + gap)
        o.append('<text class="t-h" x="10" y="%d">%s</text>' % (y + 12, name))
        o.append('<text class="t-s" x="10" y="%d">%s rows · %s cells</text>' % (y + 26, fmt(n), fmt(7 * n)))
        wa = w * a / big
        o.append('<rect class="b-adm" x="%d" y="%d" width="%.1f" height="%d" rx="2"/>' % (x0, y, wa, h))
        o.append('<rect class="b-nr" x="%.1f" y="%d" width="%.1f" height="%d" rx="2"/>' % (x0 + wa, y, w * z / big, h))
        o.append('<text class="t-l" x="%.1f" y="%d">%s · %s</text>' % (x0 + w * 7 * n / big + 8, y + 18, fmt(a), fmt(z)))
    yl = y0 + 4 * (h + gap) + 4
    o.append('<rect class="b-adm" x="10" y="%d" width="16" height="12"/>' % (yl - 10))
    o.append('<text class="t-l" x="32" y="%d">ADMITTED</text>' % yl)
    o.append('<rect class="b-nr" x="130" y="%d" width="16" height="12"/>' % (yl - 10))
    o.append('<text class="t-l" x="152" y="%d">NO-READING</text>' % yl)
    o.append('<text class="t-l" x="270" y="%d">ALARM: <tspan class="zero">0</tspan> in every family · on Π: 3,134 · 0 · 5,014 of 8,148</text>' % yl)
    return "\n".join(o)


def figB():
    o = []
    total = 3134
    x0, w = 150, 560
    scale = w / total
    o.append('<text class="t-h" x="10" y="38">all of Π</text>')
    o.append('<text class="t-s" x="10" y="52">3,134 cells</text>')
    x = x0
    for k, (label, cls) in enumerate(BASES):
        v = sum(BY_FAMILY[f][k] for f in BY_FAMILY)
        o.append('<rect class="%s" x="%.1f" y="24" width="%.1f" height="32"/>' % (cls, x, w * v / total))
        x += w * v / total
    for j, (name, n, a, z) in enumerate(FAMILIES):
        y = 84 + j * 40
        o.append('<text class="t-h" x="10" y="%d">%s</text>' % (y + 12, name))
        o.append('<text class="t-s" x="10" y="%d">%s cells</text>' % (y + 25, fmt(a)))
        x = x0
        for k, (label, cls) in enumerate(BASES):
            ww = scale * BY_FAMILY[name][k]
            if ww > 0:
                o.append('<rect class="%s" x="%.1f" y="%d" width="%.1f" height="24"/>' % (cls, x, y, max(ww, 1.2)))
            x += ww
    for k, (label, cls) in enumerate(BASES):
        v = sum(BY_FAMILY[f][k] for f in BY_FAMILY)
        col, row = k % 2, k // 2
        lx, ly = 10 + col * 370, 268 + row * 22
        o.append('<rect class="%s" x="%d" y="%d" width="14" height="12"/>' % (cls, lx, ly - 10))
        o.append('<text class="t-l" x="%d" y="%d">%s: %s</text>' % (lx + 20, ly, label, fmt(v)))
    return "\n".join(o)


def X(b):
    return 395 + float(b) * 150


def Y(q):
    return 222 - float(q) * 48


def figC(rows):
    o = []
    o.append('<rect class="band" x="%.1f" y="%.1f" width="%.1f" height="%.1f"/>' % (X(-2.4), Y(2) - 12, X(2.4) - X(-2.4), Y(-2) - Y(2) + 24))
    for k in range(-6, 7):
        b = Fr(k, 3)
        cls = "gw" if k % 3 == 0 else "gt"
        o.append('<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (cls, X(b), Y(3.6), X(b), Y(-3.6)))
        if k % 3 == 0:
            lab = str(k // 3).replace("-", "−")
            o.append('<text class="t-s" x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (X(b), Y(-3.6) + 16, lab))
    for qv in range(-3, 4):
        o.append('<line class="gt" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (X(-2.4), Y(qv), X(2.4), Y(qv)))
        o.append('<text class="t-s" x="%.1f" y="%.1f" text-anchor="end">%s</text>' % (X(-2.4) - 6, Y(qv) + 4, str(qv).replace("-", "−")))
    o.append('<text class="t-h" x="%.1f" y="%.1f">Q</text>' % (X(-2.4) - 34, Y(3.6) + 2))
    o.append('<text class="t-h" x="%.1f" y="%.1f">B</text>' % (X(2.4) + 6, Y(-3.6) + 16))
    o.append('<text class="t-s" x="%.1f" y="%.1f">listed whole charges: −2 to 2</text>' % (X(-2.35), Y(2) - 16))
    groups = {}
    for p, q, b, lo, hi in c2_bars():
        groups.setdefault(b, []).append((p, q, lo, hi))
    for b, bars in groups.items():
        for i, (p, q, lo, hi) in enumerate(sorted(bars, key=lambda t: t[0] + t[1])):
            x = X(b) + 22 + 16 * i
            if lo == hi:
                o.append('<line class="rng" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (x, Y(lo) - 1, x, Y(lo) + 1))
            else:
                o.append('<line class="rng" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (x, Y(hi), x, Y(lo)))
            for end in (lo, hi):
                if abs(end) == 3:
                    o.append('<circle class="rng-end" cx="%.1f" cy="%.1f" r="5"/>' % (x, Y(end)))
            o.append('<text class="t-s" x="%.1f" y="%.1f" text-anchor="middle" font-size="9">%d,%d</text>' % (x, Y(lo) + 15, p, q))
    pts = {}
    for name, qq, r, g in rows:
        pts[(r[1], qq)] = pts.get((r[1], qq), 0) + 1
    for (b, qq), n in sorted(pts.items()):
        o.append('<circle class="whole" cx="%.1f" cy="%.1f" r="9"/>' % (X(b), Y(qq)))
        o.append('<text class="whole-n" x="%.1f" y="%.1f" text-anchor="middle">%d</text>' % (X(b), Y(qq) + 3.8, n))
    o.append('<circle class="whole" cx="20" cy="16" r="7"/>')
    o.append('<text class="t-l" x="32" y="20">named wholes (number of names at the point)</text>')
    o.append('<line class="rng" x1="372" y1="10" x2="372" y2="22"/>')
    o.append('<text class="t-l" x="382" y="20">c2\'s charges for (p, q), p + q ≤ 5, whole B</text>')
    o.append('<circle class="rng-end" cx="672" cy="16" r="5"/>')
    o.append('<text class="t-l" x="682" y="20">|Q| = 3</text>')
    return "\n".join(o)


def vec(x, y, r, changed):
    parts = []
    for i, v in enumerate(r):
        cls = "mv" if i in changed else "keep"
        parts.append('<tspan class="%s">%s</tspan>' % (cls, str(v).replace("-", "−")))
    return '<text class="t-l mono" x="%d" y="%d">( %s )</text>' % (x, y, ", ".join(parts))


def figD(moved):
    o = []
    o.append('<text class="t-h" x="20" y="24">name</text>')
    o.append('<text class="t-h" x="120" y="24">(2I₃, B, S, C, B′) listed</text>')
    o.append('<text class="t-h" x="390" y="24">after the shear</text>')
    o.append('<text class="t-h" x="640" y="24">2Q</text>')
    for i, (name, q, r, g) in enumerate(moved):
        y = 50 + i * 24
        s = shear(r)
        changed = [k for k in range(5) if s[k] != r[k]]
        o.append('<text class="t-l" x="20" y="%d">%s</text>' % (y, NAMES.get(name, name)))
        o.append(vec(120, y, r, []))
        o.append('<text class="t-l" x="340" y="%d">→</text>' % y)
        o.append(vec(390, y, s, changed))
        o.append('<text class="sum t-l" x="640" y="%d">%s = %s</text>' % (y, str(sum(r)).replace("-", "−"), str(sum(s)).replace("-", "−")))
    return "\n".join(o)


def main():
    rows = roster()
    moved = selfcheck(rows)
    page = []
    for name in ORDER:
        with open(os.path.join(PARTS, name), encoding="utf-8") as fh:
            page.append(fh.read())
    text = "".join(page)
    fills = {"FIGA": figA(), "FIGB": figB(), "FIGC": figC(rows), "FIGD": figD(moved)}
    for k, v in fills.items():
        text = text.replace("{{%s}}" % k, v)
    left = re.findall(r"\{\{[A-Z0-9_:]+\}\}", text)
    if left:
        raise SystemExit("placeholders left: %s" % sorted(set(left)))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("selfcheck OK; roster", len(rows), "names; moved", len(moved))
    print("wrote", OUT, len(text), "characters")


if __name__ == "__main__":
    main()
