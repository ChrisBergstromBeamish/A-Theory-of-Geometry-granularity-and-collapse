"""CHECK-COSMO-CLOSURE: look up, word for word, the quotations that PART_A_RECOVERY.md section 4.3
attributes to the 16 to 17 October session (management's text), in the session transcript.
Prints, for each quotation, whether it occurs and the timestamp of the first message that holds it.

Run: python -I -B -X utf8 transcript_quotes.py <transcript.jsonl>
"""
import json
import sys

path = sys.argv[1]
quotes = [
    "I couldn't find the cosmology explanation you mean",
    "my extrapolation, not your result",
    "Your quick explanation maps onto them exactly",
    "granularity reaches infinity, then we can measure one point",
    "In the August paper the ball's size, T_H = 13.8 Gyr, is put in by hand",
    "each energy has its own ball, with its own size",
    "corresponds to the *smallest* possible transition energy, ħ/T_H ≈ 10⁻³³ eV, not the largest",
    "The record ball for transition energy E has a size set by ħc/E",
    "Status: dimensional analysis, not yet data",
    "Resolving a distinction farther back needs a more energetic transition",
]


def texts(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from texts(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from texts(v)


found = {q: None for q in quotes}
with open(path, encoding="utf-8", errors="replace") as fh:
    for line in fh:
        try:
            rec = json.loads(line)
        except Exception:
            continue
        ts = rec.get("timestamp", "?")
        if not ("2026-10-16" in ts or "2026-10-17" in ts):
            continue
        blob = "\n".join(texts(rec.get("message", {})))
        for q in quotes:
            if found[q] is None and q in blob:
                found[q] = (ts, rec.get("type"))
for q, v in found.items():
    print(("FOUND " + str(v)) if v else "NOT FOUND (exact)", "|", q)
print("END transcript_quotes.py")
