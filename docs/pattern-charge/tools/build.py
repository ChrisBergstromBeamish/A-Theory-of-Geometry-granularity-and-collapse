# build.py: joins ..\parts\ into ..\pattern-charge.html.
# Written 6 December 2026 (BUILD wave 6) after docs\unify-electrostatics\tools\build.py (itself after
# docs\force-electrostatic-overlap\tools\, from GR-Dec 3\doc3\tools\); neither is changed.
# What it does beyond joining the parts:
#   {{CARRY:key}}   the published page's approved prose, copied by program from
#                   general-relativity\Internal-Spaces\Electric-Charge\Patterns.md (v2.10.0), so that nothing
#                   carried is retyped. The words are unchanged; only the typesetting changes: its LaTeX is set
#                   in Unicode and HTML, its Markdown tables and bold are set in HTML, and links to files that
#                   are not in the published repository keep their text and lose their address (web links stay).
#   {{FIG:C}}, {{FIG:D}}, {{FIG:E}}   drawn from census edition 5 (quarks\evidence\census-ed5\census.csv) and
#                   the pair table ParticlePatterns\PairsEd3.lean, by program (numbers counted here, not typed).
#   {{PUB:path:Name}}   a link to the public release v1.2.0 of particle-reconstruction-lean-proofs at the
#                   declaration's line (read with git show).
#   {{ROOT:path:Name}}  a statement only in the Lean root LEAN\patterns: file and line, not public.
#   {{DRAFT:Name}}  a statement of the Codex draft in ..\codex_draft\PatternCharge.lean: line, not placed.
#   {{N:key}}       a number counted here from the census or the pair table.
# Run: python -I -B -X utf8 build.py
import collections
import csv
import html
import os
import re
import subprocess
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
DOC_ID = "pattern-charge"
PAGE = os.path.join(DOC, DOC_ID + ".html")
WORK = os.path.join(DOC, "reviews", "BUILD-%s_work" % DOC_ID)
PARTS = ["p00_head.html", "p01_open.html", "p02_against.html", "p03_s1.html", "p04_s2.html",
         "p05_s3.html", "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html",
         "p12_tail.html"]
SITE_MD = r"SITES\general-relativity\Internal-Spaces\Electric-Charge\Patterns.md"
PRL = r"SITES\particle-reconstruction-lean-proofs"
PRL_TAG = "v1.2.0"
LEANROOT = r"LEAN\patterns"
CENSUS = os.path.join(LEANROOT, "quarks", "evidence", "census-ed5", "census.csv")
PAIRS = os.path.join(LEANROOT, "particle-patterns", "ParticlePatterns", "PairsEd3.lean")
DRAFT = os.path.join(DOC, "codex_draft", "PatternCharge.lean")
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*"
                  r"(?:theorem|lemma|def|abbrev|structure)\s+([^\s:({\[]+)")

# ---------------------------------------------------------------- LaTeX to Unicode and HTML (typesetting only)
SYM = {
    "lvert": "|", "rvert": "|", "times": "×", "pm": "±", "le": "≤", "ge": "≥", "in": "∈", "notin": "∉",
    "subseteq": "⊆", "setminus": "∖", "cap": "∩", "varnothing": "∅", "cdot": "·", "ldots": "…", "to": "→",
    "pi": "π", "kappa": "κ", "Delta": "Δ", "mu": "μ", "omega": "ω", "epsilon": "ϵ", "varepsilon": "ε",
    "beta": "β", "Lambda": "Λ", "tau": "τ", "nu": "ν", "gamma": "γ", "alpha": "α", "sum": "Σ", "int": "∫",
    "qquad": "\u2003\u2003", "quad": "\u2003", ",": "\u2009", " ": " ", "{": "{", "}": "}", "%": "%",
    "neq": "≠", "ne": "≠", "infty": "∞", "partial": "∂", "langle": "⟨", "rangle": "⟩",
}
FONT = {"mathbb": {"Z": "ℤ", "R": "ℝ", "N": "ℕ", "Q": "ℚ", "C": "ℂ"},
        "mathcal": {"A": "𝒜", "X": "𝒳", "Y": "𝒴", "S": "𝒮", "O": "𝒪", "M": "ℳ", "C": "𝒞"}}


def _group(s, i):
    """The argument at s[i:]: a braced group or one token. Returns (text, next index)."""
    while i < len(s) and s[i] == " ":
        i += 1
    if i >= len(s):
        return "", i
    if s[i] == "{":
        depth, j = 1, i + 1
        while j < len(s) and depth:
            depth += {"{": 1, "}": -1}.get(s[j], 0)
            j += 1
        return s[i + 1:j - 1], j
    if s[i] == "\\":
        m = re.match(r"\\([A-Za-z]+|.)", s[i:])
        return s[i:i + m.end()], i + m.end()
    return s[i], i + 1


def tex(s):
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c == "\\":
            m = re.match(r"\\([A-Za-z]+|.)", s[i:])
            name = m.group(1)
            i += m.end()
            if name.isalpha():
                while i < len(s) and s[i] == " ":
                    i += 1
            if name in ("mathrm", "text", "mathit"):
                g, i = _group(s, i)
                out.append(tex(g))
            elif name == "operatorname":
                g, i = _group(s, i)
                out.append(tex(g) + " ")
            elif name == "rm":
                pass
            elif name in FONT:
                g, i = _group(s, i)
                out.append(FONT[name].get(g, g))
            elif name == "bar":
                g, i = _group(s, i)
                out.append(tex(g) + "\u0304")
            elif name == "sqrt":
                g, i = _group(s, i)
                out.append("√" + tex(g))
            elif name == "frac":
                a, i = _group(s, i)
                b, i = _group(s, i)
                ta, tb = tex(a), tex(b)
                wrap = lambda t: t if re.fullmatch(r"[\w.\u0304]+", re.sub(r"<[^>]+>", "", t)) else "(" + t + ")"
                fr = wrap(ta) + "/" + wrap(tb)
                rest = s[i:].lstrip()
                out.append("(" + fr + ")" if rest[:1] and rest[:1] not in ".,;:" else fr)
            elif name == "tag":
                g, i = _group(s, i)
                out.append("\u2003(" + g + ")")
            elif name in SYM:
                out.append(SYM[name])
            else:
                raise SystemExit("tex: unknown command \\%s in %r" % (name, s[:80]))
        elif c in "^_":
            g, i = _group(s, i + 1)
            tag = "sup" if c == "^" else "sub"
            out.append("<%s>%s</%s>" % (tag, tex(g), tag))
        elif c in "{}":
            i += 1
        elif c == "<":
            out.append(" &lt; ")
            i += 1
        elif c == ">":
            out.append(" &gt; ")
            i += 1
        elif c == "&":
            out.append("&amp;")
            i += 1
        elif c == "-":
            out.append("−")
            i += 1
        else:
            out.append(c)
            i += 1
    t = "".join(out)
    t = re.sub(r"([=≤≥∈∉⊆])", r" \1 ", t)
    t = re.sub(r" {2,}", " ", t)
    return t.strip()


def inline(md):
    """One line of the published Markdown to HTML: math, bold, italics, links, code."""
    keep = []

    def stash(h):
        keep.append(h)
        return "\x00%d\x00" % (len(keep) - 1)

    md = re.sub(r"\\\((.+?)\\\)", lambda m: stash('<span class="m">%s</span>' % tex(m.group(1))), md)
    md = re.sub(r"`([^`]+)`", lambda m: stash("<code>%s</code>" % html.escape(m.group(1))), md)

    def link(m):
        text, url = m.group(1), m.group(2)
        if url.startswith(("http://", "https://")):
            return stash('<a href="%s">%s</a>' % (html.escape(url, quote=True), inline_text(text)))
        return stash('<span class="deadlink">%s</span>' % inline_text(text))

    md = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, md)
    md = html.escape(md, quote=False)
    md = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", md)
    md = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", md)
    for _ in range(3):
        md = re.sub("\x00(\\d+)\x00", lambda m: keep[int(m.group(1))], md)
    return md


def inline_text(t):
    t = re.sub(r"\\\((.+?)\\\)", lambda m: tex(m.group(1)), t)
    return html.escape(t, quote=False)


def md_block(lines):
    """A block of the published Markdown (paragraphs, one table, display math, details) to HTML."""
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            def cells_of(r):
                keep = []

                def hide(m):
                    keep.append(m.group(0))
                    return "\x01%d\x01" % (len(keep) - 1)

                r = re.sub(r"\\\((.+?)\\\)", hide, r)
                cs = [c.strip() for c in r.strip().strip("|").split("|")]
                return [re.sub("\x01(\\d+)\x01", lambda m: keep[int(m.group(1))], c) for c in cs]

            cells = [cells_of(r) for r in rows]
            head, body = cells[0], [r for r in cells[2:]]
            t = ['<div class="wrap"><table class="carried-t"><thead><tr>']
            t += ["<th>%s</th>" % inline(c) for c in head]
            t.append("</tr></thead><tbody>")
            for r in body:
                t.append("<tr>" + "".join("<td>%s</td>" % inline(c) for c in r) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t))
            continue
        if ln.strip() == "\\[":
            j = i + 1
            buf = []
            while lines[j].strip() != "\\]":
                buf.append(lines[j].strip())
                j += 1
            out.append('<p class="disp m">%s</p>' % tex(" ".join(buf)))
            i = j + 1
            continue
        if ln.strip().startswith("\\[") and ln.strip().endswith("\\]"):
            out.append('<p class="disp m">%s</p>' % tex(ln.strip()[2:-2]))
            i += 1
            continue
        if ln.startswith("<details>"):
            m = re.match(r"<details><summary>(.*?)</summary>", ln)
            out.append('<details class="carried-d"><summary>%s</summary>' % html.escape(m.group(1)))
            i += 1
            continue
        if ln.startswith("</details>"):
            out.append("</details>")
            i += 1
            continue
        if not ln.strip():
            i += 1
            continue
        para = [ln.rstrip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("|", "<", "\\[")) \
                and lines[i].strip() != "\\[":
            para.append(lines[i].rstrip())
            i += 1
        out.append("<p>%s</p>" % inline(" ".join(para)))
    return "\n".join(out)


def carried_blocks():
    src = open(SITE_MD, encoding="utf-8").read().split("\n")

    def from_to(start, stop=None, include_stop=False, first_only=False):
        a = next(k for k, l in enumerate(src) if l.startswith(start))
        if first_only:
            return src[a:a + 1]
        b = next(k for k in range(a + 1, len(src)) if (src[k].startswith(stop) if stop else not src[k].strip()))
        return src[a:b + (1 if include_stop else 0)]

    B = {}
    B["abstract"] = from_to("**Abstract.**", first_only=True)
    B["patterntable"] = from_to("| Question | Result |")
    B["child"] = from_to("**For a child.**", first_only=True)
    B["teacher"] = from_to("**For a physics teacher.**", first_only=True)
    B["theorist"] = from_to("**For a theoretical physicist.**", first_only=True)
    B["v_intro"] = from_to("Write \\(q_p>0\\)", first_only=True) + [""] + \
        from_to("The source is the Particle Data Group", first_only=True)
    B["v_table"] = from_to("| Entry | What was read |")
    B["v_wider"] = from_to("| Listed \\(Q\\) |") + [""] + from_to("These are counts of **listing rows**.", first_only=True)
    B["p_wholes"] = from_to("**Wholes.**", first_only=True)
    B["p_precision"] = from_to("**Relative precision.**", first_only=True)
    a = next(k for k, l in enumerate(src) if l.startswith("<details><summary>See the math"))
    b = next(k for k in range(a, len(src)) if src[k].startswith("</details>"))
    B["p_details"] = src[a:b + 1]
    B["p_pairs"] = from_to("**Particle and antiparticle.**", first_only=True)
    a = next(k for k, l in enumerate(src) if l.startswith("**Inside wholes.**"))
    b = next(k for k in range(a, len(src)) if src[k].startswith("It has twelve assigned instances"))
    B["p_inside"] = src[a:b + 1]
    B["p_range"] = from_to("**Range.**", first_only=True)
    a = next(k for k, l in enumerate(src) if l.startswith("| Readings for the closing document |"))
    b = next(k for k in range(a, len(src)) if src[k].startswith("For the Form before admission"))
    B["l_table"] = src[a:b + 1]
    a = next(k for k, l in enumerate(src) if l.startswith("**What the fractional searches found.**"))
    b = next(k for k in range(a, len(src)) if src[k].startswith("| Drops and levitated matter |"))
    B["searches"] = src[a:b + 1]
    a = next(k for k, l in enumerate(src) if l.startswith("For a preparation with exposure"))
    b = next(k for k in range(a, len(src)) if src[k].startswith("On CU-P11 the true separated"))
    last = src[b]
    cut = "For an admitted higher integer there is a wave, but no production rate in (1) or (2)."
    if cut not in last:
        raise SystemExit("equation (5): the sentence to stop at is not in the source")
    B["eq5"] = src[a:b] + [last[:last.index(cut) + len(cut)]]
    B["eq5_left_out"] = [last[last.index(cut) + len(cut):].strip()]
    B["qo_table"] = from_to("| Exact obligation |")
    B["method"] = from_to("Start with the observable needed to identify the charge.", first_only=True)
    B["tests"] = from_to("| Finite test | Result |")
    return {k: md_block(v) for k, v in B.items()}, B


# ---------------------------------------------------------------- the census and the pair table, counted
def census_numbers():
    rows = list(csv.DictReader(open(CENSUS, encoding="utf-8")))
    N = {"rows": len(rows)}

    def q(r):
        return None if r["charge"] == "" else F(round(float(r["charge"]) * 3), 3)

    whole = collections.Counter()
    made = collections.Counter()
    search = collections.Counter()
    listed = collections.Counter()
    thirds = collections.Counter()
    nogiven = []
    for r in rows:
        v = q(r)
        if v is None:
            nogiven.append(r["name"])
            continue
        if r["family_db_flag"] == "Q" or v.denominator != 1:
            thirds[v] += 1
            continue
        whole[v] += 1
        if r["row_origin"].startswith("census: antiparticle by convention"):
            made[v] += 1
        elif r["family"] == "search entry":
            search[v] += 1
        else:
            listed[v] += 1
    for m in range(-2, 3):
        N["w%+d" % m] = whole[F(m)]
        N["l%+d" % m] = listed[F(m)]
        N["c%+d" % m] = made[F(m)]
        N["s%+d" % m] = search[F(m)]
    N["wholes"] = sum(whole.values())
    N["listed"] = sum(listed.values())
    N["made"] = sum(made.values())
    N["search"] = sum(search.values())
    N["thirds"] = sum(thirds.values())
    N["thirdvals"] = dict(thirds)
    N["nogiven"] = nogiven
    N["outside"] = sorted({int(k) for k in whole if abs(k) > 2})
    labels = collections.Counter(r["charge_label"] for r in rows)
    N["labels"] = dict(labels)
    byid = {r["census_id"]: r for r in rows}
    src = open(PAIRS, encoding="utf-8").read()
    pairs = re.findall(r"theorem pair_(\d{4})_(\d{4}) :\s*compareRows r\d+ r\d+ =\s*⟨\.(\w+),", src)
    kinds = collections.Counter(k for _, _, k in pairs)
    pa = collections.Counter()
    selfq = collections.Counter()
    fails = []
    for a, b, k in pairs:
        qa, qb = q(byid["CEN-" + a]), q(byid["CEN-" + b])
        if k == "self":
            selfq[qa] += 1
            if qa != 0:
                fails.append(byid["CEN-" + a]["name"])
        else:
            if qa is None or qb is None or qa + qb != 0:
                fails.append((byid["CEN-" + a]["name"], byid["CEN-" + b]["name"]))
            if k == "particleAnti":
                pa[abs(qa)] += 1
    N["pairs"] = len(pairs)
    N["kinds"] = dict(kinds)
    N["pa_by_q"] = {str(k): v for k, v in sorted(pa.items())}
    N["self_by_q"] = {str(k): v for k, v in sorted(selfq.items())}
    N["pair_fail"] = fails
    N["pair_pass"] = len(pairs) - len(fails)
    return N


def fmt(n):
    return "{:,}".format(n)


def fig_c(N):
    H, base, top = 200.0, 250, max(N["w%+d" % m] for m in range(-2, 3))
    x0 = lambda v: 340 + 70 * float(v)
    s = ['<svg viewBox="0 0 680 330" role="img" aria-labelledby="figC-t figC-d">',
         '<title id="figC-t">Figure C · The electric cells of census edition 5 by listed charge</title>',
         '<desc id="figC-d">Bars over the whole steps −2 to +2 give the census cells at each whole charge: '
         + ", ".join("%+d: %s" % (m, fmt(N["w%+d" % m])) for m in range(-2, 3)).replace("+0", "0")
         + '. Four outlined thin bars between them mark the twelve thirds, three cells each. Open circles at −4, −3, '
         '+3 and +4 mark whole steps that have a wave and no census cell; a diamond at +3 marks lithium nuclei, '
         'observed outside the listing.</desc>']
    for g in (0.25, 0.5, 0.75, 1.0):
        y = base - H * g
        s.append('<line class="grid" x1="40" y1="%.1f" x2="640" y2="%.1f" opacity=".5"/>' % (y, y))
    s.append('<line class="ink" x1="40" y1="%d" x2="640" y2="%d"/>' % (base, base))
    for m in range(-2, 3):
        n = N["w%+d" % m]
        h = H * n / top
        cls = "f-minus" if m < 0 else ("f-plus" if m > 0 else "f-zero")
        tip = "%+d: %s cells (%s listed rows, %s census-made conjugates, %s search entries)" % (
            m, fmt(n), fmt(N["l%+d" % m]), fmt(N["c%+d" % m]), fmt(N["s%+d" % m]))
        s.append('<rect class="%s" x="%.1f" y="%.1f" width="30" height="%.1f" rx="2"><title>%s</title></rect>'
                 % (cls, x0(m) - 15, base - h, h, tip.replace("+0", "0")))
        s.append('<text class="t-l" x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (x0(m), base - h - 6, fmt(n)))
    for v, n in sorted(N["thirdvals"].items()):
        col = "var(--minus)" if v < 0 else "var(--plus)"
        s.append('<rect x="%.1f" y="%d" width="10" height="10" rx="1" fill="none" stroke="%s" stroke-width="2">'
                 '<title>%s: %d cells (parts, read as shares)</title></rect>' % (x0(v) - 5, base - 10, col, v, n))
        s.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">%d</text>' % (x0(v), base - 14, n))
    for m in (-4, -3, 3, 4):
        s.append('<circle class="hollow" cx="%.1f" cy="%d" r="5"><title>%+d: a wave exists (3.6); no census cell</title></circle>'
                 % (x0(m), base, m))
    s.append('<path class="f-acc" d="M %.1f %d l 7 -9 l 7 9 l -7 9 z" opacity=".9"><title>+3: lithium nuclei, observed '
             '(AMS), outside the listing</title></path>' % (x0(3) - 7, base - 26))
    s.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">Li, observed</text>' % (x0(3), base - 42))
    s.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">|m| ≥ 3: a wave, no cell</text>' % (x0(-3.5), base - 14))
    s.append('<g class="t-s" text-anchor="middle">' + "".join(
        '<text x="%.1f" y="%d">%s</text>' % (x0(m), base + 20, ("%+d" % m).replace("+0", "0").replace("-", "−"))
        for m in range(-4, 5)) + "</g>")
    s.append('<text class="t-l" x="340" y="%d" text-anchor="middle">listed charge, in units of the proton\'s charge '
             '(whole steps m; thirds between)</text>' % (base + 44))
    s.append("</svg>")
    return "\n".join(s)


def fig_d(N, basis):
    total = sum(n for _, n, _ in basis)
    W, x, y = 600.0, 40.0, 60
    s = ['<svg viewBox="0 0 680 250" role="img" aria-labelledby="figD-t figD-d">',
         '<title id="figD-t">Figure D · The %s electric cells by what each rests on</title>' % fmt(total),
         '<desc id="figD-d">One bar of %s cells split by basis: %s.</desc>'
         % (fmt(total), "; ".join("%s %s" % (fmt(n), name) for name, n, _ in basis))]
    xs = []
    for name, n, cls in basis:
        w = W * n / total
        s.append('<rect class="%s" x="%.2f" y="%d" width="%.2f" height="36"><title>%s: %s cells</title></rect>'
                 % (cls, x, y, max(w, 0.8), name, fmt(n)))
        xs.append((x + w / 2, name, n))
        x += w
    s.append('<rect x="40" y="%d" width="600" height="36" fill="none" stroke="var(--ink2)" stroke-width="1"/>' % y)
    for k, ((name, n, cls), (cx, _, _)) in enumerate(zip(basis, xs)):
        tx = 40 + (k % 2) * 320
        ty = 128 + (k // 2) * 30
        s.append('<rect class="%s" x="%d" y="%d" width="14" height="14" stroke="var(--ink2)" stroke-width=".6"/>'
                 % (cls, tx, ty - 12))
        s.append('<text class="t-l" x="%d" y="%d"><tspan font-weight="600">%s</tspan> · %s</text>'
                 % (tx + 22, ty, fmt(n), name))
    s.append('<text class="t-s" x="40" y="40">census edition 5 (the electric labels are those of editions 2 to 5)</text>')
    s.append("</svg>")
    return "\n".join(s)


def fig_e(N):
    x0 = lambda v: 340 + 120 * float(v)
    pa = {F(k): v for k, v in N["pa_by_q"].items()}
    s = ['<svg viewBox="0 0 680 300" role="img" aria-labelledby="figE-t figE-d">',
         '<title id="figE-t">Figure E · The %s cases of the pair table, mirrored across zero</title>' % fmt(N["pairs"]),
         '<desc id="figE-d">Each particle–antiparticle pair is drawn as an arc joining minus its charge to plus its '
         'charge: %s. The %s self-flagged rows at zero sit at zero; the two self-flagged rows at −1 (μ⁻, τ⁻) are drawn '
         'in the alarm colour, each joined by a dashed arc to its explicitly listed partner at +1.</desc>'
         % ("; ".join("|q| = %s: %s pairs" % (k, fmt(v)) for k, v in sorted(pa.items())), N["self_by_q"].get("0", 0))]
    base = 220
    s.append('<line class="ink" x1="60" y1="%d" x2="620" y2="%d"/>' % (base, base))
    for v in (-2, -1, 0, 1, 2):
        s.append('<line class="thin" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (x0(v), base - 5, x0(v), base + 5))
    s.append('<text class="t-l" x="340" y="34" text-anchor="middle">particle–antiparticle pairs by |q|: '
             + " · ".join("%s: %s" % (k, fmt(v)) for k, v in sorted(pa.items())) + "</text>")
    for k, n in sorted(pa.items()):
        if k == 0:
            s.append('<path class="ink" d="M %.1f %d c -18 -28 18 -28 0 0"><title>|q| = 0: %s pairs</title></path>'
                     % (x0(0), base, fmt(n)))
            continue
        a, b = x0(-k), x0(k)
        r = (b - a) / 2
        s.append('<path class="ink" d="M %.1f %d A %.1f %.1f 0 0 1 %.1f %d"><title>|q| = %s: %s pairs</title></path>'
                 % (a, base, r, r * 0.6, b, base, k, fmt(n)))
        if k >= 1:
            s.append('<text class="t-l" x="340" y="%.1f" text-anchor="middle">%s at |q| = %s</text>'
                     % (base - r * 0.6 - 6, fmt(n), k))
        for xx in (a, b):
            s.append('<circle class="dot" cx="%.1f" cy="%d" r="3"/>' % (xx, base))
    s.append('<circle cx="%.1f" cy="%d" r="5" fill="var(--minus)"><title>μ⁻ and τ⁻: listed with the self flag at −1 (alarm on the flag)</title></circle>'
             % (x0(-1), base + 26))
    s.append('<path class="dash" d="M %.1f %d Q 340 %d %.1f %d"/>' % (x0(-1), base + 26, base + 70, x0(1), base + 26))
    s.append('<circle cx="%.1f" cy="%d" r="5" fill="var(--plus)"><title>μ⁺ and τ⁺: their explicit partners at +1</title></circle>'
             % (x0(1), base + 26))
    s.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">μ⁻, τ⁻ (self flag)</text>' % (x0(-1), base + 50))
    s.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">μ⁺, τ⁺ (explicit rows)</text>' % (x0(1), base + 50))
    s.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">%s self-flagged at 0</text>'
             % (x0(0), base + 20, fmt(N["self_by_q"].get("0", 0))))
    s.append('<g class="t-s" text-anchor="middle">' + "".join(
        '<text x="%.1f" y="%d">%s</text>' % (x0(v), base + 74, ("%+d" % v).replace("+0", "0").replace("-", "−"))
        for v in (-2, -1, 0, 1, 2)) + "</g>")
    s.append("</svg>")
    return "\n".join(s)


# ---------------------------------------------------------------- Lean citations
def line_of(text, name):
    for k, ln in enumerate(text.split("\n"), 1):
        d = DECL.match(ln)
        if d and (d.group(1) == name or d.group(1).split(".")[-1] == name):
            return k
    return None


def pub(path, name, cache={}):
    if path not in cache:
        r = subprocess.run(["git", "-C", PRL, "show", "%s:%s" % (PRL_TAG, path)], capture_output=True)
        if r.returncode:
            raise SystemExit("not at the tag: " + path)
        cache[path] = r.stdout.decode("utf-8")
    ln = line_of(cache[path], name)
    if not ln:
        raise SystemExit("not declared at the tag: %s %s" % (path, name))
    return ('<a class="ll" href="https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/'
            '%s/%s#L%d">%s</a>' % (PRL_TAG, path, ln, name.split(".")[-1]))


def root(path, name):
    p = os.path.join(LEANROOT, *path.split("/"))
    ln = line_of(open(p, encoding="utf-8").read(), name)
    if not ln:
        raise SystemExit("not declared in the Lean root: %s %s" % (path, name))
    return ('<code>%s</code> <span class="where" data-root="%s" data-line="%d" data-name="%s">(Lean root, %s, line %d; '
            'not public)</span>' % (name, path, ln, name, path, ln))


def draft(name):
    ln = line_of(open(DRAFT, encoding="utf-8").read(), name)
    if not ln:
        raise SystemExit("not in the draft: " + name)
    return ('<a class="dl" href="codex_draft/PatternCharge.lean" data-line="%d" data-name="%s">%s</a> '
            '<span class="note">(the checked draft, line %d; not placed)</span>' % (ln, name, name, ln))


def main():
    carried, raw = carried_blocks()
    N = census_numbers()
    basis = [("on the row's own tag", 8, "f-fixed"), ("through a decay's daughters (A3 item 5)", 247, "f-plus"),
             ("attributions", 25, "f-owed"), ("assignments of the listing", 901, "f-zero"),
             ("search hypotheses", 2, "f-minus"), ("parts, with no test", 12, "f-ink"),
             ("no charge given", 1, "f-none")]
    lab = N["labels"]
    # the bases are the census README's (editions 2 and 3); the labels of edition 5 must add up to them
    assert lab.get("OBSERVED", 0) == 9 and lab.get("NOT-GIVEN", 0) == 1, lab
    assert [k for k in lab if k.startswith("OBSERVED via daughters")] and \
        lab[[k for k in lab if k.startswith("OBSERVED via daughters")][0]] == 247, lab
    assert N["rows"] == 1196 and N["thirds"] == 12 and len(N["nogiven"]) == 1
    assert N["pairs"] == 665 and N["pair_pass"] == 663
    nums = {"rows": fmt(N["rows"]), "wholes": fmt(N["wholes"]), "listed": fmt(N["listed"]), "made": fmt(N["made"]),
            "search": fmt(N["search"]), "thirds": fmt(N["thirds"]), "pairs": fmt(N["pairs"]),
            "pairpass": fmt(N["pair_pass"]), "self0": fmt(N["self_by_q"].get("0", 0)),
            "pa": fmt(N["kinds"].get("particleAnti", 0)), "selfflag": fmt(N["kinds"].get("self", 0)),
            "selfanti": fmt(N["kinds"].get("selfWithAnti", 0))}
    for m in range(-2, 3):
        for k in "wlcs":
            nums["%s%+d" % (k, m)] = fmt(N["%s%+d" % (k, m)])
    for k, v in N["pa_by_q"].items():
        nums["pa" + k.replace("/", "_")] = fmt(v)
    chunks = []
    for p in PARTS:
        with open(os.path.join(DOC, "parts", p), encoding="utf-8") as fh:
            chunks.append(fh.read())
    page = "\n".join(chunks)
    page = re.sub(r"\{\{CARRY:(\w+)\}\}", lambda m: carried[m.group(1)], page)
    page = page.replace("{{FIG:C}}", fig_c(N)).replace("{{FIG:D}}", fig_d(N, basis)).replace("{{FIG:E}}", fig_e(N))
    page = re.sub(r"\{\{PUB:([^:}]+):([^}]+)\}\}", lambda m: pub(m.group(1), m.group(2)), page)
    page = re.sub(r"\{\{ROOT:([^:}]+):([^}]+)\}\}", lambda m: root(m.group(1), m.group(2)), page)
    page = re.sub(r"\{\{DRAFT:([^}]+)\}\}", lambda m: draft(m.group(1)), page)
    page = re.sub(r"\{\{N:([^}]+)\}\}", lambda m: nums[m.group(1)], page)
    left = re.findall(r"\{\{[^}]*\}\}", page)
    if left:
        raise SystemExit("placeholders left: %s" % left[:5])
    with open(PAGE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    os.makedirs(WORK, exist_ok=True)
    with open(os.path.join(WORK, "census_numbers.txt"), "w", encoding="utf-8", newline="\n") as fh:
        for k, v in N.items():
            fh.write("%s: %s\n" % (k, v))
        fh.write("left out of equation (5)'s paragraph on P1's default: %s\n" % raw["eq5_left_out"])
    print("wrote", PAGE, len(page.encode("utf-8")), "bytes")
    print({k: N[k] for k in ("wholes", "listed", "made", "search", "thirds", "pairs", "pair_pass", "kinds",
                             "pa_by_q", "self_by_q", "pair_fail", "outside")})
    return 0


if __name__ == "__main__":
    sys.exit(main())
