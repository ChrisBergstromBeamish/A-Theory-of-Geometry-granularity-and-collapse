# build.py: assemble the page wf-curvature from its parts.
# Adapted from GR-Dec 3\doc3\tools\build.py (its placeholders, its cards and its status words); doc3 is not
# changed. This program:
#   1. reads ..\cards.json (written by extract_cards.py at the release tag of lean-proofs);
#   2. writes Appendix C (every cited declaration: name, kind, status, statement, docstring, file and line,
#      copied character for character and only HTML-escaped), Section 5's table and the counts;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html, written by make_figs.py);
#   4. fills the placeholders of the hand-written parts:
#        {{G:name}}    a link to the declaration at its line, at the release tag (the text is the name);
#        {{GS:name}}   the same followed by its status word;
#        {{C:name}}    a link to the name's card in Appendix C;
#        {{PP:F.md|t}} a link to the physics proof F.md (physics-proofs, the same release tag);
#        {{D6:id|t}}   a link to Document 6 on the relativity site, at the anchor id;
#        {{AX:id|t}}   a link to the axioms page on the relativity site, at the anchor id;
#   5. joins the parts into ..\wf-curvature.html.
# A name or a placeholder that cannot be resolved stops the build.
# Run: python -I -B -X utf8 build.py
import html
import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "wf-curvature.html")
GRTOOLS = r"GR\project\tools"
TAG = "gr-site-v2.26.0"
PP_URL = "https://github.com/ChrisBergstromBeamish/physics-proofs/blob/%s/general-relativity/Proofs/General/" % TAG
SITE = "https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-Conserve-Energy/"
D6_URL = SITE + "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html"
AX_URL = SITE + "AXIOMS_GR_v0.4.html"

ORDER = ["p00_head.html", "p01_style.html", "p02_open.html", "p03_against.html", "p05_s1.html",
         "p06_s2.html", "p07_s3.html", "p08_s4.html", "p09_s5.html", "p10_s6.html", "p11_s7.html",
         "p12_appx.html"]

# Status words (WORDS.md, "Labels for premises"): PROVED (built, kernel-checked, independently reviewed);
# PROVED, REVIEW PENDING; DEFINITION. The reviews, as the library's records give them (doc3\tools\build.py,
# REVIEW_OF and REVIEWED_BY_NAME, 4 December 2026; the public README of lean-proofs, rows of Curvature,
# CurvatureAlongPaths, Scale, FieldEquations, Clock):
REVIEW_OF_FILE = {
    "Proofs/General/Curvature.lean": "REV-9, its corrections applied",
    "Proofs/General/DoesNotImply.lean": "REV-8, its corrections applied",
}
REVIEW_BY_NAME = {
    ("clock_along_straightest_path", "Proofs/General/CurvatureAlongPaths.lean"): "REV-10, its corrections applied",
    ("clock_curv_from_factor", "Proofs/General/CurvatureAlongPaths.lean"): "REV-10, its corrections applied",
    ("bridge_between_two_places", "Proofs/General/Scale.lean"): "REV-9, REV-10, its corrections applied",
    ("clockStep_from_conservation", "Proofs/General/Clock.lean"): "REV-10, its corrections applied",
    ("laplacian_divergence_form", "Proofs/General/FieldEquations.lean"): "REV-10, its corrections applied",
    ("conserved_iff_clock_curvature_totals", "Proofs/General/FieldEquations.lean"): "REV-10, its corrections applied",
}
# Written from a review's own correction (REV-13, R13-29) and copied into the library with no second reader on
# file (LEAN-OPEN 4.2): PROVED, REVIEW PENDING.
PENDING_BY_NAME = {("ray_frequency_from_crests", "Proofs/General/FieldEquations.lean")}

# The point each declaration serves, for Appendix C and Section 5
POINT = {
    "pd": "3.1", "metricInv": "3.1", "christoffel": "3.1", "riemann": "3.1", "ricci": "3.1", "scalarCurv": "3.1",
    "IsC3MetricOn": "3.1", "placeOf": "3.1", "arrangementMetric": "3.1", "arrangementMetric_det": "3.1",
    "christoffel_blocks": "3.2", "StillArrangement": "3.2", "covHess": "3.2", "covHess_spatial": "3.2",
    "ricci_00": "3.2", "still_metric_curvature": "3.2", "riemannLow": "3.2", "curvPlane": "3.2", "clock_curv": "3.2",
    "clock_curv_sum": "3.2, 3.5", "space_curv_across": "3.2",
    "clockCurvAt": "3.3", "clock_along_straightest_path": "3.3", "clock_curv_from_factor": "3.3",
    "fdrIntegral": "3.3", "bridgeFactor": "3.3", "bridge_between_two_places": "3.3",
    "clockStep_from_conservation": "3.3", "ray_frequency_from_crests": "3.4 (the search of gate test G2)",
    "lapBeltrami": "3.5", "laplacian_divergence_form": "3.5", "conserved_iff_clock_curvature_totals": "3.5",
}

E = html.escape
KIND = {"theorem": "theorem", "lemma": "theorem", "def": "definition", "abbrev": "definition",
        "structure": "definition (structure)", "class": "definition (class)"}
PILL = {"DEFINITION": "df", "PROVED": "fixed", "PROVED, REVIEW PENDING": "rp"}


def is_thm(kind):
    return kind in ("theorem", "lemma")


def status(c):
    if not is_thm(c["kind"]):
        return "DEFINITION", None
    key = (c["name"], c["file"])
    if key in PENDING_BY_NAME:
        return "PROVED, REVIEW PENDING", None
    if key in REVIEW_BY_NAME:
        return "PROVED", REVIEW_BY_NAME[key]
    if c["file"] in REVIEW_OF_FILE:
        return "PROVED", REVIEW_OF_FILE[c["file"]]
    raise SystemExit("no review record for %s in %s: add it or mark it pending" % (c["name"], c["file"]))


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def lean_text(text):
    """Lean source for a <pre>: every character as in the source, only HTML-escaped, marked up as code."""
    out = []
    for ln in text.replace("\r", "").split("\n"):
        segs = ln.split("`")
        parts = []
        for i, s in enumerate(segs):
            if i % 2 == 0:
                parts.append(("<code>%s</code>" % E(s)) if s else "")
            else:
                parts.append(E(s))
        line = "`".join(parts)
        if len(segs) % 2 == 0:
            line += "<code></code>"
        out.append(line)
    return "\n".join(out)


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s in %s" % (name, PARTS))
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def held_docstrings(cards):
    """Docstrings that the project's word check or number check flags, or that hold a message number or a local
    path: their cards show the statement only (as doc3's build does)."""
    sys.path.insert(0, GRTOOLS)
    from check_numbers import APPROX, CHOICE, VALUE, ALLOW, quote_spans  # read only
    from check_words import WORDS, CODE_SPAN, IDENT  # read only
    held = {}
    for c in cards:
        for ln in (c["doc"] or "").split("\n"):
            quotes = quote_spans(ln)
            allowed = [(m.start(), m.end()) for m in ALLOW.finditer(ln)]
            transitive = "transitive argument" in ln.lower()
            for kind, pat in (("APPROX", APPROX), ("CHOICE", CHOICE), ("VALUE", VALUE)):
                for m in pat.finditer(ln):
                    a = m.start()
                    if "The author (" in ln[:a] or any(q0 < a < q1 for q0, q1 in quotes):
                        continue
                    if kind != "APPROX" and (transitive or any(x0 <= a < x1 for x0, x1 in allowed)):
                        continue
                    held.setdefault(c["name"], []).append((kind, m.group(0), ln.strip()))
            for pat, _instead in WORDS:
                for m in re.finditer(pat, ln, flags=re.I):
                    a = m.start()
                    if any(s.start() <= a < s.end() for s in CODE_SPAN.finditer(ln)):
                        continue
                    if any(s.start() <= a < s.end() for s in IDENT.finditer(ln)) or "The author (" in ln[:a]:
                        continue
                    held.setdefault(c["name"], []).append(("WORD", m.group(0), ln.strip()))
            for m in re.finditer(r"msg_\d+|[A-Za-z]:\\|\\Users\\", ln):
                held.setdefault(c["name"], []).append(("MSG/PATH", m.group(0), ln.strip()))
    return held


def main():
    with open(os.path.join(ART, "cards.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    if data.get("tag") != TAG:
        raise SystemExit("cards.json was read at %s, not %s: run extract_cards.py" % (data.get("tag"), TAG))
    cards = data["cards"]
    by = {}
    for c in cards:
        if c["name"] in by:
            raise SystemExit("two cards named " + c["name"])
        by[c["name"]] = c
    held = held_docstrings(cards)

    def gl_line(c):
        w, rev = status(c)
        revtxt = (" (%s)" % rev) if rev else ""
        return ('<p class="gl">%s · %s%s · serves %s · <a class="ll" href="%s"><code>%s</code>, line %d</a></p>'
                % (KIND.get(c["kind"], c["kind"]), pill(w), E(revtxt), E(POINT.get(c["name"], "—")), E(c["url"]),
                   E(c["file"]), c["line"]))

    def card_html(c):
        parts = ['<div class="card" id="c-%s">' % E(c["name"]), '<h3><code>%s</code></h3>' % E(c["full"]),
                 gl_line(c),
                 '<div class="cp"><b>Statement</b><pre class="src">%s</pre></div>' % lean_text(c["statement"])]
        if c["doc"] and c["name"] in held:
            parts.append('<div class="cp"><b>Docstring</b> at the link, directly above the statement. It is not '
                         "printed here because the library's own words in it hold words, numbers or a message "
                         "number that this page's checks flag; it carries nothing.</div>")
        elif c["doc"]:
            parts.append('<div class="cp"><b>Docstring</b><pre class="src">%s</pre></div>' % lean_text(c["doc"]))
        else:
            parts.append('<div class="cp"><b>Docstring</b> none in the source.</div>')
        parts.append("</div>")
        return "\n".join(parts)

    order = sorted(cards, key=lambda c: (POINT.get(c["name"], "9"), c["file"], c["line"]))
    appx = "\n".join(card_html(c) for c in order)
    words = Counter(status(c)[0] for c in cards)
    n_thm = sum(1 for c in cards if is_thm(c["kind"]))
    rows = []
    for c in order:
        if not is_thm(c["kind"]):
            continue
        w, rev = status(c)
        rows.append('<tr><td>%s</td><td><a class="ll" href="%s"><code>%s</code></a> (<a href="#c-%s">card</a>)</td>'
                    '<td><code>%s</code>, line %d</td><td>%s</td><td>%s</td></tr>'
                    % (E(POINT.get(c["name"], "—")), E(c["url"]), E(c["name"]), E(c["name"]),
                       E(c["file"].split("Proofs/")[-1]), c["line"], pill(w), E(rev or "to come")))
    s5 = "\n".join(rows)

    text = ""
    for name in ORDER:
        t = read_part(name)
        text += t if t.endswith("\n") else t + "\n"
    for fig in sorted(set(re.findall(r"<!--FIG ([A-Za-z0-9_-]+)-->", text))):
        text = text.replace("<!--FIG %s-->" % fig, read_part("fig_%s.html" % fig))

    used = Counter()

    def rep_g(m):
        n = m.group(2)
        if n not in by:
            raise SystemExit("{{%s:%s}}: no card (add it to extract_cards.py)" % (m.group(1), n))
        used[n] += 1
        c = by[n]
        s = '<a class="ll" href="%s"><code>%s</code></a>' % (E(c["url"]), E(n))
        if m.group(1) == "GS":
            s += " " + pill(status(c)[0])
        return s

    def rep_c(m):
        n = m.group(1)
        if n not in by:
            raise SystemExit("{{C:%s}}: no card" % n)
        return '<a href="#c-%s">its card</a>' % E(n)

    def rep_pp(m):
        f, t = m.group(1).strip(), m.group(2).strip()
        if not re.fullmatch(r"[A-Za-z]+\.md", f):
            raise SystemExit("{{PP:%s}}: a file name of physics-proofs/general-relativity/Proofs/General/" % f)
        return '<a class="pp" href="%s%s">%s</a>' % (PP_URL, f, E(t))

    def rep_site(url):
        def rep(m):
            a, t = m.group(1).strip(), m.group(2).strip()
            return '<a class="site" href="%s%s">%s</a>' % (url, ("#" + a) if a else "", t)
        return rep

    text = re.sub(r"\{\{(GS|G):([^}|]+)\}\}", rep_g, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{PP:([^}|]+)\|([^}]+)\}\}", rep_pp, text)
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_site(D6_URL), text)
    text = re.sub(r"\{\{AX:([^}|]*)\|([^}]+)\}\}", rep_site(AX_URL), text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # the generated parts last, so that the Lean's own text is never read as a placeholder
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", s5)
    text = text.replace("<!--NCARDS-->", str(len(cards))).replace("<!--NTHM-->", str(n_thm))
    text = text.replace("<!--NDEF-->", str(len(cards) - n_thm)).replace("<!--NPENDING-->",
                                                                          str(words["PROVED, REVIEW PENDING"]))
    text = text.replace("<!--NPROVED-->", str(words["PROVED"]))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|N[A-Z]+)[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    with open(os.path.join(ART, "DOCSTRINGS_HELD.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("Docstrings of cited Lean declarations held at the link (their cards print the statement only),\n"
                 "with the hit that holds each. Written by tools\\build.py at each build.\n\n")
        for n, hits in sorted(held.items()):
            for kind, word, ln in hits:
                fh.write("%s\t%s\t%s\t%s\n" % (n, kind, word, ln))
    never = [c["name"] for c in cards if not used[c["name"]]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "cards", len(cards), "theorems", n_thm, "proved", words["PROVED"],
          "review pending", words["PROVED, REVIEW PENDING"], "definitions", len(cards) - n_thm)
    print("docstrings held:", ", ".join(sorted(held)) or "none")
    if never:
        print("cards with no link in the hand-written text (Appendix C only):", ", ".join(never))


if __name__ == "__main__":
    main()
