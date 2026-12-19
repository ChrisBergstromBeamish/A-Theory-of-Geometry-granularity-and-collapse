"""Print the structure of given pages of a PDF (read as bytes; nothing executed).
Usage: python -I -B -X utf8 pdf_page_info.py <pdf> <page1> [<page2> ...]   (1-based)
"""
import re
import sys
import zlib

path = sys.argv[1]
pages_wanted = [int(x) for x in sys.argv[2:]]
data = open(path, 'rb').read()

objpos = {}
for m in re.finditer(rb'(?<![0-9])(\d+)\s+0\s+obj\b', data):
    objpos[int(m.group(1))] = m.end()


def obj_dict(num):
    p = objpos[num]
    end = data.find(b'endobj', p)
    body = data[p:end]
    s = body.find(b'stream')
    return body[:s] if s >= 0 else body


def obj_stream(num):
    p = objpos[num]
    body_start = p
    hdr = obj_dict(num)
    s = data.find(b'stream', body_start) + len(b'stream')
    if data[s:s + 2] == b'\r\n':
        s += 2
    elif data[s:s + 1] in (b'\n', b'\r'):
        s += 1
    ln = re.search(rb'/Length\s+(\d+)(\s+0\s+R)?', hdr)
    if ln.group(2):
        L = int(re.search(rb'\d+', obj_dict(int(ln.group(1)))).group(0))
    else:
        L = int(ln.group(1))
    return hdr, data[s:s + L]


root = int(re.search(rb'/Root\s+(\d+)\s+0\s+R', data).group(1))
pages_ref = int(re.search(rb'/Pages\s+(\d+)\s+0\s+R', obj_dict(root)).group(1))
order = []


def walk(n):
    d = obj_dict(n)
    if re.search(rb'/Type\s*/Pages', d):
        kids = re.search(rb'/Kids\s*\[([^\]]*)\]', d).group(1)
        for k in re.findall(rb'(\d+)\s+0\s+R', kids):
            walk(int(k))
    else:
        order.append(n)


walk(pages_ref)
print('pages in tree:', len(order))
for pw in pages_wanted:
    n = order[pw - 1]
    d = obj_dict(n)
    print('=== page', pw, 'obj', n)
    print(d.decode('latin1')[:600])
    for name, ref in re.findall(rb'/(\w+)\s+(\d+)\s+0\s+R', d):
        ref = int(ref)
        if name in (b'Contents',):
            hdr, raw = obj_stream(ref)
            try:
                txt = zlib.decompress(raw) if b'Flate' in hdr else raw
            except Exception as e:
                txt = b'<decompress failed %r>' % e
            print('  contents', ref, txt.decode('latin1')[:800])
    xo = re.search(rb'/XObject\s*<<([^>]*)>>', d)
    if not xo:
        res = re.search(rb'/Resources\s+(\d+)\s+0\s+R', d)
        if res:
            rd = obj_dict(int(res.group(1)))
            print('  resources', rd.decode('latin1')[:400])
            xo = re.search(rb'/XObject\s*<<([^>]*)>>', rd)
    if xo:
        for name, ref in re.findall(rb'/(\w+)\s+(\d+)\s+0\s+R', xo.group(1)):
            print('  xobject', name.decode(), ref.decode(), obj_dict(int(ref)).decode('latin1')[:400].replace('\n', ' '))
