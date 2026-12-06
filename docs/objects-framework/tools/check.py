# check.py: the checks of the built page ..\objects-framework.html that a program can make.
# Read only (it writes its own output to ..\reviews\BUILD-objects-framework_work\CHECKS_check.txt).
# Adapted from doc3\tools\check.py by way of geometry-where-when-what\tools\check.py (6 December 2026);
# neither is changed. The checks:
#   (a) every link to a public Lean file (class "ll", a release tag of lean-proofs or of
#       particle-reconstruction-lean-proofs, with #Ln): the file at that tag in the local clone holds
#       a declaration at line n, and its name is one of the code names of the same table row;
#   (b) no placeholder "{{" left;
#   (c) ids unique; every in-page link "#id" resolves; the required ids exist;
#   (d) no message number ("msg_" and digits) anywhere in the page, visible or not;
#   (e) the words of the brief (BUILD_WAVE_1_MESSAGE.md, "Words never to write", with the series'
#       additions) in our own sentences. Left out and reported apart: code and pre (Lean names and
#       statements), the author's quoted words (after "The author (" on the line), SVG title and
#       desc. Reported as NOTE, not failed, where a listed reason applies (ALLOWED below);
#   (f) no box headed WORKED EXAMPLE or TOY CALCULATION (the page carries none);
#   (g) every quotation of the author (a double-quoted span after "The author (" on a visible line)
#       is found word for word in his archives (white space read as one space);
#   (h) the word "orthogonal" appears nowhere (the author's standing word of 2 December 2026; in WORDS);
#   (i) the Lean names the page calls are found in the files it names (local roots and the
#       working copies), at the lines it gives;
#   (j) Appendix C: each card's text equals the frozen statement in Round3_TimeCore.lean, and each
#       hash shown equals plan\FROZEN.json's sha256_full for that name;
#   (k) ..\OPEN_PROOFS.json parses and every row has the fields the brief names.
# Prints PROBLEMS n and exits 1 when n > 0.
# Run: python -I -B -X utf8 check.py
import html as H
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(ART))
GR = os.path.dirname(TR)
sys.path.insert(0, HERE)
from pagetext import Page, element_by_id  # noqa: E402

PAGE = os.path.join(ART, "objects-framework.html")
WORK = os.path.join(ART, "reviews", "BUILD-objects-framework_work")
OUTFILE = os.path.join(WORK, "CHECKS_check.txt")
CORE = os.path.join(TR, "freeze_cores", "Round3_TimeCore.lean")
FROZEN = os.path.join(TR, "plan", "FROZEN.json")
OPEN = os.path.join(ART, "OPEN_PROOFS.json")
CLONES = {
    "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/":
        r"SITES\lean-proofs",
    "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/":
        r"SITES\particle-reconstruction-lean-proofs",
}
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)")
REQUIRED = (["title", "claim", "header", "against", "s1", "s2", "s3", "s4", "s5", "s6", "s7",
             "appxA", "appxB", "appxC", "tdim", "tdim-last", "t31", "t5", "t6"]
            + ["E%d" % k for k in range(1, 5)] + ["fig%d" % k for k in range(1, 7)]
            + ["p2-%d" % k for k in range(1, 11)] + ["p3-%d" % k for k in range(1, 11)]
            + ["p4-%d" % k for k in range(1, 11)] + ["s7-%d" % k for k in range(1, 9)]
            + ["cardFE1", "cardTC1", "cardTC2", "cardTC3", "cardTC4"])
WORDS = [
    (r"\bcount(?:s|ed|ing)?\b", "amount, number"),
    (r"\bevent[ -]horizons?\b|\bhorizons?\b", "causal boundary"),
    (r"\bframes? at rest\b|\bheld frames?\b", "an observer on a platform"),
    (r"\bfar away\b", "only at infinity, or where the integral of f · dr is zero"),
    (r"\brules?\b", "axiom, law, relation; or not yet understood"),
    (r"\bmass(?:es)?\b", "the amount of energy"),
    (r"\bfields?\b", "no field as a thing"),
    (r"\bpull(?:s|ed|ing)?\b", "gravity acts through clocks and rulers"),
    (r"\bfirst[ -]order\b|\bsecond[ -]order\b|\bapproximat\w*\b", "the general calculation"),
    (r"\blight[ -]cones?\b", "the causal boundary"),
    (r"\bfit(?:s|ted|ting)?\b|\btun(?:e|es|ed|ing)\b", "fix"),
    (r"\bprocess(?:es)?\b", "collapse"),
    (r"\bstages?\b", "step"),
    (r"\brecords?\b|\brecorded\b", "observation"),
    (r"\bflux(?:es)?\b", "the amount of energy as each observer reads it"),
    (r"\bweights?\b", "the amount of energy"),
    (r"\bparameters?\b", "constants"),
    (r"\bwrong\b|\bincorrect\b|\bdisprov\w*\b|\brefut\w*\b|\bcontradict\w*\b", "say what the mathematics shows"),
    (r"no finite value", "each observer's own surface"),
    (r"\bshapes?\b", "Geometry; arrangement"),
    (r"\barriv\w*\b|\btravel\w*\b|\blate\b", "changes act at once"),
    (r"\bbookkeeping\b|\bledgers?\b", "the amount of energy"),
    (r"\borthogonal\w*\b", "the angle between two spaces is not yet defined"),
]
# (pattern, id of the nearest element, reason): reported as NOTE, not failed.
ALLOWED = [
    (r"\bfields?\b", "E1", "the premise of general relativity and standard physics stated in its own term, with 'here no field is a thing'"),
    (r"\bfields?\b", "p2-8", "the point says that no field is a thing here (the author's 'operators and fields don't exist')"),
    (r"\bfields?\b", "p3-8", "the point says that no item is a field; each job's home"),
    (r"\bfields?\b", "p4-8", "the heading of the same point"),
    (r"\bfields?\b", "appxA", "an objection's own words, answered"),
    (r"\bcount\b", "tdim-last", "the approved table's last row, carried word for word and listed for the author (7.7)"),
]
OUT = []
PROBLEMS = 0


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def bad(*a):
    global PROBLEMS
    PROBLEMS += 1
    say("PROBLEM", *a)


def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", s).strip()


def nearest_id(stack):
    for e in reversed(stack):
        if e.id:
            return e.id
    return "(no id)"


def git_show(repo, ref, path):
    r = subprocess.run(["git", "-C", repo, "show", "%s:%s" % (ref, path)], capture_output=True)
    return r.stdout.decode("utf-8", "replace") if r.returncode == 0 else None


def main():
    with open(PAGE, encoding="utf-8") as fh:
        html = fh.read()
    pg = Page(html)

    # (a) public Lean links
    say("(a) links to public Lean files")
    n_ll = 0
    for row in re.findall(r"<tr>.*?</tr>", html, flags=re.S):
        for href in re.findall(r'<a class="ll" href="([^"]+)"', row):
            n_ll += 1
            base = next((b for b in CLONES if href.startswith(b)), None)
            if not base:
                bad("ll link to an unknown repository:", href)
                continue
            rest = href[len(base):]
            ref, _, path = rest.partition("/")
            path, _, anchor = path.partition("#")
            if ref in ("main", "master"):
                bad("ll link not at a release tag:", href)
            src = git_show(CLONES[base], ref, path)
            if src is None:
                bad("file not found at its tag:", href)
                continue
            m = re.match(r"L(\d+)$", anchor)
            if not m:
                bad("ll link without a line:", href)
                continue
            line = src.split("\n")[int(m.group(1)) - 1]
            d = DECL.match(line.strip())
            names = set(re.findall(r"<code>([^<]+)</code>", row))
            short = set(n.split(".")[-1] for n in names)
            if not d:
                bad("no declaration at", href)
            elif d.group(2) not in names and d.group(2).split(".")[-1] not in short:
                bad("declaration %s at %s is not named in its row %s" % (d.group(2), href, sorted(names)))
            else:
                say("  OK", d.group(2), "at", ref, path, anchor)
    say("  ll links:", n_ll)

    # (b) placeholders
    say("(b) placeholders")
    if "{{" in html:
        bad("placeholder left")

    # (c) ids and in-page links
    say("(c) ids and in-page links")
    ids = re.findall(r'\bid="([^"]+)"', html)
    seen = set()
    for i in ids:
        if i in seen:
            bad("duplicate id", i)
        seen.add(i)
    for h in re.findall(r'href="#([^"]+)"', html):
        if h not in seen:
            bad("in-page link to a missing id:", h)
    for r in REQUIRED:
        if r not in seen:
            bad("required id missing:", r)
    say("  ids:", len(ids), "in-page links:", len(re.findall(r'href="#', html)))

    # (d) message numbers
    say("(d) message numbers")
    for m in re.finditer(r"msg_\d+", html):
        bad("message number in the page:", m.group(0))

    # (e) words, and (h) orthogonal
    say("(e) words in our own sentences")
    n_hits = 0
    for start, end, line in pg.lines():
        if not line.strip():
            continue
        cut = line.find("The author (")
        for pat, instead in WORDS:
            for m in re.finditer(pat, line, flags=re.I):
                st = pg.stack_at(start + m.start())
                if any(e.tag in ("code", "pre") for e in st):
                    continue
                if cut >= 0 and m.start() > cut:
                    seg = line[cut:]
                    pos = m.start() - cut
                    inq = any(q.start() <= pos < q.end() for q in re.finditer(r'"[^"]*"', seg))
                    if inq:
                        say("  quoted (the author's words):", m.group(0), "|", line[max(0, m.start() - 40):m.end() + 40])
                        continue
                ids_up = [e.id for e in st if e.id]
                allowed = [a for a in ALLOWED if re.search(a[0], m.group(0), flags=re.I) and a[1] in ids_up]
                if allowed:
                    say("  NOTE", m.group(0), "in", allowed[0][1], "-", allowed[0][2])
                    continue
                n_hits += 1
                bad("word '%s' in %s (say: %s): %s" % (m.group(0), nearest_id(st), instead,
                                                      line[max(0, m.start() - 60):m.end() + 60]))
    say("  word hits failed:", n_hits)

    # (f) worked examples and toy calculations
    say("(f) worked examples and toy calculations")
    for w in ("WORKED EXAMPLE", "TOY CALCULATION"):
        if w in pg.text:
            bad("box or heading found:", w)

    # (g) the author's quotations
    say("(g) the author's quotations against his archives")
    blob = []
    for a in ARCHIVES:
        for name in sorted(os.listdir(a)):
            if name.lower().endswith(".txt"):
                p = os.path.join(a, name)
                if os.name == "nt" and len(os.path.abspath(p)) >= 250:
                    p = "\\\\?\\" + os.path.abspath(p)
                with open(p, encoding="utf-8", errors="replace") as fh:
                    blob.append(norm(fh.read()))
    blob = "\n".join(blob)
    total = 0
    for start, end, line in pg.lines():
        if "The author (" not in line:
            continue
        for seg in line.split("The author (")[1:]:
            # the first quotation after each "The author (" (the model's reading): every quotation of
            # the author on this page has its own prefix
            for q in [re.search(r'"(.+?)"(?=\s*(?:$|[.;,)]|\s(?:[A-Z(]|and\b|to\b|is\b|It\b|What\b)))', seg)]:
                if not q:
                    continue
                words = norm(q.group(1))
                pieces = [p.strip().strip('"').strip() for p in re.split(r"\.\.\.|…", words) if p.strip()]
                for piece in pieces:
                    total += 1
                    if piece in blob:
                        say("  FOUND    ", piece[:100])
                    else:
                        bad("quotation not found in the archives:", piece[:140])
    say("  quotations checked:", total)

    # (i) the local Lean names at the lines given
    say("(i) local Lean names at their lines")
    CFO = r"LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation"
    local = [
        (os.path.join(CFO, "TotalsKept.lean"), [(165, "weightedTotal_phaseMap"), (173, "all_totals_iff_shares")]),
        (os.path.join(CFO, "DefinedOptions.lean"), [(85, "shiftHistory"), (169, "zero_odds_of_merge"),
                                                     (212, "rejected_odds_zero"), (216, "positive_odds_iff"),
                                                     (221, "surviving_odds_sum_one")]),
        (os.path.join(CFO, "OddsJoin.lean"), [(149, "c3_odds_eq_f1_odds_iff"), (234, "filtered_odds"),
                                              (267, "filtered_centre")]),
        (os.path.join(CFO, "Momentum.lean"), [(161, "filtered_mean")]),
        (os.path.join(CFO, "Ownership.lean"), [(366, "dimension_replace_only")]),
        (os.path.join(CFO, "Decay.lean"), [(199, "some_map_iff_candidate"), (207, "some_block_map_iff_candidate")]),
        (os.path.join(CFO, "ConservationAxiom.lean"), [(90, "collapse_keeps_of_conservation"),
                                                       (101, "faces_agree_of_conservation")]),
        (os.path.join(CFO, "CollapseAxiom.lean"), [(418, "dice_keeps_on_whole"),
                                                   (427, "mixed_every_whole_outcome_changes"),
                                                   (457, "dice_does_not_imply_keeps")]),
        (r"LEAN\patterns\minimum-scale\MinimumScale\LeastStep.lean", [(407, "least_step")]),
        (r"LEAN\patterns\minimum-scale\MinimumScale\Pairing.lean", [(237, "ms26")]),
        (r"LEAN\patterns\forces\Forces\Shared\CollapseOffset.lean",
         [(86, "no_overlap_no_force"), (98, "favours_higher_weight")]),
        (os.path.join(TR, "docs", "object-geometry", "derive", "FreezeGeoDefs.lean"),
         [(185, "InternalForm"), (608, "Geometry")]),
        (os.path.join(TR, "freeze_cores", "Round3_OptCore.lean"),
         [(134, "admitted"), (141, "Options"), (157, "Passes"), (162, "passes"), (175, "wholePlace"),
          (181, "regionOf"), (216, "region_filtered_odds"), (277, "action_of_restriction"),
          (375, "option_regions_iff_volume_half")]),
        (os.path.join(TR, "docs", "wf-born-rule", "derive", "scripts", "lean", "OddsGeneralScratch.lean"),
         [(53, "odds_strictMono_general"), (99, "odds_from_local_rulers"), (171, "odds_join_iff_filtered")]),
        (CORE, [(55, "rate_fixes_no_offset"), (70, "account"), (80, "account_kept_iff_each_moment_balances"),
                (97, "moments_fixed_by_pairing"), (125, "onset_lags_decide"), (144, "swapped_pairs_not_enough"),
                (166, "compensation_apart_without_iso"), (183, "moments_agree_where_pairing_reaches"),
                (196, "offsets_free_between_unreached_groups"), (211, "swapped_pairs_enough_at_most_two_sites")]),
        (os.path.join(ART, "derive", "scripts_T", "DeriveT.lean"),
         [(45, "rate_fixes_no_offset"), (70, "account"), (144, "account_kept_iff_each_moment_balances"),
          (200, "moments_fixed_by_pairing"), (263, "onset_lags_decide"), (319, "swapped_pairs_not_enough"),
          (360, "compensation_apart_without_iso"), (386, "moments_agree_where_pairing_reaches"),
          (410, "offsets_free_between_unreached_groups"), (431, "swapped_pairs_enough_at_most_two_sites")]),
    ]
    for path, items in local:
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().split("\n")
        for n, name in items:
            d = DECL.match(lines[n - 1].strip())
            if d and d.group(2) == name:
                say("  OK", name, "line", n, os.path.basename(path))
            else:
                bad("%s not at line %d of %s: %s" % (name, n, os.path.basename(path), lines[n - 1][:80]))
    # the line numbers the page prints for these files must be the ones checked here
    for printed in ("TotalsKept.lean, lines 165, 173", "DefinedOptions.lean, lines 169, 212, 216, 221",
                    "OddsJoin.lean, lines 234, 149, 267", "Decay.lean, lines 199, 207",
                    "Ownership.lean, line 366", "ConservationAxiom.lean, lines 90, 101",
                    "CollapseAxiom.lean, lines 427, 418", "CollapseAxiom.lean, line 457",
                    "DefinedOptions.lean, line 85", "Momentum.lean, line 161", "LeastStep.lean, line 407",
                    "CollapseOffset.lean, lines 86, 98", "lines 185, 608", "lines 53, 99, 171",
                    "lines 134 to 181, 216, 277, 375", "lines 55, 80, 97, 125, 144", "lines 45, 144, 200, 263, 319",
                    "lines 166, 183, 196, 211", "lines 360, 386, 410, 431", "ROOT-L (line 237)"):
        if printed not in html:
            bad("the page does not print the checked lines:", printed)

    # (j) Appendix C against the frozen core and the register
    say("(j) Appendix C against Round3_TimeCore.lean and plan\\FROZEN.json")
    sys.path.insert(0, HERE)
    import build  # noqa: E402
    st = build.statements()
    with open(FROZEN, encoding="utf-8") as fh:
        rows = {r["name"]: r for r in json.load(fh)["rows"] if r.get("doc") == "objects-framework"}
    for cid in ("lean-account", "lean-tc1", "lean-tc2", "lean-tc2c", "lean-tc3", "lean-tc3a", "lean-tc3b",
                "lean-tc4", "lean-tc4a", "lean-tc4b"):
        el = element_by_id(html, cid)
        if not el:
            bad("card missing:", cid)
            continue
        name = re.search(r"<h3>.*?<code>(?:DeriveT|CheckDeriveT)\.([^<]+)</code>", el, flags=re.S).group(1)
        code = H.unescape(re.search(r'<pre class="src"><code>(.*?)</code></pre>', el, flags=re.S).group(1))
        if code != st[name]:
            bad("card text differs from the frozen statement:", name)
        else:
            say("  SAME TEXT", name)
        if name != "account":
            shown = re.search(r'<p class="cp">sha256 ([0-9a-f]{64})</p>', el)
            want = rows[name].get("sha256_full")
            if not shown or shown.group(1) != want:
                bad("hash shown differs from FROZEN.json for", name)
            else:
                say("  SAME HASH", name, want[:12])
            if rows[name].get("state") != "frozen":
                bad("FROZEN.json state is not 'frozen' for", name, rows[name].get("state"))

    # (k) OPEN_PROOFS.json
    say("(k) OPEN_PROOFS.json")
    need = ["doc", "ref", "statement", "lean_name", "state", "claim_served", "missing", "objects", "kind", "general"]
    try:
        with open(OPEN, encoding="utf-8") as fh:
            op = json.load(fh)
        rows_op = op["rows"] if isinstance(op, dict) else op
        for k, r in enumerate(rows_op):
            for f in need:
                if f not in r:
                    bad("OPEN_PROOFS row %d lacks field %s" % (k, f))
            if r.get("state") not in ("to come", "frozen", "proved in scratch", "owed derivation"):
                bad("OPEN_PROOFS row %d has state %r" % (k, r.get("state")))
        say("  rows:", len(rows_op))
    except Exception as exc:  # noqa: BLE001
        bad("OPEN_PROOFS.json:", exc)

    say("PROBLEMS %d" % PROBLEMS)
    os.makedirs(WORK, exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 1 if PROBLEMS else 0


if __name__ == "__main__":
    sys.exit(main())
