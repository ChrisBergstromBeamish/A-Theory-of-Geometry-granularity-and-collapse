"""CHECK-COSMO-CLOSURE: extract the plain text of the three August documents and the readme,
section by section, so that every quotation in PART_A_RECOVERY.md and PART_B_CLOSURE.md can be
looked up word for word at its place. Equations (images in the HTML) are kept as their LaTeX alt
text between $...$. Nothing here interprets the source.

Run: python -I -B -X utf8 extract_sources.py <archive folder> <output folder>
"""
import html
import re
import sys
from pathlib import Path

src = Path(sys.argv[1])
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)


def to_text(raw):
    raw = re.sub(r"<(script|style)\b.*?</\1>", " ", raw, flags=re.S | re.I)
    # equations: images whose alt text is LaTeX
    raw = re.sub(r'<img\b[^>]*?\balt="([^"]*)"[^>]*>', lambda m: " $" + html.unescape(m.group(1)) + "$ ", raw, flags=re.S | re.I)
    # MathML annotations (the dossier): keep annotation text, if any
    raw = re.sub(r"<annotation\b[^>]*>(.*?)</annotation>", lambda m: " $" + m.group(1) + "$ ", raw, flags=re.S | re.I)
    # section starts
    raw = re.sub(r'<section\b[^>]*\bid="([^"]+)"[^>]*>', lambda m: "\n\n@@SECTION " + m.group(1) + "\n", raw, flags=re.I)
    raw = re.sub(r"<(br|p|li|h[1-6]|div|tr|section)\b[^>]*>", "\n", raw, flags=re.I)
    raw = re.sub(r"<[^>]+>", "", raw)
    txt = html.unescape(raw)
    txt = re.sub(r"[ \t\r\f\v]+", " ", txt)
    txt = re.sub(r"\n\s*\n+", "\n", txt)
    return txt


for name in ["observable_record_horizon_complete_derivation_v2.html",
             "EARLY_UNIVERSE_FROM_PROCESS_FULL_THEORETICAL_DOSSIER_V1_IPHONE_SAFE_NATIVE_MATHML.html",
             "02_Cosmology_Observability_First_and_Standard_Replay.html"]:
    raw = (src / name).read_text(encoding="utf-8", errors="strict")
    (out / (name + ".txt")).write_text(to_text(raw), encoding="utf-8")
    print(name, "->", len(to_text(raw)), "characters")
(out / "readme.txt").write_text((src / "readme.txt").read_text(encoding="utf-8"), encoding="utf-8")
print("END extract_sources.py")
