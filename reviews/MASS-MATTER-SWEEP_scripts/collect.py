# MASS-MATTER-SWEEP: collect every use of "mass" / "matter" words in the working text.
# Read only. Writes only inside theory_repo\reviews\MASS-MATTER-SWEEP_scripts\.
# Run: python -I -B -X utf8 collect.py
import os, re, json, html

GR = r"GR"
TR = os.path.join(GR, "theory_repo")
OUTDIR = os.path.dirname(os.path.abspath(__file__))

SKIP_DIRS = ("renders", "sources", "codex")


def skip_name(name):
    n = name.lower()
    return ("before_" in n) or n.startswith("_before") or (".bak" in n)


def html_files(folder):
    out = []
    if not os.path.isdir(folder):
        return out
    for f in sorted(os.listdir(folder)):
        p = os.path.join(folder, f)
        if os.path.isfile(p) and f.lower().endswith(".html") and not skip_name(f):
            out.append(p)
    return out


def md_files(folder):
    out = []
    if not os.path.isdir(folder):
        return out
    for f in sorted(os.listdir(folder)):
        p = os.path.join(folder, f)
        if os.path.isfile(p) and f.lower().endswith(".md") and not skip_name(f):
            out.append(p)
    return out


files = []  # (group, docid, path, kind)

# --- TR docs
DOCS = os.path.join(TR, "docs")
for did in sorted(os.listdir(DOCS)):
    d = os.path.join(DOCS, did)
    if not os.path.isdir(d):
        continue
    parts = os.path.join(d, "parts")
    if os.path.isdir(parts):
        for p in html_files(parts):
            files.append(("TR-docs", did, p, "html"))
    else:
        own = os.path.join(d, did + ".html")
        if os.path.isfile(own):
            files.append(("TR-docs", did, own, "html"))
    spec = os.path.join(d, "SPEC.md")
    if os.path.isfile(spec):
        files.append(("TR-docs", did, spec, "md"))
    for p in md_files(os.path.join(d, "derive")):
        files.append(("TR-docs", did, p, "md"))

# --- TR library, newest of each family (top level only)
LIB = os.path.join(TR, "library")
fam = {}
for f in sorted(os.listdir(LIB)):
    p = os.path.join(LIB, f)
    if not (os.path.isfile(p) and f.endswith(".md")) or skip_name(f):
        continue
    m = re.match(r"(.*?)_v(\d+)\.(\d+)\.md$", f)
    if m:
        key, ver = m.group(1), (int(m.group(2)), int(m.group(3)))
    elif f.startswith("ANCHORS_candidate"):
        key = "ANCHORS_candidate"
        ver = (2, 0) if f.startswith("ANCHORS_candidate2") else (1, 0)
    else:
        key, ver = f, (0, 0)
    if key not in fam or ver > fam[key][0]:
        fam[key] = (ver, p)
for key in sorted(fam):
    files.append(("TR-library", "library", fam[key][1], "md"))

# --- TR reviews TRIAGE-*.md
REV = os.path.join(TR, "reviews")
for f in sorted(os.listdir(REV)):
    if f.startswith("TRIAGE-") and f.endswith(".md") and not skip_name(f):
        files.append(("TR-reviews", "reviews", os.path.join(REV, f), "md"))

# --- TR register.json (text fields)
files.append(("TR-register", "register", os.path.join(TR, "register.json"), "json"))

# --- GR documents 1 to 12 (page source = parts)
GRMAP = {"doc1": "Document 1", "doc2": "Document 2", "doc3": "Document 3", "doc5": "Document 5",
         "doc6": "Document 6", "doc7": "Document 9", "doc8": "Document 10", "doc9": "Document 12",
         "doc10": "Document 11", "doc11": "Document 7", "doc12": "Document 8"}
for folder, docname in GRMAP.items():
    for p in html_files(os.path.join(GR, folder, "parts")):
        files.append(("GR-docs", "%s (%s)" % (docname, folder), p, "html"))
for sub in ("ce1", "ce2", "ce3", "common"):
    for p in html_files(os.path.join(GR, "doc3", "pages", sub)):
        files.append(("GR-docs", "Document 3 (doc3, counterexample page %s)" % sub, p, "html"))

# --- Read-only by rule
RO = [
    ("RO-registry", r"RULES\PHYSICS_SPRINT_ONE_v0.1\THINGS_THAT_JUST_ARE.md", "md"),
    ("RO-GR_PROMPT", r"RULES\GR_PROMPT.md", "md"),
    ("RO-axioms", os.path.join(GR, "AXIOMS_GR_v0.4.html"), "html"),
    ("RO-axioms", r"LEAN\patterns\reports\unified\axioms_premises\PRINCIPLES_DRAFT_v0.6.md", "md"),
    ("RO-axioms", r"LEAN\patterns\reports\unified\axioms_premises\A3_AND_P0_v0.6.md", "md"),
    ("RO-axioms", r"LEAN\patterns\reports\unified\axioms_premises\SECONDARY_AXIOMS_v0.6.md", "md"),
    ("RO-axioms", r"LEAN\patterns\reports\unified\axioms_premises\AXIOM_STANDING_WAVES_v0.5.md", "md"),
    ("RO-axioms", r"LEAN\patterns\reports\unified\axioms_premises\RETIRED_CONSTRUCTS_v0.1.md", "md"),
    ("RO-axioms", os.path.join(LIB, "edition1_candidate", "PRINCIPLES_DRAFT_v0.7_candidate.md"), "md"),
    ("RO-axioms", os.path.join(LIB, "edition1_candidate", "A3_AND_P0_v0.7_candidate.md"), "md"),
    ("RO-axioms", os.path.join(LIB, "edition1_candidate", "SECONDARY_AXIOMS_v0.7_candidate.md"), "md"),
]
for g, p, k in RO:
    files.append((g, os.path.basename(p), p, k))

# ---------------------------------------------------------------- matching
WORD = re.compile(r"[A-Za-z]*(?:[Mm]ass|MASS|[Mm]atter|MATTER)[A-Za-z]*(?:['\u2019]s)?(?:-energy|-equivalent)?")
NOT_PHYS = re.compile(r"^(massachusetts|amass\w*|massage\w*|massive-?ly?)$", re.I)

IDIOM = [
    r"\bno matter (?:how|what|which|where|when|whether|who|if)\b", r"\bsubject matter\b",
    r"\bfor that matter\b", r"\ba matter (?:of|for)\b", r"\bas a matter of\b",
    r"\ba (?:separate|different|another) matter\b",
    r"\b(?:does|do|did|doesn['\u2019]t|don['\u2019]t|didn['\u2019]t|would|will|won['\u2019]t|can|cannot|could|"
    r"should|shouldn['\u2019]t|wouldn['\u2019]t|might|may|must)(?:\s+(?:not|never|really|much|it))?\s+matter\b",
    r"\bmatters\b", r"\bmattered\b",
    r"\bmatter (?:most|more|less|only here|here)\b",
    r"\bhypotheses matter\b",
    r"\btoo small to matter\b",
]
IDIOM_RE = [re.compile(x, re.I) for x in IDIOM]

ATTRIB = re.compile(r"Einstein|Schwarzschild|general relativity|General Relativity|\bGR\b|Newton|textbook|"
                    r"standard model|Standard Model|\bPDG\b|CODATA|\bIAU\b|Kerr|Tolman|Komar|\bADM\b|Bondi|Misner|"
                    r"Wald\b|Hawking|Birkhoff|Lorentz|Dirac|Higgs mechanism|\bQED\b|\bQCD\b|Planck mass|"
                    r"Particle Data|their|his |Weinberg|Landau|Feynman|Kepler|Shapiro|Will\b|Cassini|Mercury|"
                    r"standard physics|established physics|cosmolog|Friedmann|FLRW|\u039bCDM|LCDM", re.I)


def strip_html_line(s):
    s = re.sub(r"<[^>]*>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s)


def quote_spans(t):
    spans = []
    # curly double quotes
    i = 0
    while True:
        a = t.find("\u201c", i)
        if a < 0:
            break
        b = t.find("\u201d", a + 1)
        if b < 0:
            spans.append((a, len(t)))
            break
        spans.append((a, b + 1))
        i = b + 1
    # straight double quotes in pairs
    idx = [m.start() for m in re.finditer(r'"', t)]
    for k in range(0, len(idx) - 1, 2):
        spans.append((idx[k], idx[k + 1] + 1))
    # German / other quotes
    for m in re.finditer(r"\u201e[^\u201c\u201d]*[\u201c\u201d]", t):
        spans.append((m.start(), m.end()))
    for m in re.finditer(r"\u00ab[^\u00bb]*\u00bb", t):
        spans.append((m.start(), m.end()))
    return spans


FULL = [""]


def sentence_of(t, pos):
    # sentence boundaries
    starts = [0] + [m.end() for m in re.finditer(r"(?<=[.!?;:])\s+(?=[A-Z\u201c\"(*\[])", t)]
    s0 = 0
    for st in starts:
        if st <= pos:
            s0 = st
        else:
            break
    nxt = [st for st in starts if st > pos]
    s1 = nxt[0] if nxt else len(t)
    sent = t[s0:s1].strip()
    FULL[0] = sent[:900]
    if len(sent) > 220:
        rel = pos - s0
        a = max(0, rel - 110)
        b = min(len(sent), rel + 110)
        sent = ("\u2026" if a > 0 else "") + sent[a:b].strip() + ("\u2026" if b < len(sent) else "")
    return sent


def lines_of(path, kind):
    with open(path, encoding="utf-8", errors="replace") as fh:
        raw = fh.read().split("\n")
    out = []
    if kind == "json":
        for n, line in enumerate(raw, 1):
            m = re.match(r'\s*"text"\s*:\s*(".*")\s*,?\s*$', line)
            if m:
                try:
                    out.append((n, json.loads(m.group(1)), "text"))
                except Exception:
                    out.append((n, m.group(1), "text"))
        return out
    mode = None  # 'style' / 'script'
    for n, line in enumerate(raw, 1):
        if kind == "html":
            low = line.lower()
            region = "text"
            if mode:
                region = mode
            if "<style" in low and "</style>" not in low:
                mode = "style"
                region = "style"
            elif "<script" in low and "</script>" not in low:
                mode = "script"
                region = "script"
            if mode == "style" and "</style>" in low:
                mode = None
            if mode == "script" and "</script>" in low:
                mode = None
            if "<script" in low and "</script>" in low:
                region = "script-inline"
            text = strip_html_line(line) if region == "text" else line
            out.append((n, text, region))
        else:
            out.append((n, line, "text"))
    return out


rows = []
idioms = {}
for group, docid, path, kind in files:
    if not os.path.isfile(path):
        rows.append({"group": group, "doc": docid, "file": path, "missing": True})
        continue
    for n, t, region in lines_of(path, kind):
        if not re.search(r"mass|matter", t, re.I):
            continue
        qs = quote_spans(t)
        for m in WORD.finditer(t):
            w = m.group(0)
            core = re.sub(r"(['\u2019]s)$", "", w)
            if NOT_PHYS.match(core):
                continue
            lw = core.lower()
            if not (lw.startswith("mass") or "matter" in lw or lw.startswith("antimatter") or lw.endswith("mass")):
                continue
            pos = m.start()
            sent = sentence_of(t, pos)
            # idiom?
            win = t[max(0, pos - 40): m.end() + 40]
            is_idiom = False
            if "matter" in lw and not lw.startswith(("antimatter", "dark", "cool")):
                for rx in IDIOM_RE:
                    for im in rx.finditer(t):
                        if im.start() <= pos < im.end():
                            is_idiom = True
                            break
                    if is_idiom:
                        break
            if is_idiom:
                idioms.setdefault((group, docid, path), []).append((n, w, sent))
                rows.append({"group": group, "doc": docid, "file": path, "line": n, "word": w,
                             "region": region, "pre": "I", "sentence": sent, "full": FULL[0], "linetext": t[:40000], "pos": pos})
                continue
            inq = any(a <= pos < b for a, b in qs)
            blockq = kind == "md" and t.lstrip().startswith(">")
            pre = "Q?" if (inq or blockq) else ("G?" if ATTRIB.search(sent) else "LD?")
            if region != "text":
                pre = "CODE"
            rows.append({"group": group, "doc": docid, "file": path, "line": n, "word": w,
                         "region": region, "pre": pre, "sentence": sent, "full": FULL[0], "linetext": t[:40000], "pos": pos})

for i, r in enumerate(rows):
    r["id"] = i + 1

idiom_out = []
for (group, docid, path), lst in idioms.items():
    idiom_out.append({"group": group, "doc": docid, "file": path, "n": len(lst),
                      "examples": [{"line": a, "word": b, "sentence": c[:160]} for a, b, c in lst]})

with open(os.path.join(OUTDIR, "candidates.json"), "w", encoding="utf-8") as fh:
    json.dump({"files": [{"group": g, "doc": d, "file": p, "kind": k, "exists": os.path.isfile(p)} for g, d, p, k in files],
               "rows": rows, "idioms": idiom_out}, fh, ensure_ascii=False, indent=1)

# summary
from collections import Counter
print("files:", len(files), "missing:", sum(1 for g, d, p, k in files if not os.path.isfile(p)))
print("rows:", len(rows), Counter(r.get("pre") for r in rows))
print("by group:", Counter(r["group"] for r in rows))
print("idiom places:", sum(x["n"] for x in idiom_out))
print("words:", Counter(r.get("word", "").lower() for r in rows).most_common(60))
