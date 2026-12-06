"""CHECK-DRAFT-BUILD-OVERVIEW, script 3.
(a) Words: search the draft and CODEX_REPLY.md for the words rule 14 forbids in our own sentences and for
    the words of WORDS.md / COMMON_RULES "Words" that a page never uses. Print each hit with its line.
(b) The step table: compare each `entry` row of the draft with the SPEC's Part T row (receipt, library,
    Lean), printing the SPEC cell beside the draft cell so a dropped qualifier can be seen.
(c) The author's two quotations: compare with the archive files, character for character.
Run: python -I -B -X utf8 s3_words_and_table.py
"""
import re, pathlib

TR = pathlib.Path(r"C:\physics\user\Desktop\Claude Code Handoff docs\GR-Dec 3\theory_repo")
DRAFT = TR / r"docs\build-particle-overview\codex_draft\BuildParticleOverview.lean"
REPLY = TR / r"docs\build-particle-overview\codex_draft\CODEX_REPLY.md"
SPEC = TR / r"docs\build-particle-overview\SPEC.md"
MSG = TR / r"codex\draft_build_particle_overview\MESSAGE.md"
ARCH = pathlib.Path(r"C:\physics\user\projects\physics-coordination\work\chris_words_2026-11-12")

draft = DRAFT.read_text(encoding="utf-8").splitlines()
reply = REPLY.read_text(encoding="utf-8").splitlines()
# Only the prose part of the reply (before the complete file) is checked separately from the Lean.
cut = next(i for i, l in enumerate(reply) if l.startswith("### Complete file"))
reply_prose = reply[:cut]

framing = r"\b(wrong|incorrect|disproves?|refutes?|refuted|contradicts?|falsified|unphysical|impossible|fails?)\b"
words = (r"\b(mass|masses|count(?!s\b)|process|fit|tune|rule|rules|at rest|horizon|light cone|pull|weight|"
         r"travels?|arrives?|late|far away|field|flux|orthogonal|Codex|Claude|Chris)\b")
for name, lines in (("draft", draft), ("reply prose", reply_prose)):
    print(f"== {name}: framing words ==")
    for i, l in enumerate(lines, 1):
        for m in re.finditer(framing, l, re.I):
            print(f"  {i}: [{m.group(0)}] {l.strip()[:150]}")
    print(f"== {name}: word-list hits ==")
    for i, l in enumerate(lines, 1):
        for m in re.finditer(words, l, re.I):
            print(f"  {i}: [{m.group(0)}] {l.strip()[:150]}")

msg = MSG.read_text(encoding="utf-8")
print("\n'Chris' in the message Codex received:", "Chris" in msg)

# (b) step table
spec = SPEC.read_text(encoding="utf-8").splitlines()
rows = [l for l in spec if re.match(r"^\| \d+ ", l)]
print("\n== SPEC Part T rows ==")
for r in rows:
    cells = [c.strip() for c in r.strip("|").split("|")]
    print("  SPEC:", cells)
src = "\n".join(draft)
print("\n== draft entry rows ==")
for m in re.finditer(r"\| \.(\w+) => ⟨(.*?)⟩", src, re.S):
    print("  DRAFT:", m.group(1), "|", re.sub(r"\s+", " ", m.group(2)))

# (c) quotations
q1 = "I don't think it has the three patterns, just what is observed. That said, you might see the patterns if you take the fourier transform (or the equivalent for the internal space)."
q2 = "Every part of a particles standing wave runs on the same clock because they're all at the same location in m3,1"
a112 = next(ARCH.glob("msg_112_*")).read_text(encoding="utf-8")
a886 = next(ARCH.glob("msg_886_*")).read_text(encoding="utf-8")
print("\nquote msg_112 in draft:", q1 in src, "| in archive:", q1 in a112)
print("quote msg_886 in draft:", q2 in src, "| in archive:", q2 in a886)
