"""FIX-DERIVE-SHARE-M: build the fixed ShareM.lean from the derivation's ShareM.lean.before_fix and
the check's CheckAppend.lean.part. Docstrings only are changed; every statement and every proof is
byte for byte the derivation's or the check's. Run: python -I -B -X utf8 build_fix_lean.py
"""
import hashlib
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
CHK = pathlib.Path(r"LEAN\patterns_codex2\check_share_m")

base = (HERE / "ShareM.lean.before_fix").read_bytes()
head = (CHK / "header.txt").read_bytes()
app = (CHK / "CheckAppend.lean.part").read_bytes()
check_whole = (CHK / "CheckShareM.lean").read_bytes()


def sha(b):
    return hashlib.sha256(b).hexdigest()


assert sha(base) == "df727829f154127d83e0ca95c02c6003e988f7affe8de181aac32f17dec22eca"
assert sha(app) == "347272c46951e58e8bf99bdaf001f527ceb8ffe9d6ab74ef01f641798381a6c7"
assert sha(check_whole) == "75b53608d7280a759eb046bba0bf1b39df117f9c408ae71c85ee5e0448f25ccb"

first, body = base.split(b"\n", 1)
assert first == b"import MinimumScale.LeastStep\r"
assert head.startswith(b"import MinimumScale.LeastStep\n")
assert head + body + app == check_whole  # the check's file is this composition

# 1. The derivation's own docstring of its part: one paragraph added (CRLF, as the body).
anchor = ("reduced, A3-M UNTRACED). Labels of every hypothesis are in `DERIVE-SHARE-M.md`, sections 2 and 4.\r\n"
          "-/\r\n").encode("utf-8")
added = ("reduced, A3-M UNTRACED). Labels of every hypothesis are in `DERIVE-SHARE-M.md`, sections 2 and 4.\r\n"
         "\r\n"
         "Fixed after CHECK-DERIVE-SHARE-M (FIX-DERIVE-SHARE-M, 6 December 2026): no statement and no proof\r\n"
         "of this part changed. Three Mathlib imports are added at the head, as the check's file has them,\r\n"
         "and the check's statements are carried in after this part, every statement, proof and name\r\n"
         "unchanged, in the namespace `MinimumScale.MS.StepObs.ShareM.Check`: C1 `share_quotient_form` (the\r\n"
         "displayed formula of SM-1 (i)); C3 `boundary_group_db`; C4 to C6, SM-3a (`partial_fractions_zero`,\r\n"
         "`partial_fractions_grouped`, `ker_inner_ne_top`, `whole_kept_per_read_velocity`); the witnesses\r\n"
         "C2 (`P41`, `p41_pass`, `boosted41`, `c2_least_step_motion_on_db_nonempty`) and C7\r\n"
         "(`c7_db_iff_rest_hyp`, `c7_whole_hyp`), which show hypothesis sets not empty and carry no result.\r\n"
         "-/\r\n").encode("utf-8")
assert body.count(anchor) == 1
body2 = body.replace(anchor, added)

# 2. The check's part: its opening docstring says where it comes from; nothing else changes.
old_doc_start = app.index(b"/-! # CHECK-DERIVE-SHARE-M")
old_doc_end = app.index(b"-/", old_doc_start) + 2
new_doc = ("/-! # CHECK-DERIVE-SHARE-M: the checker's statements, carried in\n"
           "\n"
           "Written by the independent check (6 December 2026) and carried into the derivation's\n"
           "`ShareM.lean` by FIX-DERIVE-SHARE-M (6 December 2026), every statement, every proof and every\n"
           "name unchanged. Source: `LEAN\\patterns_codex2\\check_share_m\\CheckShareM.lean`\n"
           "(sha256 `75b53608d7280a759eb046bba0bf1b39df117f9c408ae71c85ee5e0448f25ccb`), its part\n"
           "`CheckAppend.lean.part` (sha256\n"
           "`347272c46951e58e8bf99bdaf001f527ceb8ffe9d6ab74ef01f641798381a6c7`). Not a library file;\n"
           "nothing public. Pure mathematics; the docstrings are narrative only. The witnesses C2 and C7\n"
           "show hypothesis sets not empty and carry no result. -/").encode("utf-8")
app2 = app[:old_doc_start] + new_doc + app[old_doc_end:]

out = head + body2 + app2

# Every statement and proof unchanged: the parts outside the two docstrings are byte for byte.
assert out.startswith(head)
assert body2.replace(added, anchor) == body
tail_old = app[old_doc_end:]
tail_new = app2[len(app[:old_doc_start]) + len(new_doc):]
assert tail_old == tail_new
assert out.endswith(tail_old)

(HERE / "ShareM.lean").write_bytes(out)
print("ShareM.lean written:", len(out), "bytes; sha256", sha(out))
print("lines:", out.count(b"\n"))
print("check part from its namespace on, byte for byte the check's:",
      out[out.index(b"namespace MinimumScale.MS.StepObs.ShareM.Check"):] ==
      app[app.index(b"namespace MinimumScale.MS.StepObs.ShareM.Check"):])
