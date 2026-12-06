"""Assemble docs/space-charge/reviews/MATH_FOR_CODEX_2.md from the template and the scratch Lean
files.

Copied from the model (`GR-Dec 3\\reviews\\math_for_codex_1\\build_md.py`); only the file names
differ.

Run in docs/space-charge/reviews/math_for_codex_2:
    python -I -B -X utf8 build_md.py

Every placeholder {{STMT:name}} becomes the statement of `name`, copied byte for byte from the
scratch file (as hash_statements.py extracts it), with its sha256. {{CTX:file}} becomes the file's
context lines (import, open, noncomputable section, namespace) with their sha256. {{STATE}} becomes
the text of STATE_LINE.txt. The script fails if a declaration is used other than exactly once, if a
scratch file holds a CR, if a placeholder is left, or if a fenced Lean block of the output does not
hash to the value printed above it.
"""
import hashlib
import pathlib
import re


def extract(text):
    """The same extraction as hash_statements.py (copied: `python -I` does not import from the
    script's folder)."""
    out = []
    for m in re.finditer(r"(?m)^(theorem|def) ([^\s({\[]+)", text):
        kind, name = m.group(1), m.group(2)
        start = m.start()
        if kind == "theorem":
            end = text.index(":=", start)
        else:
            blank = re.search(r"\n[ \t]*\n", text[start:])
            end = start + blank.start() if blank else len(text)
        out.append((kind, name, text[start:end]))
    return out


def main():
    here = pathlib.Path(".")
    decls = {}
    for f in sorted(here.glob("*.lean")):
        raw = f.read_bytes()
        assert b"\r" not in raw, f.name  # LF only: the hash convention
        for kind, name, stmt in extract(raw.decode("utf-8")):
            assert name not in decls, name
            decls[name] = (kind, f.name, stmt, hashlib.sha256(stmt.encode("utf-8")).hexdigest())
    tpl = (here / "MATH_FOR_CODEX_2.template.md").read_text(encoding="utf-8")
    used = re.findall(r"\{\{STMT:([^}]+)\}\}", tpl)
    missing = sorted(set(decls) - set(used))
    extra = sorted(set(used) - set(decls))
    dup = sorted({u for u in used if used.count(u) > 1})
    assert not missing and not extra and not dup, (missing, extra, dup)

    def block(m):
        kind, fn, stmt, h = decls[m.group(1)]
        return f"sha256 `{h}` ({kind}, `{fn}`)\n\n```lean\n{stmt}\n```\n"

    out = re.sub(r"\{\{STMT:([^}]+)\}\}", block, tpl)

    def context(m):
        lines = [ln for ln in (here / m.group(1)).read_bytes().decode("utf-8").split("\n")
                 if re.match(r"(import |open |noncomputable section|namespace )", ln)]
        ctx = "\n".join(lines)
        h = hashlib.sha256(ctx.encode("utf-8")).hexdigest()
        return f"`{m.group(1)}`, context sha256 `{h}`:\n\n```lean\n{ctx}\n```\n"

    ctx_files = re.findall(r"\{\{CTX:([^}]+)\}\}", out)
    assert sorted(ctx_files) == sorted(f.name for f in here.glob("*.lean")), ctx_files
    out = re.sub(r"\{\{CTX:([^}]+)\}\}", context, out)
    out = out.replace("{{STATE}}", (here / "STATE_LINE.txt").read_text(encoding="utf-8").strip())
    assert "{{" not in out
    # verify every fenced Lean block against the hash printed before it
    n = 0
    for m in re.finditer(r"sha256 `([0-9a-f]{64})` \((theorem|def), `([^`]+)`\)\n\n```lean\n(.*?)\n```", out, re.S):
        assert hashlib.sha256(m.group(4).encode("utf-8")).hexdigest() == m.group(1)
        n += 1
    assert n == len(decls), (n, len(decls))
    target = here.resolve().parent / "MATH_FOR_CODEX_2.md"
    target.write_text(out, encoding="utf-8", newline="\n")
    print(f"wrote {target} with {n} statements, every hash checked")


if __name__ == "__main__":
    main()
