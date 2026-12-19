import csv, sys
p = sys.argv[1]
want = set(sys.argv[2:])
with open(p, encoding='utf-8', newline='') as f:
    r = csv.reader(f)
    hdr = next(r)
    idcol = None
    for row in r:
        if any(c in want for c in row[:3]):
            print("=====", row[:3])
            for h, v in zip(hdr, row):
                if v and v not in ('-', ''):
                    if any(k in h.lower() for k in ('j_', 'p_', 'name', 'id', 'spin', 'qed', 'source', 'label', 'premise', 'raw', 'observ', 'measur')):
                        print(h, '::', v)
