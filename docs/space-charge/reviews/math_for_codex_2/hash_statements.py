"""Extract every `theorem` and `def` of the MATH-LIB-2 scratch files and hash it.

Copied from the model (`GR-Dec 3\\reviews\\math_for_codex_1\\hash_statements.py`); only this
docstring differs.

Run: python -I -B -X utf8 hash_statements.py <folder>

For a `theorem`: the text from the keyword `theorem` (at the start of a line) to just before
the first `:=` after it, byte for byte as written (the space before `:=` included; line ends as
in the file). For a `def`: the text from `def` through the last character of its body (the
declaration ends at the first empty line after it). The sha256 is of the UTF-8 bytes.
Writes STATEMENTS_SHA256.txt (name, kind, file, sha256) and STATEMENTS.md (each statement in a
fenced block) into the folder, and prints the table.
"""
import hashlib
import pathlib
import re
import sys


def extract(text):
    out = []
    for m in re.finditer(r"(?m)^(theorem|def) ([^\s({\[]+)", text):
        kind, name = m.group(1), m.group(2)
        start = m.start()
        if kind == "theorem":
            end = text.index(":=", start)
            stmt = text[start:end]
        else:
            blank = re.search(r"\n[ \t]*\n", text[start:])
            end = start + blank.start() if blank else len(text)
            stmt = text[start:end]
        out.append((kind, name, stmt))
    return out


def main():
    folder = pathlib.Path(sys.argv[1])
    rows = []
    md = []
    for f in sorted(folder.glob("*.lean")):
        raw = f.read_bytes()
        text = raw.decode("utf-8")
        crlf = b"\r\n" in raw
        for kind, name, stmt in extract(text):
            h = hashlib.sha256(stmt.encode("utf-8")).hexdigest()
            rows.append((name, kind, f.name, h, crlf))
            md.append(f"### `{name}` ({kind}, {f.name})\n\nsha256 `{h}`\n\n```lean\n{stmt}\n```\n")
    lines = [f"{n}\t{k}\t{fn}\t{h}\tCRLF={c}" for (n, k, fn, h, c) in rows]
    (folder / "STATEMENTS_SHA256.txt").write_text("\n".join(lines) + "\n", encoding="utf-8",
                                                  newline="\n")
    (folder / "STATEMENTS.md").write_text("\n".join(md), encoding="utf-8", newline="\n")
    print("\n".join(lines))
    print(f"{len(rows)} declarations")


if __name__ == "__main__":
    main()
