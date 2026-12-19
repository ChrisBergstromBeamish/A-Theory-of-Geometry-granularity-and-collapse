"""List image objects in a PDF (no external libraries) and optionally dump them.

Usage: python -I -B -X utf8 pdf_images.py <in.pdf> [<outdir>]
Reads the PDF as bytes only. Writes JPEG streams (DCTDecode) as .jpg;
for FlateDecode images writes a PNG built from the raw samples when
BitsPerComponent is 1 or 8 and ColorSpace is DeviceGray or DeviceRGB.
"""
import re
import sys
import os
import zlib
import struct

data = open(sys.argv[1], 'rb').read()
outdir = sys.argv[2] if len(sys.argv) > 2 else None

obj_re = re.compile(rb'(\d+)\s+(\d+)\s+obj\b(.*?)endobj', re.S)


def png_write(path, w, h, bpc, ncomp, raw):
    # raw rows without PNG filter bytes; add filter byte 0 per row
    if bpc == 1:
        rowbytes = (w + 7) // 8
        colortype = 0
    else:
        rowbytes = w * ncomp
        colortype = 0 if ncomp == 1 else 2
    rows = b''.join(b'\x00' + raw[i * rowbytes:(i + 1) * rowbytes] for i in range(h))

    def chunk(t, d):
        c = struct.pack('>I', len(d)) + t + d
        return c + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
    ihdr = struct.pack('>IIBBBBB', w, h, bpc, colortype, 0, 0, 0)
    with open(path, 'wb') as f:
        f.write(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr) + chunk(b'IDAT', zlib.compress(rows, 9)) + chunk(b'IEND', b''))


n = 0
for m in obj_re.finditer(data):
    num = int(m.group(1))
    body = m.group(3)
    if b'/Image' not in body:
        continue
    d_end = body.find(b'stream')
    dic = body[:d_end] if d_end >= 0 else body
    def g(key):
        mm = re.search(rb'/' + key + rb'\s*(\[[^\]]*\]|/\w+|\d+)', dic)
        return mm.group(1).decode('latin-1') if mm else None
    w, h = g(b'Width'), g(b'Height')
    filt, bpc, cs = g(b'Filter'), g(b'BitsPerComponent'), g(b'ColorSpace')
    dp = re.search(rb'/DecodeParms\s*(<<.*?>>)', dic, re.S)
    print(num, 'W', w, 'H', h, 'Filter', filt, 'BPC', bpc, 'CS', cs, 'DP', dp.group(1)[:120] if dp else None)
    if outdir and d_end >= 0:
        s = body[d_end + 6:]
        if s.startswith(b'\r\n'):
            s = s[2:]
        elif s.startswith(b'\n') or s.startswith(b'\r'):
            s = s[1:]
        e = s.rfind(b'endstream')
        s = s[:e].rstrip(b'\r\n')
        base = os.path.join(outdir, 'img_obj%d' % num)
        if filt and 'DCTDecode' in filt:
            open(base + '.jpg', 'wb').write(s)
        elif filt and 'FlateDecode' in filt and bpc in ('1', '8') and cs in ('/DeviceGray', '/DeviceRGB'):
            try:
                raw = zlib.decompress(s)
                ncomp = 1 if cs == '/DeviceGray' else 3
                png_write(base + '.png', int(w), int(h), int(bpc), ncomp, raw)
            except Exception as ex:
                print('  flate fail', ex)
        else:
            open(base + '.bin', 'wb').write(s)
    n += 1
print('images:', n)
