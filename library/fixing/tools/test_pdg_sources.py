"""test_pdg_sources.py: the cases of pdg_sources.py, on a toy database about a made-up particle, the "toyon".

    python -I -B -X utf8 test_pdg_sources.py

Nothing of the author's theory and nothing of the real database is used. The toy database has the tables and
columns that pdg_sources.py reads, three measurements of one value, a census of one row, a reference file of three
entries and two observations, an inventory of two rows, two reading files and the list of readings.
"""
import io
import json
import os
import sqlite3
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_three_objects as C3  # noqa: E402
import pdg_sources as P  # noqa: E402

REFERENCE = """# A toy reference file

### TOY-001: the rest energy of the toyon

- What: what a balance of energies reads for one toyon at rest.
- State: FIXED ON FILE, NOT RE-CHECKED
- Value: 1.50
- Uncertainty: 0.10
- Unit: units
- Fixed by: OBS-001

### TOY-002: the colour of the toyon

- What: a made-up property that no table lists. It mentions Z999Q, which is no node.
- State: NOT FIXED
- Would be fixed by: nothing on file.

### TOY-003: something else about the toyon

- What: a made-up number.
- State: NOT FIXED
- Would be fixed by: a reading like OBS-002.

### OBS-001: the tabulated rest energy of the toyon

- What was observed: the value the table prints.
- Inventory id: O-001
- Value: 1.50
- Uncertainty: 0.10
- Unit: units
- Source: the toy table
- Quote: "1.50+-0.10"
- Read: compilation only
- Kind: THROUGH A MODEL: the table's average

### OBS-002: the toyon's row in the toy table

- What was observed: the row the table prints.
- Inventory id: O-002
- Value: see the table
- Uncertainty: not stated on file
- Unit: units
- Source: the toy table
- Quote: "toyon"
- Read: compilation only
- Kind: THROUGH A MODEL: the table's average
"""

INVENTORY = ("| Id | File id | What |\n|---|---|---|\n"
             "| O-001 | CEN-0001 | the toyon's rest energy, from the toy table |\n"
             "| O-002 | CEN-0001 | the toyon, from the toy table |\n")
CENSUS = "census_id,name,rest_energy_node,width_node,lifetime_node\nCEN-0001,toyon,T001M,,T001T\n"
# The reading of the first paper. It also CITES the third paper's DOI, which must not make the third paper "read".
READING = "# A toy reading of the first paper\n\nRead in full. It cites doi 10.9999/toy.3 among earlier work.\n"
REGISTRY = [
    {"reading": "READING_toy.md", "read": "full text", "doi": ["10.9999/TOY.1"], "pdg_document": ["beta  1999"]},
    {"reading": "READING_gone.md", "read": "full text", "doi": ["10.9999/toy.3"]},
]


def build(folder):
    db = os.path.join(folder, "toy.sqlite")
    con = sqlite3.connect(db)
    con.executescript("""
        create table pdginfo (id integer, name text, value text);
        create table pdgdoc (id integer, table_name text, column_name text, value text, indicator text, description text, comment text);
        create table pdgid (id integer, pdgid text, parent_id integer, parent_pdgid text, description text, mode_number integer, data_type text, flags text, year_added integer, sort integer);
        create table pdgdata (id integer, pdgid_id integer, pdgid text, edition text, value_type text, in_summary_table integer, confidence_level real, limit_type text, comment text, value real, value_text text, error_positive real, error_negative real, scale_factor real, unit_text text, display_value_text text);
        create table pdgreference (id integer, document_id text, publication_name text, publication_year integer, doi text, inspire_id text, title text);
        create table pdgmeasurement (id integer, pdgid_id integer, pdgid text, pdgreference_id integer, event_count text, confidence_level real, place text, technique text, charge text, changebar integer, comment text, sort integer);
        create table pdgmeasurement_values (id integer, pdgmeasurement_id integer, column_name text, value_text text, unit_text text, display_value_text text, display_power_of_ten integer, display_in_percent integer, limit_type text, used_in_average integer, used_in_fit integer, value real, error_positive real, error_negative real, stat_error_positive real, stat_error_negative real);
        insert into pdginfo values (1, 'edition', '2099');
        insert into pdgdoc values (1, 'PDGDATA', 'VALUE_TYPE', 'AC', 'OUR AVERAGE', 'from weighted average of selected data', '');
        insert into pdgid values (1, 'T001', null, null, 'toyon', null, 'PART', '', 2099, 1);
        insert into pdgid values (2, 'T001M', 1, 'T001', 'toyon MASS', null, 'M', 'D', 2099, 2);
        insert into pdgid values (3, 'T001T', 1, 'T001', 'toyon MEAN LIFE', null, 'T', 'D', 2099, 3);
        insert into pdgdata values (1, 2, 'T001M', '2098', 'AC', 1, null, null, '', 1.4, '1.40+-0.20', 0.2, 0.2, null, 'units', '');
        insert into pdgdata values (2, 2, 'T001M', '2099', 'AC', 1, null, null, '', 1.5, '1.50+-0.10', 0.1, 0.1, null, 'units', '');
        insert into pdgreference values (1, 'ALPHA 2001', 'TOY A1 100', 2001, '10.9999/toy.1', '1', 'First paper');
        insert into pdgreference values (2, 'BETA 1999 ', 'TL B12 0345', 1999, '', '2', 'Second paper');
        insert into pdgreference values (3, 'GAMMA 1990', 'TL 7 21', 1990, '10.9999/toy.3', '3', 'Third paper');
        insert into pdgmeasurement values (1, 2, 'T001M', 1, '', null, '', 'CNTR', '', 0, 'first', 1);
        insert into pdgmeasurement values (2, 2, 'T001M', 2, '', null, '', 'CNTR', '', 0, 'second', 2);
        insert into pdgmeasurement values (3, 2, 'T001M', 3, '', null, '', 'CNTR', '', 0, 'third', 3);
        insert into pdgmeasurement_values values (1, 1, 'VALUE', '1.52+-0.12', 'units', '', 0, 0, null, 1, 1, 1.52, 0.12, 0.12, null, null);
        insert into pdgmeasurement_values values (2, 2, 'VALUE', '1.47+-0.18', 'units', '', 0, 0, null, 1, 1, 1.47, 0.18, 0.18, null, null);
        insert into pdgmeasurement_values values (3, 3, 'VALUE', '1.9+-0.6', 'units', '', 0, 0, null, 0, 0, 1.9, 0.6, 0.6, null, null);
    """)
    con.commit()
    con.close()
    files = {"reference": ("reference.md", REFERENCE), "inventory": ("inventory.md", INVENTORY), "census": ("census.csv", CENSUS)}
    opts = {"db": db, "readings": os.path.join(folder, "readings")}
    for key, (name, text) in files.items():
        opts[key] = os.path.join(folder, name)
        with io.open(opts[key], "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    os.makedirs(opts["readings"])
    for name, text in (("READING_toy.md", READING), ("READING_extra.md", "# A reading that the list does not name\n\ndoi 10.9999/toy.3\n")):
        with io.open(os.path.join(opts["readings"], name), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    with io.open(os.path.join(opts["readings"], P.REGISTRY), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(REGISTRY, fh)
    return opts


def main():
    results = []

    def case(name, ok, got=""):
        results.append(ok)
        print("%s  %s%s" % ("pass" if ok else "FAIL", name, "" if ok else "   got: %r" % (got,)))

    with tempfile.TemporaryDirectory() as folder:
        opts = build(folder)
        con = P.open_db(opts["db"])
        readings = P.load_readings(opts["readings"])

        info = P.node_info(con, "T001M")
        ms = info["measurements"]
        case("Q01 a node gives its three measurements, two of them used", len(ms) == 3 and [m["used_in_average"] for m in ms] == [True, True, False], ms)
        case("Q02 the Group's value is the newest edition's, with what the value type means",
             [(d["value"], d["meaning"]) for d in info["data"]] == [("1.50+-0.10", "OUR AVERAGE: from weighted average of selected data")], info["data"])
        case("Q03 a node the database does not have gives nothing", P.node_info(con, "Z999Q") is None)
        case("Q04 a census row gives its rest-energy and lifetime nodes and leaves out the empty width",
             P.census_nodes(opts["census"], "CEN-0001") == [("rest energy", "T001M"), ("lifetime", "T001T")], P.census_nodes(opts["census"], "CEN-0001"))
        case("Q05 a census row that is not there gives None", P.census_nodes(opts["census"], "CEN-9999") is None)
        hits = [P.read_in(readings, m) for m in ms]
        case("Q06 read at its source: by DOI in the list, by document name in the list, and not by a mere citation",
             hits == [["READING_toy.md (full text)"], ["READING_toy.md (full text)"], []], hits)
        case("Q07 a reading file that the list does not name is reported", readings["left_out"] == ["READING_extra.md"], readings["left_out"])
        case("Q08 a listed reading whose file is not in the folder marks nothing as read",
             [r["there"] for r in readings["listed"]] == [True, False], readings["listed"])
        entries, _, _ = C3.parse(REFERENCE)
        inv = P.inventory_rows(opts["inventory"])
        e, nodes = P.entry_nodes(con, opts, entries, inv, "TOY-001")
        case("Q09 an entry reaches its node through its observation and the inventory row; the words 'rest energy' pick the node",
             [(n, t) for _, n, t in nodes] == [("T001M", "OBS-001 (inventory row O-001)")], nodes)
        e2, nodes2 = P.entry_nodes(con, opts, entries, inv, "TOY-002")
        case("Q10 a name that looks like a node and is not in the database is not taken", e2 is not None and nodes2 == [], nodes2)
        e3, nodes3 = P.entry_nodes(con, opts, entries, inv, "TOY-003")
        case("Q11 where the text names no quantity, every node of the census row is taken and marked so",
             [n for _, n, _ in nodes3] == ["T001M", "T001T"] and all("does not say which quantity" in h for h, _, _ in nodes3), nodes3)
        case("Q12 an entry that is not in the reference file gives None", P.entry_nodes(con, opts, entries, inv, "TOY-777")[0] is None)
        out = os.path.join(folder, "report.md")
        r = P.report(con, opts, out)
        text = io.open(out, encoding="utf-8").read()
        case("Q13 the report tallies entries, nodes, measurements, used and read",
             (r["entries"], r["nodes"], r["measurements"], r["used"], r["read"], r["none"]) == (2, 3, 6, 4, 4, 1), r)
        case("Q14 the report has one table row for each measurement, says where a node has none, and names what is left out",
             text.count("| in its average |") == 4 and text.count("| no | 1.9+-0.6 units |") == 2
             and text.count("The database lists no measurement for this node.") == 1 and "TOY-002" in text
             and "READING_extra.md" in text and "NOT IN THE FOLDER" in text, text[:1800])
        try:
            con.execute("insert into pdginfo values (9, 'x', 'y')")
            wrote = True
        except sqlite3.OperationalError:
            wrote = False
        case("Q15 the database is opened read-only", not wrote)
        lines = []
        P.show_node(info, readings, lines)
        case("Q16 the printed node says which measurements the Group used and which were read",
             sum("[average]" in l for l in lines) == 2 and sum("[not used]" in l for l in lines) == 1 and sum("not read here" in l for l in lines) == 1, lines)
        con.close()
    print("%d of %d pass" % (sum(results), len(results)))
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
