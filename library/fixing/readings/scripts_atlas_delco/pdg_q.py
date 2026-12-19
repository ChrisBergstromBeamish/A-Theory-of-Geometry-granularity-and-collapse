import sqlite3
con = sqlite3.connect('file:RULES/PHYSICS_SPRINT_ONE_v0.1/wp47_four_part_sequence/pdg_2026/pdgall-2026.0.sqlite?mode=ro', uri=True)
cur = con.cursor()
def cols(t):
    return [r[1] for r in cur.execute(f"pragma table_info({t})")]
pm, pv, pr = cols('pdgmeasurement'), cols('pdgmeasurement_values'), cols('pdgreference')
print('pdgmeasurement', pm); print('values', pv); print('ref', pr)
q = """select m.pdgid, m.id, r.publication_name, r.publication_year, r.doi, r.inspire_id, v.value_text, v.used_in_average, v.used_in_fit, m.*
from pdgmeasurement m join pdgmeasurement_values v on v.pdgmeasurement_id=m.id join pdgreference r on r.id=m.pdgreference_id
where (m.pdgid like 'S035M%' and (r.publication_name like '%41%13%' or r.doi like '%PhysRevLett.41.13%'))
   or (m.pdgid like 'S126CP%' and r.publication_year in (2013))"""
try:
    for row in cur.execute(q): print(row)
except Exception as e:
    print('ERR', e)
for row in cur.execute("select pdgid, description from pdgid where pdgid like 'S126CP%' or pdgid like 'S035M%' or pdgid like 'S035J%'"):
    print(row)
