# verify_pairs_general.py <old document> <pairs file> <output file> <mark, e.g. v0.8> [required new item names...]
# Each old text exactly once in the old document; no overlap; applies in order; every sentence S unchanged;
# every new text holds the mark; refused words in new texts and in the result; item names kept; new names listed.
import json, re, sys

doc_path, pairs_path, out_path, mark = sys.argv[1:5]
required = sys.argv[5:]
doc = open(doc_path, encoding='utf-8').read()
pairs = json.load(open(pairs_path, encoding='utf-8'))
ok = True
print('pairs:', len(pairs))
spans = []
for i, (old, new) in enumerate(pairs, 1):
    c = doc.count(old)
    if c != 1:
        ok = False; print(f'P{i}: old found {c} times')
    else:
        s = doc.index(old); spans.append((s, s + len(old), i))
    if mark not in new:
        ok = False; print(f'P{i}: no mark {mark}')
spans.sort()
for (a0, a1, ia), (b0, b1, ib) in zip(spans, spans[1:]):
    if b0 < a1:
        ok = False; print(f'overlap P{ia} P{ib}')
print('in document order:', [i for _, _, i in spans] == sorted(i for _, _, i in spans))
cur = doc
for i, (old, new) in enumerate(pairs, 1):
    if cur.count(old) != 1:
        ok = False; print(f'P{i}: found {cur.count(old)} times during application')
        continue
    cur = cur.replace(old, new, 1)
S = lambda t: [l for l in t.split('\n') if l.startswith('### S')]
print('sentences S unchanged:', S(doc) == S(cur), len(S(doc)))
if S(doc) != S(cur):
    ok = False
print('version line:', cur.split('\n')[2][:60])
words = ['field', 'fields', 'operator', 'operators', 'flux', 'law', 'laws', 'pull', 'pulls', 'weight', 'weights',
         'matter', 'matters', 'history', 'histories', 'store', 'stored', 'merge', 'merged', 'count', 'counts',
         'counted', 'counting', 'process', 'processes', 'stage', 'stages', 'shape', 'shapes', 'bookkeeping',
         'record', 'records', 'recorded', 'event horizon', 'light cone', 'gravitational coupling', 'charge coupling']
for w in words:
    pat = re.compile(r'(?<![A-Za-z])' + re.escape(w) + r'(?![A-Za-z])', re.I)
    for i, (old, new) in enumerate(pairs, 1):
        if pat.search(new):
            print(f'P{i}: refused word {w!r}')
    for n, l in enumerate(cur.split('\n'), 1):
        if pat.search(l):
            print(f'result line {n}: refused word {w!r}')
names = lambda t: re.findall(r'^\*\*(M[0-9]+[a-z]?(?:\.0)?′?) \(', t, re.M)
missing = [n for n in names(doc) if n not in names(cur)]
print('item names before:', len(names(doc)), 'after:', len(names(cur)), 'missing:', missing,
      'new:', [n for n in names(cur) if n not in names(doc)])
if missing:
    ok = False
for r in required:
    if r not in names(cur):
        ok = False; print('required item missing:', r)
print('marks', mark, 'in result:', cur.count(mark))
open(out_path, 'w', encoding='utf-8').write(cur)
print('ALL CHECKS PASSED' if ok else 'SOME CHECKS FAILED')
