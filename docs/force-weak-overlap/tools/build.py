# build.py: joins ..\parts\*.html, in the order of their names, into ..\force-weak-overlap.html, and fills
# the placeholders. Written 6 December 2026 for the index document force-weak-overlap, after the model of
# GR-Dec 3\doc3\tools\build.py (not copied: that program builds Document 3's own exhibit and cards).
# Placeholders:
#   {{TITLE}}, {{BUILT}}              the page's title; the time of the build (pass it: --built "<from date>")
#   {{DOC5}}, {{DOC6}}                the public pages of Documents 5 and 6
#   {{TAG_LP}}, {{TAG_PR}}            the release tags the Lean links point to
#   {{L:name}}  a public Lean declaration: a link to its line at the release tag; the line is read from the
#               local clone of the public repository at that tag (git show TAG:path), never typed by hand
#   {{N:name}}  a Lean declaration that is not public (the local Lean root): its name, marked, no link
#   {{C:name}}  a card to state at its holder (no Lean yet): its name, marked, no link
#   {{K:name}}  a frozen core in the index repository's working copy (freeze_cores\proved\): a relative link
#   {{S:id}}    another document of the index: a relative link to its SPEC.md (the file must exist)
# Out: ..\force-weak-overlap.html and ..\CHECKS_build.txt (every placeholder filled, with its target).
# Run: python -I -B -X utf8 build.py --built "Sunday 6 December 2026, 07:40 PST"
import os
import re
import subprocess
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                       # TR\docs\force-weak-overlap
DOCS = os.path.dirname(ART)                       # TR\docs
TR = os.path.dirname(DOCS)                        # TR
PARTS = os.path.join(ART, "parts")
PAGE = os.path.join(ART, "force-weak-overlap.html")
OUTFILE = os.path.join(ART, "CHECKS_build.txt")

TITLE = ("The Weak Nuclear Force as the Offset of the Collapse\u2019s Odds Where Particles\u2019 Waves Overlap: "
         "For Every Wave and Every Arrangement the Centre of the Odds Lies Cov(x, w\u00b7g)/E[w\u00b7g] From the "
         "Wave\u2019s Own Centre, Toward Where the Factor Rises and Away From the Options Granularity Removes, "
         "at Once and With No Energy of a Pair; How the Overlap Sets the Factor So That Nuclei Hold Is Not Yet "
         "Understood")

GH = r"SITES"
REPOS = {
    # key: (local clone, release tag, folder inside the repository, public base address)
    "LP": (os.path.join(GH, "lean-proofs"), "gr-site-v2.26.0", "general-relativity/",
           "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/gr-site-v2.26.0/general-relativity/"),
    "PR": (os.path.join(GH, "particle-reconstruction-lean-proofs"), "v1.2.0", "",
           "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"),
}
PUBLIC = {
    "odds_eq_share_of_physical_volume": ("LP", "Proofs/Odds/CurvedOdds.lean"),
    "odds_gt_flat_iff": ("LP", "Proofs/Odds/CurvedOdds.lean"),
    "offset_eq": ("LP", "Proofs/Odds/CurvedOdds.lean"),
    "favours_higher_factor": ("LP", "Proofs/Odds/CurvedOdds.lean"),
    "two_point_offset": ("LP", "Proofs/Odds/CurvedOdds.lean"),
    "odds_greater_in_curved_space": ("LP", "Proofs/Odds/CurvedOdds.lean"),
    "bridge_between_two_places": ("LP", "Proofs/General/Scale.lean"),
    "law_from_point_amount": ("LP", "Proofs/General/Source.lean"),
    "complete_amount": ("LP", "Proofs/General/Source.lean"),
    "at_once_from_energy": ("LP", "Proofs/General/AtOnce.lean"),
    "delayed_law_breaks_energy": ("LP", "Proofs/General/AtOnce.lean"),
    "wholeTurn_iff": ("PR", "collapse/collapse-from-observation/CollapseFromObservation/Admission.lean"),
    "wave_exists_iff_wholeTurn": ("PR", "collapse/collapse-from-observation/CollapseFromObservation/TripsWholeTurn.lean"),
    "signed_binding": ("PR", "internal-wave-speed/InternalWaveSpeed/RestEnergy.lean"),
}
# not public: where each is declared in the local Lean root (for the record; checked by check.py)
LOCAL_ROOT = r"LEAN\patterns"
NOT_PUBLIC = {
    "filtered_mean": "collapse/collapse-from-observation/CollapseFromObservation/Momentum.lean",
    "skew_away": "collapse/collapse-from-observation/CollapseFromObservation/Momentum.lean",
    "one_condition": "collapse/collapse-from-observation/CollapseFromObservation/Momentum.lean",
    "overlap_passes_iff": "collapse/collapse-from-observation/CollapseFromObservation/Momentum.lean",
    "passing_phases_null": "collapse/collapse-from-observation/CollapseFromObservation/Momentum.lean",
    "filtered_odds": "collapse/collapse-from-observation/CollapseFromObservation/OddsJoin.lean",
    "c3_odds_eq_f1_odds_iff": "collapse/collapse-from-observation/CollapseFromObservation/OddsJoin.lean",
    "separation_test": "particle-patterns/ParticlePatterns/Handedness.lean",
    "no_overlap_no_force": "forces/Forces/Shared/CollapseOffset.lean",
}
WORKING = {  # frozen cores proved, in the index repository's working copy
    "sq_norm_trig_sum_int_null": "freeze_cores/proved/MomCore_codex.lean",
    "mean_after_zero_one_reweight": "freeze_cores/proved/MomCore_codex.lean",
}
DOC5 = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-Conserve-"
        "Energy/Document_5_Conservation_Requires_That_Changes_Are_Instantaneous.html")
DOC6 = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-Conserve-"
        "Energy/Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*(?:theorem|lemma|def|structure)\s+(\S+)")

LOG = []


def say(s):
    print(s)
    LOG.append(s)


def git_show(clone, tag, path):
    out = subprocess.run(["git", "-C", clone, "show", "%s:%s" % (tag, path)], capture_output=True)
    if out.returncode != 0:
        raise SystemExit("git show failed for %s:%s in %s" % (tag, path, clone))
    return out.stdout.decode("utf-8")


def decl_line(text, name):
    for n, ln in enumerate(text.split("\n"), 1):
        m = DECL.match(ln)
        if m and m.group(1).split(".")[-1] == name:
            return n
    return None


def main():
    built = None
    if "--built" in sys.argv:
        built = sys.argv[sys.argv.index("--built") + 1]
    if not built:
        built = datetime.now().strftime("%A %d %B %Y, %H:%M") + " (local clock)"
    names = sorted(f for f in os.listdir(PARTS) if f.endswith(".html"))
    page = "".join(open(os.path.join(PARTS, f), encoding="utf-8").read() for f in names)
    say("parts joined: " + ", ".join(names))
    cache = {}
    problems = 0

    def lean_public(m):
        nonlocal problems
        name = m.group(1)
        if name not in PUBLIC:
            problems += 1
            say("PROBLEM: no public address for " + name)
            return "<code>%s</code>" % name
        key, path = PUBLIC[name]
        clone, tag, folder, base = REPOS[key]
        if (key, path) not in cache:
            cache[(key, path)] = git_show(clone, tag, folder + path)
        line = decl_line(cache[(key, path)], name)
        if line is None:
            problems += 1
            say("PROBLEM: %s not declared in %s at %s" % (name, path, tag))
            return "<code>%s</code>" % name
        url = "%s%s#L%d" % (base, path, line)
        say("L  %-34s %s" % (name, url))
        return '<a class="ll" href="%s"><code>%s</code></a>' % (url, name)

    def lean_local(m):
        name = m.group(1)
        say("N  %-34s not public (local root: %s)" % (name, NOT_PUBLIC.get(name, "?")))
        return ('<code class="np" title="not public: proved in the local Lean root, not yet released">%s</code>'
                % name)

    def card(m):
        name = m.group(1)
        say("C  %-34s a card to state at its holder" % name)
        return '<code class="np" title="a card to state at its holder; no Lean yet">%s</code>' % name

    def working(m):
        nonlocal problems
        name = m.group(1)
        rel = WORKING[name]
        text = open(os.path.join(TR, rel.replace("/", os.sep)), encoding="utf-8").read()
        line = decl_line(text, name)
        if line is None:
            problems += 1
            say("PROBLEM: %s not in %s" % (name, rel))
        say("K  %-34s %s, line %s" % (name, rel, line))
        return ('<a href="../../%s"><code>%s</code></a> (working copy, %s, line %s)'
                % (rel, name, rel.split("/")[-1], line))

    def spec(m):
        nonlocal problems
        ident = m.group(1)
        target = os.path.join(DOCS, ident, "SPEC.md")
        if not os.path.exists(target):
            problems += 1
            say("PROBLEM: no SPEC.md for " + ident)
        return '<a href="../%s/SPEC.md"><code>%s</code></a>' % (ident, ident)

    page = page.replace("{{TITLE}}", TITLE).replace("{{BUILT}}", built)
    page = page.replace("{{DOC5}}", DOC5).replace("{{DOC6}}", DOC6)
    page = page.replace("{{TAG_LP}}", REPOS["LP"][1]).replace("{{TAG_PR}}", REPOS["PR"][1])
    page = re.sub(r"\{\{L:([A-Za-z0-9_'.]+)\}\}", lean_public, page)
    page = re.sub(r"\{\{N:([A-Za-z0-9_'.]+)\}\}", lean_local, page)
    page = re.sub(r"\{\{C:([A-Za-z0-9_'.]+)\}\}", card, page)
    page = re.sub(r"\{\{K:([A-Za-z0-9_'.]+)\}\}", working, page)
    page = re.sub(r"\{\{S:([A-Za-z0-9-]+)\}\}", spec, page)
    left = re.findall(r"\{\{[^}]*\}\}", page)
    if left:
        problems += len(left)
        say("PROBLEM: placeholders left: " + ", ".join(sorted(set(left))))
    with open(PAGE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    say("written %s (%d characters); built %s" % (PAGE, len(page), built))
    say("PROBLEMS %d" % problems)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(LOG) + "\n")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
