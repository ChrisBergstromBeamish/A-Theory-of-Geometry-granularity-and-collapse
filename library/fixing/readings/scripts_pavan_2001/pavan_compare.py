"""Compare the pi+ p rows of the on-disk CSV transcription with the arXiv TeX source
of Pavan et al. 2001 (nucl-ex/0103006), Tables III to IX, and with the PDF text layer.

Usage: python -I -B -X utf8 pavan_compare.py <Paper.tex> <csv> <pdftotext_layout.txt>
Reads the files as data only. Prints every comparison.
"""
import csv
import re
import sys

tex_path, csv_path, pdf_path = sys.argv[1], sys.argv[2], sys.argv[3]

with open(tex_path, encoding="latin-1") as fh:
    tex = fh.read()

roman = {"141": "Table III", "155": "Table IV", "169": "Table V", "193": "Table VI",
         "218": "Table VII", "241": "Table VIII", "267": "Table IX"}

rows_tex = []
for lab, tabname in roman.items():
    m = re.search(r"\\label\{tab:dsg_results" + lab + r"\}(.*?)\\end\{tabular\}", tex, re.S)
    body = m.group(1)
    tm = re.search(r"T\$_\{\\pi\}\$ = ([0-9.]+) \$\\pm\$ ([0-9.]+) MeV", body)
    T, Tu = tm.group(1), tm.group(2)
    blocks = re.split(r"\\tableline", body)
    for blk in blocks:
        nm = re.search(r"\[\$\\Delta\$N = ([0-9.]+)\\% \(\$\\Sigma\$ = ([0-9.]+)\\%\)", blk)
        if not nm:
            continue
        dN, Sig = nm.group(1), nm.group(2)
        lines = [ln for ln in blk.split("\n") if "&" in ln and "Delta$N" not in ln and "N/A" not in ln]
        target = None
        detect = None
        for ln in lines:
            ln2 = ln.replace("\\\\", "").strip()
            cells = [c.strip() for c in ln2.split("&")]
            if len(cells) < 4:
                continue
            label = cells[0]
            if "CH$_{2}$" in label:
                target = label.split("CH")[0].strip() + " CH2"
            elif "LH$_{2}$" in label:
                target = "LH2"
            elif "Arm" in label:
                detect = label
            angle, val, err = cells[1], cells[2], cells[3]
            if not re.match(r"^[0-9.]+$", angle):
                continue
            rows_tex.append({"table": tabname, "T": T, "Tu": Tu, "target": target,
                             "detect_label": label, "angle": angle, "val": val, "err": err,
                             "dN": dN, "Sig": Sig})

# detection label: the second row of each block carries it; propagate per block
# (re-derive: in each block, the first row has the target, the second the detection mode)
cur = None
for i, r in enumerate(rows_tex):
    pass

with open(csv_path, encoding="utf-8", newline="") as fh:
    rows_csv = list(csv.DictReader(fh))

print("TeX pi+ rows parsed:", len(rows_tex))
print("CSV rows:", len(rows_csv))

fields = [("T", "T_pi_MeV"), ("Tu", "T_pi_uncertainty_MeV"), ("angle", "angle_cm_deg"),
          ("val", "dsigma_dOmega_cm_mb_per_sr"), ("err", "point_uncertainty_mb_per_sr"),
          ("dN", "normalization_uncertainty_percent"), ("Sig", "normalization_linear_sum_percent"),
          ("table", "source_table_arXiv_nucl-ex_0103006"), ("target", "target")]

n_cmp = 0
n_diff = 0
for i, (rt, rc) in enumerate(zip(rows_tex, rows_csv)):
    for ft, fc in fields:
        a = rt[ft]
        b = rc[fc]
        if ft == "val" and a == "-":
            a = ""
        if ft == "err" and a == "-":
            a = ""
        n_cmp += 1
        if a != b:
            n_diff += 1
            print("DIFF row", i + 2, ft, "TeX=", repr(a), "CSV=", repr(b))

print("field comparisons:", n_cmp, "differences:", n_diff)

# number of numeric value strings compared (value and error, non-empty)
nv = sum(1 for r in rows_tex if r["val"] != "-")
print("pi+ values with uncertainty compared:", nv, "(each value and its uncertainty)")


# PDF text-layer check: pi+ value pairs appear in the left value column (start col < 70)
with open(pdf_path, encoding="latin-1") as fh:
    pdf_lines = fh.read().split("\n")
start = next(i for i, l in enumerate(pdf_lines) if "TABLE III." in l)
pairs = []
for l in pdf_lines[start:]:
    if "MeV" in l:
        continue
    for m in re.finditer(r"(-|[0-9]+\.[0-9]+)\s*\xef\xbf\xbd|(-|[0-9]+\.[0-9]+)\s*[^\x00-\x7f]+\s*(-|[0-9]+\.[0-9]+)", l):
        if m.group(2) is None:
            continue
        if m.start() < 70:
            pairs.append((m.group(2), m.group(3)))
tex_pairs = [(r["val"], r["err"]) for r in rows_tex]
print("PDF text-layer pi+ pairs found:", len(pairs))
pd = 0
for i, (p, t) in enumerate(zip(pairs, tex_pairs)):
    if p != t:
        pd += 1
        print("PDF/TeX DIFF at", i, "PDF=", p, "TeX=", t)
print("PDF vs TeX pair differences:", pd, "of", min(len(pairs), len(tex_pairs)))
