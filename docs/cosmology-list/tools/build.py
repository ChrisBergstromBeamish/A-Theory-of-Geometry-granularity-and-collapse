# build.py: joins ..\parts\ into ..\cosmology-list.html.
# Adapted on 6 December 2026 (BUILD wave 8) from docs\unify-electrostatics\tools\build.py, itself adapted from
# GR-Dec 3\doc3\tools\build.py by way of docs\force-electrostatic-overlap\tools; none of those is changed.
# This document has no frozen statements of its own (plan\FROZEN.json has no row of it), so there is no
# Appendix C to generate; the page is the parts joined in the article template's order.
# Run: python -I -B -X utf8 build.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
DOC_ID = "cosmology-list"
PAGE = os.path.join(DOC, DOC_ID + ".html")
PARTS = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html",
         "p05_s3.html", "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html",
         "p11_tail.html"]


def main():
    chunks = []
    for p in PARTS:
        with open(os.path.join(DOC, "parts", p), encoding="utf-8") as fh:
            chunks.append(fh.read())
    page = "\n".join(chunks)
    left = re.findall(r"\{\{[^}]*\}\}", page)
    if left:
        raise SystemExit("placeholders left: %s" % left[:5])
    with open(PAGE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    print("wrote", PAGE, len(page.encode("utf-8")), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
