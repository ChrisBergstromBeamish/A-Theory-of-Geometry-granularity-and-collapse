# fix_parts_msg.py: one-time edit of the parts written by the builder (6 December 2026):
# message numbers are replaced by the date of the author's word (the public pages of the series
# carry no message number). Each old text must be found exactly once. Run once:
#   python -I -B -X utf8 fix_parts_msg.py
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(os.path.dirname(HERE), "parts")

EDITS = [
    ("p06_s3.html",
     "the author's word of 3 December 2026; msg_888, HINT, quoted at 2.2)",
     "the author's word of 3 December 2026; his word of 30 November 2026, a HINT, quoted at 2.2)"),
    ("p06_s3.html",
     "(Ownership.lean, the formal reading of msg_887, HINT)",
     "(Ownership.lean, the formal reading of the author's word of 30 November 2026 that the internal spaces are largely unaffected, a HINT)"),
    ("p06_s3.html",
     "P = Q is the case msg_886 names;",
     "P = Q is the case the author named on 30 November 2026 (quoted at 2.3);"),
    ("p06_s3.html",
     "on CURV-M31 (HINT, msg_888's formal reading)",
     "on CURV-M31 (HINT, the formal reading of the author's word of 30 November 2026 quoted at 2.2)"),
    ("p06_s3.html",
     "which is what msg_886 says of \"Every part of a particles standing wave\"",
     "which is what the author's word of 30 November 2026 (quoted at 2.3) says of \"Every part of a particles standing wave\""),
    ("p06_s3.html",
     "with HINTs beside it: msg_886 (quoted at 2.3);",
     "with HINTs beside it: the author's word of 30 November 2026 (quoted at 2.3);"),
    ("p06_s3.html",
     "(the author, 2 December 2026, msg_1105: \"This one is correct..\")",
     "(The author (2 December 2026), to that sentence: \"This one is correct..\")"),
]


def main():
    for name, old, new in EDITS:
        p = os.path.join(PARTS, name)
        with open(p, encoding="utf-8") as fh:
            s = fh.read()
        n = s.count(old)
        if n != 1:
            raise SystemExit("%s: found %d times: %s" % (name, n, old[:70]))
        s = s.replace(old, new)
        with open(p, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(s)
        print("applied:", name, old[:60])


if __name__ == "__main__":
    main()
