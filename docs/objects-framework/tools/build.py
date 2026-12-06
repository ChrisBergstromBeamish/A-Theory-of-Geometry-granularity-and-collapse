# build.py: joins ..\parts\ into ..\objects-framework.html and fills the placeholders of Appendix C
# (each frozen Lean statement, character for character, from theory_repo\freeze_cores\Round3_TimeCore.lean;
# each hash from theory_repo\plan\FROZEN.json, field sha256_full). Adapted from doc3\tools\build.py
# (6 December 2026): no stubs file, no cards.json; the page's other parts are written by the builder.
# Run: python -I -B -X utf8 build.py
import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(ART))
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "objects-framework.html")
CORE = os.path.join(TR, "freeze_cores", "Round3_TimeCore.lean")
FROZEN = os.path.join(TR, "plan", "FROZEN.json")
ORDER = ["p00_head.html", "p01_style.html", "p02a_style.html", "p02b_style.html", "p03_open.html",
         "p04_s1.html", "p05_s2.html", "p06_s3.html", "p07_s4.html", "p08_s5.html", "p09_s6.html",
         "p10_s7.html", "p11_appx.html", "p12_tail.html"]


def statements():
    """name -> the statement's text in the frozen core: a theorem from its keyword to the line that
    ends with ':= by' (that ':= by' cut off); the definition `account` whole."""
    with open(CORE, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    out = {}
    i = 0
    while i < len(lines):
        m = re.match(r"^(theorem|noncomputable def)\s+([^\s:({\[]+)", lines[i])
        if not m:
            i += 1
            continue
        name = m.group(2)
        block = []
        j = i
        while j < len(lines):
            block.append(lines[j])
            if m.group(1) == "theorem" and lines[j].rstrip().endswith(":= by"):
                break
            if m.group(1) == "noncomputable def" and lines[j].strip() == "" :
                block.pop()
                break
            j += 1
        text = "\n".join(block)
        if m.group(1) == "theorem":
            text = text.rstrip()
            assert text.endswith(":= by"), name
            text = text[: -len(":= by")].rstrip()
        out[name] = text
        i = j + 1
    return out


def hashes():
    with open(FROZEN, encoding="utf-8") as fh:
        rows = json.load(fh)["rows"]
    return {r["name"]: r.get("sha256_full") or r.get("sha256") for r in rows if r.get("doc") == "objects-framework"}


def main():
    page = []
    for name in ORDER:
        with open(os.path.join(PARTS, name), encoding="utf-8") as fh:
            page.append(fh.read())
    text = "".join(page)
    st = statements()
    hs = hashes()
    for name in re.findall(r"\{\{CARD:([^}]+)\}\}", text):
        text = text.replace("{{CARD:%s}}" % name, html.escape(st[name], quote=False))
    for name in re.findall(r"\{\{SHA:([^}]+)\}\}", text):
        text = text.replace("{{SHA:%s}}" % name, hs[name])
    left = re.findall(r"\{\{[A-Za-z0-9_:]+\}\}", text)
    if left:
        raise SystemExit("placeholders left: %s" % sorted(set(left)))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote", OUT, len(text), "characters;", len(st), "statements read from the frozen core")


if __name__ == "__main__":
    main()
