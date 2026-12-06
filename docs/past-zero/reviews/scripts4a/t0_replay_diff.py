"""CHECK-PAST-ZERO-4A, t0: the draft's hash, the reply's code block against
the draft, admissions, and the declarations of lines 20 to 1944 that round
four copies from round three (PastZero3.lean) or from the round-three
checker's appendix (CheckAppendix3.lean), compared statement and proof,
whitespace aside.

Run: python -I -B -X utf8 t0_replay_diff.py
"""
import hashlib
import pathlib
import re

BASE = pathlib.Path(r"TR\docs\past-zero\codex_draft")
D4 = BASE / "PastZero4.lean"
D3 = BASE / "PastZero3.lean"
CK3 = pathlib.Path(r"LEAN\patterns_codex2\check_past_zero_3\CheckAppendix3.lean")
MYCOPY = pathlib.Path(r"LEAN\patterns_codex2\check_past_zero_4a\PastZero4.lean")
REPLY = BASE / "CODEX_REPLY_04_COMPLETE.md"

out = []


def say(*a):
    out.append(" ".join(str(x) for x in a))


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


b4 = D4.read_bytes()
h4 = hashlib.sha256(b4).hexdigest()
say("sha256 PastZero4.lean:", h4)
say("starts with 102aebcd9337ffa5:", h4.startswith("102aebcd9337ffa5"))
say("checker A's copy has the same sha256:", hashlib.sha256(MYCOPY.read_bytes()).hexdigest() == h4)
text4 = b4.decode("utf-8")
lines4 = text4.splitlines()
say("lines:", len(lines4), " bytes:", len(b4))

reply = REPLY.read_text(encoding="utf-8")
m = re.search(r"```lean\n(.*?)\n```", reply, re.S)
say("complete reply's code block equals the draft (trailing newline aside):",
    m is not None and m.group(1).rstrip("\n") == text4.rstrip("\n"))

# admissions: outside comments and docstrings
def strip_comments(t):
    t = re.sub(r"/-.*?-/", " ", t, flags=re.S)
    t = re.sub(r"--[^\n]*", " ", t)
    return t

code4 = strip_comments(text4)
say("'sorry' in code (comments and docstrings removed):", len(re.findall(r"\bsorry\b", code4)))
say("'admit' in code:", len(re.findall(r"\badmit\b", code4)))
say("'axiom' declarations:", len(re.findall(r"(?m)^\s*axiom\s", code4)))
say("'opaque' declarations:", len(re.findall(r"(?m)^\s*opaque\s", code4)))
say("'admit' anywhere (docstrings included):", len(re.findall(r"admit", text4)))
say("#print axioms lines:", len(re.findall(r"(?m)^#print axioms", text4)))


def decls(text):
    """name -> statement+proof (from the keyword to the next top-level item)."""
    ls = text.splitlines()
    res = {}
    starts = []
    for i, ln in enumerate(ls):
        mm = re.match(r"(?:private\s+)?(theorem|lemma|def|abbrev|structure)\s+([^\s({:]+)", ln)
        if mm:
            starts.append((i, mm.group(2)))
    for k, (i, name) in enumerate(starts):
        j = i + 1
        while j < len(ls):
            l = ls[j]
            if re.match(r"(/--|/-!|theorem|lemma|def|abbrev|structure|example|section|end |namespace|open |variable|private|#print|noncomputable|set_option|local )", l):
                break
            j += 1
        res[name] = "\n".join(ls[i:j])
    return res


d4 = decls(text4)
d3 = decls(D3.read_text(encoding="utf-8"))
dk = decls(CK3.read_text(encoding="utf-8"))

# declarations of checker A's part (lines 20 to 1944)
mine = []
for i, ln in enumerate(lines4, 1):
    if 20 <= i < 1944:
        mm = re.match(r"(?:private\s+)?(theorem|lemma|def|abbrev|structure)\s+([^\s({:]+)", ln)
        if mm:
            mine.append((i, mm.group(1), mm.group(2)))
say("declarations in lines 20 to 1943:", len(mine),
    "of which theorem/lemma:", sum(1 for _, k, _ in mine if k in ("theorem", "lemma")))

for i, kind, name in mine:
    src = None
    if name in d3:
        src = ("PastZero3", d3[name])
    elif name in dk:
        src = ("CheckAppendix3", dk[name])
    if src:
        same = norm(src[1]) == norm(d4[name])
        say(f"  line {i} {kind} {name}: copied from {src[0]}; identical (whitespace aside): {same}")

new = [n for _, k, n in mine if n not in d3 and n not in dk]
say("new in round four (lines 20 to 1943):", len(new))
say("  ", ", ".join(new))

p = pathlib.Path(__file__).with_name("t0_replay_diff_output.txt")
p.write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
