# data.py: the data of the page hk-verification.html (its Appendix C, "the data for Part X"), read from the
# files when the page is built. No number of the page's data is typed by hand: build.py fills every {{N:key}} of
# the hand-written parts from summary() and puts appendix_c() in place of <!--DATA-->.
# Written by BUILD-hk-verification, 6 December 2026 (a first pass of the SPEC's a1, by totals only: the table
# result by result is the SPEC's a1, owed). Read only: it writes nothing; build.py writes the page.
# Run alone to print the summary: python -I -B -X utf8 data.py
import hashlib
import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\hk-verification
DOCS = os.path.dirname(ART)                      # TR\docs
TR = os.path.dirname(DOCS)                       # TR
GH = r"SITES"
SITE = "\\\\?\\" + GH + r"\general-relativity\Relativity\Textbook-Solution-Does-Not-Conserve-Energy"
SITE_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/"
            "Textbook-Solution-Does-Not-Conserve-Energy/")
SELF = "hk-verification"

SRC = {
    "proofs": ("the proof register", os.path.join(TR, "plan", "PROOFS.json"), "plan/PROOFS.json"),
    "frozen": ("the freeze file", os.path.join(TR, "plan", "FROZEN.json"), "plan/FROZEN.json"),
    "register": ("the open-proofs register", os.path.join(TR, "plan", "OPEN_PROOFS_REGISTER.json"),
                 "plan/OPEN_PROOFS_REGISTER.json"),
    "audits": ("the Lean audits of the first-pass pages, waves 3 to 6",
               os.path.join(TR, "reviews", "WAVE-PASS-6_work", "audit_numbers.json"),
               "reviews/WAVE-PASS-6_work/audit_numbers.json"),
    "wf_lp": ("the build workflow of lean-proofs",
              os.path.join(GH, "lean-proofs", ".github", "workflows", "general-relativity.yml"),
              "lean-proofs: .github/workflows/general-relativity.yml"),
    "wf_prl": ("the build workflow of particle-reconstruction-lean-proofs",
               os.path.join(GH, "particle-reconstruction-lean-proofs", ".github", "workflows", "lean.yml"),
               "particle-reconstruction-lean-proofs: .github/workflows/lean.yml"),
}

# The open-proofs register's rows that are checks of what is already written: a replay in Lean's kernel, an
# independent review, a second reader, a physics derivation beside a proof. Read from each row's statement.
CHECK_ROW = re.compile(r"\bleanchecker\b|\bkernel replay|\bKernel replay|\bindependent reviews?\b|\bsecond reader\b|"
                       r"\bphysics derivations? beside\b|\bphysics derivations of\b|\bone short physics derivation\b")

STATES_P = ["to state", "frozen", "proved", "reviewed", "refuted", "set aside"]
GATES = ["GENERAL", "INSTANCE", "SPECIFIC", "NOT GENERAL", "TEXTBOOK CASE", "FIRST VERDICT ONLY",
         "NOT YET THROUGH THE PROOF GATE"]
STATES_F = ["frozen", "sent", "proved", "verified", "placed"]
AUDIT = ["ON CHAIN", "STEP", "DUPLICATE", "SPECIFIC", "UNUSED"]


def esc(s):
    return html.escape(str(s), quote=False)


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load(key):
    with open(SRC[key][1], encoding="utf-8") as fh:
        return json.load(fh)


def text(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def src_line(key, made=None):
    name, path, shown = SRC[key]
    s = "Source: %s, <code>%s</code> (sha256 <code>%s…</code>)" % (esc(name), esc(shown), sha(path)[:16])
    if made:
        s += "; its own line: <q class=\"src\">%s</q>" % esc(made)
    return '<p class="src">%s.</p>' % s


def table(head, rows, num_cols=()):
    out = ["<table><thead><tr>"]
    for i, h in enumerate(head):
        out.append('<th%s>%s</th>' % (' class="n"' if i in num_cols else "", h))
    out.append("</tr></thead><tbody>")
    for r in rows:
        out.append("<tr>")
        for i, c in enumerate(r):
            out.append('<td%s>%s</td>' % (' class="n"' if i in num_cols else "", c))
        out.append("</tr>")
    out.append("</tbody></table>")
    return "".join(out)


# ---------------------------------------------------------------- the proof register
def proofs():
    p = load("proofs")
    c = p["counts"]
    s = {"proofs_rows": c["rows"]}
    for st in STATES_P:
        s["proofs_" + st.replace(" ", "_")] = c["by_state"].get(st, 0)
    for g in GATES:
        s["gate_" + g.replace(" ", "_").lower()] = c["by_gate"].get(g, 0)
    s["gate_sum"] = sum(c["by_gate"].values())
    s["physics_derivations"] = c["with_physics_derivation"]
    s["root_g"] = c["by_root"].get("ROOT-G", 0)
    s["root_l"] = c["by_root"].get("ROOT-L", 0)
    pi = c["by_part"]["Part I"]
    s["part1_rows"] = pi["rows"]
    s["part1_reviewed"] = pi["by_state"]["reviewed"]
    s["part1_proved"] = pi["by_state"]["proved"]
    g = c["gate_from_the_specs_gate_tables"]
    dis = g["rows whose SPECs give different verdicts"]
    s["gate_from_specs"] = g["rows given their gate by a SPEC's table"]
    s["gate_disagree"] = len(dis)
    made = p["_state"]
    h = [src_line("proofs", made)]
    h.append("<h4>The rows by state</h4>")
    h.append(table(["State (the register's own word)", "Rows"],
                   [["<code>%s</code>" % esc(st), str(c["by_state"].get(st, 0))] for st in STATES_P]
                   + [["all", str(c["rows"])]],
                   num_cols=(1,)))
    h.append("<h4>The rows by the proof gate's verdict</h4>")
    h.append(table(["Verdict, where it was read (the row's <code>gate</code> and <code>gate_basis</code>)", "Rows"],
                   [[esc(gg), str(c["by_gate"].get(gg, 0))] for gg in GATES] + [["all", str(s["gate_sum"])]],
                   num_cols=(1,)))
    h.append("<p>Rows whose verdict a document's own gate table gives: %d. Rows to which two or more documents' "
             "gate tables give different verdicts: %d; each file's verdict is shown beside the others, none chosen:</p>"
             % (s["gate_from_specs"], s["gate_disagree"]))
    h.append("<details><summary>The %d rows, each with every verdict and where it stands</summary><ul class=\"blocks\">"
             % len(dis))
    for d in dis:
        h.append("<li>%s</li>" % esc(d))
    h.append("</ul></details>")
    h.append("<h4>Other numbers of the register</h4>")
    h.append(table(["What", "Rows"], [
        ["rows with a physics derivation on file (a section headed with the statement's name in physics-proofs)",
         str(s["physics_derivations"])],
        ["rows in the Lean root of Part I (the relativity documents)", str(s["root_g"])],
        ["rows in the Lean root of the other parts", str(s["root_l"])],
        ["rows of Part I: proved, a review naming it on file", str(s["part1_reviewed"])],
        ["rows of Part I: proved, no review naming it read", str(s["part1_proved"])],
    ], num_cols=(1,)))
    return s, "".join(h)


# ---------------------------------------------------------------- the freeze file
def frozen():
    f = load("frozen")
    rows = f["rows"]
    s = {"frozen_rows": len(rows)}
    for st in STATES_F:
        s["frz_" + st] = sum(1 for r in rows if r.get("state") == st)
    placed = [r for r in rows if r.get("state") == "placed"]
    s["frz_placed_replay"] = sum(1 for r in placed if "leanchecker" in str(r.get("placed", "")))
    ver = [r for r in rows if r.get("state") == "verified"]
    s["frz_verified_replay"] = sum(1 for r in ver if "leanchecker" in str(r.get("verified", "")))
    two = [r for r in rows if r.get("sha256_full") and r.get("sha256") != r.get("sha256_full")]
    s["frz_two_hashes"] = len(two)
    s["frz_two_verified"] = sum(1 for r in two if r.get("state") == "verified")
    s["frz_two_placed"] = sum(1 for r in two if r.get("state") == "placed")
    s["frz_not_placed"] = len(rows) - len(placed)
    s["frz_proved_already"] = sum(1 for r in rows if r.get("state") == "frozen" and r.get("proved_already"))
    docs = sorted({r.get("doc") for r in rows})
    s["frz_docs"] = len(docs)
    h = [src_line("frozen")]
    h.append("<h4>The rows by state (the freeze file's own words)</h4>")
    h.append(table(["State", "Rows", "Of them: a replay in Lean's kernel named in the row"],
                   [[st, str(s["frz_" + st]),
                     (str(s["frz_placed_replay"]) + " (in the <code>placed</code> entry)") if st == "placed" else
                     (str(s["frz_verified_replay"]) + " (in the <code>verified</code> entry)") if st == "verified" else
                     "—"] for st in STATES_F] + [["all", str(len(rows)), ""]], num_cols=(1,)))
    h.append("<p>Rows in state <code>frozen</code> that name a proof of the same text in a check's scratch "
             "(<code>proved_already</code>): %d of %d.</p>" % (s["frz_proved_already"], s["frz_frozen"]))
    h.append("<h4>Rows whose two fingerprints differ</h4><p>Each row carries <code>sha256</code> (the fingerprint as "
             "it was frozen) and <code>sha256_full</code> (the whole statement, to the <code>:=</code> that opens "
             "the proof). They differ in %d rows:</p>" % len(two))
    h.append(table(["Statement", "Holder", "State"],
                   [["<code>%s</code>" % esc(r["name"]), "<code>%s</code>" % esc(r.get("doc")), esc(r["state"])]
                    for r in two]))
    h.append("<h4>The rows by holder and state</h4>")
    hd = ["Holder"] + STATES_F + ["all"]
    tb = []
    for d in docs:
        rr = [r for r in rows if r.get("doc") == d]
        tb.append(["<code>%s</code>" % esc(d)] + [str(sum(1 for r in rr if r.get("state") == st)) for st in STATES_F]
                  + [str(len(rr))])
    h.append(table(hd, tb, num_cols=tuple(range(1, len(hd)))))
    return s, "".join(h)


# ---------------------------------------------------------------- the open-proofs register
def register():
    r = load("register")
    rows = r["rows"]
    s = {"register_rows": len(rows)}
    checks = [x for x in rows if CHECK_ROW.search(x.get("statement", ""))]
    s["register_checks"] = len(checks)
    w = [g for g in r["groups"] if g["group"] == "W"]
    s["group_w"] = w[0]["register_rows"] if w else 0
    made = r["written"].split(";")[0]
    h = [src_line("register", made)]
    h.append("<p>The register's rows whose statement names a replay in Lean's kernel, an independent review, a "
             "second reader or a physics derivation beside a proof (read from the statement by the expression "
             "<code>%s</code>): %d of %d rows.</p>" % (esc(CHECK_ROW.pattern), len(checks), len(rows)))
    tb = []
    for x in checks:
        tb.append(["<code>%s</code>" % esc(x["row"]), "<code>%s</code>" % esc(x["key"]),
                   '<span class="cp">%s</span>' % esc(x["state"]), '<span class="cp">%s</span>' % esc(x["verdict"]),
                   '<span class="cp">%s</span>' % esc(", ".join(x.get("waits", [])))])
    h.append(table(["Row", "Key", "State", "Verdict", "Documents that wait on it"], tb))
    if w:
        h.append("<p>Group W of the register: %d rows. Its missing step, in the register's words: <q class=\"src\">%s</q></p>"
                 % (w[0]["register_rows"], esc(w[0]["missing_step"])))
        s["group_w_text"] = w[0]["missing_step"]
    return s, "".join(h)


# ---------------------------------------------------------------- the blocks on established physics
ENTRY = re.compile(r'<(?:div|section|li)\b[^>]*\bid="([^"]+)"[^>]*>\s*<h3[^>]*>(.*?)</h3>', re.S)


def block_entries(page):
    i = page.find('id="against"')
    if i < 0:
        return None
    j = page.find("<h2", i + 20)
    seg = page[i: j if j > 0 else len(page)]
    out = []
    for m in ENTRY.finditer(seg):
        t = html.unescape(re.sub(r"<[^>]+>", " ", m.group(2)))
        t = re.sub(r"\s+", " ", t).strip()
        out.append((m.group(1), t))
    return out


def blocks():
    s = {}
    idx = []
    for d in sorted(os.listdir(DOCS)):
        p = os.path.join(DOCS, d, d + ".html")
        if d == SELF or not os.path.isfile(p):
            continue
        idx.append((d, block_entries(text(p))))
    gr = []
    names = [x for x in os.listdir(SITE) if x.startswith("Document_") and x.endswith(".html")]
    for fn in sorted(names, key=lambda x: (int(x.split("_")[1]), x)):
        if True:
            with open(SITE + "\\" + fn, encoding="utf-8") as fh:
                gr.append((fn, block_entries(fh.read())))
    s["pages_built"] = len(idx)
    s["pages_with_block"] = sum(1 for _d, e in idx if e is not None)
    s["pages_block_entries"] = sum(len(e) for _d, e in idx if e)
    s["pages_block_unread"] = sum(1 for _d, e in idx if e is not None and not e)
    s["gr_docs"] = len(gr)
    s["gr_docs_with_block"] = sum(1 for _f, e in gr if e is not None)
    s["gr_block_entries"] = sum(len(e) for _f, e in gr if e)
    h = ['<p class="src">Source: each first-pass page of the index, <code>docs/&lt;id&gt;/&lt;id&gt;.html</code>, as '
         'it stands when this page is built; and each relativity document as published (its copy in the site\'s '
         'repository). Each entry is its page\'s own heading, character for character as text; nothing is '
         'summarised.</p>']
    h.append("<h4>The relativity documents (Part I), as published</h4>")
    for fn, e in gr:
        num = fn.split("_")[1]
        rest = fn[len("Document_") + len(num) + 1:-5]
        title = "Document %s%s" % (num, (": " + rest.replace("_", " ")) if rest.startswith("Counterexample") else "")
        url = SITE_URL + fn
        if e is None:
            h.append('<p><a href="%s">%s</a>: no block of its own (it is part of a document whose block stands on '
                     'that document\'s page).</p>' % (esc(url), esc(title)))
            continue
        h.append('<p><a href="%s#against">%s</a>: %d entries</p><ul class="blocks">' % (esc(url), esc(title), len(e)))
        for eid, t in e:
            h.append('<li><a href="%s#%s">%s</a></li>' % (esc(url), esc(eid), esc(t)))
        h.append("</ul>")
    h.append("<h4>The first-pass pages of the other parts</h4>")
    for d, e in idx:
        link = "../%s/%s.html" % (d, d)
        if e is None:
            h.append('<p><a class="wc" href="%s"><code>%s</code></a>: no block found on the page.</p>' % (link, d))
            continue
        if not e:
            h.append('<p><a class="wc" href="%s#against"><code>%s</code></a>: its block is on the page; this program '
                     'does not read its entries (they are not headed as the others are).</p>' % (link, d))
            continue
        h.append('<p><a class="wc" href="%s#against"><code>%s</code></a>: %d entries</p><ul class="blocks">'
                 % (link, d, len(e)))
        for eid, t in e:
            h.append('<li><a class="wc" href="%s#%s">%s</a></li>' % (link, esc(eid), esc(t)))
        h.append("</ul>")
    return s, "".join(h)


# ---------------------------------------------------------------- the public Lean: what the workflows run
def workflows():
    s = {}
    h = []
    rows = []
    for key in ("wf_lp", "wf_prl"):
        t = text(SRC[key][1])
        on = re.findall(r"^\s{2}(push|pull_request|workflow_dispatch):", t, flags=re.M)
        args = re.findall(r"build-args:\s*\"?([^\"\n]*)\"?", t)
        uses = re.findall(r"uses:\s*(\S+)", t)
        rep = "leanchecker" in t
        axi = "print axioms" in t or "#print" in t
        s[key + "_replay"] = int(rep)
        s[key + "_axioms"] = int(axi)
        rows.append([esc(SRC[key][2]), "<code>%s</code>" % esc(", ".join(on)), "<code>%s</code>" % esc(", ".join(uses)),
                     esc(args[0]) if args else "none named (the action's own)",
                     "yes" if rep else "no", "yes" if axi else "no"])
    h.append('<p class="src">Source: the two workflow files, as their local copies of the public repositories hold '
             'them when this page is built.</p>')
    h.append(table(["Workflow", "Runs on", "Steps it names", "Build arguments", "Names a replay in Lean's kernel",
                    "Names the printing of the axioms"], rows))
    return s, "".join(h)


# ---------------------------------------------------------------- the pages' own Lean audits
def audits():
    a = load("audits")
    s = {}
    tot = a["waves_3_to_6"]
    s["audit_total"] = tot["total"]
    s["audit_on_chain"] = tot["on_chain"]
    s["audit_specific"] = tot["specific"]
    s["audit_duplicate"] = tot["duplicate"]
    s["audit_step"] = tot["step"]
    s["audit_unused"] = tot["unused"]
    s["audit_instances"] = a["certificate_class"]["total_instances"]
    rows = []
    for w, v in a["earlier"].items():
        rows.append([esc(w)] + [str(x) for x in v] + [str(sum(v))])
    w6 = a["wave6"]
    rows.append(["wave 6"] + [str(w6[k]) for k in ("on_chain", "step", "duplicate", "specific", "unused")]
                + [str(w6["total"])])
    rows.append(["waves 3 to 6"] + [str(tot[k]) for k in ("on_chain", "step", "duplicate", "specific", "unused")]
                + [str(tot["total"])])
    h = [src_line("audits")]
    h.append(table(["Wave"] + AUDIT + ["all"], rows, num_cols=tuple(range(1, 7))))
    h.append("<p>Apart from these, the generated census certificates are taken as one class of instances: %d.</p>"
             % s["audit_instances"])
    return s, "".join(h)


# ---------------------------------------------------------------- the files of the checks on disk
def check_files():
    s = {}
    derive, checks, reviewed = 0, 0, 0
    for d in sorted(os.listdir(DOCS)):
        if d != SELF and os.path.isfile(os.path.join(DOCS, d, d + ".html")) and \
                os.path.isfile(os.path.join(DOCS, d, "reviews", "REV-%s.md" % d)):
            reviewed += 1
        dp = os.path.join(DOCS, d, "derive")
        if os.path.isdir(dp):
            derive += sum(1 for f in os.listdir(dp) if f.startswith("DERIVE") and f.endswith(".md"))
        rp = os.path.join(DOCS, d, "reviews")
        if os.path.isdir(rp):
            checks += sum(1 for f in os.listdir(rp) if f.startswith("CHECK-") and f.endswith(".md"))
    top = sum(1 for f in os.listdir(os.path.join(TR, "reviews")) if f.startswith("CHECK-") and f.endswith(".md"))
    s["pages_reviewed"] = reviewed
    s["derive_files"] = derive
    s["check_files_docs"] = checks
    s["check_files_top"] = top
    return s


def summary_and_html():
    s = {}
    parts = []
    for name, fn in (("C.1", proofs), ("C.2", frozen), ("C.3", register), ("C.4", blocks), ("C.5", workflows),
                     ("C.6", audits)):
        ss, hh = fn()
        s.update(ss)
        parts.append((name, hh))
    s.update(check_files())
    return s, parts


if __name__ == "__main__":
    s, _p = summary_and_html()
    for k in sorted(s):
        v = s[k]
        print(k, v if not isinstance(v, str) else v[:100])
