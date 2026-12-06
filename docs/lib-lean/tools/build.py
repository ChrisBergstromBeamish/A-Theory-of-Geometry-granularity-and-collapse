# build.py: assemble the working page lib-lean.html ("The Lean proofs") from ..\parts\.
# Written by BUILD-lib-lean, 6 December 2026, after the build of TR\docs\particle-w\tools\build.py (itself from
# GR-Dec 3\doc3's); the sources are not changed. What it does:
#   1. runs the two reading programs of this page (count_lean.py, count_duplicates.py) and reads their output;
#   2. reads plan\FROZEN.json, the wave passes' Lean-audit totals (reviews\WAVE-PASS-3.md to -6.md), the ten
#      wave 7 pages' own audit numbers (docs\<id>\reviews\BUILD-<id>_HANDBACK.md, the line "Numbers:"), the model
#      minimum-chain audit (GR-Dec 3\reviews\MIN-CHAIN-DOC5.md) and the folders of the public copies (readmes);
#      checks that the sums agree (waves 3 to 6 against WAVE-PASS-6's line; 23 new modules against the named
#      folders) and stops if not;
#   3. reads every cited Lean declaration from its file in the local copy of its public repository at its tag,
#      finds its line, copies its statement (keyword to the ":=" that opens the proof) character for character,
#      and compares it with the root's copy;
#   4. fills the placeholders of the hand-written parts:
#        {{N:key}}         a number computed above (stops if the key is unknown);
#        {{L:key}}         a cited declaration, linked to its line at its release tag;
#        {{LS:key}}        the same, followed by its status word;
#        {{W:key}}         its file and line, linked;
#        {{R:path|text}}   a link to a file of the index repository, relative to this page (must exist);
#      and the inserts <!--FIG name-->, <!--INDEXTABLE-->, <!--CHANGEDLIST-->, <!--NEWLIST-->, <!--DUPTABLE-->
#      (the specification's T.5 table, its message numbers replaced by the author's dates), <!--AUDITTABLE-->,
#      <!--W7TABLE-->, <!--APPXC-->;
#   5. joins the parts into lib-lean.html and writes the numbers to ..\reviews\BUILD-lib-lean_work\numbers.json.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled or a message number.
# Run: python -I -B -X utf8 build.py
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\lib-lean
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "lib-lean.html")
WORK = os.path.join(ART, "reviews", "BUILD-lib-lean_work")
CLONES = r"SITES"
PUB = os.path.join(CLONES, "particle-reconstruction-lean-proofs")
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
GRP = os.path.join(CLONES, "lean-proofs")
GRP_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/gr-site-v2.26.0/"
ROOT_L = r"LEAN\patterns"
ROOT_G = r"LEAN\gemini"
sys.path.insert(0, HERE)
import count_lean  # noqa: E402
import count_duplicates  # noqa: E402

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]
E = html.escape

# key, name, repository ("PUB" particle-reconstruction-lean-proofs at v1.2.0, "GRP" lean-proofs at gr-site-v2.26.0),
# file in the repository, status word
DECLS = [
    ("classified_residual", "classified_residual", "PUB", "Patterns/Finite/Roster.lean", "PROVED, PUBLIC"),
    ("same_clock_iff_fdr_integral_zero", "same_clock_iff_fdr_integral_zero", "GRP",
     "general-relativity/Proofs/FieldEquations/SameClock.lean", "PROVED"),
    ("bridge_between_two_places", "bridge_between_two_places", "GRP",
     "general-relativity/Proofs/General/Scale.lean", "PROVED"),
    ("free_amount_constant", "free_amount_constant", "GRP", "general-relativity/Proofs/General/Scale.lean",
     "PROVED"),
    ("free_amount_rate_still", "free_amount_rate_still", "GRP", "general-relativity/Proofs/General/Motion.lean",
     "PUBLIC"),
]
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])")
WAVE7 = ["particle-photon", "particle-muon", "particle-tau", "particle-electron-neutrino", "particle-muon-neutrino",
         "particle-tau-neutrino", "particle-gluon", "particle-w", "particle-z", "particle-higgs"]
VERD = ["ON CHAIN", "STEP", "DUPLICATE", "SPECIFIC", "UNUSED"]
# message numbers in the specification's table, replaced by the author's dates (WORDS: no message number on a page)
MSG_DATES = {"msg_1198": "the author, 3 December 2026", "msg_1199": "the author, 3 December 2026"}


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def statement_of(lines, i):
    out, depth = [], 0
    for ln in lines[i:]:
        cut, j = None, 0
        while j < len(ln):
            ch = ln[j]
            if ch in "([{⟨":
                depth += 1
            elif ch in ")]}⟩":
                depth -= 1
            elif ln.startswith(":=", j) and depth == 0:
                cut = j
                break
            j += 1
        if cut is not None:
            out.append(ln[:cut].rstrip())
            break
        out.append(ln.rstrip())
    return "\n".join(out).rstrip()


def find_decl(path, name):
    lines = read(path).replace("\r", "").split("\n")
    pat = re.compile(DECL_RE % re.escape(name))
    hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
    if len(hits) != 1:
        raise SystemExit("not one declaration of %s in %s: %d" % (name, path, len(hits)))
    return hits[0] + 1, statement_of(lines, hits[0])


def load_decls():
    cards, drift = {}, []
    for key, name, repo, rel, word in DECLS:
        base, url = (PUB, PUB_URL) if repo == "PUB" else (GRP, GRP_URL)
        path = os.path.join(base, rel.replace("/", os.sep))
        line, st = find_decl(path, name)
        root_rel = rel if repo == "PUB" else rel[len("general-relativity/"):]
        root_path = os.path.join(ROOT_L if repo == "PUB" else ROOT_G, root_rel.replace("/", os.sep))
        if not os.path.isfile(root_path) or find_decl(root_path, name)[1] != st:
            drift.append(key)
        cards[key] = {"name": name, "repo": repo, "file": rel, "line": line, "statement": st, "word": word,
                      "url": url + rel + "#L%d" % line, "cls": "ll" if repo == "PUB" else "llg"}
    return cards, drift


def lean_files(repo):
    n = 0
    for dp, dn, fn in os.walk(repo):
        dn[:] = [d for d in dn if d not in (".git", ".lake")]
        n += sum(1 for f in fn if f.endswith(".lean"))
    return n


def readme_folders(repo):
    allf, without = 0, 0
    for dp, dn, fn in os.walk(repo):
        dn[:] = [d for d in dn if d not in (".git", ".lake", ".github")]
        allf += 1
        if not any(f.lower() in ("readme.md", "readme.txt") for f in fn):
            without += 1
    return allf, without


def audit_numbers():
    rx = re.compile(r"\*\*ON CHAIN (\d+), STEP (\d+), DUPLICATE (\d+), SPECIFIC (\d+), UNUSED (\d+): (\d+) verdicts")
    waves = {}
    for w in (3, 4, 5, 6):
        t = read(os.path.join(TR, "reviews", "WAVE-PASS-%d.md" % w))
        sec = t[t.index("## 4. The Lean audits"):]
        m = rx.search(sec)
        if not m:
            raise SystemExit("no audit totals in WAVE-PASS-%d" % w)
        v = [int(x) for x in m.groups()]
        if sum(v[:5]) != v[5]:
            raise SystemExit("wave %d: the verdicts do not add up" % w)
        waves[w] = v
    t6 = read(os.path.join(TR, "reviews", "WAVE-PASS-6.md"))
    m = re.search(r"Waves 3 to 6 together: (\d+) verdicts, ON CHAIN (\d+) \([^)]*\), STEP (\d+) \([^)]*\), "
                  r"DUPLICATE (\d+), SPECIFIC (\d+), UNUSED (\d+)", t6)
    tog = [int(x) for x in m.groups()]
    for k in range(5):
        if sum(waves[w][k] for w in waves) != tog[k + 1]:
            raise SystemExit("waves 3 to 6 do not add up to WAVE-PASS-6's line")
    w7 = {}
    for d in WAVE7:
        t = read(os.path.join(TR, "docs", d, "reviews", "BUILD-%s_HANDBACK.md" % d))
        line = [ln for ln in t.split("\n") if ln.startswith("Numbers:")]
        if len(line) != 1:
            raise SystemExit("not one Numbers line in " + d)
        ln = line[0]
        tot = int(re.search(r"Numbers: (\d+) statements", ln).group(1))
        row = []
        for v in VERD:
            pat = r"SPECIFIC(?: with a proof of its own)? (\d+)" if v == "SPECIFIC" else re.escape(v) + r" (\d+)"
            mm = re.search(pat, ln)
            row.append(int(mm.group(1)) if mm else 0)
        if sum(row) != tot:
            raise SystemExit("%s: %s add to %d, not %d" % (d, row, sum(row), tot))
        w7[d] = row + [tot]
    return waves, tog, w7


def minchain():
    t = read(os.path.join(GR, "reviews", "MIN-CHAIN-DOC5.md"))
    get = lambda lab: int(re.search(r"\| %s \| (\d+) \|" % re.escape(lab), t).group(1))
    m = re.search(r"of its (\d+) theorems, (\d+) sit on the chain", t)
    pend = re.search(r"\| Pending cards \((\d+)\) \|", t)
    out = {"mc.write": get("WRITE"), "mc.oneline": get("ONE-LINE"), "mc.notneeded": get("NOT NEEDED"),
           "mc.existing": int(m.group(1)), "mc.onchain": int(m.group(2)), "mc.pending": int(pend.group(1))}
    if out["mc.write"] + out["mc.oneline"] + out["mc.notneeded"] != out["mc.pending"]:
        raise SystemExit("the model audit's pending cards do not add up")
    return out


def frozen_numbers():
    rows = json.loads(read(os.path.join(TR, "plan", "FROZEN.json")))["rows"]
    st = {}
    for r in rows:
        st[r["state"]] = st.get(r["state"], 0) + 1
    placed = [r for r in rows if r["state"] == "placed"]
    where = [(r.get("file_placed") or r.get("placed") or "") for r in placed]
    if any("lean/patterns/" not in w.replace("\\", "/") for w in where):
        raise SystemExit("a placed statement outside the patterns root")
    return {"fz.rows": len(rows), "fz.frozen": st.get("frozen", 0), "fz.verified": st.get("verified", 0),
            "fz.proved": st.get("proved", 0), "fz.placed": st.get("placed", 0),
            "fz.placed_round2": sum(1 for w in where if "Patterns/Round2/" in w),
            "fz.placed_math": sum(1 for w in where if "Patterns/Math/" in w)}


def spec_np():
    t = read(os.path.join(ART, "SPEC.md"))
    return int(re.search(r"\*\*T\.2 Not yet public\*\* \(ROOT-L only\)\. (\d+) Lean module files", t).group(1))


def numbers(lc, dup):
    g, l_ = lc["ROOT-G"], lc["ROOT-L"]
    by = g["by_library"]
    N = {"G.all": sum(g["total"].values()), "G.Gemini": sum(by["Gemini"].values()),
         "G.Proofs": sum(by["Proofs"].values()), "G.phys": g["physics_pages"]}
    if g["total"].get("PUBLIC-EQUAL") != N["G.all"]:
        raise SystemExit("ROOT-G is no longer public whole: the page says it is")
    N["L.all"] = sum(l_["total"].values())
    N["L.equal"] = l_["total"].get("PUBLIC-EQUAL", 0)
    N["L.changed"] = l_["total"].get("PUBLIC-CHANGED", 0)
    N["L.public"] = N["L.equal"] + N["L.changed"]
    N["L.np"] = l_["total"].get("NOT PUBLIC", 0)
    N["L.np_spec"] = spec_np()
    N["L.np_new"] = N["L.np"] - N["L.np_spec"]
    new = [r["path"] for r in l_["rows"] if r["state"] == "NOT PUBLIC" and
           (r["path"].startswith("Patterns/Round2/") or r["path"].startswith("Patterns/Spaces/Spin"))]
    if len(new) != N["L.np_new"]:
        raise SystemExit("the new modules (%d) are not the difference from the specification (%d)"
                         % (len(new), N["L.np_new"]))
    N["L.clone"] = lean_files(PUB)
    N["L.clone_other"] = N["L.clone"] - N["L.public"]
    if g["public_only"] or l_["public_only"]:
        raise SystemExit("a public module file is missing from its root: the page says none is")
    t = dup["totals"]
    N.update({"dup.G": t["ROOT-G"]["groups"], "dup.Gd": t["ROOT-G"]["declarations"],
              "dup.L": t["ROOT-L"]["groups"], "dup.Ld": t["ROOT-L"]["declarations"]})
    N["dup.groups"] = N["dup.G"] + N["dup.L"]
    N["dup.decls"] = N["dup.Gd"] + N["dup.Ld"]
    a, b = readme_folders(PUB)
    N["rd.L.all"], N["rd.L.without"] = a, b
    N["rd.G.all"], gw = readme_folders(GRP)
    N["rd.P.all"], pw = readme_folders(os.path.join(CLONES, "physics-proofs"))
    if gw or pw:
        raise SystemExit("a folder of lean-proofs or physics-proofs has no readme: the page says every one has")
    N.update(frozen_numbers())
    N.update(minchain())
    return N, new


def td(x, cls=""):
    return '<td%s>%s</td>' % (' class="%s"' % cls if cls else "", x)


def index_table(lc):
    pubname = {"ROOT-G": "<code>lean-proofs</code>, <code>general-relativity/</code>",
               "ROOT-L": "<code>particle-reconstruction-lean-proofs</code>"}
    out = ['<table id="t-index"><tr><th>Root</th><th>Library</th><th>Public repository</th>'
           '<th class="n">PUBLIC-EQUAL</th><th class="n">PUBLIC-CHANGED</th><th class="n">NOT PUBLIC</th>'
           '<th class="n">With a physics page</th></tr>']
    for rid in ("ROOT-G", "ROOT-L"):
        rows = lc[rid]["rows"]
        for lib, t in lc[rid]["by_library"].items():
            eq, ch, np_ = t.get("PUBLIC-EQUAL", 0), t.get("PUBLIC-CHANGED", 0), t.get("NOT PUBLIC", 0)
            ph = sum(1 for r in rows if r["lib"] == lib and r["physics_page"])
            phs = str(ph) if rid == "ROOT-G" else "none yet"
            cls = ' class="np"' if eq + ch == 0 else ""
            out.append("<tr%s>%s%s%s%s%s%s%s</tr>" % (cls, td(rid), td("<code>%s</code>" % lib), td(pubname[rid]),
                                                      td(eq, "n"), td(ch, "n"), td(np_, "n"), td(phs, "n")))
        tt = lc[rid]["total"]
        ph = sum(1 for r in rows if r["physics_page"])
        out.append("<tr>%s%s%s%s%s%s%s</tr>" % (td("<b>%s</b>" % rid), td("<b>all</b>"), td(""),
                                                 td("<b>%d</b>" % tt.get("PUBLIC-EQUAL", 0), "n"),
                                                 td("<b>%d</b>" % tt.get("PUBLIC-CHANGED", 0), "n"),
                                                 td("<b>%d</b>" % tt.get("NOT PUBLIC", 0), "n"),
                                                 td("<b>%s</b>" % (ph if rid == "ROOT-G" else "none yet"), "n")))
    out.append("</table>")
    return "\n".join(out)


def changed_list(lc):
    rows = [r["path"] for r in lc["ROOT-L"]["rows"] if r["state"] == "PUBLIC-CHANGED"]
    return "<ul>\n" + "\n".join("<li><code>%s</code></li>" % E(p) for p in rows) + "\n</ul>"


def new_list(new):
    groups = [("Patterns/Round2/Witnesses/", "the witnesses"), ("Patterns/Round2/", "the frozen statements"),
              ("Patterns/Spaces/Spin", "space-spin's draft")]
    out, seen = ["<ul>"], set()
    for pre, what in groups:
        ps = [p for p in new if p.startswith(pre) and p not in seen]
        seen.update(ps)
        out.append("<li>%s (%d): %s</li>" % (what, len(ps), ", ".join("<code>%s</code>" % E(p) for p in ps)))
    out.append("</ul>")
    if seen != set(new):
        raise SystemExit("a new module in no group")
    return "\n".join(out)


def md_inline(s):
    s = E(s, quote=False)
    s = re.sub(r"`([^`]+)`", lambda m: "<code>%s</code>" % m.group(1), s)
    return s


def holder_links(cell):
    def rep(m):
        name = m.group(1)
        d = os.path.join(TR, "docs", name)
        if os.path.isdir(d):
            target = "%s.html" % name if os.path.isfile(os.path.join(d, "%s.html" % name)) else "SPEC.md"
            return '<a class="wc" href="../%s/%s"><code>%s</code></a>' % (name, target, name)
        return "<code>%s</code>" % name
    return re.sub(r"<code>([a-z0-9-]+)</code>", rep, cell)


def dup_table():
    t = read(os.path.join(ART, "SPEC.md"))
    a = t.index("| # | Declarations (module) | Stays | Holder | Why |")
    block = t[a:t.index("\n\n", a)].split("\n")
    out = ['<table id="t-dup"><tr><th>Group</th><th>Declarations (module)</th><th>Stays</th><th>Holder</th>'
           '<th>Why</th></tr>']
    n = 0
    for ln in block[2:]:
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) != 5:
            raise SystemExit("a row of T.5 with %d cells" % len(cells))
        cells = [re.sub(r"\s*\(KL\d\)", "", c) for c in cells]
        for k, v in MSG_DATES.items():
            cells = [c.replace(k, v) for c in cells]
        if any("msg_" in c for c in cells):
            raise SystemExit("a message number left in T.5: " + ln)
        h = [md_inline(c) for c in cells]
        h[3] = holder_links(h[3])
        out.append("<tr>" + "".join(td(x) for x in h) + "</tr>")
        n += 1
    out.append("</table>")
    return "\n".join(out), n


def audit_table(waves, tog, w7):
    out = ['<table><tr><th>Pages</th>' + "".join('<th class="n">%s</th>' % v for v in VERD) +
           '<th class="n">Verdicts</th></tr>']
    names = {3: "Wave 3 (Part III, new)", 4: "Wave 4 (rebuilds)", 5: "Wave 5 (Part V, the first quarks)",
             6: "Wave 6 (the top quark, the patterns, the electron)"}
    for w in (3, 4, 5, 6):
        out.append("<tr>" + td(names[w]) + "".join(td(x, "n") for x in waves[w]) + "</tr>")
    out.append("<tr>" + td("<b>Waves 3 to 6</b>") + "".join(td("<b>%d</b>" % x, "n") for x in tog[1:]) +
               td("<b>%d</b>" % tog[0], "n") + "</tr>")
    s7 = [sum(r[k] for r in w7.values()) for k in range(6)]
    out.append("<tr>" + td("Wave 7 (the particles), the pages' own numbers, census certificates inside") +
               "".join(td(x, "n") for x in s7) + "</tr>")
    out.append("</table>")
    return "\n".join(out), s7


def w7_table(w7):
    out = ['<table><tr><th>Page</th>' + "".join('<th class="n">%s</th>' % v for v in VERD) +
           '<th class="n">Statements</th></tr>']
    for d, r in w7.items():
        link = '<a class="wc" href="../%s/reviews/BUILD-%s_HANDBACK.md"><code>%s</code></a>' % (d, d, d)
        out.append("<tr>" + td(link) + "".join(td(x, "n") for x in r) + "</tr>")
    out.append("</table>")
    return "\n".join(out)


def appx_c(cards):
    out = []
    for key, d in cards.items():
        out.append('<h4><a class="%s" href="%s"><code>%s</code></a> · <code>%s</code>, line %d</h4>'
                   % (d["cls"], E(d["url"]), E(d["name"]), E(d["file"]), d["line"]))
        out.append('<pre class="src"><code>%s</code></pre>' % E(d["statement"]))
    return "\n".join(out)


def fill(text, N, cards):
    def n_(m):
        k = m.group(1)
        if k not in N:
            raise SystemExit("unknown number " + k)
        v = N[k]
        return "{:,}".format(v) if isinstance(v, int) and v >= 10000 else str(v)

    def l_(m):
        d = cards[m.group(2)]
        a = '<a class="%s" href="%s"><code>%s</code></a>' % (d["cls"], E(d["url"]), E(d["name"]))
        if m.group(1) == "LS":
            return a + " (%s)" % d["word"]
        return a

    def w_(m):
        d = cards[m.group(1)]
        return '<a class="%s" href="%s"><code>%s</code>, line %d</a>' % (d["cls"], E(d["url"]), E(d["file"]),
                                                                         d["line"])

    def r_(m):
        path, text = m.group(1), m.group(2)
        full = os.path.normpath(os.path.join(ART, path.replace("/", os.sep)))
        if not os.path.isfile(full):
            raise SystemExit("no file for a link: " + path)
        return '<a class="wc" href="%s">%s</a>' % (E(path), text)

    text = re.sub(r"\{\{N:([A-Za-z0-9_.]+)\}\}", n_, text)
    text = re.sub(r"\{\{(LS|L):([A-Za-z0-9_]+)\}\}", l_, text)
    text = re.sub(r"\{\{W:([A-Za-z0-9_]+)\}\}", w_, text)
    text = re.sub(r"\{\{R:([^|}]+)\|(.*?)\}\}", r_, text)
    return text


def main():
    count_lean.main()
    count_duplicates.main()
    lc = json.loads(read(os.path.join(WORK, "lean_counts.json")))
    dup = json.loads(read(os.path.join(WORK, "dup_groups.json")))
    N, new = numbers(lc, dup)
    waves, tog, w7 = audit_numbers()
    N.update({"aud.w36.total": tog[0], "aud.w36.on": tog[1], "aud.w36.step": tog[2], "aud.w36.dup": tog[3],
              "aud.w36.spec": tog[4], "aud.w36.unused": tog[5]})
    atab, s7 = audit_table(waves, tog, w7)
    N["aud.w7.total"] = s7[5]
    cards, drift = load_decls()
    dtab, ndup = dup_table()
    page = "".join(read(os.path.join(PARTS, p)) for p in ORDER)
    for m in re.findall(r"<!--FIG (\w+)-->", page):
        page = page.replace("<!--FIG %s-->" % m, read(os.path.join(PARTS, "fig_%s.html" % m)))
    inserts = {"<!--INDEXTABLE-->": index_table(lc), "<!--CHANGEDLIST-->": changed_list(lc),
               "<!--NEWLIST-->": new_list(new), "<!--DUPTABLE-->": dtab, "<!--AUDITTABLE-->": atab,
               "<!--W7TABLE-->": w7_table(w7), "<!--APPXC-->": appx_c(cards)}
    for k, v in inserts.items():
        if page.count(k) != 1:
            raise SystemExit("insert %s found %d times" % (k, page.count(k)))
        page = page.replace(k, v)
    page = fill(page, N, cards)
    if "{{" in page or re.search(r"<!--(?:FIG|[A-Z0-9]+TABLE|[A-Z]+LIST|APPXC)", page):
        raise SystemExit("a placeholder left")
    if re.search(r"msg_\d", page):
        raise SystemExit("a message number on the page")
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    os.makedirs(WORK, exist_ok=True)
    with open(os.path.join(WORK, "numbers.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"numbers": N, "waves": {str(k): v for k, v in waves.items()}, "waves_3_to_6": tog,
                   "wave7": w7, "decls": {k: {kk: vv for kk, vv in d.items()} for k, d in cards.items()},
                   "drift_public_vs_root": drift, "dup_table_rows": ndup}, fh, ensure_ascii=False, indent=1)
    print("built", OUT)
    print("numbers:", json.dumps(N, ensure_ascii=False))
    print("declarations:", ", ".join("%s L%d" % (k, d["line"]) for k, d in cards.items()))
    print("drift between the public copy and the root:", drift or "none")
    print("T.5 rows:", ndup)


if __name__ == "__main__":
    main()
