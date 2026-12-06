"""REV-LEAN-P1 scratch: assemble one file that `lake env lean` can check on this laptop.

The patterns root here has no `.lake/build` (only Mathlib's oleans), so a scratch file cannot
import `Patterns.Spaces.Charge`. This program copies the bodies of the modules, unchanged, into one
file that imports Mathlib only, each body inside its own `section ... end` so that no `open` or
`variable` of one file reaches the next, and appends the reviewer's part (members, axioms).

    python -I -B -X utf8 assemble.py <out.lean> <reviewer part .lean> <module path> ...

Each module path is a file of the root; its `import` lines are dropped (every one imports Mathlib
or a module listed before it). The sha256 of every input is printed.
"""
import hashlib
import io
import sys

HEAD = """import Mathlib

-- REV-LEAN-P1 scratch (assembled by assemble.py; not a file of the root).
-- The root's lakefile options that bear on elaboration:
set_option relaxedAutoImplicit false
set_option maxSynthPendingDepth 3

"""


def main():
    out, part, mods = sys.argv[1], sys.argv[2], sys.argv[3:]
    chunks = [HEAD]
    for m in mods:
        raw = io.open(m, "rb").read()
        print(hashlib.sha256(raw).hexdigest(), m)
        text = raw.decode("utf-8").replace("\r\n", "\n")
        lines = text.split("\n")
        body = [l for l in lines if not l.startswith("import ")]
        chunks.append("section\n-- BEGIN %s\n" % m.replace("\\", "/"))
        chunks.append("\n".join(body).rstrip() + "\n")
        chunks.append("-- END %s\nend\n\n" % m.replace("\\", "/"))
    ptext = io.open(part, encoding="utf-8").read().replace("\r\n", "\n")
    print(hashlib.sha256(ptext.encode("utf-8")).hexdigest(), part)
    chunks.append(ptext)
    io.open(out, "w", encoding="utf-8", newline="\n").write("".join(chunks))
    print("written", out)


if __name__ == "__main__":
    main()
