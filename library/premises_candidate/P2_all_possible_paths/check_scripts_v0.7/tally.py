import re, sys
t = open(sys.argv[1], encoding='utf-8').read()
body = t.split('## 1. Codex', 1)[1].split('## 7. A note', 1)[0]
lines = [ln for ln in body.split('\n') if ln.startswith('- **')]
conf = part = wrong = 0
corr = none = 0
for ln in lines:
    mult = 8 if ln.startswith('- **C2-1 to C2-8') else 1
    head = ln.split('**', 2)[2]
    v = re.search(r'\b(CONFIRMED|PARTLY|WRONG)\b', head).group(1)
    if v == 'CONFIRMED': conf += mult
    elif v == 'PARTLY': part += mult
    else: wrong += mult
    has_p = re.search(r'\bP\d+\b', head) is not None and 'No correction' not in head
    if mult == 8:
        # P27 and P24 apply to two of the eight
        corr += 2; none += 6
    elif has_p:
        corr += 1
    else:
        none += 1
print('findings', conf + part + wrong, 'CONFIRMED', conf, 'PARTLY', part, 'WRONG', wrong)
print('with a correction', corr, 'none', none)
words = ['field', 'fields', 'operator', 'operators', 'flux', 'law', 'laws', 'pull', 'pulls',
         'weight', 'weights', 'matter', 'matters', 'history', 'histories', 'store', 'stored',
         'merge', 'merged', 'count', 'counts', 'counted', 'counting', 'process', 'processes',
         'stage', 'stages', 'shape', 'shapes', 'bookkeeping', 'record', 'records', 'recorded',
         'event horizon', 'light cone', 'gravitational coupling', 'charge coupling']
for w in words:
    pat = re.compile(r'(?<![A-Za-z])' + re.escape(w) + r'(?![A-Za-z])', re.I)
    for i, ln in enumerate(t.split('\n'), 1):
        for m in pat.finditer(ln):
            print(f'line {i}: {w!r}: ...{ln[max(0, m.start()-60):m.end()+40]}...')
