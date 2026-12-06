# build.py: builds lib-physics-proofs.html from parts\ and the reading of read_index.py. Written by
# BUILD-lib-physics-proofs, 6 December 2026, in the manner of GR-Dec 3\doc3\tools\build.py and its later copies
# (the parts are joined in file order; placeholders are filled; nothing else is changed). Reads:
#   ..\parts\p*.html; ..\reviews\BUILD-lib-physics-proofs_INDEX_READING.json; ..\OPEN_PROOFS.json;
#   TR\plan\PROOFS.json (the gate and first verdict of the six statements of a4).
# Placeholders: {{TAG}} {{TAG_L}} {{COMMIT_LP}} {{COMMIT_PP}} {{COMMIT_PR}} {{PJ_STATE}}; {{N:key}} a number;
#   {{WC:path|text}} a link to a working copy of the index repository (class wc);
#   {{PP:path|text}} a page of physics-proofs at the tag (class pp); {{LF:path|text}} a Lean file at the tag
#   (class lf); {{LL:path#Lk|name}} a Lean line at the tag (class ll); {{T:name}} a generated table.
# Run: python -I -B -X utf8 build.py   (run read_index.py first)
import glob
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(ART))
READING = os.path.join(ART, "reviews", "BUILD-lib-physics-proofs_INDEX_READING.json")
OPEN = os.path.join(ART, "OPEN_PROOFS.json")
PROOFS = os.path.join(TR, "plan", "PROOFS.json")
PAGE = os.path.join(ART, "lib-physics-proofs.html")
TAG = "gr-site-v2.26.0"
TAG_L = "v1.2.0"
PPURL = "https://github.com/ChrisBergstromBeamish/physics-proofs/blob/%s/general-relativity/" % TAG
LPURL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/%s/general-relativity/" % TAG
PILL = {"GENERAL": "gen", "INSTANCE": "ins", "MOVED": "mov"}
SIX_READING = {
    "covDiv_zero": "Stands as step 2 of the section <code>kappa_zero_refutes_class</code> (DoesNotImply.md), the GENERAL theorem that calls it; a section of its own waits on KP4.",
    "lower_zero": "Stands as step 4 of the same section; a section of its own waits on KP4.",
    "einstein_zero_of_ricci_zero": "One use, inside a result of a MOVED page; no document read cites it. Whether a claim needs it: the batch's audit (G7, G9).",
    "grSource_zero_of_ricci_zero": "As the row above.",
    "one_scale_loophole": "No caller in the Lean, no step on a page, no citation in a document read. Whether a claim needs it: the batch's audit.",
    "static_constant_missing_share": "As the row above; and two holders read its generality differently (KP9).",
}


def e(s):
    return html.escape(s, quote=True)


def num(v):
    return "{:,}".format(v) if isinstance(v, int) and v >= 1000 else str(v)


def numbers(r, open_rows):
    st = r["pages_by_state"]
    rows = r["rows"]
    moved_tc = sum(1 for x in rows if x["state"] == "MOVED" and x["lean_proof_to_come_links"])
    tc_pages = r["lean_proof_to_come"]["pages"]
    pj = r["proofs_json_physics_marks"]
    return {
        "lean_files": r["lean_files"], "root_import_files": len(r["root_import_files"]), "pages": r["pages"],
        "GENERAL": st.get("GENERAL", 0), "INSTANCE": st.get("INSTANCE", 0), "MOVED": st.get("MOVED", 0),
        "without": r["lean_files_without_a_page"], "without_Proofs": r["without_page_by_top_folder"].get("Proofs", 0),
        "without_Gemini": r["without_page_by_top_folder"].get("Gemini", 0),
        "tocome_links": r["lean_proof_to_come"]["links"], "tocome_pages": tc_pages,
        "tocome_targets": len(r["lean_proof_to_come"]["by_target"]),
        "rootl_public": r["root_l"]["public_lean_files"], "pp_projects": len(r["physics_proofs_project_folders"]),
        "pages_without_lean": len(r["pages_without_a_lean_file"]), "MOVED_with_tocome": moved_tc,
        "other_with_tocome": tc_pages - moved_tc,
        "pages_with_specific": sum(1 for x in rows if x["sections_on_a_specific_case"]),
        "sections_specific": r["sections_on_a_specific_case"],
        "sections_GENERAL": r["sections_by_state"].get("GENERAL", 0),
        "sections_INSTANCE": r["sections_by_state"].get("INSTANCE", 0),
        "pj_present_G": pj.get("ROOT-G present", 0), "pj_absent_G": pj.get("ROOT-G absent", 0),
        "pj_absent_L": pj.get("ROOT-L absent", 0), "open_rows": open_rows,
    }


def lf(path, text=None):
    return '<a class="lf" href="%s%s"><code>%s</code></a>' % (LPURL, e(path), e(text or path))


def pp(path, text=None):
    return '<a class="pp" href="%s%s"><code>%s</code></a>' % (PPURL, e(path), e(text or path))


def table_pages(r):
    order = {"GENERAL": 0, "INSTANCE": 1, "MOVED": 2}
    rows = sorted(r["rows"], key=lambda x: (order.get(x["state"], 9), x["page"]))
    out = ['<table class="idx" id="t-pages">',
           '<tr><th class="n">#</th><th>Path under <code>general-relativity/Proofs/</code></th><th>State</th>'
           '<th>The page · the Lean file</th>'
           '<th class="n">Sections</th><th class="n">On a specific case</th><th class="n">Rows of the moved table</th>'
           '<th class="n">"Lean proof to come"</th></tr>']
    for k, x in enumerate(rows, 1):
        stem = x["page"][:-3]
        shown = stem[len("Proofs/"):] if stem.startswith("Proofs/") else stem
        links = '<a class="pp" href="%s%s">.md</a> · %s' % (
            PPURL, e(x["page"]),
            ('<a class="lf" href="%s%s">.lean</a>' % (LPURL, e(x["lean"]))) if x["lean_exists"] else "no Lean file")
        out.append('<tr><td class="n">%d</td><td><code>%s</code></td><td><span class="pill %s">%s</span></td><td>%s</td>'
                   '<td class="n">%d</td><td class="n">%d</td><td class="n">%d</td><td class="n">%d</td></tr>'
                   % (k, e(shown), PILL.get(x["state"], "owe"), e(x["state"]), links, x["sections"],
                      x["sections_on_a_specific_case"], x["moved_table_rows"], x["lean_proof_to_come_links"]))
    out.append("</table>")
    return "\n".join(out)


def table_tocome(r):
    t = r["lean_proof_to_come"]
    out = ['<table class="idx" id="t-tocome">',
           '<tr><th>The file a link names</th><th class="n">Links</th><th>The file at the tag</th>'
           '<th>The statement each link promised</th></tr>']
    for path, v in t["by_target"].items():
        out.append('<tr><td>%s</td><td class="n">%d</td><td>%s</td><td>not yet read, link by link (a1)</td></tr>'
                   % (lf(path), v["links"], "exists" if v["file_exists_at_tag"] else "MISSING"))
    out.append("</table>")
    pages = ", ".join("%s (%d)" % (pp(p, p.split("/")[-1]), n) for p, n in t["by_page"].items())
    out.append('<p class="small">The pages holding them, with the number of links on each: %s.</p>' % pages)
    return "\n".join(out)


def table_owed(r, top, plan):
    out = ['<table class="idx" id="t-owed-%s">' % top.lower(),
           '<tr><th>Folder</th><th class="n">Files</th><th>The Lean files with no page</th><th>Plan</th></tr>']
    for sub, files in r["without_page"][top].items():
        out.append('<tr><td><code>%s/</code></td><td class="n">%d</td><td>%s</td><td>%s</td></tr>'
                   % (e(sub), len(files), " · ".join(lf(f, f.split("/")[-1]) for f in files), plan))
    out.append("</table>")
    return "\n".join(out)


def table_six(r, gates):
    out = ['<table class="idx" id="t-six">',
           '<tr><th style="width:24%">Lean name, file, line</th><th>Called in the Lean (the theorem around each use)</th>'
           '<th>Where the pages cite it</th><th>Gate in <code>plan/PROOFS.json</code>; first verdict</th>'
           '<th>Reading, for the batch\'s audit</th></tr>']
    for s in r["six"]:
        callers = {}
        for c in s["lean_callers"]:
            m = re.match(r"(.+?):(\d+) in (.+)", c)
            callers.setdefault((m.group(3), m.group(1)), []).append(m.group(2))
        cl = "; ".join("<code>%s</code> (%s:%s)" % (e(t), e(f.replace("Proofs/", "")), ", ".join(ls))
                       for (t, f), ls in sorted(callers.items())) or "none"
        pages = "; ".join(e(p.replace("Proofs/", "")) for p in s["pages"]) or "none"
        g = gates.get(s["name"], {})
        out.append('<tr><td><a class="ll" href="%s%s#L%d"><code>%s</code></a><br><span class="small">%s, line %d</span></td>'
                   '<td>%s</td><td>%s</td><td>%s; %s</td><td>%s</td></tr>'
                   % (LPURL, e(s["file"]), s["line"], e(s["name"]), e(s["file"].replace("Proofs/", "")), s["line"],
                      cl, pages, e(g.get("gate") or "none"), e((g.get("first_verdict") or "none").split(" (")[0]),
                      SIX_READING[s["name"]]))
    out.append("</table>")
    return "\n".join(out)


def main():
    r = json.load(open(READING, encoding="utf-8"))
    open_rows = len(json.load(open(OPEN, encoding="utf-8"))["rows"])
    pj = json.load(open(PROOFS, encoding="utf-8"))
    names = {s["name"] for s in r["six"]}
    gates = {x["name"]: x for x in pj["rows"] if x.get("name") in names and x.get("root") == "ROOT-G"}
    n = numbers(r, open_rows)
    text = "".join(open(p, encoding="utf-8").read() for p in sorted(glob.glob(os.path.join(ART, "parts", "p*.html"))))
    commits = {k: v.split("commit ")[1].rstrip(")") for k, v in r["inputs"].items() if "commit " in str(v)}
    simple = {"TAG": TAG, "TAG_L": TAG_L, "COMMIT_LP": commits["lean-proofs"], "COMMIT_PP": commits["physics-proofs"],
              "COMMIT_PR": commits["particle-reconstruction-lean-proofs"],
              "PJ_STATE": e("made by <code>tools/make_proofs.py</code> at %s" % re.search(
                  r"at (\S+?)\.?\s", r["inputs"]["plan/PROOFS.json"]["_state"] + " ").group(1)).replace(
                  "&lt;code&gt;", "<code>").replace("&lt;/code&gt;", "</code>")}
    tables = {"pages": table_pages(r), "tocome": table_tocome(r),
              "owed_proofs": table_owed(r, "Proofs", "a2: its gate verdict first; GENERAL page or MOVED page"),
              "owed_gemini": table_owed(r, "Gemini", "a3: after the gate audit and B10"),
              "six": table_six(r, gates)}
    missing = []

    def sub(m):
        kind, arg = m.group(1), m.group(2)
        if kind in simple and arg is None:
            return simple[kind]
        if kind == "N":
            if arg not in n:
                missing.append(m.group(0))
                return m.group(0)
            return num(n[arg])
        if kind == "T":
            return tables[arg]
        target, _, label = arg.partition("|")
        if kind == "WC":
            return '<a class="wc" href="%s">%s</a>' % (e(target), label)
        if kind == "PP":
            return '<a class="pp" href="%s%s">%s</a>' % (PPURL, e(target), label)
        if kind == "LF":
            return '<a class="lf" href="%s%s">%s</a>' % (LPURL, e(target), label)
        if kind == "LL":
            return '<a class="ll" href="%s%s"><code>%s</code></a>' % (LPURL, e(target), e(label))
        missing.append(m.group(0))
        return m.group(0)

    for _ in range(2):
        text = re.sub(r"\{\{([A-Z_]+)(?::([^{}]*?))?\}\}", sub, text)
    with open(PAGE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote", PAGE, len(text), "characters;", "unfilled:", missing or "none")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
