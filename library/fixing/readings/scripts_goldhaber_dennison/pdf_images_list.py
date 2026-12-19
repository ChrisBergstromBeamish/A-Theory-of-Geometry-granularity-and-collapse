"""List image XObjects in a PDF (read as bytes; nothing executed from it).
Usage: python -I -B -X utf8 pdf_images_list.py <pdf> [max_objects]
"""
import re
import sys

path = sys.argv[1]
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 50
data = open(path, 'rb').read()
print('bytes', len(data))
obj_re = re.compile(rb'(\d+)\s+(\d+)\s+obj\s*<<(.*?)>>\s*stream\r?\n', re.S)
n = 0
filters = {}
for m in obj_re.finditer(data):
    d = m.group(3)
    if b'/Image' not in d:
        continue
    n += 1
    f = re.search(rb'/Filter\s*(\[[^\]]*\]|/\w+)', d)
    key = f.group(1) if f else b'none'
    filters[key] = filters.get(key, 0) + 1
    if n <= limit:
        w = re.search(rb'/Width\s+(\d+)', d)
        h = re.search(rb'/Height\s+(\d+)', d)
        bpc = re.search(rb'/BitsPerComponent\s+(\d+)', d)
        cs = re.search(rb'/ColorSpace\s*(/\w+|\[[^\]]*\]|\d+ \d+ R)', d)
        ln = re.search(rb'/Length\s+(\d+(?:\s+\d+\s+R)?)', d)
        print(m.group(1).decode(), 'W', w and w.group(1).decode(), 'H', h and h.group(1).decode(),
              'bpc', bpc and bpc.group(1).decode(), 'cs', cs and cs.group(1).decode(),
              'filter', key.decode('latin1'), 'len', ln and ln.group(1).decode(), 'at', m.start())
print('image objects:', n)
print('filters:', {k.decode('latin1'): v for k, v in filters.items()})
print('pages (/Type /Page):', len(re.findall(rb'/Type\s*/Page[^s]', data)))
