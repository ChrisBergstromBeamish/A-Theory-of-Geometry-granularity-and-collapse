"""pdg_sources.py: the single measurements that stand behind a value of the Particle Data Group, with their
references, which of them the Group used, and which of them have been read at their source here.

    python -I -B -X utf8 pdg_sources.py node <NODE>            for example  node S004T
    python -I -B -X utf8 pdg_sources.py census <CEN-nnnn>      the rest-energy, width and lifetime nodes of a census row
    python -I -B -X utf8 pdg_sources.py entry <NAME>           an entry of the reference file, for example  entry COL-015
    python -I -B -X utf8 pdg_sources.py report <out.md>        every entry of the reference file that names a node

Options (each has a default for this machine):
    --db <file>          the Group's database (pdgall-2026.0.sqlite); it is opened read-only
    --census <file>      census.csv (columns census_id, rest_energy_node, width_node, lifetime_node)
    --reference <file>   the reference file of the three objects (THREE_OBJECTS_NUMERICALLY_DEFINED.md)
    --inventory <file>   the inventory of observations (OBSERVATIONS_ON_FILE_v0.1.md)
    --readings <folder>  the folder of reading files (READING_*.md)

WHY. A value in the Group's tables is an average, a fit or an estimate that the Group forms from several
measurements. Under the fixing plan such a value fixes nothing and tests nothing: the single measurement behind it
does, once it has been read at its source. The database lists those measurements. This tool prints them.

HOW AN ENTRY IS TIED TO NODES. An entry of the reference file names observations (OBS-nnn). Each observation's own
text, and its row in the inventory (through its line "Inventory id: O-nnn"), may name a node of the Group (for
example S004T) or a census row (CEN-nnnn). A name is taken as a node only if the database has it. A census row has
up to three nodes: of its rest energy, its width and its lifetime. Which of them is meant is taken from the words
of the text that names the row: "mean life" or "lifetime" takes the lifetime node, "width" the width node, "rest
energy" or "mass" the rest-energy node. If none of these words stands in the text, all three are taken, and the
output says for each which it is.

READ AT ITS SOURCE. The folder of readings holds a list, READ_AT_SOURCE.json: one object for each reading file,
with "reading" (the file's name), "read" ("full text" or "less than full text"), and what the file is a reading
OF: "doi" (a list) and, where the Group's database gives the reference no DOI, "pdg_document" (the database's
document name, for example "TISHCHENKO 2013"). A measurement is marked as read only when its DOI or its document
name stands in that list and the reading file is there. A reading file that merely cites a reference does not
count: the first version of this tool matched any mention, and marked nine measurements as read where one was.
A reading file that the list does not name is reported, so that no reading is left out of it.

Nothing here judges a measurement or compares it with anything. The tool lists.
"""
import csv
import glob
import hashlib
import io
import json
import os
import re
import sqlite3
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENT = os.path.normpath(os.path.join(HERE, ".."))
GRD = os.path.normpath(os.path.join(ENT, ".."))
sys.path.insert(0, HERE)
import check_three_objects as C3  # noqa: E402  (its parser of the reference file's entries)

DEFAULTS = {
    "db": "RULES/PHYSICS_SPRINT_ONE_v0.1/wp47_four_part_sequence/pdg_2026/pdgall-2026.0.sqlite",
    "census": "LEAN/patterns/quarks/evidence/census-ed5/census.csv",
    "reference": os.path.join(GRD, "theory_repo", "library", "THREE_OBJECTS_NUMERICALLY_DEFINED.md"),
    "inventory": os.path.join(ENT, "trial1", "fixing", "OBSERVATIONS_ON_FILE_v0.1.md"),
    "readings": os.path.join(ENT, "trial1", "fixing", "readings"),
}
NODE = re.compile(r"\b[A-Z]\d{3}[A-Z0-9]*\b")
CEN = re.compile(r"\bCEN-\d{4}\b")
OBS = re.compile(r"\bOBS-\d{3}\b")
INV = re.compile(r"\bO-\d{3}\b")


def open_db(path):
    return sqlite3.connect("file:" + path.replace("\\", "/") + "?mode=ro", uri=True)


def value_types(con):
    out = {}
    for value, indicator, description in con.execute(
            "select value, indicator, description from pdgdoc where upper(table_name)='PDGDATA' and upper(column_name)='VALUE_TYPE'"):
        out[value] = ("%s: %s" % (indicator, description)) if indicator else (description or "")
    return out


def edition_of(con):
    row = con.execute("select value from pdginfo where name='edition'").fetchone()
    if row:
        return row[0]
    row = con.execute("select max(edition) from pdgdata").fetchone()
    return row[0] if row else None


def node_info(con, node):
    """Everything the database holds on one node, or None if it has no such node."""
    row = con.execute("select pdgid, parent_pdgid, description, data_type from pdgid where pdgid = ?", (node,)).fetchone()
    if not row:
        return None
    ed = edition_of(con)
    kinds = value_types(con)
    data = [{"value_type": vt, "meaning": kinds.get(vt, ""), "value": vtext, "unit": unit or "", "in_summary": bool(insum)}
            for vt, vtext, unit, insum in con.execute(
                "select value_type, value_text, unit_text, in_summary_table from pdgdata where pdgid = ? and edition = ? order by id",
                (node, ed))]
    meas = []
    for mid, technique, comment, doc, pub, year, doi, inspire, title in con.execute(
            "select m.id, m.technique, m.comment, r.document_id, r.publication_name, r.publication_year, r.doi, "
            "r.inspire_id, r.title from pdgmeasurement m left join pdgreference r on r.id = m.pdgreference_id "
            "where m.pdgid = ? order by m.sort, m.id", (node,)):
        vals = list(con.execute(
            "select column_name, value_text, unit_text, used_in_average, used_in_fit from pdgmeasurement_values "
            "where pdgmeasurement_id = ? order by id", (mid,)))
        meas.append({
            "values": [(c or "", v or "", u or "") for c, v, u, _, _ in vals],
            "used_in_average": any(a for _, _, _, a, _ in vals),
            "used_in_fit": any(f for _, _, _, _, f in vals),
            "document": (doc or "").strip(), "publication": (pub or "").strip(), "year": year,
            "doi": (doi or "").strip(), "inspire": (inspire or "").strip() if isinstance(inspire, str) else (inspire or ""),
            "title": (title or "").strip(), "technique": (technique or "").strip(), "comment": (comment or "").strip(),
        })
    return {"node": row[0], "parent": row[1], "description": row[2] or "", "data_type": row[3] or "",
            "edition": ed, "data": data, "measurements": meas}


def census_nodes(census_path, cen_id):
    """The rest-energy, width and lifetime nodes of one census row, as [(what, node)]; None if there is no such row."""
    with io.open(census_path, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            if row.get("census_id") == cen_id:
                out = []
                for what, col in (("rest energy", "rest_energy_node"), ("width", "width_node"), ("lifetime", "lifetime_node")):
                    n = (row.get(col) or "").strip()
                    if n:
                        out.append((what, n))
                return out
    return None


REGISTRY = "READ_AT_SOURCE.json"


def load_readings(folder):
    """{"listed": the objects of the folder's READ_AT_SOURCE.json, each with "there" (whether its reading file
    exists); "left_out": the reading files of the folder that the list does not name}."""
    path = os.path.join(folder, REGISTRY)
    listed = []
    if os.path.isfile(path):
        with io.open(path, encoding="utf-8") as fh:
            listed = json.load(fh)
    for r in listed:
        r["there"] = os.path.isfile(os.path.join(folder, r.get("reading", "")))
    named = set(r.get("reading") for r in listed)
    left_out = [os.path.basename(p) for p in sorted(glob.glob(os.path.join(folder, "READING_*.md")))
                if os.path.basename(p) not in named]
    return {"listed": listed, "left_out": left_out}


def read_in(readings, m):
    """The reading files that are readings OF this measurement's reference, each as 'name (how read)'."""
    hits = []
    doi = m["doi"].lower()
    doc = " ".join(m["document"].split()).upper()
    for r in readings["listed"]:
        if not r.get("there"):
            continue
        dois = [d.lower() for d in r.get("doi", [])]
        docs = [" ".join(d.split()).upper() for d in r.get("pdg_document", [])]
        if (doi and doi in dois) or (doc and doc in docs):
            hits.append("%s (%s)" % (r["reading"], r.get("read", "how read not stated")))
    return hits


QUANTITY = (("lifetime", ("mean life", "lifetime")), ("width", ("width",)), ("rest energy", ("rest energ", "mass")))


def nodes_in_text(con, census_path, text):
    """[(how it was named, node)] for every node the text names directly or through a census row, in order."""
    out, seen = [], set()
    for cand in NODE.findall(text):
        if cand not in seen and con.execute("select 1 from pdgid where pdgid = ?", (cand,)).fetchone():
            seen.add(cand)
            out.append(("named", cand))
    low = text.lower()
    meant = [what for what, words in QUANTITY if any(w in low for w in words)]
    for cen in dict.fromkeys(CEN.findall(text)):
        for what, node in (census_nodes(census_path, cen) or []):
            if meant and what not in meant:
                continue
            if node not in seen:
                seen.add(node)
                out.append(("%s, %s%s" % (cen, what, "" if meant else "; the text does not say which quantity"), node))
    return out


def inventory_rows(inventory_path):
    rows = {}
    with io.open(inventory_path, encoding="utf-8") as fh:
        for line in fh:
            m = re.match(r"^\|\s*(O-\d{3})\s*\|", line)
            if m and m.group(1) not in rows:
                rows[m.group(1)] = line
    return rows


def entry_text(entries, name):
    for e in entries:
        if e["name"] == name:
            return e, " ".join("%s: %s" % kv for kv in e["labels"].items())
    return None, ""


def entry_nodes(con, opts, entries, inv, name):
    """(entry, [(how, node, through which observation)]) for one entry of the reference file."""
    e, text = entry_text(entries, name)
    if e is None:
        return None, []
    out, seen = [], set()
    for how, node in nodes_in_text(con, opts["census"], text):
        seen.add(node)
        out.append((how, node, "the entry's own text"))
    for obs in dict.fromkeys(OBS.findall(text)):
        oe, otext = entry_text(entries, obs)
        if oe is None:
            continue
        inv_id = (INV.search(oe["labels"].get("Inventory id", "")) or [None])
        inv_id = inv_id.group(0) if hasattr(inv_id, "group") else None
        whole = otext + " " + (inv.get(inv_id, "") if inv_id else "")
        for how, node in nodes_in_text(con, opts["census"], whole):
            if node not in seen:
                seen.add(node)
                out.append((how, node, obs + ((" (inventory row %s)" % inv_id) if inv_id else "")))
    return e, out


def show_node(info, readings, out):
    out.append("%s  %s" % (info["node"], info["description"]))
    for d in info["data"]:
        out.append("  the Group's %s value: %s %s   [%s]%s" % (info["edition"], d["value"], d["unit"], d["meaning"] or d["value_type"],
                                                               "" if d["in_summary"] else "  (not in the summary tables)"))
    if not info["data"]:
        out.append("  the Group gives no value of the %s edition for this node" % info["edition"])
    ms = info["measurements"]
    out.append("  measurements: %d; used in the Group's average: %d; used in its fit: %d"
               % (len(ms), sum(1 for m in ms if m["used_in_average"]), sum(1 for m in ms if m["used_in_fit"])))
    for m in ms:
        used = "average" if m["used_in_average"] else ("fit" if m["used_in_fit"] else "not used")
        val = "; ".join(("%s %s" % (v, u)).strip() if c in ("", "VALUE") else ("%s = %s %s" % (c, v, u)).strip() for c, v, u in m["values"])
        hits = read_in(readings, m)
        out.append("    [%s] %s | %s (%s) | doi %s | %s" % (used, val, m["publication"] or m["document"], m["year"] or "no year",
                                                             m["doi"] or "none", ("read: " + ", ".join(hits)) if hits else "not read here"))


def cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def report(con, opts, out_path):
    with io.open(opts["reference"], encoding="utf-8") as fh:
        entries, _, _ = C3.parse(fh.read())
    inv = inventory_rows(opts["inventory"])
    readings = load_readings(opts["readings"])
    with open(opts["db"], "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    body, none = [], []
    n_entries = n_nodes = n_meas = n_read = n_used = 0
    for e in entries:
        if e["name"].startswith("OBS-"):
            continue
        _, nodes = entry_nodes(con, opts, entries, inv, e["name"])
        if not nodes:
            none.append(e["name"])
            continue
        n_entries += 1
        body.append("#### %s: %s (%s)\n" % (e["name"], e["title"], e["labels"].get("State", "no state").strip()))
        for how, node, through in nodes:
            info = node_info(con, node)
            n_nodes += 1
            vals = "; ".join("%s %s [%s]" % (d["value"], d["unit"], d["meaning"] or d["value_type"]) for d in info["data"]) or "none of this edition"
            body.append("**%s, %s.** Reached through %s (%s). The Group's %s value: %s.\n" % (node, info["description"], through, how, info["edition"], vals))
            if not info["measurements"]:
                body.append("The database lists no measurement for this node.\n")
                continue
            body.append("| Used by the Group | Value | Reference | Year | DOI | Read at its source here |")
            body.append("|---|---|---|---|---|---|")
            for m in info["measurements"]:
                n_meas += 1
                used = "in its average" if m["used_in_average"] else ("in its fit" if m["used_in_fit"] else "no")
                n_used += 0 if used == "no" else 1
                hits = read_in(readings, m)
                n_read += 1 if hits else 0
                val = "; ".join(("%s %s" % (v, u)).strip() if c in ("", "VALUE") else ("%s = %s %s" % (c, v, u)).strip() for c, v, u in m["values"])
                body.append("| %s | %s | %s | %s | %s | %s |" % (used, cell(val), cell(m["publication"] or m["document"]), m["year"] or "",
                                                               cell(m["doi"]) or "none", ", ".join("`%s`" % h for h in hits) if hits else "no"))
            body.append("")
    head = [
        "# The measurements behind the Group's values that the reference file's entries name",
        "",
        "Made by program: `engine_no_textbook/tools/pdg_sources.py report`. Nothing here is typed by hand, and nothing is judged: the program lists.",
        "",
        "The database: the Particle Data Group's, edition %s, `%s`, sha256 `%s`." % (edition_of(con), os.path.basename(opts["db"]), digest),
        "",
        "For each entry of the reference file (`../THREE_OBJECTS_NUMERICALLY_DEFINED.md`) that names a value of the Group, directly, through an observation or through a census row: the Group's value, and every single measurement the database lists behind it, with its reference, whether the Group used it, and whether a reading file in `readings/` is a reading of that reference. A value of the Group fixes nothing and tests nothing; the single measurement does, once it has been read at its source.",
        "",
        "Entries that name a value of the Group: %d. Nodes: %d. Measurements listed: %d, of which the Group used %d. Measurements read at their source here: %d."
        % (n_entries, n_nodes, n_meas, n_used, n_read),
        "",
        "What the program can and cannot reach. It reaches a value of the Group only where the reference file, an observation or the observation's row in the inventory names the node (for example S004T) or a census row (CEN-nnnn). An observation that names the Group only in words (\"the 2026 lepton tables\") is not reached until its node is written into it, on a line \"Group node:\". A measurement that enters several entries is listed under each, so the numbers above add it once for each entry.",
        "",
        "Entries of the reference file that name no value of the Group (%d): %s." % (len(none), ", ".join(none)),
        "",
        "Readings on file (`readings/%s`): %s." % (REGISTRY, "; ".join(
            "`%s` (%s)%s" % (r.get("reading"), r.get("read", "how read not stated"), "" if r.get("there") else " NOT IN THE FOLDER")
            for r in readings["listed"]) or "none"),
        "",
    ]
    if readings["left_out"]:
        head += ["Reading files that the list does not name, so that nothing is marked as read through them: %s."
                 % ", ".join("`%s`" % n for n in readings["left_out"]), ""]
    with io.open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(head + body) + "\n")
    return {"entries": n_entries, "nodes": n_nodes, "measurements": n_meas, "used": n_used, "read": n_read, "none": len(none)}


def main(argv):
    opts = dict(DEFAULTS)
    args = []
    i = 1
    while i < len(argv):
        a = argv[i]
        if a.startswith("--") and a[2:] in opts and i + 1 < len(argv):
            opts[a[2:]] = argv[i + 1]
            i += 2
        else:
            args.append(a)
            i += 1
    if len(args) < 2:
        print(__doc__)
        return 2
    cmd, what = args[0], args[1]
    con = open_db(opts["db"])
    readings = load_readings(opts["readings"]) if os.path.isdir(opts["readings"]) else {"listed": [], "left_out": []}
    out = []
    for name in readings["left_out"]:
        out.append("NOTE: the reading file %s is not named in %s, so nothing is marked as read through it" % (name, REGISTRY))
    for r in readings["listed"]:
        if not r.get("there"):
            out.append("NOTE: %s names the reading file %s, which is not in the folder" % (REGISTRY, r.get("reading")))
    if cmd == "node":
        info = node_info(con, what)
        if info is None:
            print("the database has no node %s" % what)
            return 1
        show_node(info, readings, out)
    elif cmd == "census":
        nodes = census_nodes(opts["census"], what)
        if nodes is None:
            print("the census has no row %s" % what)
            return 1
        if not nodes:
            print("the census row %s names no node for its rest energy, width or lifetime" % what)
        for kind, node in nodes:
            out.append("%s, %s:" % (what, kind))
            info = node_info(con, node)
            if info is None:
                out.append("  the database has no node %s" % node)
            else:
                show_node(info, readings, out)
    elif cmd == "entry":
        with io.open(opts["reference"], encoding="utf-8") as fh:
            entries, _, _ = C3.parse(fh.read())
        e, nodes = entry_nodes(con, opts, entries, inventory_rows(opts["inventory"]), what)
        if e is None:
            print("the reference file has no entry %s" % what)
            return 1
        out.append("%s: %s (%s)" % (e["name"], e["title"], e["labels"].get("State", "no state").strip()))
        if not nodes:
            out.append("  this entry names no value of the Group, neither directly nor through its observations")
        for how, node, through in nodes:
            out.append("through %s (%s):" % (through, how))
            show_node(node_info(con, node), readings, out)
    elif cmd == "report":
        r = report(con, opts, what)
        out.append("written %s: entries %d; nodes %d; measurements %d (used by the Group %d); read at their source here %d; entries with no value of the Group %d"
                   % (what, r["entries"], r["nodes"], r["measurements"], r["used"], r["read"], r["none"]))
    else:
        print(__doc__)
        return 2
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
