# CHECK-TURNING-BODY: extract the text operators of a PDF (stdlib only), to read IERS Table 1.1 at source.
# Usage: python -I -B -X utf8 check_turning_pdf_text.py <pdf> <out.txt>
# The PDF is untrusted data: it is only parsed, never executed.
import re
import sys
import zlib


def streams(data):
    for m in re.finditer(rb"stream\r?\n", data):
        start = m.end()
        end = data.find(b"endstream", start)
        if end < 0:
            continue
        raw = data[start:end]
        head = data[max(0, m.start() - 400):m.start()]
        if b"FlateDecode" in head:
            for cut in (raw, raw.rstrip(b"\r\n")):
                try:
                    yield zlib.decompress(cut)
                    break
                except Exception:
                    try:
                        yield zlib.decompressobj().decompress(cut)
                        break
                    except Exception:
                        pass
        else:
            yield raw


def text_of(content):
    out = []
    # string literals inside Tj / TJ arrays, with escapes; a line break at each BT and T* / Td / TD
    tokens = re.finditer(rb"\((?:\\.|[^\\)])*\)|BT|ET|T\*|Td|TD|Tm|'", content)
    for t in tokens:
        s = t.group(0)
        if s in (b"BT", b"T*", b"Td", b"TD", b"Tm", b"'"):
            out.append("\n" if s != b"Td" else " ")
            continue
        if s == b"ET":
            continue
        body = s[1:-1]
        body = re.sub(rb"\\([0-7]{1,3})", lambda m: bytes([int(m.group(1), 8) & 0xFF]), body)
        body = body.replace(rb"\(", b"(").replace(rb"\)", b")").replace(rb"\\", b"\\")
        out.append(body.decode("latin-1"))
    return "".join(out)


def main():
    pdf, outp = sys.argv[1], sys.argv[2]
    data = open(pdf, "rb").read()
    parts = []
    for s in streams(data):
        if b"BT" in s and (b"Tj" in s or b"TJ" in s):
            parts.append(text_of(s))
    with open(outp, "w", encoding="utf-8") as f:
        f.write("\n=====\n".join(parts))
    print("streams with text:", len(parts))


if __name__ == "__main__":
    main()
