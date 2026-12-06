# build.py: joins ..\parts\ into ..\space-flavour.html. Adapted from doc3\tools\build.py by way of
# object-geometry's build.py (6 December 2026); neither is changed. It also
#   - writes parts\p04b_summary.html from the published summary (make_summary_part.py);
#   - fills {{S5_TABLE}} (Section 5) from lean_rows.ROWS;
#   - fills {{APPX_D}} (Appendix D) with each statement of lean_rows.APPX_D, character for character,
#     from the public file at its tag (git show; read only);
#   - fills {{SUMMARY_SCRIPT}} with the published summary's own script, unchanged (it draws the
#     gallery and the animation of Section 1's second and third figures).
# No Lean is built and no stubs file is read.
# Run: python -I -B -X utf8 build.py
import html as H
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "space-flavour.html")
sys.path.insert(0, HERE)
import lean_rows as LR  # noqa: E402
import make_summary_part  # noqa: E402

CLONE = {"PRL": (r"SITES\particle-reconstruction-lean-proofs", "v1.2.0"),
         "GRL": (r"SITES\lean-proofs", "gr-site-v2.26.0")}
ORDER = ["p00_head.html", "p01_style.html", "p02a_style.html", "p02b_style.html", "p03_open.html",
         "p04a_s1.html", "p04b_summary.html", "p04c_figs.html", "p05_s2.html", "p06_s3.html", "p07_s4.html",
         "p08_s5.html", "p09_s6.html", "p10_s7.html", "p11_appx.html", "p12_tail.html"]


def git_show(where, path):
    repo, tag = CLONE[where]
    r = subprocess.run(["git", "-C", repo, "show", "%s:%s" % (tag, path)], capture_output=True)
    if r.returncode:
        raise SystemExit("git show failed: %s %s" % (where, path))
    return r.stdout.decode("utf-8")


def url(where, path, line):
    base = LR.PRL if where == "PRL" else LR.GRL
    return "%s%s#L%d" % (base, path, line)


def name_html(n):
    m = re.match(r"^([cf]\d) (\S+)$", n)
    if m:
        return "%s <code>%s</code>" % (m.group(1), H.escape(m.group(2)))
    if re.match(r"^[A-Za-z_.][A-Za-z0-9_.]*$", n):
        return "<code>%s</code>" % H.escape(n)
    return H.escape(n)


def s5_table():
    out = []
    for k, names, where, decl, status, gap in LR.ROWS:
        nm = ", ".join(name_html(n) for n in names)
        if where is None:
            loc = "—"
        else:
            w, path, line = where
            if w in ("PRL", "GRL"):
                loc = '<a class="ll" href="%s" title="%s">%s, line %d</a>' % (
                    url(w, path, line), H.escape(path), H.escape("/".join(path.split("/")[-2:])), line)
            elif w == "GB4":
                loc = '<a href="%s">GeneralBatch4.lean</a> (working copy; line %d)' % (path, line)
            else:
                loc = "not public: <code>%s</code>, line %d (patterns root)" % (H.escape(path), line)
        out.append("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (k, nm, loc, status, gap))
    return "\n".join(out)


def statement(src, line):
    lines = src.split("\n")
    i = line - 1
    first = lines[i].strip()
    got = []
    if re.match(r"^(noncomputable\s+)?def\s", first):
        while i < len(lines) and lines[i].strip():
            got.append(lines[i])
            i += 1
        return "\n".join(got)
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        got.append(ln)
        if not s.startswith("let ") and (s.endswith(":=") or ":= by" in s):
            cut = ln.index(":= by") + 2 if ":= by" in ln else ln.rindex(":=") + 2
            got[-1] = ln[:cut]
            break
        i += 1
    return "\n".join(got)


def appx_d():
    out = []
    for where, path, line, label in LR.APPX_D:
        src = git_show(where, path)
        st = statement(src, line)
        out.append('<p class="tag">%s · <a href="%s">%s, line %d</a></p>\n<pre>%s</pre>'
                   % (H.escape(label), url(where, path, line), H.escape(path), line, H.escape(st)))
    return "\n".join(out)


def summary_script():
    with open(make_summary_part.SRC, encoding="utf-8") as fh:
        src = fh.read()
    a = src.index("<script>")
    b = src.index("</script>") + len("</script>")
    return src[a:b]


def main():
    make_summary_part.main()
    page = []
    for name in ORDER:
        with open(os.path.join(PARTS, name), encoding="utf-8") as fh:
            page.append(fh.read())
    html = "".join(page)
    fills = {"S5_TABLE": s5_table(), "APPX_D": appx_d(), "SUMMARY_SCRIPT": summary_script()}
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
