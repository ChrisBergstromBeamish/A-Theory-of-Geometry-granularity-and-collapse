# build.py: assemble the working page hk-testing.html ("How to test") from ..\parts\.
# Written by BUILD-hk-testing, 6 December 2026, after the pattern of TR\docs\particle-higgs\tools\build.py (itself
# from GR-Dec 3\doc3\tools\build.py); no source is changed. This page holds no Lean and cites none as a carrier, so
# the model's reading of Lean declarations is left out. What it does:
#   1. copies, character for character, two parts of the published page "The AI Reviews" (GR-Dec 3\AI-reviews\
#      index.html, byte-identical to the relativity site's copy; the build checks that too):
#        {{PUB:trouble}}  its three paragraphs under "Why an AI assistant has trouble with these documents";
#        {{PUB:how}}      its numbered list under "How a review here works" (items 1 to 5);
#   2. makes the table of roles (3.3) from the step table of TR\specs\THEORY_STEP_BRIEFS.md: the rows P0 to P11, in
#      order, with the author's metaphor as that table gives it, and beside each the role and what it may not do
#      (ROLES below, each with its carrier); a step missing from either side stops the build ({{ROLES}});
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the links:
#        {{R:path|text}}  a file of the index repository, relative to this page (it must exist);
#        {{W:key|text}}   a public page (SITE below); a page of the relativity site must exist in the site's local
#                         clone, with its anchor;
#        {{LP:key}}       a public Lean declaration of lean-proofs at its tag, read with `git show <tag>:<path>` in
#                         the local clone: the declaration must stand at the line the link names;
#   5. joins the parts into the one HTML file.
# A key that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\hk-testing
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "hk-testing.html")
STEPS = os.path.join(TR, "specs", "THEORY_STEP_BRIEFS.md")
PUB_LOCAL = os.path.join(GR, "AI-reviews", "index.html")
SITE_CLONE = r"SITES\general-relativity"
SITE_DIR = os.path.join(SITE_CLONE, "Relativity", "Textbook-Solution-Does-Not-Conserve-Energy")
SITE_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/"
            "Textbook-Solution-Does-Not-Conserve-Energy/")
LEAN_CLONE = r"SITES\lean-proofs"
LEAN_TAG = "gr-site-v2.26.0"
LEAN_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/%s/" % LEAN_TAG

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

D1 = "Document_1_General_Relativitys_Definition_of_Conservation_Is_Incorrect.html"
D6 = "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html"
D10 = ("Document_10_One_Causal_Boundary_for_Every_Observer_Holds_Exactly_Where_the_Integral_of_f_dr_Between_"
       "Them_Is_Zero.html")
D12 = ("Document_12_None_of_Nine_Real_Systems_Meets_the_Two_Requirements_and_with_Every_Rulers_Computed_Mercury_"
       "and_Cassini_Exclude_the_One_Fixed_Number_in_Every_Observers_Law.html")

# key: (url, local file under SITE_DIR or None, anchor or None)
SITE = {
    "AIREV": (SITE_URL + "AI-reviews/index.html", os.path.join("AI-reviews", "index.html"), None),
    "REQ": (SITE_URL + "The_Requirements_of_the_Proofs.html", "The_Requirements_of_the_Proofs.html", None),
    "ORG": (SITE_URL + "How_This_Project_Is_Organised.html", "How_This_Project_Is_Organised.html", None),
    "D1": (SITE_URL + D1, D1, None),
    "D6A": (SITE_URL + D6 + "#appxA", D6, "appxA"),
    "D6A9": (SITE_URL + D6 + "#A9", D6, "A9"),
    "D10": (SITE_URL + D10, D10, None),
    "D12": (SITE_URL + D12, D12, None),
    "LEANREPO": ("https://github.com/ChrisBergstromBeamish/lean-proofs", None, None),
    "PPREPO": ("https://github.com/ChrisBergstromBeamish/physics-proofs", None, None),
    "PRREPO": ("https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs", None, None),
    "INDEX": ("https://github.com/ChrisBergstromBeamish/A-Theory-of-Geometry-granularity-and-collapse", None, None),
}

# key: (path in lean-proofs, line, declaration name)
LEAN = {
    "gr_test_passes_every_metric": ("general-relativity/Proofs/BianchiGeneral.lean", 1029,
                                    "gr_test_passes_every_metric"),
    "fixed_amount_conserved_iff_fdr_zero": ("general-relativity/Proofs/General/Circumstances.lean", 419,
                                            "fixed_amount_conserved_iff_fdr_zero"),
}

# The role at each step and what it may not do. Carriers: the step templates T0 to T9 and T-GAP of
# THEORY_STEP_BRIEFS.md; CODEX_CLAUDE_DIVISION.md sections 3 and 4; the requirements R15, R23, R24.
ROLES = {
    "P0": ("A writer of specifications: the claim at its carriers' strength, the four lists, what carries over "
           "from an older form and what is rebuilt.",
           "Derive anything new; ask the author what his files already answer."),
    "P1": ("A deriver: the general statement first, then each case as an instance of it; every premise "
           "labelled; where the derivation stops, exactly what is not yet understood.",
           "Offer a law to close a gap; prove a chosen case in place of the claim."),
    "P2": ("A checker that did not write the derivation: the premises audited first, then everything recomputed "
           "with its own scripts; the pull looked for in both directions.",
           "Disagree because a result is not standard: a \u201cdoes not agree\u201d stands only with mathematics."),
    "P3": ("The assistant that directs the work: the statement written down, with the fingerprint of its text, "
           "before anyone proves it.",
           "Change a frozen statement in silence: where it cannot be proved as frozen, the caller changes, and "
           "says so."),
    "P4": ("A writer of Lean, the only assistant that builds in its Lean library: general statements before any "
           "case; for each new general theorem, a member that meets its hypotheses.",
           "Change a statement to make it provable; leave an unfinished proof or add an axiom."),
    "P5": ("The assistant that directs the work, with its own program: the build, the replay in Lean's kernel, "
           "the axioms printed, a search for any unfinished proof, the fingerprint recomputed.",
           "Take a writer's report in place of the rebuild."),
    "P6": ("A checker of the Lean that did not write it: each statement against its derivation, general or not, "
           "not empty.",
           "Apply a correction that would weaken a statement: that goes to the author."),
    "P7": ("A writer of physics derivations: one short proof in physics beside each Lean proof.",
           "Make it carry anything: it is not load bearing."),
    "P8": ("A writer of the page: from the checked derivations and Lean; its checks run; rendered in light and "
           "dark and looked at.",
           "Say less, or more, than the carriers."),
    "P9": ("A checker of the page that did not write it: every statement against its carrier, every number "
           "recomputed, every quotation compared.",
           "Change the page; cut it for length alone."),
    "P10": ("An editor: the corrections in one round; every check run again.",
            "Apply a correction that would weaken a result: that goes to the author."),
    "P11": ("The assistant that directs the work: the index's link, the library's rows, the publication.",
            "Publish what has not passed its checks."),
}
GAP_ROW = ("Before a gap is reported or a question written", "a search of the catalog and of the author's archive",
           "Call a gap open, or ask a question, before the search; a closure by a textbook law is no closure.")


def longp(p):
    """A path Windows can open past 260 characters (the site's file names are long)."""
    p = os.path.abspath(p)
    return "\\\\?\\" + p if os.name == "nt" and not p.startswith("\\\\?\\") else p


def read(p):
    with open(longp(p), encoding="utf-8") as fh:
        return fh.read()


def section_after(page, heading):
    """The HTML between <h2>heading</h2> and the next <h2>."""
    i = page.index("<h2>%s</h2>" % heading) + len("<h2>%s</h2>" % heading)
    j = page.index("<h2>", i)
    return page[i:j].strip()


def pub_parts():
    page = read(PUB_LOCAL)
    clone = read(os.path.join(SITE_DIR, "AI-reviews", "index.html"))
    if page != clone:
        sys.exit("STOP: the published page of AI reviews differs from the site's copy")
    trouble = section_after(page, "Why an AI assistant has trouble with these documents")
    if trouble.count("<p>") != 3:
        sys.exit("STOP: expected three paragraphs under 'Why an AI assistant has trouble'")
    how = section_after(page, "How a review here works")
    if not (how.startswith("<ol>") and how.endswith("</ol>")) or how.count("<li>") != 5:
        sys.exit("STOP: expected the numbered list of five items under 'How a review here works'")
    return {"trouble": trouble, "how": how}


def step_rows():
    rows = []
    for ln in read(STEPS).splitlines():
        m = re.match(r"^\| (P\d+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|", ln)
        if m:
            rows.append((m.group(1), m.group(2).strip()))
    return rows


def roles_table():
    rows = step_rows()
    names = [r[0] for r in rows]
    if names != ["P%d" % k for k in range(12)]:
        sys.exit("STOP: the step table does not hold P0 to P11 in order: %s" % names)
    if set(names) != set(ROLES):
        sys.exit("STOP: a step without a role, or a role without a step")
    out = ['<table id="roles">', "<tr><th>Step</th><th>In the author's metaphor (the step table)</th>"
           "<th>Who does it, and how</th><th>What it may not do</th></tr>"]
    for step, metaphor in rows:
        who, nott = ROLES[step]
        out.append("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>"
                   % (step, html.escape(metaphor), html.escape(who, quote=False), html.escape(nott, quote=False)))
    a, b, c = GAP_ROW
    out.append('<tr><td>&mdash;</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (a, b, html.escape(c, quote=False)))
    out.append("</table>")
    return "\n".join(out)


def site_link(key, text):
    if key not in SITE:
        sys.exit("STOP: unknown site key " + key)
    url, local, anchor = SITE[key]
    if local:
        p = os.path.join(SITE_DIR, local)
        if not os.path.exists(longp(p)):
            sys.exit("STOP: no local copy of " + local)
        if anchor and ('id="%s"' % anchor) not in read(p):
            sys.exit("STOP: no anchor %s in %s" % (anchor, local))
    return '<a class="web" href="%s">%s</a>' % (html.escape(url), text)


def lean_link(key):
    path, line, name = LEAN[key]
    r = subprocess.run(["git", "-C", LEAN_CLONE, "show", "%s:%s" % (LEAN_TAG, path)], capture_output=True,
                       text=True, encoding="utf-8")
    if r.returncode != 0:
        sys.exit("STOP: cannot read %s at %s" % (path, LEAN_TAG))
    lines = r.stdout.splitlines()
    if line > len(lines) or not re.match(r"^theorem %s\b" % re.escape(name), lines[line - 1]):
        sys.exit("STOP: %s is not at line %d of %s at %s" % (name, line, path, LEAN_TAG))
    return '<a class="ll" href="%s%s#L%d"><code>%s</code></a>' % (LEAN_URL, path, line, name)


def repo_link(path, text):
    p = os.path.normpath(os.path.join(ART, path))
    if not os.path.exists(p):
        sys.exit("STOP: no file " + path)
    return '<a class="wc" href="%s">%s</a>' % (html.escape(path), text)


def fill(text, pub):
    text = re.sub(r"\{\{PUB:(\w+)\}\}", lambda m: pub[m.group(1)], text)
    text = text.replace("{{ROLES}}", roles_table())
    text = re.sub(r"\{\{R:([^|}]+)\|([^}]+)\}\}", lambda m: repo_link(m.group(1), m.group(2)), text)
    text = re.sub(r"\{\{W:(\w+)\|([^}]+)\}\}", lambda m: site_link(m.group(1), m.group(2)), text)
    text = re.sub(r"\{\{LP:(\w+)\}\}", lambda m: lean_link(m.group(1)), text)

    def fig(m):
        p = os.path.join(PARTS, "fig_%s.html" % m.group(1))
        if not os.path.exists(p):
            sys.exit("STOP: no figure " + m.group(1))
        return read(p).strip()
    text = re.sub(r"<!--FIG (\w+)-->", fig, text)
    return text


def main():
    pub = pub_parts()
    page = "\n".join(fill(read(os.path.join(PARTS, n)), pub) for n in ORDER)
    left = re.findall(r"\{\{[^}]*\}\}|<!--FIG [^>]*-->", page)
    if left:
        sys.exit("STOP: unfilled: %s" % left[:5])
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    print("written", OUT, len(page), "characters")


if __name__ == "__main__":
    main()
