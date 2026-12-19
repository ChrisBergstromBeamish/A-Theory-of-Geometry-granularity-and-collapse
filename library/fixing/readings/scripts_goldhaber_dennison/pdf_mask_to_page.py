"""For given pages of a mixed-raster PDF, copy the JBIG2 soft-mask stream of the
foreground image (bytes unchanged) into a new one-page PDF, drawn black on white.
Reads the source as bytes; nothing in it is executed.
Usage: python -I -B -X utf8 pdf_mask_to_page.py <pdf> <outdir> <page> [<page> ...]
"""
import os
import re
import sys

path, outdir = sys.argv[1], sys.argv[2]
pages_wanted = [int(x) for x in sys.argv[3:]]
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
    hdr = obj_dict(num)
    s = data.find(b'stream', p) + len(b'stream')
    if data[s:s + 2] == b'\r\n':
        s += 2
    elif data[s:s + 1] in (b'\n', b'\r'):
        s += 1
    ln = re.search(rb'/Length\s+(\d+)(\s+0\s+R)?', hdr)
    L = int(re.search(rb'\d+', obj_dict(int(ln.group(1)))).group(0)) if ln.group(2) else int(ln.group(1))
    return hdr, data[s:s + L]


root = int(re.search(rb'/Root\s+(\d+)\s+0\s+R', data).group(1))
pages_ref = int(re.search(rb'/Pages\s+(\d+)\s+0\s+R', obj_dict(root)).group(1))
order = []


def walk(n):
    d = obj_dict(n)
    if re.search(rb'/Type\s*/Pages', d):
        for k in re.findall(rb'(\d+)\s+0\s+R', re.search(rb'/Kids\s*\[([^\]]*)\]', d).group(1)):
            walk(int(k))
    else:
        order.append(n)


walk(pages_ref)
for pw in pages_wanted:
    pd = obj_dict(order[pw - 1])
    mb = re.search(rb'/MediaBox\s*\[([^\]]*)\]', pd).group(1).decode().split()
    W, H = mb[2], mb[3]
    smask = None
    for ref in re.findall(rb'/fzImg\d+\s+(\d+)\s+0\s+R', pd):
        m = re.search(rb'/SMask\s+(\d+)\s+0\s+R', obj_dict(int(ref)))
        if m:
            smask = int(m.group(1))
    hdr, raw = obj_stream(smask)
    print('page', pw, 'smask obj', smask, hdr.decode('latin1').replace('\n', ' ')[:300])
    w = re.search(rb'/Width\s+(\d+)', hdr).group(1).decode()
    h = re.search(rb'/Height\s+(\d+)', hdr).group(1).decode()
    filt = re.search(rb'/Filter\s*(/\w+)', hdr).group(1).decode()
    glob = re.search(rb'/JBIG2Globals\s+(\d+)\s+0\s+R', hdr)
    objs = []
    objs.append(b'<< /Type /Catalog /Pages 2 0 R >>')
    objs.append(b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>')
    objs.append(('<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %s %s] /Resources << /XObject << /Im0 4 0 R >> >> /Contents 5 0 R >>' % (W, H)).encode())
    parms = ''
    extra = None
    if glob:
        gh, graw = obj_stream(int(glob.group(1)))
        parms = ' /DecodeParms << /JBIG2Globals 6 0 R >>'
        extra = b'<< /Length %d >>\nstream\n' % len(graw) + graw + b'\nendstream'
    img = ('<< /Type /XObject /Subtype /Image /Width %s /Height %s /BitsPerComponent 1 /ColorSpace /DeviceGray /Decode [1 0] /Filter %s%s /Length %d >>\nstream\n' % (w, h, filt, parms, len(raw))).encode() + raw + b'\nendstream'
    objs.append(img)
    content = ('q %s 0 0 %s 0 0 cm /Im0 Do Q' % (W, H)).encode()
    objs.append(b'<< /Length %d >>\nstream\n' % len(content) + content + b'\nendstream')
    if extra:
        objs.append(extra)
    out = bytearray(b'%PDF-1.5\n%\xe2\xe3\xcf\xd3\n')
    offs = []
    for i, o in enumerate(objs, 1):
        offs.append(len(out))
        out += b'%d 0 obj\n' % i + o + b'\nendobj\n'
    xref = len(out)
    out += b'xref\n0 %d\n0000000000 65535 f \n' % (len(objs) + 1)
    for o in offs:
        out += b'%010d 00000 n \n' % o
    out += b'trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n' % (len(objs) + 1, xref)
    fn = os.path.join(outdir, 'derived_textmask_leaf%04d.pdf' % pw)
    open(fn, 'wb').write(out)
    print('wrote', fn, len(out))
