# build_report.py: write MASS-MATTER-SWEEP.md and MASS-MATTER-SWEEP.json from classified.json (read only elsewhere).
# Run: python -I -B -X utf8 build_report.py
import json, os, re
from collections import Counter, defaultdict, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
REV = os.path.dirname(HERE)
GR = os.path.normpath(os.path.join(REV, "..", ".."))
C = json.load(open(os.path.join(HERE, "classified.json"), encoding="utf-8"))
ROWS = C["rows"]
AMB = C["amb"]
FILES = C["files"]


def rel(p):
    p = os.path.normpath(p)
    if p.lower().startswith(GR.lower()):
        return "GR\\" + p[len(GR) + 1:]
    return p


def short(s, n=200):
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) > n:
        s = s[:n - 1].rstrip() + "\u2026"
    return s


def cell(s):
    return s.replace("|", "\\|").replace("\n", " ")


def docname(r):
    return r["doc"]


# ---------------------------------------------------------------- frame flags (symbols named a mass, carried unconverted)
FRAME_PATS = [
    (r"felderzeugende Masse|mass generating the field|mit M die", "FRAME: Einstein's M, one fixed number in every observer's law, not converted to the observer's 𝓜/f (FRAME-AUDIT to join)"),
    (r"Masse abh\u00e4ngt|value of the mass at the origin", "FRAME: Schwarzschild's \u03b1, set by one mass at the origin for every observer (FRAME-AUDIT to join)"),
    (r"This is where the mass \\\(M\\\) enters|This is where the mass|limit far from the mass|Far from the mass, Newton's law|outside the mass M|au\u00dferhalb der Masse", "FRAME: the M of the derivation quoted, fixed far away and carried inward unconverted (FRAME-AUDIT to join)"),
    (r"Masse im Nullpunkt|ruhenden Masse", "FRAME: Einstein's or Schwarzschild's mass at the origin, one number for every observer (FRAME-AUDIT to join)"),
]
for r in ROWS:
    if not r.get("frame"):
        for pat, msg in FRAME_PATS:
            if re.search(pat, r.get("full") or r["sentence"]):
                r["frame"] = msg
                break

ORDER_AMB = ["CURV", "VAC", "MODEL", "VEL", "FALL", "DARK", "PATH", "ENC", "M1473", "EDGE", "MEQ", "COM"]
AUTHOR_AMB = {"M1473", "EDGE", "MEQ", "COM"}

# ---------------------------------------------------------------- JSON
jrows = []
for r in ROWS:
    keep = r["cls"] in ("L", "D") or (r["cls"] == "G" and r["flag"]) or bool(r["amb"]) or bool(r.get("frame"))
    if not keep:
        continue
    a = AMB.get(r["amb"]) if r["amb"] else None
    jrows.append(OrderedDict([
        ("file", os.path.normpath(r["file"])),
        ("line", r["line"]),
        ("class", r["cls"] + ("-flagged" if (r["cls"] == "G" and r["flag"]) else "")),
        ("sentence", short(r["sentence"])),
        ("attribute", r.get("attr") or (a["attr"] if a else "")),
        ("replacement", (r.get("repl") or (a["repl"] if a else "")) if r["cls"] != "Q" else "none: inside the author's or a source's words, which stay as written"),
        ("ambiguous", bool(r["amb"])),
        ("hidden_question", a["q"] if a else ""),
        ("gr_premise", a["gr"] if a else ""),
        ("frame_flag", r.get("frame") or ""),
        ("doc", r["doc"]),
        ("word", r["word"]),
        ("ambiguity_group", r["amb"] or ""),
        ("read_only", bool(r.get("read_only"))),
        ("note", r.get("sub") or ""),
    ]))
json.dump({"generated": "MASS-MATTER-SWEEP, Mon 7 Dec 2026 (PST)", "rows": jrows,
           "groups": {k: AMB[k] for k in ORDER_AMB}},
          open(os.path.join(REV, "MASS-MATTER-SWEEP.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- counts
by_doc = defaultdict(Counter)
for r in ROWS:
    by_doc[r["doc"]][r["cls"]] += 1
tot = Counter(r["cls"] for r in ROWS)
nfiles = len(FILES)

out = []
W = out.append
W("# MASS-MATTER-SWEEP: every \"mass\" and \"matter\" in the working text, classified")
W("")
W("STATE (MASS-MATTER-SWEEP, Mon 7 Dec 2026, last build 05:37 PST by `date`): DONE, read only. No page, specification, derivation, registry, axioms file or rule file was changed. Written: this file, `MASS-MATTER-SWEEP.json`, and the scripts in `MASS-MATTER-SWEEP_scripts\\`.")
W("")
W("**Why** (the author, 7 December 2026, msg_1502): \"First off, what do you mean by \"matter\". In our physics, \"matter\" doesn't have a meaning. It refers to several attributes, but it isn't one thing.\" (msg_1503): \"So, we can't use the term \"mass\" or \"matter\" in math or prose when the argument is load bearing or meant to describe math that is load bearing.\" (msg_1008, 1 December): \"Mass is another \"red flag word\". In our Physics, mass doesn't actually exist. It's a collection of other things (like inertia).\"")
W("")
W("**Totals.** %d places in %d files read: L %d, D %d, G %d (of which %d a reader could misattribute), Q %d, I %d. AMBIGUOUS: %d places (%d in our own L, D or G sentences; %d inside the author's quotations, allowed)." % (
    len(ROWS), nfiles, tot["L"], tot["D"], tot["G"], sum(1 for r in ROWS if r["cls"] == "G" and r["flag"]), tot["Q"], tot["I"],
    sum(1 for r in ROWS if r["amb"]), sum(1 for r in ROWS if r["amb"] and r["cls"] in ("L", "D", "G")), sum(1 for r in ROWS if r["amb"] and r["cls"] == "Q")))
W("")
W("Classes: **L** load bearing (premise, definition, step, law, symbol); **D** describes load-bearing mathematics; **G** general relativity's or established physics' own premise, named as theirs; **Q** inside the author's words, a source's title or words, or the word only mentioned (word lists, search strings, file names); **I** idiom (\"why it matters\", \"a matter of\"). The read-only files are in section 6 and are included in the totals.")
W("")
W("Attributes on file used below: rest energy E\u2080 (the sum of the stores on the internal spaces); the resistance to a push E\u2080/C\u00b2 (`attr-amount-of-energy`); the complete amount of energy (axiom A3; law (T) of Document 6 under H-P, HINT); the gravitational coupling \u03bb_G (registry 1.6); the inertia space K_I (`space-inertia`); momentum; the \"what\" (index Part III, the internal spaces); and, for \"matter\" against \"antimatter\", the antiparticle attribute (`attr-antiparticle`, principle G4). Where none applies: \"none on file; the document \"What is matter?\" (msg_1503) is where it would be defined\".")
W("")

# ---------------------------------------------------------------- 1. AMBIGUOUS
W("## 1. AMBIGUOUS: what each word hides")
W("")
W("Grouped by the question the word hides. Groups 1.1 to 1.8 are our own sentences (to be rewritten once the question is answered, or rewritten now naming both readings). Groups 1.9 to 1.12 sit inside the author's quotations: allowed, never changed; the question goes to him.")
W("")
k = 0
for key in ORDER_AMB:
    rows = [r for r in ROWS if r["amb"] == key]
    if not rows:
        continue
    k += 1
    a = AMB[key]
    W("### 1.%d %s (%d place%s)" % (k, a["title"], len(rows), "" if len(rows) == 1 else "s"))
    W("")
    W("- **Hidden question.** " + a["q"])
    W("- **Premise of general relativity touched.** " + a["gr"])
    W("- **The readings (attributes).** " + a["attr"])
    W("- **Replacement.** " + a["repl"])
    W("")
    if key in AUTHOR_AMB:
        per = Counter(rel(r["file"]) for r in rows)
        ex = rows[0]
        W("Where (file: places): " + "; ".join("`%s` %d" % (f, n) for f, n in sorted(per.items())) + ".")
        W("")
        W("Example: " + short(ex["sentence"], 220))
        W("")
        continue
    W("| file:line | class | sentence |")
    W("|---|---|---|")
    for r in rows:
        W("| `%s`:%d | %s%s | %s |" % (rel(r["file"]), r["line"], r["cls"], " (flagged)" if r["flag"] else "", cell(short(r["sentence"]))))
    W("")

# ---------------------------------------------------------------- 2. L and D by document
W("## 2. L and D, by document")
W("")
W("The number of places per document, every class (L, D, G, Q, I), then the L and D rows with the attribute meant and a replacement in the theory's terms. Rows marked AMB:<group> carry their group's question (section 1).")
W("")
W("| document | L | D | G | Q | I | total |")
W("|---|---|---|---|---|---|---|")


def dkey(name):
    m = re.match(r"Document (\d+)", name)
    if m:
        return (0, int(m.group(1)), name)
    if name in ("library", "reviews", "register"):
        return (2, 0, name)
    if name.endswith(".md") or name.endswith(".html"):
        return (3, 0, name)
    return (1, 0, name)


for dn in sorted(by_doc, key=dkey):
    c = by_doc[dn]
    W("| %s | %d | %d | %d | %d | %d | %d |" % (dn, c["L"], c["D"], c["G"], c["Q"], c["I"], sum(c.values())))
W("| **all** | %d | %d | %d | %d | %d | %d |" % (tot["L"], tot["D"], tot["G"], tot["Q"], tot["I"], len(ROWS)))
W("")
for dn in sorted(by_doc, key=dkey):
    rows = [r for r in ROWS if r["doc"] == dn and r["cls"] in ("L", "D")]
    if not rows:
        continue
    c = by_doc[dn]
    W("### %s (L %d, D %d)" % (dn, c["L"], c["D"]))
    W("")
    W("| file:line | class | sentence | attribute | replacement |")
    W("|---|---|---|---|---|")
    for r in rows:
        a = AMB.get(r["amb"]) if r["amb"] else None
        attr = r.get("attr") or (a["attr"] if a else "")
        repl = r.get("repl") or (a["repl"] if a else "")
        tag = r["cls"] + (" AMB:" + r["amb"] if r["amb"] else "") + (" (read only)" if r.get("read_only") else "")
        W("| `%s`:%d | %s | %s | %s | %s |" % (rel(r["file"]), r["line"], tag, cell(short(r["sentence"], 180)), cell(attr), cell(repl)))
    W("")


# ---------------------------------------------------------------- 3. symbols
def where(pat, limit=6):
    hits = []
    for r in ROWS:
        if re.search(pat, (r.get("full") or r["sentence"])):
            h = "`%s`:%d" % (rel(r["file"]), r["line"])
            if h not in hits:
                hits.append(h)
    more = len(hits) - limit
    return "; ".join(hits[:limit]) + (" and %d more" % more if more > 0 else "")


SYMS = [
    ("M (Einstein)", where(r"felderzeugende Masse|mass generating the field"), "Einstein's quoted definition: \"wenn mit M die felderzeugende Masse bezeichnet wird\"", "general relativity's one number for the source; ours is the complete amount \U0001d4dc (A3), which each observer's law holds as \U0001d4dc/f", "G (quoted)", "FRAME: one fixed number in every observer's law (msg_1499, \"remember how eintein forgot to adjust M\")"),
    ("\u03b1 (Schwarzschild)", where(r"Masse abh\u00e4ngt|value of the mass at the origin"), "\"welche von der Gr\u00f6\u00dfe der im Nullpunkt befindlichen Masse abh\u00e4ngt\"", "\u03b1 = 2GM/c\u00b2, the same one number; ours: \U0001d4dc/f in each observer's law", "G (quoted)", "FRAME"),
    ("M (the quoted derivation of the second paper's site, Document 2's exhibit)", where(r"This is where the mass|Far from the mass, Newton's law|limit far from the mass"), "\"This is where the mass M enters\"; \"C = \u22122GM/c\u00b2\"", "the one number fixed far away", "Q (quoted)", "FRAME"),
    ("m (A3.3, f \u00b7 m = \U0001d4dc)", "the pages: `GR\\AXIOMS_GR_v0.4.html`, Documents 6 to 12; named \"mass\" only in Lean docstrings, which every page's note on older words reports (" + where(r"older words \(\"mass\" for the amount of energy", 3) + ")", "the pages: \"the amounts of energy read\" (m_Q/m_P = \u0393)", "the amount of energy an observer reads at the place (A3.3)", "Q (docstring word mentioned)", "none: converted by f; the Lean docstrings still say \"mass\" (outside this sweep: Lean sources)"),
    ("\U0001d4dc", where(r"### mass", 2) + " (the axioms' entry headed \"mass\")", "SECONDARY_AXIOMS v0.6 Part 3, entry \"mass\": it lists \U0001d4dc (A3 item 1), read by each frame as \U0001d4dc/f, as one of the word's parts", "the complete amount of energy (A3)", "Q (entry that takes the word apart)", "none: read as \U0001d4dc/f by each observer"),
    ("Mmax, \U0001d4dc_max", where(r"Mmax|maximum mass", 4), "the author, msg_1247: \"define Mmax (maximum mass)\"; the documents: \"\U0001d4dc_max the largest own amount of energy of a quantum\", E_cap = \U0001d4dc_max\u00b7C\u00b2 (`docs\\cosmo-registered-edge\\SPEC.md`:48)", "the amount of energy of a quantum, in its own units", "Q (his word); DEFINITION in the documents", "none found: E_cap is held in each observer's own units (D3)"),
    ("m \u2192 E/C\u00b2; `var_vx_massive(E0)`", where(r"massive form|var_vx_massive|massive_form", 4), "\"the massive form with m -> E/C^2\"", "the resistance to a push E/C\u00b2 (E\u2080/C\u00b2 for a whole with rest energy E\u2080 > 0)", "L", ""),
    ("\u03bc = E\u2080/C\u00b2 (\u03ba = \u0127/\u03bc); Lean `BornExponent`'s m", where(r"\u03ba = \u0127/\u03bc: \u03bc = E\u2080/C\u00b2", 2), "the Words line pairs it with \"mass\"; the Lean name's docstring says \u03ba = \u0127/m", "the resistance to a push E\u2080/C\u00b2 (Schr\u00f6dinger's free motion, IMPORT)", "Q (mention) / IMPORT", ""),
    ("M_I = e_H/C\u00b2", where(r"M_I = e_H", 2), "the Words line of `particle-higgs`: \"mass\" (M_I = e_H/C\u00b2) in our own sentences becomes the inertia E/C\u00b2", "the resistance to a push of the Higgs's energy e_H", "Q (mention)", ""),
    ("m (PDG, gluon)", where(r"Mass m = 0", 3), "the listing's \"Mass m = 0.\"", "the listing's rest energy over c\u00b2 (zero here)", "Q (the listing's)", ""),
    ("m_e (CODATA)", where(r"mass energy equivalent in MeV", 2), "\"electron mass energy equivalent in MeV, m_e c^2 = 0.510 998 950 69(16) MeV\"", "the electron's rest energy E\u2080 (m_e c\u00b2)", "Q (CODATA's name)", ""),
    ("P[\"mass\"] = 1.4", where(r"P\[\"mass\"\]", 2), "X-PSI's data key for the synthetic star", "general relativity's M of the star, read by the page as \"the amount, 1.4 in units of the Sun's\"", "Q (the example's)", "FRAME? whether the 1.4 is converted for observers other than the far one: FRAME-AUDIT to join"),
    ("Q_M", where(r"total mass Q_M", 2), "\"one positive law \u03bd of total mass Q_M\"", "none of the physics attributes: the total of a positive measure (mathematics)", "L", ""),
    ("c (share measure)", where(r"atomless part \(mass c", 2), "\"its atomless part (mass c = 1 \u2212 S_a)\"", "none of the physics attributes: the total of the atomless part (mathematics)", "L", ""),
    ("hMass", where(r"hMass", 3), "Lean hypothesis label: hMass : 0 < \u222b x, \u03c1 x \u2202\u03bd", "a positive total of the density \u03c1", "L (Lean label shown on the page)", ""),
    ("T_\u03bc\u03bd \"of matter\", \u03c1 \"of matter\"", where(r"Energietensor der Materie|T_\u03bc\u03bd of matter|density \u03c1 of matter|energy density of matter", 5), "Einstein's \"den Energietensor der Materie\"; Bose's \"density \u03c1 of matter\"", "general relativity's source, read through its totals", "G / Q", ""),
    ("\u03c3 = \u00b11", where(r"\u03c3 = \+1 \(matter\)|\u03c3 = \u22121 \(antimatter\)|\u03c3 = \+1 matter", 3), "\"\u03c3 = +1 (matter)\", \"\u03c3 = \u22121 (antimatter)\"", "the antiparticle attribute: +1 particle, \u22121 antiparticle (not a mass)", "L", ""),
]
W("## 3. Symbols that a definition line calls a mass (or matter's)")
W("")
W("| symbol | where defined or quoted | definition line | attribute it stands for | class | FRAME |")
W("|---|---|---|---|---|---|")
for s in SYMS:
    W("| %s | %s | %s | %s | %s | %s |" % tuple(cell(x) for x in s))
W("")
W("No symbol of our own L or D sentences is called a mass on its definition line except m in the code of `cosmo-closure` (m \u2192 E/C\u00b2), Q_M and c (measure theory) and the Lean label hMass. The FRAME rows are all general relativity's one number M (Einstein's, Schwarzschild's \u03b1, the quoted derivation's M, and the example's 1.4 in Document 9): each is carried into every observer's law without the conversion to \U0001d4dc/f.")
W("")

# ---------------------------------------------------------------- 4. G rows a reader could misattribute
W("## 4. G rows a reader could misattribute")
W("")
W("General relativity's or established physics' premise, stated in a heading, a table cell or a sentence that does not name whose it is (the IMPORT label alone, or \"the premise this mathematics bears on\"). A reader could take these for our own statements.")
W("")
W("| file:line | sentence | whose | suggested naming |")
W("|---|---|---|---|")
for r in ROWS:
    if r["cls"] == "G" and r["flag"]:
        whose = r.get("attr") or (AMB[r["amb"]]["gr"] if r["amb"] else "")
        W("| `%s`:%d | %s | %s | %s |" % (rel(r["file"]), r["line"], cell(short(r["sentence"], 180)), cell(whose), cell(r.get("repl") or "")))
W("")

# ---------------------------------------------------------------- 5. idioms
W("## 5. Idioms (I), by file")
W("")
idf = Counter(rel(r["file"]) for r in ROWS if r["cls"] == "I")
W("%d places in %d files (\"why it matters\", \"a matter of\", \"does not matter\", \"the choice matters\", \"too small to matter\", \"on other matters\" and the like; the author's \"It wouldn't matter how far apart they are\" and \"it doesn't matter\" are included here)." % (sum(idf.values()), len(idf)))
W("")
W("| file | places |")
W("|---|---|")
for f, n in sorted(idf.items()):
    W("| `%s` | %d |" % (f, n))
W("")

# ---------------------------------------------------------------- 6. read only by rule
W("## 6. Files read only by rule, with their hits (report only; they change only on the author's word)")
W("")
ro_files = [f for f in FILES if f["group"].startswith("RO-")]
for f in ro_files:
    rows = [r for r in ROWS if os.path.normpath(r["file"]) == os.path.normpath(f["file"])]
    cc = Counter(r["cls"] for r in rows)
    W("- `%s`: %d place%s%s" % (rel(f["file"]), len(rows), "" if len(rows) == 1 else "s", (" (" + ", ".join("%s %d" % (k2, v) for k2, v in sorted(cc.items())) + ")") if rows else " (none)"))
    for r in rows:
        if r["cls"] in ("L", "D", "G"):
            a = AMB.get(r["amb"]) if r["amb"] else None
            W("  - line %d, %s: %s%s" % (r["line"], r["cls"], short(r["sentence"], 170), ("; attribute: " + (r.get("attr") or (a["attr"] if a else ""))) if r["cls"] in ("L", "D") else ""))
W("")
W("The registry has no \"mass\" and no \"matter\". GR_PROMPT's one place is Einstein's 1916 condition (\"the matter producing the field moves only slowly\"), attributed. In the axioms (v0.6 and the v0.7 candidate alike): the principle G4 \"Antimatter is matter with one distance imaginary\" and its Lean line (\"the matter results carry over\") are L (replacement: \"an antiparticle is its particle's pattern with one distance imaginary\"); \"The source of matter has zero covariant divergence\" is general relativity's version, labelled comparison side; SECONDARY_AXIOMS Part 3's entry headed \"mass\" already takes the word apart (rest energy E\u2080; the resistance to a push E\u2080/C\u00b2 and \u03b3E\u2080/C\u00b2 in motion; \U0001d4dc read by each frame as \U0001d4dc/f; the gravitational coupling \u03bb_G) and has no matching entry for \"matter\".")
W("")

# ---------------------------------------------------------------- 7. how tallied
W("## 7. How tallied")
W("")
n_tr = sum(1 for f in FILES if f["group"] == "TR-docs")
n_gr = sum(1 for f in FILES if f["group"] == "GR-docs")
W("Searched by `MASS-MATTER-SWEEP_scripts\\collect.py` (python -I -B -X utf8), Mon 7 Dec 2026, last run 05:35 PST, every word matching `[A-Za-z]*(mass|matter)[A-Za-z]*` with a following `'s`, `-energy` or `-equivalent` (so \"mass\", \"masses\", \"massive\", \"massless\", \"mass-energy\", \"matter\", \"matter's\", \"antimatter\", \"centerMass\", \"Massenpunkt\", \"Masse\"), case-insensitive, in %d files: TR `docs\\<id>\\parts\\*.html` (top level; `<id>.html` where no parts folder exists, which is never the case on file), `docs\\<id>\\SPEC.md`, `docs\\<id>\\derive\\*.md` (top level), together %d files; TR `library\\*.md` newest of each family (top level: `ANCHORS_candidate2.md`, `CENTRAL_INSIGHTS_v1.0.md`, `CHECK-ANCHORS.md`, `COLLAPSE_LIST_FOR_THE_AUTHOR.md`, `FUNDAMENTAL_GAPS_v0.1.md` (written 05:32 today, during this run), `LEDGER_COLLAPSE.md`, `LEDGER_GEOMETRY.md`, `LEDGER_GRANULARITY.md`, `SOURCE_FILE_ERRATA.md`); TR `reviews\\TRIAGE-*.md` (FORCES, OBJECTS, QUARKS, REST); TR `register.json`, its 107 \"text\" entries; GR page sources, %d files: the `parts\\*.html` named by each builder's ORDER list plus its figure and generated parts (doc1 = Document 1, doc2 = 2, doc3 = 3 with `doc3\\pages\\ce1`, `ce2`, `ce3`, `common` for its three counterexample pages, doc5 = 5, doc6 = 6, doc11 = 7, doc12 = 8, doc7 = 9, doc8 = 10, doc10 = 11, doc9 = 12; there is no Document 4 and no doc4 folder); read only by rule: the registry `PHYSICS_SPRINT_ONE_v0.1\\THINGS_THAT_JUST_ARE.md`, `design-engine-round-loop\\GR_PROMPT.md` (not in GR), the axioms page `GR\\AXIOMS_GR_v0.4.html`, the v0.6 axioms files named by `lib-axioms` (PRINCIPLES_DRAFT, A3_AND_P0, SECONDARY_AXIOMS, with AXIOM_STANDING_WAVES_v0.5 and RETIRED_CONSTRUCTS_v0.1) and the v0.7 candidate in `library\\edition1_candidate\\`. HTML was read line by line with tags removed; the line numbers are the source file's. Skipped: every `*.before_*`, `_before_*` and `.bak*`; `renders\\`, `*_work\\`, `sources\\`, `fetched*`, `codex\\` and `codex_draft\\`; Lean sources; HANDOFF.md; `chris_words\\`; `GR\\docN\\derive\\` (not a page source; outside the brief); the older page `GR\\Document_3_Conservation_Is_Violated_in_Einsteins_Equations.html` (built only by `doc3\\edit_d3_before`). Idioms and quotations were pre-sorted by pattern (`collect.py`), then every L, D and G place was read in its sentence and sorted by content rules (`classify.py`); this file and the JSON are written by `build_report.py`. A \"place\" is one occurrence of the word: a sentence with \"matter and antimatter\" is two places." % (nfiles, n_tr, n_gr))
W("")
W("The JSON holds one object per L, D, flagged-G, AMBIGUOUS or FRAME place (%d objects), with the keys asked for and four more: `doc`, `word`, `ambiguity_group` and `read_only` (true for the files of section 6, which the page pass must not change). Q objects in it are there only for their question or their FRAME mark; their replacement is \"none\"." % len(jrows))
W("")
open(os.path.join(REV, "MASS-MATTER-SWEEP.md"), "w", encoding="utf-8").write("\n".join(out))
print("md lines:", len(out), "json rows:", len(jrows))
print(tot)
