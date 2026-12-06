# build.py: makes the page hk-gaps.html, the data file data/gap_register.jsonl, and the two lists the wave pass
# merges (OPEN_PROOFS.json, OBJECT_PROPERTIES.json), from the files. Written by BUILD-hk-gaps (build wave 8),
# Sunday 6 December 2026. No row, holder, state or closure is typed here: each is read from the file and row named.
# Reads: the sources of SOURCES below, the totals of the catalog (catalog/COUNTS.json), the names (only) of the
# files of the author's two archives (for the date of each message), and the names of the built pages under docs/.
# Writes only in this document's folder. Deterministic: run again on unchanged files, it writes the same bytes.
# Run: python -I -B -X utf8 build.py          (writes)
#      python -I -B -X utf8 build.py --dry    (writes nothing; prints the sha256 of each output)
import hashlib
import html
import json
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(ART))
GR = os.path.dirname(TR)
DOC = "hk-gaps"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
OUT_PAGE = os.path.join(ART, DOC + ".html")
OUT_DATA = os.path.join(ART, "data", "gap_register.jsonl")
OUT_OP = os.path.join(ART, "OPEN_PROOFS.json")
OUT_PROPS = os.path.join(ART, "OBJECT_PROPERTIES.json")
BODY = os.path.join(ART, "parts", "body.html")
STYLE = os.path.join(ART, "parts", "style.css")

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]
MON3 = {m[:3]: i + 1 for i, m in enumerate(MONTHS)}
DAYS = {"Sun": "Sunday", "Mon": "Monday", "Tue": "Tuesday", "Wed": "Wednesday", "Thu": "Thursday",
        "Fri": "Friday", "Sat": "Saturday"}
DATE = re.compile(r"(Sun|Mon|Tue|Wed|Thu|Fri|Sat) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) +(\d{1,2}) "
                  r"(\d\d):(\d\d):\d\d PST (\d{4})")
TASK_HEADS = {"W": "OPEN, A TASK: FREEZE, PLACE, REVIEW", "MATH": "OPEN, A TASK: MATHEMATICS",
              "SOURCES": "OPEN, A TASK: AN OBSERVATION OR A SOURCE", "PHYS-DERIV": "OPEN, A TASK: A PHYSICS DERIVATION",
              "RULERS": "OPEN, A TASK: A DERIVATION BY f · dr"}
NOT_GAP_HEADS = {"ALREADY": "ALREADY ON FILE", "REDUNDANT": "THE SAME AS ANOTHER ROW",
                 "SPECIFIC": "A USE CASE; ITS GENERAL FORM NAMED", "NOT NEEDED": "NOT NEEDED"}
PROP_GAP_WORDS = ["NOT YET UNDERSTOOD", "UNTRACED", "JUST IS candidate", "HINT"]
OBJECTS = [("C", "Collapse", "library/LEDGER_COLLAPSE.json", "the Collapse"),
           ("G", "Granularity", "library/LEDGER_GRANULARITY.json", "Granularity"),
           ("Y", "Geometry", "library/LEDGER_GEOMETRY.json", "the Geometry")]
PATHS = [(r"C:[\\/]+Users[\\/]+user[\\/]+Desktop[\\/]+Claude Code Handoff docs[\\/]+GR-Dec 3[\\/]+theory_repo", "TR"),
         (r"C:[\\/]+Users[\\/]+user[\\/]+Desktop[\\/]+Claude Code Handoff docs[\\/]+GR-Dec 3", "GR"),
         (r"C:[\\/]+Users[\\/]+user[\\/]+lean", "LEAN"),
         (r"C:[\\/]+Users[\\/]+user[\\/]+projects", "PROJECTS"),
         (r"C:[\\/]+Users[\\/]+user", "HOME"),
         (r"TR", "TR"),
         (r"GR", "GR"),
         (r"HOME", "HOME"),
         (r"\buser\b", "the user")]
FLAG_TEXT = {
    "rulers": "the rulers: a derivation task by the integral of f · dr, never a question",
    "L": "names L as a place: to reference the result that there is no difference between inside and outside L",
    "paper1": "names the first paper: never a source",
    "workings": "names the workings of the Collapse: to be read; they are out of scope, never a gap to derive",
}


# ---------------------------------------------------------------- reading
def rel(p):
    return p.replace("\\", "/")


def read_bytes(relpath):
    with open(os.path.join(TR, *relpath.split("/")), "rb") as fh:
        return fh.read()


def latest_insights():
    ks = []
    for f in os.listdir(os.path.join(TR, "library")):
        m = re.match(r"CENTRAL_INSIGHTS_v0\.(\d+)\.md$", f)
        if m:
            ks.append(int(m.group(1)))
    return "library/CENTRAL_INSIGHTS_v0.%d.md" % max(ks)


def msg_dates():
    out = {}
    for a in ARCHIVES:
        if not os.path.isdir(a):
            continue
        for f in sorted(os.listdir(a)):
            m = re.match(r"msg_(\d+)[a-z]?(?:_(?:to_)?(\d+))?_(\d{4})-(\d{2})-(\d{2})", f)
            if m:
                lo = int(m.group(1))
                hi = int(m.group(2) or lo)
                for k in range(lo, hi + 1):
                    out.setdefault(k, (int(m.group(3)), int(m.group(4)), int(m.group(5))))
    return out


MSG = msg_dates()
BUILT = sorted(d for d in os.listdir(os.path.join(TR, "docs"))
               if d != DOC and os.path.isfile(os.path.join(TR, "docs", d, d + ".html")))


def show_date(m):
    return "%s %d %s %s, %s:%s PST" % (DAYS[m.group(1)], int(m.group(3)), MONTHS[MON3[m.group(2)] - 1],
                                       m.group(6), m.group(4), m.group(5))


def last_date(s):
    ms = list(DATE.finditer(s))
    return show_date(ms[-1]) if ms else "no date line"


def last_pass(s):
    ns = [int(n) for n in re.findall(r"WAVE-PASS-(\d+)", s)]
    return ("the wave-%d pass" % max(ns)) if ns else "no wave pass named"


# ---------------------------------------------------------------- text
def dated(k):
    if k in MSG:
        y, mo, d = MSG[k]
        return "his message of %d %s %d" % (d, MONTHS[mo - 1], y)
    return "a message of his (no date found in the archive)"


def tidy(s):
    s = "" if s is None else str(s)
    s = re.sub(r"msg_(\d+)", lambda m: dated(int(m.group(1))), s)
    for pat, lab in PATHS:
        s = re.sub(pat, lab, s)
    return s


def cap(s):
    return s[:1].upper() + s[1:]


def esc(s):
    return html.escape(s, quote=False)


def held(s, tag="span"):
    s = tidy(s)
    if not s.strip():
        return ""
    e = esc(s)
    e = re.sub(r"`([^`\n]+)`", r"<code>\1</code>", e)
    e = re.sub(r"\*\*([^*\n]+)\*\*", r"\1", e)
    return '<%s class="held">%s</%s>' % (tag, e, tag)


def code(s):
    return "<code>%s</code>" % esc(tidy(s))


def doclink(d):
    d = str(d)
    if d in BUILT:
        return '<a href="../%s/%s.html"><code>%s</code></a>' % (d, d, esc(d))
    return code(d)


def docs_line(ds):
    ds = [d for d in ds if d]
    return ", ".join(doclink(d) for d in ds) if ds else "none named"


def k(label):
    return '<span class="k">%s</span>' % label


def pill(text, cls):
    return '<span class="pill %s">%s</span>' % (cls, esc(text))


def flags_of(text, group=""):
    out = []
    if group == "RULERS" or re.search(r"rulers?[^.]{0,80}not yet understood|not yet understood[^.]{0,80}\brulers?",
                                      text, re.I):
        out.append("rulers")
    if re.search(r"\b(?:inside|outside|within|beyond|exactly at|at) L(?![\w\-])", text):
        out.append("L")
    if re.search(r"\bpaper 1\b|\bfirst paper\b|Photon Thought Experiment|Why Is It Impossible to Escape", text, re.I):
        out.append("paper1")
    if re.search(r"how (?:the |a )?collapse works|workings of the collapse|which outcome is drawn|"
                 r"which outcome (?:it|a collapse) draws|how (?:the )?outcome is (?:chosen|drawn)", text, re.I):
        out.append("workings")
    return out


def flag_pills(fl):
    return " ".join(pill("FLAG: " + {"rulers": "the rulers", "L": "L as a place", "paper1": "the first paper",
                                     "workings": "the Collapse's workings"}[f], "fl") for f in fl)


# ---------------------------------------------------------------- the sources
def load():
    S = {}
    ci_path = latest_insights()
    S["files"] = [("register", "plan/OPEN_PROOFS_REGISTER.json", "the open-proofs register",
                   "every row: its statement, members, documents waiting, state, kind, verdict, group, what is missing, "
                   "insights, and every column after an insight; every group"),
                  ("ledC", "library/LEDGER_COLLAPSE.json", "the Collapse's property list", "every row"),
                  ("ledG", "library/LEDGER_GRANULARITY.json", "Granularity's property list", "every row"),
                  ("ledY", "library/LEDGER_GEOMETRY.json", "the Geometry's property list", "every row"),
                  ("ci", ci_path, "the central insights", "the table of the list at a glance"),
                  ("clist", "library/COLLAPSE_LIST_FOR_THE_AUTHOR.md", "the Collapse's list for the author",
                   "every question: its title, its line Held on, what waits on it, the question"),
                  ("qlist", "plan/04_QUESTIONS_FOR_CHRIS.md", "the author's list of questions and alarms",
                   "every numbered item of Parts A, B and C: its head"),
                  ("cat", "catalog/COUNTS.json", "the catalog's totals", "its totals of gaps, by kind and by verdict")]
    S["bytes"] = {key: read_bytes(p) for key, p, _, _ in S["files"]}
    S["text"] = {key: b.decode("utf-8") for key, b in S["bytes"].items()}
    S["reg"] = json.loads(S["text"]["register"])
    S["led"] = {o: json.loads(S["text"]["led" + o]) for o, _, _, _ in OBJECTS}
    S["cat"] = json.loads(S["text"]["cat"])
    S["cat_mtime"] = os.path.getmtime(os.path.join(TR, "catalog", "COUNTS.json"))
    S["page_mtimes"] = sorted(os.path.getmtime(os.path.join(TR, "docs", d, d + ".html")) for d in BUILT)
    return S


def written_of(S, key):
    t = S["text"][key]
    if key == "register":
        w = S["reg"]["written"]
        return last_pass(w), last_date(w)
    if key.startswith("led"):
        w = S["led"][key[3]]["written"]
        return last_pass(w), last_date(w)
    if key == "ci":
        ms = list(re.finditer(r"\*\*Version 0\.\d+\*\* \((WAVE-PASS-\d+), ", t[:20000]))
        if ms:
            seg = t[ms[-1].start():ms[-1].start() + 200]
            return last_pass(seg), last_date(seg)
        return "no writer line", last_date(t[:3000])
    if key == "clist":
        head = t[:3000]
        return last_pass(head), last_date(head)
    if key == "qlist":
        return "kept by the project manager", "no date line of its own (read as it stands)"
    if key == "cat":
        lt = time.localtime(S["cat_mtime"])
        return "the catalog's program", "%s %d %s %d, %02d:%02d PST (the time of its file)" % (
            time.strftime("%A", lt), lt.tm_mday, MONTHS[lt.tm_mon - 1], lt.tm_year, lt.tm_hour, lt.tm_min)
    return "", ""


# ---------------------------------------------------------------- the register
def member_doc(x):
    if not x["members"]:
        return None, "no member listed"
    first = x["members"][0]
    src = x["member_sources"].get(first, "")
    m = re.match(r"docs/([^/]+)/OPEN_PROOFS\.json", src)
    if m:
        return m.group(1), "%s (%s)" % (first, src)
    return None, "%s (%s)" % (first, src)


def reg_head(x):
    v = x["verdict"]
    if v in NOT_GAP_HEADS:
        return NOT_GAP_HEADS[v]
    if re.search(r"(?<!not )\bset aside\b", x["state"] + " " + x["note"], re.I):
        return "SET ASIDE BY THE AUTHOR'S WORD"
    g = x["group"]
    if g in TASK_HEADS:
        return TASK_HEADS[g]
    return "OPEN, A STEP MISSING"


def after_cols(rows):
    return [c for c in rows[0] if c.startswith("after_")]


def changed(x, cols):
    out = []
    for c in cols:
        v = str(x.get(c, ""))
        if v.startswith("UNCHANGED") and not v.startswith("UNCHANGED in its own statement"):
            continue
        if v.startswith("not OPEN"):
            continue
        out.append((c, v))
    return out


def glance(S):
    out = {}
    t = S["text"]["ci"]
    a = t.find("## The list at a glance")
    b = t.find("\n## ", a + 5)
    for line in t[a:b].split("\n"):
        m = re.match(r"\| (\d+) \| (.+?) \| (.+?) \| (.+?) \| (.+?) \|\s*$", line)
        if m:
            out[m.group(1)] = (m.group(2), m.group(3))
    return out


def insight_bits(ids, GL):
    bits = []
    for i in ids:
        i = str(i).strip()
        if i in GL:
            bits.append('<a href="#ci-%s">%s</a> (%s)' % (i, i, held(GL[i][1])))
        elif re.match(r"S\d+$", i):
            bits.append("%s (a supporting entry)" % esc(i))
        else:
            bits.append(held(i))
    return "; ".join(bits)


# ---------------------------------------------------------------- the Collapse's list and the author's list
def collapse_questions(S):
    t = S["text"]["clist"]
    lines = t.split("\n")
    head_open = any("questions are waiting for your word" in ln for ln in lines[:6])
    qs = []
    cur = None
    for n, ln in enumerate(lines, 1):
        m = re.match(r"### Question (\d+)\. (.+?)\s*$", ln)
        if m:
            cur = {"n": m.group(1), "title": m.group(2), "line": n, "held_on": "", "waits": "", "question": ""}
            qs.append(cur)
            continue
        if ln.startswith("## ") or ln.startswith("### "):
            cur = None
            continue
        if cur is None:
            continue
        for lab, key in (("**Held on:**", "held_on"), ("**What waits on it.**", "waits"), ("**The question.**", "question")):
            if ln.startswith(lab):
                cur[key] = ln[len(lab):].strip()
    for q in qs:
        title = q["title"]
        q["state"] = ("ANSWERED" if re.search(r"\bANSWERED\b", title) else
                      ("OPEN, WITH THE AUTHOR" if head_open else "OPEN, NOT YET JUDGED"))
    return qs


def author_list(S):
    t = S["text"]["qlist"]
    out = []
    for n, ln in enumerate(t.split("\n"), 1):
        m = re.match(r"\*\*([ABC]\d+)\. (.+?)\*\*", ln)
        if not m:
            continue
        codev, head = m.group(1), m.group(2)
        part = codev[0]
        if part == "C":
            st = "ALARM, TOLD (not asked)"
        elif head.startswith("WITHDRAWN"):
            st = "WITHDRAWN"
        elif head.startswith("DECIDED ON FILE"):
            st = "DECIDED ON FILE"
        elif head.startswith("ANSWERED"):
            st = "ANSWERED, TO BE DERIVED (a HINT)" if part == "A" else "ANSWERED"
        else:
            st = "OPEN, WITH THE AUTHOR"
        out.append({"code": codev, "head": head, "line": n, "state": st, "part": part})
    return out


# ---------------------------------------------------------------- build
def make():
    S = load()
    reg = S["reg"]
    rows = reg["rows"]
    groups = reg["groups"]
    gorder = [g["group"] for g in groups]
    gmap = {g["group"]: g for g in groups}
    cols = after_cols(rows)
    GL = glance(S)
    by_key = {x["key"]: x["row"] for x in rows}
    by_row = {x["row"]: x for x in rows}
    task_groups = [g for g in gorder if str(gmap[g].get("central_insight", "")).startswith("none needed")]

    # properties
    props = []
    for o, name, path, the in OBJECTS:
        for i, x in enumerate(S["led"][o]["rows"]):
            x = dict(x)
            x["_src"] = path
            x["_i"] = i
            rids = []
            for e in x.get("register_rows", []):
                m = re.search(r"\bR\d{3}\b", str(e))
                if m:
                    rids.append(m.group(0))
                elif str(e).strip() in by_key:
                    rids.append(by_key[str(e).strip()])
            x["_rids"] = rids
            props.append(x)
    pmap = {p["id"]: p for p in props}

    # questions of the Collapse's list, with their joins
    cqs = collapse_questions(S)
    for q in cqs:
        pids = [p for p in re.findall(r"\b([CGY]\d{2})\b", q["held_on"]) if p in pmap]
        rids = re.findall(r"\bR\d{3}\b", q["held_on"])
        for m in re.finditer(r"register(?: row)? ([A-Z][A-Z0-9-]+)", q["held_on"]):
            if m.group(1) in by_key:
                rids.append(by_key[m.group(1)])
        q["_pids"] = list(dict.fromkeys(pids))
        q["_rids"] = list(dict.fromkeys(rids))
    reg_props = {}
    for p in props:
        for r in p["_rids"]:
            reg_props.setdefault(r, []).append(p["id"])
    reg_qs, prop_qs = {}, {}
    for q in cqs:
        for r in q["_rids"]:
            reg_qs.setdefault(r, []).append(q["n"])
        for pid in q["_pids"]:
            prop_qs.setdefault(pid, []).append(q["n"])
            for r in pmap[pid]["_rids"]:
                reg_qs.setdefault(r, [])
                if q["n"] not in reg_qs[r]:
                    reg_qs[r].append(q["n"])

    aq = author_list(S)

    data = []
    flagged = []

    # register rows
    def reg_text(x):
        return " ".join([x["statement"], x["missing"], x["note"], x["kind_as_written"], x["state"]])

    def reg_card(x, open_row):
        rid = x["row"]
        head = reg_head(x)
        fl = flags_of(reg_text(x), x["group"])
        if fl:
            flagged.append(("register row " + rid, "#reg-" + rid, fl))
        hdoc, hfirst = member_doc(x)
        ch = changed(x, cols)
        settled = [c for c, v in ch if v.startswith("SETTLED")]
        cls = "gr" if open_row else "gr ng"
        h = ['<div class="%s" id="reg-%s">' % (cls, rid),
             '<p class="rh"><b>%s</b> %s %s%s %s</p>' % (rid, code(x["key"]), pill(head, "hs"),
                                                      (" " + pill("ALSO MARKED SETTLED: " + ", ".join(settled), "st"))
                                                      if settled else "", flag_pills(fl)),
             "<p>%s%s</p>" % (k("Statement"), held(x["statement"]))]
        if x["lean_names"]:
            h.append("<p>%s%s</p>" % (k("Lean names"), ", ".join(code(n) for n in x["lean_names"])))
        h.append("<p>%s%s <span class=\"src\">(the first member the register lists: %s)</span> · %s%s</p>" % (
            k("Held in"), doclink(hdoc) if hdoc else "not a page", held(hfirst), k("Waiting"),
            docs_line(x["waits"])))
        h.append("<p>%s%s · %s%s · %s%s · %s%s%s <span class=\"src\">(register row %s: its state, kind, "
                 "general and verdict%s)</span></p>" % (
                     k("State"), held(x["state"]), k("Kind"), held(x["kind_as_written"]), k("General"),
                     held(x["general"]), k("Verdict"), esc(x["verdict"]),
                     (', group <a href="#grp-%s">%s</a>' % (x["group"], esc(x["group"]))) if x["group"] else "",
                     rid, ", group" if x["group"] else ""))
        if x["note"]:
            h.append("<p>%s%s</p>" % (k("Note"), held(x["note"])))
        if x["serves"]:
            h.append("<p>%s%s</p>" % (k("Serves"), held("; ".join(map(str, x["serves"])))))
        if x["missing"]:
            h.append("<p>%s%s</p>" % (k("What is missing"), held(x["missing"])))
        place = []
        if x["verdict_ref"]:
            place.append(held(x["verdict_ref"]))
        if open_row and x["group"] == "W":
            place.append("the freeze round's prover, its placement and one review (the register's group W), after "
                         "the author's hold on proofs")
        if x["insights"]:
            place.append("the central insights named: " + insight_bits(x["insights"], GL))
        if not place:
            place.append("no closure path on file yet")
        h.append("<p>%s%s</p>" % (k("The place that answers it"), "; ".join(place)))
        if ch:
            h.append("<div>%s<ul class=\"ch\">%s</ul></div>" % (k("Changed by the insights"), "".join(
                "<li>%s: %s</li>" % (code(c), held(v)) for c, v in ch)))
        j = []
        if rid in reg_props:
            j.append("properties " + ", ".join('<a href="#prop-%s">%s</a>' % (p, p) for p in reg_props[rid]))
        if rid in reg_qs and reg_qs[rid]:
            j.append("the Collapse's questions " + ", ".join('<a href="#cq-%s">%s</a>' % (n, n) for n in reg_qs[rid]))
        if j:
            h.append("<p>%s%s</p>" % (k("Joined"), "; ".join(j)))
        h.append("</div>")
        states = [{"state": head, "from": "plan/OPEN_PROOFS_REGISTER.json row %s: verdict %s%s" % (
            rid, x["verdict"], (", group " + x["group"]) if x["group"] else "")},
            {"state": tidy(x["state"]), "from": "plan/OPEN_PROOFS_REGISTER.json row %s: state" % rid},
            {"state": tidy(x["kind_as_written"]), "from": "plan/OPEN_PROOFS_REGISTER.json row %s: kind" % rid}]
        states += [{"state": tidy(v), "from": "plan/OPEN_PROOFS_REGISTER.json row %s: %s" % (rid, c)} for c, v in ch]
        data.append({"id": "REG-" + rid, "source": "plan/OPEN_PROOFS_REGISTER.json", "at": "row " + rid,
                     "key": x["key"], "statement": tidy(x["statement"]), "lean_names": x["lean_names"],
                     "holder": hdoc or tidy(hfirst), "waiting": x["waits"], "head_state": head, "states": states,
                     "missing": tidy(x["missing"]), "closure": tidy(x["verdict_ref"]) or None,
                     "insights": x["insights"], "flags": fl,
                     "joined": ["PROP-" + p for p in reg_props.get(rid, [])] + ["CQ-" + n for n in reg_qs.get(rid, [])]})
        return "\n".join(h)

    t_rows = []
    seen = set()
    for g in gorder:
        grows = [x for x in rows if x["verdict"] == "OPEN" and x["group"] == g]
        miss = gmap[g].get("missing_step", "")
        t_rows.append('<details class="grp" id="grp-%s"><summary><b>%s</b> · %d open row%s · %s</summary>' % (
            g, esc(g), len(grows), "" if len(grows) == 1 else "s", held(miss[:160] + ("…" if len(miss) > 160 else ""))))
        for x in grows:
            t_rows.append(reg_card(x, True))
            seen.add(x["row"])
        t_rows.append("</details>")
    stray = [x for x in rows if x["verdict"] == "OPEN" and x["row"] not in seen]
    if stray:
        t_rows.append('<details class="grp" id="grp-none"><summary><b>No group named</b> · %d open rows</summary>' % len(stray))
        for x in stray:
            t_rows.append(reg_card(x, True))
            seen.add(x["row"])
        t_rows.append("</details>")
    t_notgaps = []
    for v in ["ALREADY", "REDUNDANT", "SPECIFIC", "NOT NEEDED"]:
        vr = [x for x in rows if x["verdict"] == v]
        t_notgaps.append('<details class="grp" id="ng-%s"><summary><b>%s</b> · %d row%s</summary>' % (
            v.replace(" ", "-"), esc(NOT_GAP_HEADS[v]), len(vr), "" if len(vr) == 1 else "s"))
        for x in vr:
            t_notgaps.append(reg_card(x, False))
            seen.add(x["row"])
        t_notgaps.append("</details>")
    other = [x for x in rows if x["row"] not in seen]
    if other:
        t_notgaps.append('<details class="grp" id="ng-other"><summary><b>Another verdict</b> · %d rows</summary>' % len(other))
        for x in other:
            t_notgaps.append(reg_card(x, False))
            seen.add(x["row"])
        t_notgaps.append("</details>")
    assert len(seen) == len(rows) == len({x["row"] for x in rows}), "a register row is missing or doubled"

    # groups table
    t_groups = ['<table class="small"><thead><tr><th>Group</th><th>What is missing (the register\'s sentence)</th>'
                '<th>Central insights named</th><th>Open rows</th><th>Documents waiting</th><th>Joined</th></tr></thead><tbody>']
    for g in gorder:
        G = gmap[g]
        grow_ids = [x["row"] for x in rows if x["verdict"] == "OPEN" and x["group"] == g]
        kind = "a task" if g in task_groups else "a step missing"
        jp = sorted({p for r in grow_ids for p in reg_props.get(r, [])}, key=lambda s: (s[0], int(s[1:])))
        jq = sorted({n for r in grow_ids for n in reg_qs.get(r, [])}, key=int)
        jtxt = []
        if jp:
            jtxt.append("properties " + ", ".join('<a href="#prop-%s">%s</a>' % (p, p) for p in jp))
        if jq:
            jtxt.append("questions " + ", ".join('<a href="#cq-%s">%s</a>' % (n, n) for n in jq))
        t_groups.append('<tr id="x1-%s"><td><a href="#grp-%s"><b>%s</b></a><br><span class="muted">%s</span></td><td>%s</td>'
                        '<td>%s</td><td>%d</td><td>%d</td><td>%s</td></tr>' % (
                            g, g, esc(g), kind, held(G.get("missing_step", "")), held(str(G.get("central_insight", ""))),
                            len(grow_ids), len(G.get("documents", [])), "; ".join(jtxt) or "none"))
        data.append({"id": "GRP-" + g, "source": "plan/OPEN_PROOFS_REGISTER.json", "at": "groups: " + g,
                     "statement": tidy(G.get("missing_step", "")), "kind": kind, "holder": "the open-proofs register",
                     "waiting": G.get("documents", []), "head_state": "OPEN, A TASK" if g in task_groups else "OPEN, A STEP MISSING",
                     "states": [{"state": kind, "from": "plan/OPEN_PROOFS_REGISTER.json groups: %s central_insight" % g}],
                     "closure": tidy(str(G.get("central_insight", ""))), "open_rows": grow_ids,
                     "joined": ["PROP-" + p for p in jp] + ["CQ-" + n for n in jq], "flags": []})
    t_groups.append("</tbody></table>")

    # properties
    t_props = []
    for o, name, path, the in OBJECTS:
        pr = [p for p in props if p["_src"] == path]
        gaps = [p for p in pr if p.get("status_word") in PROP_GAP_WORDS]
        rest = [p for p in pr if p.get("status_word") not in PROP_GAP_WORDS]
        t_props.append('<h4 id="x4-%s">%s: %d rows; %d gaps today</h4>' % (o, esc(cap(the)), len(pr), len(gaps)))
        for p in gaps:
            pid = p["id"]
            fl = flags_of(" ".join([p["statement"], p["status"], p["carrier_or_why"]]))
            if fl:
                flagged.append(("property " + pid, "#prop-" + pid, fl))
            sw = p["status_word"]
            if sw == "NOT YET UNDERSTOOD":
                head = "NOT YET UNDERSTOOD: A DERIVATION OR AN OBSERVATION OWED"
            elif sw == "UNTRACED":
                head = "UNTRACED"
            elif sw == "JUST IS candidate":
                head = ("OPEN, WITH THE AUTHOR: A CANDIDATE FOR THE REGISTRY" if pid in prop_qs
                        else "A CANDIDATE FOR THE REGISTRY (NOT ASKED IN THE COLLAPSE'S LIST)")
            else:
                head = "A HINT ON FILE: NOTHING RESTS ON IT UNTIL A DERIVATION CARRIES IT"
            regs = ", ".join('<a href="#reg-%s">%s</a>' % (r, r) for r in p["_rids"] if r in by_row)
            h = ['<div class="gr" id="prop-%s">' % pid,
                 '<p class="rh"><b>%s</b> %s %s %s</p>' % (pid, held(p["property"]), pill(head, "hs"), flag_pills(fl)),
                 "<p>%s%s</p>" % (k("Statement"), held(p["statement"])),
                 "<p>%s%s <span class=\"src\">(%s, row %s: status)</span></p>" % (k("Status"), held(p["status"]), code(path), pid),
                 "<p>%s%s</p>" % (k("Carrier, or where it stops"), held(p["carrier_or_why"])),
                 "<p>%s%s</p>" % (k("Documents served"), docs_line(p.get("documents", []))),
                 "<p>%s%s</p>" % (k("Register rows"), regs or "none named")]
            if p.get("shared_with"):
                h.append("<p>%s%s</p>" % (k("Shared with"), held(p["shared_with"])))
            if pid in prop_qs:
                h.append("<p>%s%s</p>" % (k("Asked as"), ", ".join(
                    '<a href="#cq-%s">the Collapse\'s question %s</a>' % (n, n) for n in prop_qs[pid])))
            h.append("</div>")
            t_props.append("\n".join(h))
            data.append({"id": "PROP-" + pid, "source": path, "at": "row " + pid, "property": tidy(p["property"]),
                         "statement": tidy(p["statement"]), "holder": the + "'s property list",
                         "waiting": p.get("documents", []), "head_state": head,
                         "states": [{"state": tidy(p["status"]), "from": "%s row %s: status" % (path, pid)}],
                         "closure": tidy(p["carrier_or_why"]), "flags": fl,
                         "joined": ["REG-" + r for r in p["_rids"]] + ["CQ-" + n for n in prop_qs.get(pid, [])]})
        if rest:
            t_props.append('<details class="grp"><summary>%s: the %d rows derived, defined or in the registry</summary>'
                           '<table class="small"><thead><tr><th>Id</th><th>Property</th><th>Status</th></tr></thead><tbody>' % (
                               esc(cap(the)), len(rest)))
            for p in rest:
                t_props.append('<tr id="prop-%s"><td>%s</td><td>%s</td><td>%s</td></tr>' % (
                    p["id"], p["id"], held(p["property"]), held(p["status"])))
                data.append({"id": "PROP-" + p["id"], "source": path, "at": "row " + p["id"],
                             "property": tidy(p["property"]), "statement": tidy(p["statement"]),
                             "holder": the + "'s property list", "waiting": p.get("documents", []),
                             "head_state": "NOT A GAP TODAY: " + p.get("status_word", ""),
                             "states": [{"state": tidy(p["status"]), "from": "%s row %s: status" % (path, p["id"])}],
                             "closure": tidy(p["carrier_or_why"]), "flags": [],
                             "joined": ["REG-" + r for r in p["_rids"]]})
            t_props.append("</tbody></table></details>")

    # the Collapse's questions
    t_cq = []
    for q in cqs:
        fl = flags_of(" ".join([q["title"], q["held_on"], q["question"]]))
        if fl:
            flagged.append(("the Collapse's question " + q["n"], "#cq-" + q["n"], fl))
        links = ", ".join(['<a href="#prop-%s">%s</a>' % (p, p) for p in q["_pids"]] +
                          ['<a href="#reg-%s">%s</a>' % (r, r) for r in q["_rids"] if r in by_row])
        t_cq.append("\n".join([
            '<div class="gr" id="cq-%s">' % q["n"],
            '<p class="rh"><b>Question %s</b> %s %s %s</p>' % (q["n"], held(q["title"]), pill(q["state"], "hs"), flag_pills(fl)),
            "<p>%s%s %s</p>" % (k("Held on"), held(q["held_on"]), ("(" + links + ")") if links else ""),
            "<p>%s%s</p>" % (k("What waits on it"), held(q["waits"])),
            "<p>%s%s <span class=\"src\">(%s, line %d)</span></p>" % (k("The question"), held(q["question"]),
                                                                    code("library/COLLAPSE_LIST_FOR_THE_AUTHOR.md"), q["line"]),
            "</div>"]))
        data.append({"id": "CQ-" + q["n"], "source": "library/COLLAPSE_LIST_FOR_THE_AUTHOR.md", "at": "line %d" % q["line"],
                     "statement": tidy(q["title"]), "holder": "the Collapse's list for the author",
                     "head_state": q["state"], "states": [{"state": q["state"], "from":
                     "library/COLLAPSE_LIST_FOR_THE_AUTHOR.md line 3 (its head) and line %d" % q["line"]}],
                     "closure": "the author's word: a registry entry, or a derivation to look for",
                     "question": tidy(q["question"]), "flags": fl,
                     "joined": ["PROP-" + p for p in q["_pids"]] + ["REG-" + r for r in q["_rids"]]})

    # the author's list
    t_aq = ['<table class="small"><thead><tr><th>Item</th><th>Its head, as the list writes it</th><th>State</th>'
            '<th>Line</th></tr></thead><tbody>']
    for a in aq:
        fl = flags_of(a["head"])
        if fl:
            flagged.append(("the author's item " + a["code"], "#aq-" + a["code"], fl))
        t_aq.append('<tr id="aq-%s"><td><b>%s</b></td><td>%s %s</td><td>%s</td><td>%d</td></tr>' % (
            a["code"], a["code"], held(a["head"]), flag_pills(fl), esc(a["state"]), a["line"]))
        data.append({"id": "AQ-" + a["code"], "source": "plan/04_QUESTIONS_FOR_CHRIS.md", "at": "line %d" % a["line"],
                     "statement": tidy(a["head"]), "holder": "the author's list", "head_state": a["state"],
                     "states": [{"state": a["state"], "from": "plan/04_QUESTIONS_FOR_CHRIS.md line %d (its head)" % a["line"]}],
                     "closure": "the author's word" if a["state"].startswith("OPEN") else None, "flags": fl, "joined": []})
    t_aq.append("</tbody></table>")

    # the central insights
    t_ci = ['<table class="small"><thead><tr><th>No.</th><th>The insight, in a few words</th><th>Status, as the list '
            'writes it</th></tr></thead><tbody>']
    for n, (words, status) in GL.items():
        t_ci.append('<tr id="ci-%s"><td>%s</td><td>%s</td><td>%s</td></tr>' % (n, n, held(words), held(status)))
    t_ci.append("</tbody></table>")

    # flags
    if flagged:
        t_flags = ['<table class="small"><thead><tr><th>Row</th><th>Flag</th></tr></thead><tbody>']
        for what, href, fl in flagged:
            t_flags.append('<tr><td><a href="%s">%s</a></td><td>%s</td></tr>' % (href, esc(what), "; ".join(
                esc(FLAG_TEXT[f]) for f in fl)))
        t_flags.append("</tbody></table>")
    else:
        t_flags = ["<p>No row is flagged.</p>"]

    # sources table
    t_src = ['<table class="small"><thead><tr><th>Source</th><th>File</th><th>Last written (read from the file)</th>'
             '<th>What is read</th><th>SHA-256 (first 16)</th></tr></thead><tbody>']
    for key, path, name, what in S["files"]:
        who, when = written_of(S, key)
        t_src.append("<tr><td>%s</td><td>%s</td><td>%s; %s</td><td>%s</td><td>%s</td></tr>" % (
            esc(name), code(path), esc(who), esc(when), esc(what), code(hashlib.sha256(S["bytes"][key]).hexdigest()[:16])))
    t_src.append("<tr><td>the author's archives</td><td>two folders of his messages</td><td>as they stand</td><td>the names "
                 "of the files only, for the date of each message (%d dated)</td><td>none</td></tr>" % len(MSG))
    t_src.append("<tr><td>the built pages</td><td><code>docs/</code></td><td>as they stand</td><td>which documents have a "
                 "page (%d), so that a document's name links to its page</td><td>none</td></tr>" % len(BUILT))
    t_src.append("</tbody></table>")

    # summary
    from collections import Counter
    vc = Counter(x["verdict"] for x in rows)
    hc = Counter(reg_head(x) for x in rows if x["verdict"] == "OPEN")
    n_open = vc.get("OPEN", 0)
    n_step = sum(1 for x in rows if x["verdict"] == "OPEN" and x["group"] not in task_groups)
    n_task = n_open - n_step
    n_settled = sum(1 for x in rows if any(v.startswith("SETTLED") for c, v in changed(x, cols)))
    n_narrowed = sum(1 for x in rows if any(v.startswith("NARROWED") for c, v in changed(x, cols)))
    n_added = sum(1 for x in rows if any(v.startswith("ADDED WORK") for c, v in changed(x, cols)))
    pc = {}
    for p in props:
        pc.setdefault(p["_src"], Counter())[p.get("status_word", "")] += 1
    n_prop_gaps = sum(1 for p in props if p.get("status_word") in PROP_GAP_WORDS)
    aqc = Counter(a["state"] for a in aq)
    fc = Counter(f for _, _, fl in flagged for f in fl)
    summ = ['<table class="small"><thead><tr><th>Source</th><th>Rows</th><th>By state</th></tr></thead><tbody>']
    summ.append("<tr><td>The open-proofs register</td><td>%d</td><td>%s</td></tr>" % (
        len(rows), "; ".join("%s %d" % (esc(v), vc[v]) for v in ["OPEN", "ALREADY", "REDUNDANT", "SPECIFIC", "NOT NEEDED"]
                             if v in vc)))
    summ.append("<tr><td>Its open rows, by head state</td><td>%d</td><td>%s</td></tr>" % (
        n_open, "; ".join("%s %d" % (esc(h), c) for h, c in sorted(hc.items(), key=lambda t: (-t[1], t[0])))))
    summ.append("<tr><td>Its open rows: a step missing, or a task</td><td>%d</td><td>a step missing (%d groups) %d; a task "
                "(%d groups) %d</td></tr>" % (n_open, len(gorder) - len(task_groups), n_step, len(task_groups), n_task))
    summ.append("<tr><td>Its rows changed by the insights</td><td>%d</td><td>at least one column NARROWED %d; ADDED WORK %d; "
                "SETTLED %d</td></tr>" % (len([x for x in rows if changed(x, cols)]), n_narrowed, n_added, n_settled))
    for o, name, path, the in OBJECTS:
        c = pc.get(path, Counter())
        summ.append("<tr><td>%s's property list</td><td>%d</td><td>%s</td></tr>" % (
            esc(cap(the)), sum(c.values()), "; ".join("%s %d" % (esc(w), n) for w, n in sorted(c.items(), key=lambda t: (-t[1], t[0])))))
    summ.append("<tr><td>The Collapse's list: questions</td><td>%d</td><td>%s</td></tr>" % (
        len(cqs), "; ".join("%s %d" % (esc(s), n) for s, n in Counter(q["state"] for q in cqs).items())))
    summ.append("<tr><td>The author's list</td><td>%d</td><td>%s</td></tr>" % (
        len(aq), "; ".join("%s %d" % (esc(s), n) for s, n in sorted(aqc.items(), key=lambda t: (-t[1], t[0])))))
    summ.append("<tr><td>Joins by id</td><td></td><td>register rows a property names %d; register rows a question of the "
                "Collapse's list names, directly or through a property, %d</td></tr>" % (
                    len(reg_props), len([r for r in reg_qs if reg_qs[r]])))
    summ.append("<tr><td>Flags (7.5)</td><td>%d</td><td>%s</td></tr>" % (
        len(flagged), "; ".join("%s %d" % (esc(FLAG_TEXT[f].split(":")[0]), fc[f]) for f in ["rulers", "L", "paper1", "workings"]
                                if f in fc) or "none"))
    summ.append("</tbody></table>")

    # the catalog line
    cat = S["cat"]
    older = all(S["cat_mtime"] < t for t in S["page_mtimes"])
    who, when = written_of(S, "cat")
    gk = cat.get("gaps by kind", {})
    gv = cat.get("gaps by verdict", {})
    cat_line = ("At its last build (%s), %s, it held %d rows (%s; by the hunt's verdict: %s)." % (
        when, "older than every page built in the waves" if older else "not older than every built page",
        cat.get("gaps", 0), "; ".join("%s %d" % (esc(kk), vv) for kk, vv in gk.items()),
        "; ".join("%s %d" % (esc(kk), vv) for kk, vv in gv.items())))

    # the page
    reg_pass, reg_when = written_of(S, "register")
    led_pass, led_when = written_of(S, "ledC")
    ci_pass, ci_when = written_of(S, "ci")
    cl_pass, cl_when = written_of(S, "clist")
    with open(BODY, encoding="utf-8") as fh:
        body = fh.read()
    with open(STYLE, encoding="utf-8") as fh:
        style = fh.read()
    fill = {"REG_PASS": esc(reg_pass), "REG_WHEN": esc(reg_when), "LED_PASS": esc(led_pass), "LED_WHEN": esc(led_when),
            "CI_WHEN": esc("%s, %s" % (ci_pass, ci_when)), "CL_WHEN": esc("%s, %s" % (cl_pass, cl_when)),
            "N_REG": str(len(rows)), "N_OPEN": str(n_open), "N_PROPS": str(len(props)), "N_PROP_GAPS": str(n_prop_gaps),
            "N_CQ": str(len(cqs)), "N_AQ": str(len(aq)), "N_GROUPS": str(len(gorder)),
            "CAT_LINE": cat_line,
            "T_SOURCES": "\n".join(t_src), "T_SUMMARY": "\n".join(summ), "T_FLAGS": "\n".join(t_flags),
            "T_GROUPS": "\n".join(t_groups), "T_ROWS": "\n".join(t_rows), "T_NOTGAPS": "\n".join(t_notgaps),
            "T_PROPS": "\n".join(t_props), "T_CQ": "\n".join(t_cq), "T_AQ": "\n".join(t_aq), "T_CI": "\n".join(t_ci)}
    for key, val in fill.items():
        body = body.replace("{{%s}}" % key, val)
    page = ("<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n<title>Gaps</title>\n<style>\n"
            + style + "\n</style>\n</head>\n<body>\n<main>\n" + body +
            "\n<p class=\"foot\">Made by <code>tools/build.py</code> of this folder from the files of 7.1; the data file "
            "<code>data/gap_register.jsonl</code> holds every row of Part X, each state with the file and row it is read "
            "from.</p>\n</main>\n</body>\n</html>\n")

    # the data file and the two lists for the wave pass
    jl = "".join(json.dumps(d, ensure_ascii=False, sort_keys=True) + "\n" for d in data)
    note = ("Written by tools/build.py of docs/hk-gaps (BUILD-hk-gaps, build wave 8), from the sources named in the "
            "page's 7.1; nothing derived, no proof written (the author's hold on proofs until every wave is built).")
    op = {"doc": DOC, "written": note,
          "how_to_read": "One row per Lean statement or owed derivation the page waits on. The page states no physics "
                         "and waits on none: its own open items are software and text (its SPEC's list (a): a1 to a8, "
                         "Section 5 of the page), not proofs, so this list is empty.",
          "rows": []}
    ob = {"doc": DOC, "written": note,
          "how_to_read": "One row per property the page needs of an object. The page states no physics and needs no "
                         "property of the Geometry, Granularity or the Collapse; it shows every property the three lists "
                         "hold, at their strength (Part X, X.4). So this list is empty.",
          "rows": []}
    outs = {OUT_PAGE: page.encode("utf-8"), OUT_DATA: jl.encode("utf-8"),
            OUT_OP: (json.dumps(op, ensure_ascii=False, indent=1) + "\n").encode("utf-8"),
            OUT_PROPS: (json.dumps(ob, ensure_ascii=False, indent=1) + "\n").encode("utf-8")}
    info = {"rows": len(rows), "open": n_open, "props": len(props), "prop_gaps": n_prop_gaps, "cq": len(cqs),
            "aq": len(aq), "flagged": flagged, "data_rows": len(data), "msg_dated": len(MSG), "built": len(BUILT)}
    return outs, info


def main():
    outs, info = make()
    for path, b in outs.items():
        print("%s  %s  %d bytes" % (hashlib.sha256(b).hexdigest()[:16], os.path.relpath(path, ART), len(b)))
        if "--dry" not in sys.argv:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as fh:
                fh.write(b)
    print("register rows %(rows)d (open %(open)d); properties %(props)d (gaps %(prop_gaps)d); the Collapse's questions "
          "%(cq)d; the author's items %(aq)d; data rows %(data_rows)d; flagged %(nf)d; messages dated %(msg_dated)d; "
          "built pages %(built)d" % dict(info, nf=len(info["flagged"])))


if __name__ == "__main__":
    main()
