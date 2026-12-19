import json, re, sys

doc_path, pairs_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
doc = open(doc_path, encoding='utf-8').read()
pairs = json.load(open(pairs_path, encoding='utf-8'))
print('pairs:', len(pairs))
ok = True

# 1. every old text exactly once in v0.6; spans disjoint
spans = []
for i, (old, new) in enumerate(pairs, 1):
    c = doc.count(old)
    if c != 1:
        ok = False
        print(f'P{i}: old found {c} times: {old[:80]!r}')
    else:
        s = doc.index(old)
        spans.append((s, s + len(old), i))
    if old == new:
        ok = False
        print(f'P{i}: old equals new')
    if 'v0.7' not in new:
        ok = False
        print(f'P{i}: new text has no v0.7 mark')
spans.sort()
for (a0, a1, ia), (b0, b1, ib) in zip(spans, spans[1:]):
    if b0 < a1:
        ok = False
        print(f'overlap P{ia} and P{ib}')
# order of pairs follows the document
order = [i for (_, _, i) in spans]
print('pairs in document order:', order == sorted(order))

# 2. apply in order; each old exactly once in the current text at its turn
cur = doc
for i, (old, new) in enumerate(pairs, 1):
    c = cur.count(old)
    if c != 1:
        ok = False
        print(f'P{i}: during application, old found {c} times')
        continue
    cur = cur.replace(old, new, 1)

# 3. first pair is the version line
print('first line of result:', cur.split('\n')[2][:120])
print('starts with Version 0.7:', cur.split('\n')[2].startswith('Version 0.7, 18 December 2026.'))

# 4. sentences S unchanged
def s_lines(t):
    return [ln for ln in t.split('\n') if ln.startswith('### S')]
print('S lines unchanged:', s_lines(doc) == s_lines(cur), len(s_lines(doc)))

# 5. refused words in the new texts (whole word, case-insensitive), outside quoted source text
words = ['field', 'fields', 'operator', 'operators', 'flux', 'law', 'laws', 'pull', 'pulls',
         'weight', 'weights', 'matter', 'matters', 'history', 'histories', 'store', 'stored',
         'merge', 'merged', 'count', 'counts', 'counted', 'counting', 'process', 'processes',
         'stage', 'stages', 'shape', 'shapes', 'bookkeeping', 'record', 'records', 'recorded',
         'event horizon', 'light cone', 'gravitational coupling', 'charge coupling']
for i, (old, new) in enumerate(pairs, 1):
    for w in words:
        pat = re.compile(r'(?<![A-Za-z])' + re.escape(w) + r'(?![A-Za-z])', re.I)
        for m in pat.finditer(new):
            print(f'P{i}: refused word {w!r} in new text: ...{new[max(0, m.start()-50):m.end()+50]}...')
# whole result
for w in words:
    pat = re.compile(r'(?<![A-Za-z])' + re.escape(w) + r'(?![A-Za-z])', re.I)
    for ln_no, ln in enumerate(cur.split('\n'), 1):
        for m in pat.finditer(ln):
            print(f'result line {ln_no}: {w!r}: ...{ln[max(0, m.start()-50):m.end()+50]}...')

# 6. number of (v0.7) marks
print('v0.7 marks in result:', cur.count('v0.7'))

# 7. the coordinator's four changes (18 December 2026)
mark = "(v0.7, added while checking Codex's findings; not in Codex's reply)"
n_mark = cur.count(mark)
print('mark of the helper\'s additions:', n_mark, '(7 additions + 1 in the version line expected)')
if n_mark != 8:
    ok = False
key = '- DEFINITION: it names an object. Nothing is claimed.\n'
print('key line for DEFINITION unchanged:', key in cur)
if key not in cur:
    ok = False
for name in ['**M1′ (MATHEMATICS', '**M5a′ (MATHEMATICS', '**M17a′ (MATHEMATICS', '**M16c (MATHEMATICS']:
    print('present:', name, cur.count(name))
    if cur.count(name) != 1:
        ok = False
print('"counted" left in result:', bool(re.search(r'(?<![A-Za-z])counted(?![A-Za-z])', cur)))
# every item name of v0.6 still present once as a heading
names_old = re.findall(r'^\*\*(M[0-9]+[a-z]?(?:\.0)?) \(', doc, re.M)
names_new = re.findall(r'^\*\*(M[0-9]+[a-z]?(?:\.0)?′?) \(', cur, re.M)
missing = [n for n in names_old if n not in names_new]
print('item names in v0.6:', len(names_old), 'after pairs:', len(names_new), 'missing:', missing)
print('new item names:', [n for n in names_new if n not in names_old])
if missing:
    ok = False
# print every DEFINITION item after the pairs, for reading
print('=== DEFINITION items after the pairs ===')
paras = cur.split('\n\n')
for p in paras:
    if re.match(r'^\*\*M[0-9]+[a-z]?′? \(DEFINITION', p):
        print(p)
        print('---')
open(out_path, 'w', encoding='utf-8').write(cur)
print('ALL CHECKS PASSED' if ok else 'SOME CHECKS FAILED')
