# extract_cards.py: the Lean declarations that the page wf-curvature cites, read at the release tag of the
# public repository lean-proofs (git show TAG:path, so the text is exactly what the page's links open).
# Adapted from GR-Dec 3\doc3\tools\extract_cards.py (its idea: one card per cited name, character for
# character); doc3 is not changed. Writes ..\cards.json. Read only otherwise.
# Run: python -I -B -X utf8 extract_cards.py
import hashlib
import json
import os
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
CLONE = r"SITES\lean-proofs"
TAG = "gr-site-v2.26.0"
SUB = "general-relativity/"
URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/%s/general-relativity/" % TAG

# (name, file under general-relativity/)
CITED = [
    ("pd", "Proofs/ConservationDoesNotImplyEinstein.lean"),
    ("metricInv", "Proofs/ConservationDoesNotImplyEinstein.lean"),
    ("christoffel", "Proofs/ConservationDoesNotImplyEinstein.lean"),
    ("riemann", "Proofs/ConservationDoesNotImplyEinstein.lean"),
    ("ricci", "Proofs/ConservationDoesNotImplyEinstein.lean"),
    ("scalarCurv", "Proofs/ConservationDoesNotImplyEinstein.lean"),
    ("IsC3MetricOn", "Proofs/BianchiGeneral.lean"),
    ("placeOf", "Proofs/General/DoesNotImply.lean"),
    ("arrangementMetric", "Proofs/General/DoesNotImply.lean"),
    ("arrangementMetric_det", "Proofs/General/DoesNotImply.lean"),
    ("christoffel_blocks", "Proofs/General/Curvature.lean"),
    ("StillArrangement", "Proofs/General/Curvature.lean"),
    ("covHess", "Proofs/General/Curvature.lean"),
    ("covHess_spatial", "Proofs/General/Curvature.lean"),
    ("ricci_00", "Proofs/General/Curvature.lean"),
    ("still_metric_curvature", "Proofs/General/Curvature.lean"),
    ("riemannLow", "Proofs/General/Curvature.lean"),
    ("curvPlane", "Proofs/General/Curvature.lean"),
    ("clock_curv", "Proofs/General/Curvature.lean"),
    ("clock_curv_sum", "Proofs/General/Curvature.lean"),
    ("space_curv_across", "Proofs/General/Curvature.lean"),
    ("clockCurvAt", "Proofs/General/CurvatureAlongPaths.lean"),
    ("clock_along_straightest_path", "Proofs/General/CurvatureAlongPaths.lean"),
    ("clock_curv_from_factor", "Proofs/General/CurvatureAlongPaths.lean"),
    ("fdrIntegral", "Proofs/General/Scale.lean"),
    ("bridgeFactor", "Proofs/General/Scale.lean"),
    ("bridge_between_two_places", "Proofs/General/Scale.lean"),
    ("clockStep_from_conservation", "Proofs/General/Clock.lean"),
    ("lapBeltrami", "Proofs/FieldEquations/CurvatureForm.lean"),
    ("laplacian_divergence_form", "Proofs/General/FieldEquations.lean"),
    ("conserved_iff_clock_curvature_totals", "Proofs/General/FieldEquations.lean"),
    ("ray_frequency_from_crests", "Proofs/General/FieldEquations.lean"),
]

DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)")
TOP = re.compile(r"^(?:/-|@\[|(?:private|protected|noncomputable|partial)\s|(?:theorem|lemma|def|abbrev|instance|"
                 r"structure|example|class|inductive|axiom|opaque|end|namespace|section|open|variable|include)\b|#)")


def show(path):
    r = subprocess.run(["git", "-C", CLONE, "show", "%s:%s%s" % (TAG, SUB, path)],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit("git show failed for %s: %s" % (path, r.stderr.strip()))
    return r.stdout.replace("\r", "")


def namespaces_at(lines, idx):
    """The namespaces open at line idx (0-based), from namespace/end lines (sections are skipped)."""
    stack = []
    for ln in lines[:idx]:
        m = re.match(r"^namespace\s+(\S+)", ln)
        if m:
            stack.append(("ns", m.group(1)))
            continue
        m = re.match(r"^section\b\s*(\S*)", ln)
        if m:
            stack.append(("sec", m.group(1)))
            continue
        m = re.match(r"^end\b\s*(\S*)", ln)
        if m and stack:
            stack.pop()
    return [n for k, n in stack if k == "ns"]


def card(name, path, text):
    lines = text.split("\n")
    hits = [i for i, ln in enumerate(lines) if (lambda d: d and d.group(2) == name)(DECL.match(ln))]
    if len(hits) != 1:
        raise SystemExit("%s in %s: %d declarations" % (name, path, len(hits)))
    i = hits[0]
    kind = DECL.match(lines[i]).group(1)
    # the statement: theorems up to ":= by" or ":="; definitions and structures whole, up to the next
    # top-level item or blank line
    out = []
    j = i
    if kind in ("theorem", "lemma"):
        while j < len(lines):
            ln = lines[j]
            k = ln.find(":= by")
            if k < 0:
                k = ln.find(":=")
            if k >= 0:
                out.append(ln[:k].rstrip() + " :=")
                break
            out.append(ln)
            j += 1
    else:
        out.append(lines[j])
        j += 1
        while j < len(lines) and lines[j].strip() and not TOP.match(lines[j]):
            out.append(lines[j])
            j += 1
    # the docstring directly above (attributes may stand between)
    k = i - 1
    while k >= 0 and lines[k].startswith("@["):
        k -= 1
    doc = None
    if k >= 0 and lines[k].rstrip().endswith("-/"):
        e = k
        while k >= 0 and "/--" not in lines[k]:
            k -= 1
        if k >= 0:
            d = "\n".join(lines[k:e + 1])
            d = d[d.index("/--") + 3:]
            d = d[:d.rindex("-/")]
            doc = d.strip()
    ns = namespaces_at(lines, i)
    stmt = "\n".join(out)
    return {"name": name, "full": ".".join(ns + [name]), "kind": kind, "line": i + 1, "file": path,
            "statement": stmt, "doc": doc, "url": URL + path + "#L%d" % (i + 1),
            "stmt_sha256": hashlib.sha256(stmt.encode("utf-8")).hexdigest()}


def main():
    cache = {}
    cards = []
    for name, path in CITED:
        if path not in cache:
            cache[path] = show(path)
        cards.append(card(name, path, cache[path]))
    head = subprocess.run(["git", "-C", CLONE, "rev-parse", TAG + "^{commit}"],
                          capture_output=True, text=True).stdout.strip()
    data = {"source": "lean-proofs at tag %s (%s), read with git show" % (TAG, head), "tag": TAG,
            "url_base": URL, "cards": cards}
    with open(os.path.join(ART, "cards.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
    for c in cards:
        print("%-40s %-50s line %5d  %s" % (c["name"], c["file"], c["line"], c["kind"]))
    print("cards:", len(cards), "tag", TAG, head[:8])


if __name__ == "__main__":
    main()
