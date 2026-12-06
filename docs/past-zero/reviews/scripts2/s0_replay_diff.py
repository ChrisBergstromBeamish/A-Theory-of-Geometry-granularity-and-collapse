"""CHECK-PAST-ZERO-2, s0: are the round-one declarations replayed word for word,
and is the reply's code block the draft file?  Run: python -I -B -X utf8 s0_replay_diff.py"""
import re, sys, hashlib, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2] / "codex_draft"
r1 = (ROOT / "PastZero.lean").read_text(encoding="utf-8").splitlines()
r2 = (ROOT / "PastZero2.lean").read_text(encoding="utf-8").splitlines()
reply = (ROOT / "CODEX_REPLY_02.md").read_text(encoding="utf-8").splitlines()

STARTS = re.compile(r"^(?:(?:theorem|def|abbrev|structure|example|section|end|variable|open|set_option|noncomputable|namespace)\b|/--|/-!|--|#print)")

def decl(lines, kind, name):
    pat = re.compile(rf"^{kind}\s+{re.escape(name)}\b")
    for i, l in enumerate(lines):
        if pat.match(l):
            out = [l]
            for m in lines[i + 1:]:
                if m.strip() == "" or STARTS.match(m):
                    break
                out.append(m)
            return " ".join(" ".join(out).split())
    return None

names = [("abbrev", "Cov"), ("abbrev", "Ruler"), ("def", "Euclidean"), ("def", "share"),
         ("def", "beta"), ("def", "raiseH"), ("def", "curlV"), ("def", "J"), ("def", "div"),
         ("def", "Regions"), ("def", "Q"), ("def", "currentTotals"), ("def", "familyTotals"),
         ("def", "platformLaw"), ("def", "properStep"),
         ("theorem", "shared_time_curl"), ("theorem", "flux_cancel"), ("theorem", "clock_and_current"),
         ("theorem", "exterior_iff"), ("theorem", "slice_derivative"), ("theorem", "native_clock")]
ok_all = True
for kind, n in names:
    a, b = decl(r1, kind, n), decl(r2, kind, n)
    same = (a is not None) and (a == b)
    ok_all &= same
    print(f"{kind} {n}: identical (statement and proof, whitespace aside) = {same}")

# docstrings carried over unchanged (round one's check corrected two of them)
for n in ["flux_cancel", "exterior_iff"]:
    def doc(lines):
        for i, l in enumerate(lines):
            if re.match(rf"^theorem\s+{n}\b", l):
                j = i - 1
                buf = []
                while j >= 0 and not lines[j].startswith("/--"):
                    buf.insert(0, lines[j]); j -= 1
                buf.insert(0, lines[j])
                return " ".join(" ".join(buf).split())
    print(f"docstring of {n} unchanged from round one = {doc(r1) == doc(r2)}")

# reply code block versus the file
start = next(i for i, l in enumerate(reply) if l.strip() == "```lean")
stop = next(i for i in range(start + 1, len(reply)) if reply[i].strip() == "```")
block = reply[start + 1:stop]
print("reply code block equals the draft file, line for line =", block == r2)
print("draft sha256 =", hashlib.sha256((ROOT / "PastZero2.lean").read_bytes()).hexdigest())
print("SUMMARY all replays identical =", ok_all)
