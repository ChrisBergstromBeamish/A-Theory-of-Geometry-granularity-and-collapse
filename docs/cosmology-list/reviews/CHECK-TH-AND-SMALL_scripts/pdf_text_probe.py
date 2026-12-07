# CHECK-TH-AND-SMALL: read a fetched PDF's text streams (no PDF library on this machine).
# Inflates every FlateDecode stream, collects the strings of the text operators Tj/TJ,
# and prints the lines around the search words. Usage:
#   python -I -B -X utf8 pdf_text_probe.py <pdf path> <word> [<word> ...]
import re
import sys
import zlib

path = sys.argv[1]
words = sys.argv[2:]
data = open(path, "rb").read()

streams = []
for m in re.finditer(rb"stream\r?\n", data):
    start = m.end()
    end = data.find(b"endstream", start)
    if end < 0:
        continue
    raw = data[start:end]
    for cut in (raw, raw.rstrip(b"\r\n")):
        try:
            streams.append(zlib.decompress(cut))
            break
        except Exception:
            try:
                d = zlib.decompressobj()
                streams.append(d.decompress(cut))
                break
            except Exception:
                pass


def pdf_string_bits(s):
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == 0x28:  # (
            depth = 1
            j = i + 1
            buf = bytearray()
            while j < len(s) and depth:
                ch = s[j]
                if ch == 0x5C and j + 1 < len(s):  # backslash
                    nx = s[j + 1]
                    if nx in b"nrtbf":
                        buf += {ord("n"): b"\n", ord("r"): b"\r", ord("t"): b"\t", ord("b"): b"\b", ord("f"): b"\f"}[nx]
                        j += 2
                        continue
                    if 0x30 <= nx <= 0x37:
                        k = j + 1
                        octs = b""
                        while k < len(s) and len(octs) < 3 and 0x30 <= s[k] <= 0x37:
                            octs += bytes([s[k]])
                            k += 1
                        buf.append(int(octs, 8) & 0xFF)
                        j = k
                        continue
                    buf.append(nx)
                    j += 2
                    continue
                if ch == 0x28:
                    depth += 1
                elif ch == 0x29:
                    depth -= 1
                    if depth == 0:
                        break
                buf.append(ch)
                j += 1
            out.append(bytes(buf))
            i = j + 1
        else:
            i += 1
    return out


text_lines = []
for st in streams:
    if b"BT" not in st:
        continue
    for block in re.findall(rb"BT(.*?)ET", st, flags=re.S):
        pieces = []
        for op in re.finditer(rb"(\[.*?\]\s*TJ|\(.*?\)\s*Tj|T\*|Td|TD)", block, flags=re.S):
            tok = op.group(0)
            if tok.endswith(b"Td") or tok.endswith(b"TD") or tok == b"T*":
                pieces.append(b" ")
                continue
            bits = pdf_string_bits(tok)
            pieces.append(b"".join(bits))
        line = b"".join(pieces).decode("latin-1")
        text_lines.append(line)

full = "\n".join(text_lines)
print("streams inflated:", len(streams), " text blocks:", len(text_lines), " characters:", len(full))
for w in words:
    for m in re.finditer(re.escape(w), full):
        a = max(0, m.start() - 400)
        b = min(len(full), m.end() + 400)
        print("=== hit for", repr(w), "at", m.start())
        print(full[a:b].replace("\n", " | "))
