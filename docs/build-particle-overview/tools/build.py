# build.py: joins ..\parts\ into ..\build-particle-overview.html, draws Picture 2 (the seven working
# Forms) and copies the checked draft's statements into Appendix C. Adapted from
# particle-standing-waves\tools\build.py (itself from doc3\tools\build.py), 6 December 2026; neither is
# changed. Every number in the drawing is a drawing constant (pixels, radians); nothing on the page
# uses one as a result. A declaration it cannot find at its line stops the build.
# Run: python -I -B -X utf8 build.py
import html
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "build-particle-overview.html")
DRAFT = os.path.join(ART, "codex_draft", "BuildParticleOverview.lean")
ORDER = ["p00_head.html", "p01_style.html", "p02a_style.html", "p02b_style.html", "p03_open.html",
         "p04_s1.html", "p05_s2.html", "p06_s3.html", "p07_s4.html", "p08_s5.html", "p09_s6.html",
         "p10_s7.html", "p11_appx.html", "p12_tail.html"]


def sub(name):
    return 'K<tspan baseline-shift="sub" font-size="9">%s</tspan>' % name


def path_of(points):
    return "M" + " L".join("%.1f %.1f" % p for p in points)


def interval(x0, y, w, k, amp, cls, n=120):
    pts = [(x0 + w * i / n, y - amp * math.sin(k * math.pi * i / n)) for i in range(n + 1)]
    return '<path class="%s" d="%s"/>' % (cls, path_of(pts))


def loop(cx, cy, r, amp, m, cls, turns=1.0, n=240):
    pts = []
    for i in range(n + 1):
        t = 2 * math.pi * turns * i / n
        rr = r + amp * math.cos(m * t)
        pts.append((cx + rr * math.sin(t), cy - rr * math.cos(t)))
    return '<path class="%s" d="%s"/>' % (cls, path_of(pts))


PANELS = [
    # (x0, y0, space, attribute, colour index, status)
    (15, 10, "Q", "electric", 1, "sufficient, not unique"),
    (225, 10, "C", "colour", 2, "sufficient, not unique"),
    (435, 10, "F", "flavour", 3, "no Form selected"),
    (645, 10, "S", "spin", 4, "no Form selected"),
    (120, 170, "I", "inertia", 5, "no Form selected"),
    (330, 170, "G", "gravitational coupling", 6, "no Form selected"),
    (540, 170, "E", "charge coupling", 7, "no Form selected"),
]
PW, PH = 200, 150


def panel(x0, y0, s, attr, c, status):
    o = ['<rect class="fb" x="%d" y="%d" width="%d" height="%d" rx="8"/>' % (x0, y0, PW, PH),
         '<rect class="band d%d" x="%d" y="%d" width="%d" height="6" rx="3"/>' % (c, x0, y0, PW),
         '<text class="t-h" x="%d" y="%d">%s · %s</text>' % (x0 + 12, y0 + 26, sub(s), attr)]
    cx, cy = x0 + PW / 2, y0 + 74
    f = "f%d" % c
    if s == "Q":
        a, b = x0 + 25, x0 + PW - 25
        o.append('<line class="fl %s" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (f, a, cy, b, cy))
        for e in (a, b):
            o.append('<line class="fl %s" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (f, e, cy - 12, e, cy + 12))
        o.append(interval(a, cy, b - a, 1, 24, "fw " + f))
        o.append(interval(a, cy, b - a, 2, 16, "fthin " + f))
        o.append('<text class="t-s" x="%d" y="%.1f">fixed ends; two values per point</text>' % (x0 + 12, y0 + 124))
    elif s == "C":
        o.append('<circle class="fthin %s" cx="%.1f" cy="%.1f" r="28"/>' % (f, cx, cy))
        o.append(loop(cx, cy, 28, 6, 1.5, "fw " + f))
        o.append('<line class="fl %s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (f, cx, cy - 38, cx, cy - 20))
        o.append('<path class="d%d" d="M%.1f %.1f l-4 -8 l8 0 z"/>' % (c, cx + 34, cy + 2))
        o.append('<text class="t-s" x="%d" y="%.1f">a mark; a sign on the return</text>' % (x0 + 12, y0 + 124))
    elif s == "F":
        a, b = x0 + 25, x0 + PW - 25
        o.append('<line class="fl %s" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (f, a, cy, b, cy))
        for e in (a, b):
            o.append('<circle class="d%d" cx="%d" cy="%.1f" r="4"/>' % (c, e, cy))
        o.append(interval(a, cy, b - a, 3, 18, "fw " + f))
        o.append('<text class="t-s" x="%d" y="%.1f">a real interval; indexed modes</text>' % (x0 + 12, y0 + 124))
    elif s == "S":
        o.append('<circle class="fl %s" cx="%.1f" cy="%.1f" r="30"/>' % (f, cx, cy))
        o.append('<ellipse class="fthin %s" cx="%.1f" cy="%.1f" rx="30" ry="10"/>' % (f, cx, cy))
        o.append('<ellipse class="fthin %s" cx="%.1f" cy="%.1f" rx="11" ry="30"/>' % (f, cx, cy))
        o.append('<text class="t-s" x="%d" y="%.1f">a projection of the three-sphere</text>' % (x0 + 12, y0 + 124))
    else:
        m, amp, label = {"I": (3, 6, "a circle"), "G": (2, 5, "a receiver circle (the tide)"),
                         "E": (4, 5, "a receiver circle (the charge)")}[s]
        o.append('<circle class="fthin %s" cx="%.1f" cy="%.1f" r="28"/>' % (f, cx, cy))
        o.append(loop(cx, cy, 28, amp, m, "fw " + f))
        if s in ("G", "E"):
            o.append('<circle class="d%d" cx="%.1f" cy="%.1f" r="4"/>' % (c, cx, cy))
        o.append('<text class="t-s" x="%d" y="%.1f">%s</text>' % (x0 + 12, y0 + 124, label))
    o.append('<text class="t-l" x="%d" y="%d" font-weight="600">%s</text>' % (x0 + 12, y0 + 143, status))
    return "\n".join(o)


def picture2():
    out = [panel(*p) for p in PANELS]
    plus = [(215, 85), (425, 85), (635, 85), (325, 245), (535, 245)]
    for x, y in plus:
        out.append('<text class="t-h" x="%d" y="%d" text-anchor="middle">+</text>' % (x - 2, y))
    return "\n".join(out)


# Appendix C: the draft's declarations, in file order, with the check's verdict (CHECK-DRAFT-BUILD-OVERVIEW,
# section 3) and the page's audit (7.8).
DECLS = [
    ("receipt_coverage", 66, "AGREE AFTER CORRECTION (C1, C2)", "UNUSED"),
    ("edition_details", 94, "AGREE AFTER CORRECTION (C3)", "UNUSED"),
    ("discharge", 114, "AGREE; GENERAL", "STEP"),
    ("decoupled_read", 127, "AGREE; GENERAL", "DUPLICATE"),
    ("per_space_readout", 152, "AGREE; a re-export", "DUPLICATE"),
    ("admission", 169, "AGREE; a re-export", "DUPLICATE"),
    ("candidate_comparisons", 177, "AGREE; a re-export", "DUPLICATE"),
    ("whole_checks", 189, "AGREE AFTER CORRECTION (C4, C5, C6)", "ON CHAIN; its roster conjunct SPECIFIC"),
    ("FixesOn", 201, "a definition", "used by 3.7"),
    ("constants_procedure", 208, "AGREE; GENERAL", "ON CHAIN"),
    ("historical_constants", 234, "AGREE; GENERAL over compatible editions", "ON CHAIN"),
    ("reversal_readings", 268, "AGREE; GENERAL", "ON CHAIN"),
    ("Turn", 308, "a structure", "used by the export"),
    ("Form", 317, "a structure", "used by c1, c2"),
    ("Bindings", 339, "a structure", "used by c1"),
    ("december", 363, "a GAP (its first block)", "to freeze"),
    ("Sufficient", 368, "a definition", "used by c1, c2"),
    ("select_form", 374, "GAP: AGREE AFTER CORRECTION (C7)", "ON CHAIN (c2)"),
    ("packet_comparison", 384, "GAP: AGREE AFTER CORRECTION (C8)", "DUPLICATE (object-granularity c6)"),
    ("agreeing", 391, "a definition", "used by c1"),
    ("ConstantResult", 397, "a definition", "used by c1"),
    ("Export", 406, "a structure", "used by c1"),
    ("G1On", 426, "a definition", "used by c1"),
    ("build_particle", 438, "GAP: AGREE AFTER CORRECTION (C9)", "ON CHAIN (c1)"),
    ("edition_one_constants", 471, "AGREE; an instance (a worked example)", "SPECIFIC"),
    ("up_electric", 477, "AGREE AFTER CORRECTION (C12)", "DUPLICATE"),
    ("electric_packet", 483, "AGREE; general on the electric turn", "ON CHAIN"),
    ("up_exports", 493, "AGREE AFTER CORRECTION (C11, C13); a citation", "DUPLICATE"),
    ("up_card", 508, "GAP: AGREE AFTER CORRECTION (C10); an instance (a worked example)", "SPECIFIC"),
]
DECL = re.compile(r"^(?:noncomputable\s+)?(theorem|def|structure|inductive)\s+([A-Za-z_][A-Za-z0-9_']*)")
# Statements not copied, with the reason shown in their place: edition_details names in its
# statement the roles that ran the units, strings that never stand on a page (WORDS.md; correction C14).
NOT_COPIED = {"edition_details": "Not copied: a check of the draft's own transcription (the unrun UNI "
              "interval, the freeze numbers read from the claims file, three lookups in the draft's own "
              "lists); its statement names the roles that ran the units, which stay off a page "
              "(correction C14). It is in the draft at its line."}


def statement(lines, start, kind):
    out = []
    i = start
    while i < len(lines):
        ln = lines[i]
        if kind in ("structure", "inductive", "def"):
            if i > start and (not ln.strip() or ln.startswith("/-") or DECL.match(ln)):
                break
            out.append(ln)
        else:
            # a theorem's statement ends where its proof begins: ":= by", or a line ending in ":="
            # (a "let x := …" inside the statement is part of it)
            if ":= by" in ln:
                out.append(ln[:ln.index(":= by")].rstrip() + " := …")
                break
            if ln.rstrip().endswith(":="):
                out.append(ln.rstrip()[:-2].rstrip() + " := …")
                break
            out.append(ln)
        i += 1
    return "\n".join(out).rstrip()


def gaps(lines, start):
    """The GAP comments inside a declaration, up to the next declaration."""
    out, i, cur = [], start + 1, None
    while i < len(lines) and not DECL.match(lines[i]) and not lines[i].startswith("/-"):
        s = lines[i].strip()
        if s.startswith("-- GAP:"):
            cur = [s[3:].strip()]
            out.append(cur)
        elif cur is not None and s.startswith("--"):
            cur.append(s[2:].strip())
        else:
            cur = None
        i += 1
    return [" ".join(g) for g in out]


def appendix_c():
    with open(DRAFT, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    cards = []
    for name, line, verdict, audit in DECLS:
        d = DECL.match(lines[line - 1])
        if not d or d.group(2) != name:
            raise SystemExit("%s is not at line %d of the draft: %s" % (name, line, lines[line - 1][:80]))
        st = statement(lines, line - 1, d.group(1))
        gp = gaps(lines, line - 1) if d.group(1) == "theorem" else []
        gtxt = "".join('<p class="cp"><b>GAP (the draft\'s words; the check restates it):</b> %s</p>'
                       % html.escape(g) for g in gp)
        if name in NOT_COPIED:
            body = '<p class="cp">%s</p>' % NOT_COPIED[name]
        else:
            body = '<pre class="src"><code>%s</code></pre>' % html.escape(st)
        cards.append('<div class="card" id="c-%s"><h3><code>%s</code> · line %d</h3>'
                     '<p class="gl">The check: %s · this page\'s audit: %s</p>%s%s</div>'
                     % (name, name, line, html.escape(verdict), html.escape(audit), body, gtxt))
    return "\n".join(cards)


def main():
    page = []
    for name in ORDER:
        with open(os.path.join(PARTS, name), encoding="utf-8") as fh:
            page.append(fh.read())
    text = "".join(page)
    fills = {"P2": picture2(), "APPX_C": appendix_c()}
    for k, v in fills.items():
        text = text.replace("{{%s}}" % k, v)
    left = re.findall(r"\{\{[A-Z0-9_:]+\}\}", text)
    if left:
        raise SystemExit("placeholders left: %s" % sorted(set(left)))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote", OUT, len(text), "characters")


if __name__ == "__main__":
    main()
