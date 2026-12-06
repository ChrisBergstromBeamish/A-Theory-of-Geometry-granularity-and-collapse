import re, html, os, sys
d = '\\\\?\\SITES\\general-relativity\\Relativity\\Textbook-Solution-Does-Not-Conserve-Energy'
prefix = sys.argv[1]
pats = sys.argv[2:]
fn = [x for x in os.listdir(d) if x.startswith(prefix)][0]
t = open(os.path.join(d, fn), encoding='utf8').read()
t = re.sub(r'<[^>]+>', '', t)
t = html.unescape(t)
print('FILE', fn[:60])
for pat in pats:
    for m in re.finditer(pat, t):
        s = max(0, m.start() - 600)
        e = min(len(t), m.end() + 900)
        print('[' + pat + ']', t[s:e].replace('\n', ' '))
        print('-----')
