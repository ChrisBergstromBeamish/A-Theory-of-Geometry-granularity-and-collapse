# show.py ID [ID ...] [-w N]: print the stripped line text around each candidate's word (read only).
import json, os, re, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "candidates.json"), encoding="utf-8"))
R = {r["id"]: r for r in d["rows"]}
args = sys.argv[1:]
W = 260
if "-w" in args:
    k = args.index("-w")
    W = int(args[k + 1])
    args = args[:k] + args[k + 2:]


def strip(s):
    s = re.sub(r"<[^>]*>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s))


for a in args:
    r = R[int(a)]
    with open(r["file"], encoding="utf-8", errors="replace") as fh:
        lines = fh.read().split("\n")
    t = lines[r["line"] - 1]
    if r["file"].endswith(".html"):
        t = strip(t)
    if r["file"].endswith("register.json"):
        t = t
    # find nth occurrence of word near the sentence
    sent = r["sentence"].strip("…")
    k = t.find(sent[:60]) if sent else -1
    w = t.find(r["word"], max(0, k))
    if w < 0:
        w = t.find(r["word"])
    print("[%d] %s | %s:%d" % (r["id"], r["doc"], os.path.basename(r["file"]), r["line"]))
    print("    " + t[max(0, w - W): w + W])
