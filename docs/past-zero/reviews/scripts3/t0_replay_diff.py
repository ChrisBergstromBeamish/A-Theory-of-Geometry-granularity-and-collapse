"""CHECK-PAST-ZERO-3, t0: the reply's code block against the draft, and the
declarations copied from rounds one and two against their sources.

Run: python -I -B -X utf8 t0_replay_diff.py
"""
import hashlib
import pathlib
import re
import sys

BASE = pathlib.Path(r"TR\docs\past-zero\codex_draft")
D3 = BASE / "PastZero3.lean"
D2 = BASE / "PastZero2.lean"
D1 = BASE / "PastZero.lean"
REPLY = BASE / "CODEX_REPLY_03.md"

out = []


def say(*a):
    out.append(" ".join(str(x) for x in a))


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


text3 = D3.read_text(encoding="utf-8")
say("sha256 PastZero3.lean:", hashlib.sha256(D3.read_bytes()).hexdigest())
say("starts with b603c747bae85490:", hashlib.sha256(D3.read_bytes()).hexdigest().startswith("b603c747bae85490"))
say("lines in PastZero3.lean:", len(text3.splitlines()))

reply = REPLY.read_text(encoding="utf-8")
m = re.search(r"```lean\n(.*?)\n```", reply, re.S)
block = m.group(1)
say("reply code block equals the draft (exact, trailing newline aside):", block.rstrip("\n") == text3.rstrip("\n"))

# the sorry
lines = text3.splitlines()
for i, ln in enumerate(lines, 1):
    if re.search(r"\bsorry\b", ln) and not ln.strip().startswith("--"):
        say("sorry at line", i, ":", ln.strip())
for i, ln in enumerate(lines, 1):
    if "expSource_flat_has_constant_segment" in ln and ln.lstrip().startswith("theorem"):
        say("declaration expSource_flat_has_constant_segment at line", i)
say("count of 'axiom ' declarations:", sum(1 for ln in lines if re.match(r"\s*axiom\s", ln)))
say("count of 'opaque ' declarations:", sum(1 for ln in lines if re.match(r"\s*opaque\s", ln)))

KW = r"(theorem|lemma|def|abbrev|structure|example|instance|section|end|namespace|/--|/-!|#print|noncomputable|open|variable|omit|local|set_option)"


def decls(text):
    """Map name -> (statement+proof text, docstring) for theorem/def/abbrev/structure."""
    res = {}
    ls = text.splitlines()
    starts = []
    for i, ln in enumerate(ls):
        mm = re.match(r"\s*(theorem|lemma|def|abbrev|structure)\s+([^\s({:]+)", ln)
        if mm:
            starts.append((i, mm.group(2)))
    for k, (i, name) in enumerate(starts):
        j = i + 1
        while j < len(ls):
            s = ls[j]
            if re.match(r"\s*" + KW + r"\b", s) or s.startswith("/--") or s.startswith("/-!") or s.startswith("-- "):
                if not s.startswith("    "):
                    break
            j += 1
        body = "\n".join(ls[i:j])
        # docstring just above
        d = i - 1
        doc = []
        if d >= 0 and ls[d].rstrip().endswith("-/"):
            while d >= 0:
                doc.insert(0, ls[d])
                if ls[d].lstrip().startswith("/--"):
                    break
                d -= 1
        res[name] = (body, "\n".join(doc))
    return res


d3 = decls(text3)
d2 = decls(D2.read_text(encoding="utf-8"))
d1 = decls(D1.read_text(encoding="utf-8"))
say("declarations in round three:", len(d3))
for name in d3:
    src = None
    if name in d2:
        src = ("round two", d2[name])
    elif name in d1:
        src = ("round one", d1[name])
    if src is None:
        continue
    same_body = norm(d3[name][0]) == norm(src[1][0])
    same_doc = norm(d3[name][1]) == norm(src[1][1])
    say(f"  {name}: from {src[0]}; statement and proof identical (whitespace aside): {same_body}; docstring identical: {same_doc}")
    if not same_body:
        a = norm(d3[name][0])
        b = norm(src[1][0])
        k = next((i for i in range(min(len(a), len(b))) if a[i] != b[i]), min(len(a), len(b)))
        say("     first difference at char", k)
        say("     round three:", a[max(0, k - 80):k + 120])
        say("     source     :", b[max(0, k - 80):k + 120])
    if not same_doc:
        say("     round-three docstring:", norm(d3[name][1]))
        say("     source docstring     :", norm(src[1][1]))

new = [n for n in d3 if n not in d2 and n not in d1]
say("new in round three:", ", ".join(new))

pathlib.Path(__file__).with_name("t0_replay_diff_output.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
