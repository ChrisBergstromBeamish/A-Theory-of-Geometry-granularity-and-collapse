"""Build the candidate edition 1 of the source of truth (LIB-EDITION, 4 December 2026).

Reads (never writes) the version 0.6 files in the folder of the axioms, the standing-wave axiom v0.5, and the published
axioms page AXIOMS_GR_v0.4.html; writes the candidate files into the folder above this one.

Changes, and nothing else:
  PRINCIPLES_DRAFT: title and a "What changed from v0.6" note; the row A3 and the note [^a3] become pointers to the one
                    holder; G3's two items of values for a single centre are replaced by the page's general form of G3.
  A3_AND_P0:        a "What changed from v0.6" note; the row A3 and item 4 take the fuller v0.6 text of PRINCIPLES_DRAFT.
  SECONDARY_AXIOMS: header line, title, a "What changed from v0.6" note; SA-6's heading and its line "Consequence, not a
                    premise."; EP-1's three lines of values for one body; EP-2's line of values for one body.
  AXIOM_STANDING_WAVES: a header, then the v0.5 text byte for byte.
Every old text must be found exactly once, or the program stops. The page's HTML is turned into Markdown by fixed
substitutions only (links, code, sub- and superscripts, entities); every word is kept.

Run:  python -I -B -X utf8 build_edition1.py
"""
import difflib
import hashlib
import html
import json
import os
import re
import sys

AX = r"LEAN\patterns\reports\unified\axioms_premises"
GRD = r"GR"
OUT = GRD + r"\theory_repo\library\edition1_candidate"
PROG = os.path.join(OUT, "program")
PAGE = GRD + r"\AXIOMS_GR_v0.4.html"
LINKS = GRD + r"\project\general_links.json"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def read_text(path):
    with open(path, "rb") as f:
        return f.read().decode("utf-8")


def write_text(path, text):
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))


# ---------------------------------------------------------------- the texts of the edition
texts = {}
cur = None
for line in read_text(os.path.join(PROG, "edition_texts.md")).replace("\r\n", "\n").split("\n"):
    m = re.match(r"@@@ (\w+)$", line)
    if m:
        cur = m.group(1)
        texts[cur] = []
        continue
    if cur:
        texts[cur].append(line)
texts = {k: "\n".join(v).strip("\n") for k, v in texts.items() if k != "END"}

# ---------------------------------------------------------------- the page, turned into Markdown
page = read_text(PAGE)
links = json.loads(read_text(LINKS))
SUBS = {"x": "ₓ", "0": "₀", "1": "₁", "2": "₂", "i": "ᵢ", "j": "ⱼ"}


def sub(m):
    s = m.group(1)
    if all(c in SUBS for c in s):
        return "".join(SUBS[c] for c in s)
    return "_" + s if len(s) == 1 else "_{" + s + "}"


def sup(m):
    s = m.group(1)
    return "^" + s if len(s) == 1 else "^{" + s + "}"


lean_seen = []


def md(fragment):
    s = fragment

    def link(m):
        url, name = m.group(1), m.group(2)
        lean_seen.append((name, url))
        return "[`%s`](%s)" % (name, url)

    s = re.sub(r'<a class="ph" href="([^"]+)">([^<]*)<code>([^<]*)</code></a>', lambda m: "[%s`%s`](%s)" % (m.group(2), m.group(3), m.group(1)), s)
    s = re.sub(r'<a href="([^"]+)"><code>([^<]*)</code></a>', link, s)
    s = re.sub(r"<code>([^<]*)</code>", r"`\1`", s)
    s = re.sub(r"<sub>([^<]*)</sub>", sub, s)
    s = re.sub(r"<sup>([^<]*)</sup>", sup, s)
    s = re.sub(r'<a href="#([^"]+)">([^<]*)</a>', r"\2", s)
    assert not re.search(r"<[A-Za-z/]", s), "a tag is left: " + s[:200]
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def math_cell(eid):
    m = re.search(r'<tr id="%s">(.*?)</tr>' % re.escape(eid), page, re.S)
    assert m, eid
    cells = re.findall(r'<td class="m">(.*)</td><td class="p">', m.group(1), re.S)
    assert len(cells) == 1, eid
    return cells[0]


# G3: the four paragraphs and the status line
g3_paras = re.findall(r"<p(?: class=\"status\")?>(.*?)</p>", math_cell("G3"), re.S)
assert len(g3_paras) == 5, len(g3_paras)
G3_NEW = texts["PR_G3_MATH_HEAD"] + "\n" + "\n".join("  - " + md(p) for p in g3_paras) + "\n"

# SA-6: from "In A's units" to the end of the cell
sa6 = md(math_cell("SA-6"))
i = sa6.index("In A's units, with dτ = f dt")
assert sa6[:i].strip() == "dℓ/dτ = C, with dτ and dℓ the observer's own readings at his place.", sa6[:i]
SA6_NEW = sa6[i:]

# EP-1: from "In A's units it moves" to the end
ep1 = md(math_cell("EP-1"))
i = ep1.index("In A's units it moves at")
assert ep1[:i].strip() == "Light moves at C on each observer's own clock and ruler (SA-6).", ep1[:i]
EP1_NEW = ep1[i:]

# EP-2: the clock sentence, without the closing sentence on FD (which the held text had too)
ep2 = md(math_cell("EP-2"))
tail = " Where a force acts, a frame is one event (FD)."
assert ep2.endswith(tail), ep2[-80:]
EP2_NEW = ep2[: -len(tail)]
assert EP2_NEW.startswith("A clock at the place x runs at dτ/dt = f(x) = exp(−I)")

# every Lean link carried must be the URL general_links.json gives for that name
for name, url in lean_seen:
    assert name in links, name
    assert links[name]["url"] == url, (name, url, links[name]["url"])

# ---------------------------------------------------------------- the sources
SRC = {
    "PR": os.path.join(AX, "PRINCIPLES_DRAFT_v0.6.md"),
    "A3P": os.path.join(AX, "A3_AND_P0_v0.6.md"),
    "SEC": os.path.join(AX, "SECONDARY_AXIOMS_v0.6.md"),
    "SWA": os.path.join(AX, "AXIOM_STANDING_WAVES_v0.5.md"),
}
DST = {
    "PR": os.path.join(OUT, "PRINCIPLES_DRAFT_v0.7_candidate.md"),
    "A3P": os.path.join(OUT, "A3_AND_P0_v0.7_candidate.md"),
    "SEC": os.path.join(OUT, "SECONDARY_AXIOMS_v0.7_candidate.md"),
    "SWA": os.path.join(OUT, "AXIOM_STANDING_WAVES_carried.md"),
}
raw = {k: read_text(v) for k, v in SRC.items()}
pr = raw["PR"]
a3p = raw["A3P"].replace("\r\n", "\n")   # written back with CRLF, as v0.6 has it
sec = raw["SEC"]
assert "\r" not in pr and "\r" not in sec and "\r" not in a3p

# the A3 text of the principles draft (row and note)
pr_row = next(l for l in pr.split("\n") if l.startswith("| A3 |"))
n0 = pr.index("[^a3]: **What \"conserved\" means here (msg_976).**")
n1 = pr.index("\n\n[^a4]:", n0)
pr_note = pr[n0:n1]
pr_item4 = next(l for l in pr_note.split("\n") if l.startswith("    4. **Momentum, at every moment.**"))
a3p_item4 = next(l for l in a3p.split("\n") if l.startswith("    4. **Momentum, at every moment.**"))
a3p_row = next(l for l in a3p.split("\n") if l.startswith("| A3 |"))

g3_old_start = pr.index("- **Math** (item 5):\n  - outside one body, r > L:")
g3_old_end = pr.index("  - the word \"only\" in \"only through clocks and rulers\"", g3_old_start)
G3_OLD = pr[g3_old_start:g3_old_end]

CHANGES = [
    # file, id, title, old, new, authority, lean
    ("PR", "P-1", "Title, and the note \"What changed from v0.6\"",
     "# Axioms, central principles and central results: draft v0.6 (3 December 2026)\n\n",
     texts["PR_TITLE"] + "\n\n" + texts["PR_HEADER"] + "\n\n", "edition", ""),
    ("PR", "P-2", "The row A3 becomes a pointer to its one holder", pr_row, texts["PR_A3_ROW"], "holder", ""),
    ("PR", "P-3", "The note [^a3] becomes a pointer to its one holder", pr_note, texts["PR_A3_NOTE"], "holder", ""),
    ("PR", "P-4", "G3: its mathematics takes the general form the page carries", G3_OLD, G3_NEW, "general",
     "clockStep_from_conservation; clock_eq_exp_neg_fdr_integral_path; joined_rods_from_bridge; light_path; "
     "conserved_iff_clock_curvature_totals; law_from_point_amount; (and the stub General/Clock.lean: which clock rate a given distribution gives, a Lean proof to come)"),
    ("A3P", "A-1", "The note \"What changed from v0.6\"", None, texts["A3P_HEADER"] + "\n\n", "edition", ""),
    ("A3P", "A-2", "The row A3: the fuller v0.6 text (the footnote mark)", a3p_row, pr_row, "holder", ""),
    ("A3P", "A-3", "Item 4: the fuller v0.6 text (the sentences on MOMENTUM-1)", a3p_item4, pr_item4, "holder", ""),
    ("SEC", "S-1", "The header line names the candidate core files",
     sec.split("\n")[0], texts["SEC_HEADER_LINK"], "edition", ""),
    ("SEC", "S-2", "Title, and the note \"What changed from v0.6\"",
     "# Secondary axioms, v0.6 (3 December 2026)\n\n",
     texts["SEC_TITLE"] + "\n\n" + texts["SEC_HEADER"] + "\n\n", "edition", ""),
    ("SEC", "S-3", "SA-6: its heading",
     "### SA-6. Light moves at C, read at one place (msg_1004, \"It's local\")",
     "### SA-6. Light moves at C, read at the observer's own place (msg_1004, \"It's local\")", "general",
     "(the heading of the page's general form)"),
    ("SEC", "S-4", "SA-6: its line \"Consequence, not a premise.\" takes the general form",
     "- **Consequence, not a premise.** In A's units (the frame of the calculation: r read from circumferences, t on A's clock), light's radial speed near one body is dr/dt = C f(r)/B_r = C f² = C(1 − L/r), and its sideways speed is C f (GL-1 `far_reads_local_light`).",
     "- **Consequence, not a premise.** " + SA6_NEW, "general",
     "light_path; bridge_between_two_places_at_rest"),
    ("SEC", "S-5", "EP-1: the three lines of values for one body take the general form",
     "   - Sideways, the held frame's rulers are A's (B = 1; statement 4, premise 4), so f = 1 at every place.\n"
     "   - Along r, B_r = 1/f (OB-4 `ruler_from_two_integrals`; OB-6), so f² = 1.\n"
     "   - But OB-6 `oneBody_clock` gives f² = 1 − L/r. So near one body light's radial speed in A's units is C(1 − L/r) (GL-3), and at r = L (κ_A = 0, draft A7 CB-3a) it is 0.",
     "   - " + EP1_NEW, "general", "light_path"),
    ("SEC", "S-6", "EP-2: the line of values for one body takes the general form",
     "   - OB-6 gives dτ_r/dt = f(r) = √(1 − L/r) < 1.",
     "   - " + EP2_NEW, "general",
     "clock_eq_exp_neg_fdr_integral_path; clock_compare_one_iff_fdr_integral; clock_lt_one_of_g_pos"),
]

work = {"PR": pr, "A3P": a3p, "SEC": sec}
records = []
for f, cid, title, old, new, kind, lean in CHANGES:
    t = work[f]
    if old is None:
        line_no = 1
        t = new + t
    else:
        c = t.count(old)
        assert c == 1, (cid, c)
        line_no = t[: t.index(old)].count("\n") + 1
        t = t.replace(old, new, 1)
    work[f] = t
    records.append({"id": cid, "file": f, "title": title, "line_v06": line_no, "old": old, "new": new,
                    "kind": kind, "lean": lean})

# the line numbers above are those of the file as each change found it; give the v0.6 numbers
orig = {"PR": pr, "A3P": a3p, "SEC": sec}
for r in records:
    if r["old"] is not None:
        r["line_v06"] = orig[r["file"]][: orig[r["file"]].index(r["old"])].count("\n") + 1
        r["lines_v06"] = (r["line_v06"], r["line_v06"] + r["old"].rstrip("\n").count("\n"))
    else:
        r["lines_v06"] = (1, 0)

# the one holder: the A3 text of the candidate A3_AND_P0 equals the v0.6 principles draft's, byte for byte
c_a3p = work["A3P"]
assert next(l for l in c_a3p.split("\n") if l.startswith("| A3 |")) == pr_row
k0 = c_a3p.index("[^a3]: **What \"conserved\" means here (msg_976).**")
k1 = c_a3p.index("\n\n## Top-level premise", k0)
assert c_a3p[k0:k1] == pr_note, "the holder's note differs from the principles draft's"
# and the principles candidate no longer restates any line of it
for l in pr_note.split("\n"):
    if len(l.strip()) > 40:
        assert l not in work["PR"], "still restated: " + l[:80]

os.makedirs(OUT, exist_ok=True)
write_text(DST["PR"], work["PR"])
write_text(DST["A3P"], work["A3P"].replace("\n", "\r\n"))
write_text(DST["SEC"], work["SEC"])
write_text(DST["SWA"], texts["SWA_HEADER"] + "\n\n" + raw["SWA"])
assert read_text(DST["SWA"]).endswith(raw["SWA"])

# ---------------------------------------------------------------- what changed, line by line (a check)
summary = []
for f in ("PR", "A3P", "SEC"):
    a = orig[f].split("\n")
    b = read_text(DST[f]).replace("\r\n", "\n").split("\n")
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    hunks = [(op, i1 + 1, i2, j1 + 1, j2) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]
    summary.append({"file": f, "lines_v06": len(a), "lines_candidate": len(b),
                    "kept_unchanged": sum(i2 - i1 for op, i1, i2, j1, j2 in sm.get_opcodes() if op == "equal"),
                    "hunks": hunks})

# ---------------------------------------------------------------- CHANGES.md part 1, from the records
FENCE = "~~~~"


def block(text):
    return FENCE + "text\n" + (text if text is not None else "(nothing: inserted at the top)") + "\n" + FENCE


NAMES = {"PR": "PRINCIPLES_DRAFT_v0.7_candidate.md (from PRINCIPLES_DRAFT_v0.6.md)",
         "A3P": "A3_AND_P0_v0.7_candidate.md (from A3_AND_P0_v0.6.md)",
         "SEC": "SECONDARY_AXIOMS_v0.7_candidate.md (from SECONDARY_AXIOMS_v0.6.md)"}
AUTH = {
    "general": "The author (msg_1236, 3 December 2026): \"4,5,6,8: yes\", to question 5, part (b), as the session recorded it beside his message: \"apply the three held items (G3, AN-5, the one-body values of SA-6, EP-1, EP-2) when Document 6's Lean proves their general forms, without asking again\" (the session's record, not his words). His condition, in his own message, quoting the session's option: The author (msg_1234, 3 December 2026): \"the one-body results stay on the page until Document 6 has their general proofs\". The new text is the page's, AXIOMS_GR_v0.4.html, as it stands (4 December 2026, 08:19).",
    "holder": "The brief of this edition (LIB-EDITION): \"A3's text, held in two files, is given ONE holder and the other points to it\". No new text of A3: the holder carries the fuller of the two v0.6 texts byte for byte. Why this holder: section 1.3 above.",
    "edition": "The edition itself: a new version is a new file beside the old (the manifest's convention); the header says what changed and points to this file.",
}
parts = []
for r in records:
    a, b = r["lines_v06"]
    where = ("v0.6 line %d" % a) if a == b else ("v0.6 lines %d to %d" % (a, b))
    if r["old"] is None:
        where = "v0.6, before line 1"
    parts.append("### %s. %s\n\nFile: %s; %s.\n\nOld text:\n\n%s\n\nNew text:\n\n%s\n\nAuthority: %s%s\n" % (
        r["id"], r["title"], NAMES[r["file"]], where, block(r["old"]), block(r["new"]), AUTH[r["kind"]],
        ("\n\nLean: " + ", ".join("`%s`" % x.strip() if not x.strip().startswith("(") else x.strip()
                                  for x in r["lean"].split(";"))) if r["lean"] else ""))
diff_lines = []
for s in summary:
    diff_lines.append("- %s: %d lines in v0.6, %d in the candidate, %d kept unchanged; changed places (v0.6 lines → candidate lines): %s." % (
        NAMES[s["file"]].split(" ")[0], s["lines_v06"], s["lines_candidate"], s["kept_unchanged"],
        "; ".join("%s %d–%d → %d–%d" % (op, i1, i2, j1, j2) for op, i1, i2, j1, j2 in s["hunks"])))

tmpl = read_text(os.path.join(PROG, "CHANGES_template.md"))
assert "{{CHANGE_BLOCKS}}" in tmpl and "{{DIFF_SUMMARY}}" in tmpl
write_text(os.path.join(OUT, "CHANGES.md"),
           tmpl.replace("{{CHANGE_BLOCKS}}", "\n".join(parts)).replace("{{DIFF_SUMMARY}}", "\n".join(diff_lines)))

# ---------------------------------------------------------------- MANIFEST.json
PS1 = r"RULES"
entries = [
    ("PRINCIPLES_DRAFT_v0.7_candidate.md", DST["PR"], "candidate", "the axioms A1 to A6, the principles G1 to G4, C1 to C5, F1, central results 1 to 14, P0, general relativity's corrected derivation", SRC["PR"],
     "G3 in its general form; A3's row and note point to A3_AND_P0. Still cites older versions in places (CHANGES.md, section 4)."),
    ("A3_AND_P0_v0.7_candidate.md", DST["A3P"], "candidate", "A3, the conservation laws: its one holder; P0 (also held in the principles draft)", SRC["A3P"],
     "A3's text is the fuller v0.6 text, byte for byte."),
    ("SECONDARY_AXIOMS_v0.7_candidate.md", DST["SEC"], "candidate", "FD, (L), SA-1 to SA-9, the red-flag words, EP-1 to EP-15, the premises not used", SRC["SEC"],
     "SA-6, EP-1, EP-2 in their general forms; SA-4 unchanged (waits for the author)."),
    ("AXIOM_STANDING_WAVES_carried.md", DST["SWA"], "ready", "the standing-wave axiom", SRC["SWA"],
     "The v0.5 text byte for byte under a header; its own header still links the v0.5 core."),
    ("OBJECT_GEOMETRY_v0.1.md", os.path.join(AX, "OBJECT_GEOMETRY_v0.1.md"), "known not consistent", "the Geometry (level 3)", None,
     "Its consistency check v0.3: Does not pass. Cites the v0.4 and v0.5 core (CHANGES.md, section 3)."),
    ("OBJECT_GRANULARITY_v0.1.md", os.path.join(AX, "OBJECT_GRANULARITY_v0.1.md"), "known not consistent", "Granularity (level 3)", None,
     "Its consistency check v0.3: Does not pass. Cites the v0.4 and v0.5 core (CHANGES.md, section 3)."),
    ("OBJECT_COLLAPSE_v0.1.md", os.path.join(AX, "OBJECT_COLLAPSE_v0.1.md"), "known not consistent", "the Collapse (level 3)", None,
     "Its consistency check v0.3: Does not pass. Cites the v0.4 and v0.5 core (CHANGES.md, section 3)."),
    ("DEFINITIONS_ATTRIBUTES_v0.1.md", os.path.join(AX, "DEFINITIONS_ATTRIBUTES_v0.1.md"), "ready", "the attributes, each by its characteristics (level 3)", None,
     "Its header cites the v0.4 core and secondary files (CHANGES.md, section 3); three alarms on file (FL3, GF1, CC4)."),
    ("ATTRIBUTES_BY_SPACE_v0.1.md", os.path.join(AX, "ATTRIBUTES_BY_SPACE_v0.1.md"), "ready", "the seven spaces and their attributes (a view; section 2 approved, msg_1057)", None, "A view: it defines nothing."),
    ("SELECTORS_v0.1.md", os.path.join(AX, "SELECTORS_v0.1.md"), "ready", "the selector of each space's Form (level 3)", None,
     "Its header cites the v0.4 core (CHANGES.md, section 3). Electric only in full: sufficient, not unique."),
    ("RETIRED_CONSTRUCTS_v0.1.md", os.path.join(AX, "RETIRED_CONSTRUCTS_v0.1.md"), "ready", "the constructs used only inside a proof (level 3)", None, ""),
    ("ANCHORS_v0.2.md", os.path.join(AX, "ANCHORS_v0.2.md"), "ready", "the anchors AN-1 to AN-11 (level 2)", None,
     "AN-5 is in its form for one body; the axioms page carries its general form (FOR_THE_AUTHOR.md). Cites the v0.5 core."),
    ("OBSERVATIONS_v0.1.md", os.path.join(AX, "OBSERVATIONS_v0.1.md"), "ready", "anchors, constraints, deciding and impossible observations (level 4)", None,
     "Cites SECONDARY_AXIOMS v0.2."),
    ("THINGS_THAT_JUST_ARE.md", os.path.join(PS1, r"PHYSICS_SPRINT_ONE_v0.1\THINGS_THAT_JUST_ARE.md"), "ready", "the registry: every derivation chain ends at an entry", None,
     "Only the author adds, moves or removes an entry."),
    ("PHYSICS_KNOWN_FALSE.md", os.path.join(PS1, "PHYSICS_KNOWN_FALSE.md"), "ready", "the statements known to be false, each with its proof", None, ""),
    ("WORDS.md", GRD + r"\project\WORDS.md", "ready", "the words: what to write and what never to write", None, ""),
]
manifest = {
    "edition": "edition 1, candidate",
    "written": sys.argv[1] if len(sys.argv) > 1 else "",
    "status": "CANDIDATE: not the source of truth until the author says so (FOR_THE_AUTHOR.md). Nothing in the folder of the axioms was changed.",
    "states": {"candidate": "a new text of this edition, waiting for the author's word",
               "ready": "carried into the edition as it stands today",
               "known not consistent": "carried as it stands; its last consistency check did not pass (the same item held by two files at 24 places, 2 December 2026)"},
    "files": [],
    "page_compared": {"path": PAGE, "sha256": sha(PAGE)},
    "lean_links": {"path": LINKS, "sha256": sha(LINKS)},
    "program": {"build": os.path.join(PROG, "build_edition1.py"), "build_sha256": sha(os.path.join(PROG, "build_edition1.py")),
                "texts": os.path.join(PROG, "edition_texts.md"), "texts_sha256": sha(os.path.join(PROG, "edition_texts.md")),
                "changes_template": os.path.join(PROG, "CHANGES_template.md"), "changes_template_sha256": sha(os.path.join(PROG, "CHANGES_template.md"))},
}
for name, path, state, holds, src, note in entries:
    e = {"file": name, "path": path, "sha256": sha(path), "bytes": os.path.getsize(path), "state": state, "holds": holds}
    if src:
        e["made_from"] = {"path": src, "sha256": sha(src)}
    if note:
        e["note"] = note
    manifest["files"].append(e)
write_text(os.path.join(OUT, "MANIFEST.json"), json.dumps(manifest, ensure_ascii=False, indent=1) + "\n")

print("changes applied:", len(records))
for s in summary:
    print(s["file"], "v0.6 lines", s["lines_v06"], "candidate lines", s["lines_candidate"], "kept", s["kept_unchanged"], "hunks", s["hunks"])
print("Lean links carried:", sorted(set(n for n, u in lean_seen)))
for e in manifest["files"]:
    print("%-40s %s %s" % (e["file"], e["sha256"][:16], e["state"]))
