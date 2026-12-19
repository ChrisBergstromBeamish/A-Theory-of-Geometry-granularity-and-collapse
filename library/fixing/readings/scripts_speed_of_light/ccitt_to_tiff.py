"""Wrap the CCITT Group 4 image streams of a scanned PDF in TIFF files.

Reads the PDF as bytes only (no code from it is run). Writes one TIFF per
image XObject into the output folder given. Usage:
    python -I -B -X utf8 ccitt_to_tiff.py <in.pdf> <out_dir> <prefix>
"""
import os
import re
import struct
import sys


def main():
    pdf_path, out_dir, prefix = sys.argv[1], sys.argv[2], sys.argv[3]
    data = open(pdf_path, 'rb').read()
    objs = {}
    for m in re.finditer(rb'(\d+)\s+0\s+obj', data):
        objs[int(m.group(1))] = m.end()
    count = 0
    for num in sorted(objs):
        start = objs[num]
        head_end = data.find(b'stream', start)
        endobj = data.find(b'endobj', start)
        if head_end < 0 or (0 <= endobj < head_end):
            continue
        head = data[start:head_end]
        if b'/Subtype /Image' not in head and b'/Subtype/Image' not in head:
            continue
        if b'CCITTFaxDecode' not in head:
            continue
        w = int(re.search(rb'/Width\s+(\d+)', head).group(1))
        h = int(re.search(rb'/Height\s+(\d+)', head).group(1))
        km = re.search(rb'/K\s+(-?\d+)', head)
        k = int(km.group(1)) if km else 0
        b1 = re.search(rb'/BlackIs1\s+true', head) is not None
        lm = re.search(rb'/Length\s+(\d+)(\s+0\s+R)?', head)
        if lm.group(2):
            ref = int(lm.group(1))
            lstart = objs[ref]
            length = int(re.search(rb'\s*(\d+)', data[lstart:lstart + 40]).group(1))
        else:
            length = int(lm.group(1))
        s = head_end + len(b'stream')
        if data[s:s + 2] == b'\r\n':
            s += 2
        elif data[s:s + 1] in (b'\n', b'\r'):
            s += 1
        stream = data[s:s + length]
        compression = 4 if k < 0 else 3
        # Checked on tf.nist.gov 310.pdf: Photometric 1 rendered inverted, so 0 is used
        # when BlackIs1 is absent (WhiteIsZero), and 1 when BlackIs1 is true.
        photometric = 1 if b1 else 0
        count += 1
        out = os.path.join(out_dir, '%s_page%02d.tif' % (prefix, count))
        write_tiff(out, w, h, compression, photometric, stream, k)
        print(out, w, h, 'K=%d' % k, 'len=%d' % length, 'photometric=%d' % photometric)


def write_tiff(path, w, h, compression, photometric, stream, k):
    entries = [
        (256, 4, 1, w),            # ImageWidth
        (257, 4, 1, h),            # ImageLength
        (258, 3, 1, 1),            # BitsPerSample
        (259, 3, 1, compression),  # Compression
        (262, 3, 1, photometric),  # PhotometricInterpretation
        (266, 3, 1, 1),            # FillOrder
        (273, 4, 1, 0),            # StripOffsets (patched)
        (277, 3, 1, 1),            # SamplesPerPixel
        (278, 4, 1, h),            # RowsPerStrip
        (279, 4, 1, len(stream)),  # StripByteCounts
    ]
    if compression == 4:
        entries.append((293, 4, 1, 0))  # T6Options
    else:
        entries.append((292, 4, 1, 0))  # T4Options
    entries.sort()
    ifd_offset = 8
    ifd_size = 2 + 12 * len(entries) + 4
    data_offset = ifd_offset + ifd_size
    out = bytearray(b'II*\x00' + struct.pack('<I', ifd_offset))
    out += struct.pack('<H', len(entries))
    for tag, typ, cnt, val in entries:
        if tag == 273:
            val = data_offset
        if typ == 3:
            out += struct.pack('<HHIHH', tag, typ, cnt, val, 0)
        else:
            out += struct.pack('<HHII', tag, typ, cnt, val)
    out += struct.pack('<I', 0)
    out += stream
    with open(path, 'wb') as f:
        f.write(out)


if __name__ == '__main__':
    main()
