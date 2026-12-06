# tally_s5.py (BUILD-quark-attributes, 6 December 2026): reads the census comparison of edition 3,
# LEAN\patterns\particle-patterns\reports\S5\spincomp_ed3.json, and prints the tallies that
# 3.6 of quark-attributes.html cites, each summed from the file's own sections; exits 1 if any differs from
# the page's number. Read only.
# Run: python -I -B -X utf8 tally_s5.py
import json
import sys

SRC = r"LEAN\patterns\particle-patterns\reports\S5\spincomp_ed3.json"
d = json.load(open(SRC, encoding="utf-8"))
side = d["identifications_side_by_side"]["all"]


def total(cells, prefix):
    return sum(v for k, v in cells.items() if k.startswith(prefix))


got = {
    "rows in the edition": d["rows_in_edition"],
    "SHARES ADMITTED": total(side["SHARES"], "ADMITTED"),
    "SHARES ALARM": total(side["SHARES"], "ALARM"),
    "SHARES ADMITTED on an OBSERVED whole J": total(side["SHARES"], "ADMITTED OBSERVED"),
    "SHARES ADMITTED on an assignment": total(side["SHARES"], "ADMITTED IMPORT"),
    "TAG-SUM ADMITTED": total(side["TAG-SUM"], "ADMITTED"),
    "TAG-SUM ALARM": total(side["TAG-SUM"], "ALARM"),
    "TAG-SUM alarms with an OBSERVED whole J": d["observed_J_premise_split"]["TAG-SUM alarms"]["OBSERVED"],
    "of those, without QED or electromagnetic-model premises": d["observed_J_premise_split"]["TAG-SUM alarms"]["without"],
    "two-share wholes with integer J": d["share_count_and_degree_parity"]["2 shares, integer J"],
    "three-share wholes with half-odd J": d["share_count_and_degree_parity"]["3 shares, half-odd J"],
    "three-share rows with a lower bound only": d["share_count_and_degree_parity"]["3 shares, lower bound"],
}
page = {"rows in the edition": 1196, "SHARES ADMITTED": 574, "SHARES ALARM": 0,
        "SHARES ADMITTED on an OBSERVED whole J": 63, "SHARES ADMITTED on an assignment": 511,
        "TAG-SUM ADMITTED": 116, "TAG-SUM ALARM": 458, "TAG-SUM alarms with an OBSERVED whole J": 50,
        "of those, without QED or electromagnetic-model premises": 38, "two-share wholes with integer J": 288,
        "three-share wholes with half-odd J": 282, "three-share rows with a lower bound only": 4}
bad = 0
for k, v in got.items():
    ok = v == page[k]
    bad += not ok
    print("%s %-58s file %5d  page %5d" % ("ok  " if ok else "DIFF", k, v, page[k]))
print("DIFFERENCES", bad)
sys.exit(1 if bad else 0)
