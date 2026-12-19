"""Wrap the CCITT G4 image strips of each PDF page as single-strip TIFF files.

Usage: python -I -B -X utf8 pdf_g4_to_tiff.py <in.pdf> <outdir>
Reads the PDF as bytes only. Writes <outdir>/p<NN>_s<MMM>.tif and manifest.txt
(page, strip, file, width, height, y-position from the content stream if found).
"""
import re
import sys
import os
import struct

data = open(sys.argv[1], 'rb').read()
outdir = sys.argv[2]
os.makedirs(outdir, exist_ok=True)

objs = {}
for m in re.finditer(rb'(\d+)\s+0\s+obj\b(.*?)endobj', data, re.S):
    objs[int(m.group(1))] = m.group(2)


def ref(body, key):
    mm = re.search(rb'/' + key + rb'\s+(\d+)\s+0\s+R', body)
    return int(mm.group(1)) if mm else None


def stream_of(body):
    i = body.find(b'stream')
    s = body[i + 6:]
    if s.startswith(b'\r\n'):
        s = s[2:]
    elif s[:1] in (b'\n', b'\r'):
        s = s[1:]
    e = s.rfind(b'endstream')
    return s[:e]


def length_of(body):
    mm = re.search(rb'/Length\s+(\d+)\s+0\s+R', body)
    if mm:
        return int(objs[int(mm.group(1))].strip().split()[0])
    mm = re.search(rb'/Length\s+(\d+)', body)
    return int(mm.group(1))


# page order from the Pages tree
root_pages = None
for n, b in objs.items():
    if re.search(rb'/Type\s*/Pages\b', b) and b'/Parent' not in b:
        root_pages = n
order = []


def walk(n):
    b = objs[n]
    if re.search(rb'/Type\s*/Pages\b', b):
        kids = re.search(rb'/Kids\s*\[(.*?)\]', b, re.S).group(1)
        for k in re.findall(rb'(\d+)\s+0\s+R', kids):
            walk(int(k))
    else:
        order.append(n)


walk(root_pages)


def tiff(w, h, payload):
    entries = [
        (256, 4, 1, w), (257, 4, 1, h), (258, 3, 1, 1), (259, 3, 1, 4),
        (262, 3, 1, 1), (273, 4, 1, 0), (277, 3, 1, 1), (278, 4, 1, h),
        (279, 4, 1, len(payload)), (293, 4, 1, 0),
    ]
    ifd_off = 8
    data_off = ifd_off + 2 + 12 * len(entries) + 4
    out = bytearray(b'II*\x00' + struct.pack('<I', ifd_off))
    out += struct.pack('<H', len(entries))
    for tag, typ, cnt, val in entries:
        if tag == 273:
            val = data_off
        if typ == 3:
            out += struct.pack('<HHIHH', tag, typ, cnt, val, 0)
        else:
            out += struct.pack('<HHII', tag, typ, cnt, val)
    out += struct.pack('<I', 0)
    out += payload
    return bytes(out)


man = []
for pi, pn in enumerate(order, 1):
    pb = objs[pn]
    xo = ref(pb, b'XObject')
    xb = objs[xo]
    names = re.findall(rb'/im(\d+)\s+(\d+)\s+0\s+R', xb)
    names = sorted((int(a), int(b)) for a, b in names)
    # content streams: find "/imN Do" order and the cm before it
    cont = re.search(rb'/Contents\s*(\[.*?\]|\d+\s+0\s+R)', pb, re.S).group(1)
    crefs = [int(x) for x in re.findall(rb'(\d+)\s+0\s+R', cont)]
    ctext = b''
    for c in crefs:
        cb = objs[c]
        s = stream_of(cb)
        if b'/Filter' in cb.split(b'stream')[0]:
            import zlib
            try:
                s = zlib.decompress(s)
            except Exception:
                pass
        ctext += s + b'\n'
    ypos = {}
    for mm in re.finditer(rb'([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+cm\s*/im(\d+)\s+Do', ctext):
        ypos[int(mm.group(7))] = (float(mm.group(5)), float(mm.group(6)), float(mm.group(1)), float(mm.group(4)))
    for si, (imn, on) in enumerate(names, 1):
        b = objs[on]
        dic = b[:b.find(b'stream')]
        w = int(re.search(rb'/Width\s+(\d+)', dic).group(1))
        h = int(re.search(rb'/Height\s+(\d+)', dic).group(1))
        s = stream_of(b)
        L = length_of(b)
        s = s[:L]
        fn = 'p%02d_s%03d.tif' % (pi, si)
        open(os.path.join(outdir, fn), 'wb').write(tiff(w, h, s))
        man.append('%d\t%d\t%s\t%d\t%d\tim%d\t%s' % (pi, si, fn, w, h, imn, ypos.get(imn)))
open(os.path.join(outdir, 'manifest.txt'), 'w').write('\n'.join(man) + '\n')
print('pages', len(order), 'strips', len(man))
print('\n'.join(man[:40]))
