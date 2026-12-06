# build.py: joins ..\parts\*.html, in the order of their names, into ..\collapse-fusion.html, and fills
# the placeholders. Written 6 December 2026 for the index document collapse-fusion, from
# docs\force-weak-overlap\tools\build.py (itself adapted from GR-Dec 3\doc3\tools\build.py; neither is changed).
# Placeholders:
#   {{TITLE}}, {{BUILT}}              the page's title; the time of the build (pass it: --built "<from date>")
#   {{TAG_LP}}, {{TAG_PR}}            the release tags the Lean links point to
#   {{L:name}}  a public Lean declaration: a link to its line at the release tag; the line is read from the
#               local clone of the public repository at that tag (git show TAG:path), never typed by hand
#   {{N:name}}  a Lean declaration that is not public (the local Lean root): its name, marked, no link
#   {{C:name}}  a card to state at its holder (no Lean yet): its name, marked, no link
#   {{K:name}}  a frozen statement or core in the index repository's working copy (freeze_cores\): a relative link
#   {{D:name}}  a declaration of a draft or scratch file in the index repository's working copy (a Codex draft,
#               a derivation's scratch file): a relative link to the file, with its line
#   {{S:id}}    another document of the index: a relative link to its SPEC.md (the file must exist)
# Out: ..\collapse-fusion.html and ..\CHECKS_build.txt (every placeholder filled, with its target).
# Run: python -I -B -X utf8 build.py --built "Sunday 6 December 2026, 09:00 PST"
import os
import re
import subprocess
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                       # TR\docs\collapse-fusion
DOCS = os.path.dirname(ART)                       # TR\docs
TR = os.path.dirname(DOCS)                        # TR
PARTS = os.path.join(ART, "parts")
PAGE = os.path.join(ART, "collapse-fusion.html")
OUTFILE = os.path.join(ART, "CHECKS_build.txt")

TITLE = ("Fusion: Where the Waves of Two or More Complete Particles Overlap in Their Internal Spaces, the "
         "Collapse Lands Only on the Options Granularity Passes; Almost No Option With Their Waves on One Mode "
         "at One Place Passes, So the Odds Skew Away; an Outcome in Which One Complete Particle Holds the "
         "Content of Two or More Incoming Particles Is a Fusion, Which Keeps Every Conserved Total of the "
         "Incoming Wave and Lasts as the Decay Document\u2019s Survival Law Gives")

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
    "complete_amount": ("LP", "Proofs/General/Source.lean"),
    "wholeTurn_iff": ("PR", "collapse/collapse-from-observation/CollapseFromObservation/Admission.lean"),
    "literal_separation": ("PR", "minimum-scale/MinimumScale/Geometric.lean"),
}
# not public: where each is declared in the local Lean root (for the record; checked by check.py)
LOCAL_ROOT = r"LEAN\patterns"
CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
R2 = "Patterns/Round2/CollapseFusion.lean"
NOT_PUBLIC = {
    # the library (DECAY-C, TOTALS-KEPT, the conservation axiom, the odds, momentum)
    "Complete": CFO + "Decay.lean",
    "Candidate": CFO + "Decay.lean",
    "CanProduce": CFO + "Decay.lean",
    "one_or_several": CFO + "Decay.lean",
    "split_chance_bounds": CFO + "Decay.lean",
    "split_chance_positive_iff": CFO + "Decay.lean",
    "positive_odds_iff": CFO + "DefinedOptions.lean",
    "face_condition_of_conservation": CFO + "ConservationAxiom.lean",
    "collapse_keeps_of_conservation": CFO + "ConservationAxiom.lean",
    "RollsOccurAt": CFO + "ConservationAxiom.lean",
    "decay_totals_kept": CFO + "TotalsKept.lean",
    "every_outcome_balances": CFO + "TotalsKept.lean",
    "mode_persistence": CFO + "TotalsKept.lean",
    "filtered_odds": CFO + "OddsJoin.lean",
    "filtered_mean": CFO + "Momentum.lean",
    "skew_away": CFO + "Momentum.lean",
    "passing_phases_null": CFO + "Momentum.lean",
    "passing_phases_finite": CFO + "Momentum.lean",
    "overlap_turning": CFO + "Momentum.lean",
    "overlap_passes_iff": CFO + "Momentum.lean",
    # this document's statements, frozen and placed (freeze round 2), review pending
    "one_or_several_of_fields": R2,
    "collision_readings": R2,
    "outcome_chance_bounds": R2,
    "outcome_chance_positive_iff": R2,
    "regroup_of_count": R2,
    "CollisionCandidate": R2,
    "CanProduceFrom": R2,
    "Fus": R2,
    "Sep": R2,
}
WORKING = {  # frozen statements and verified cores, in the index repository's working copy
    "sq_norm_trig_sum_int_null": "freeze_cores/proved/MomCore_codex.lean",
    "mean_after_zero_one_reweight": "freeze_cores/proved/MomCore_codex.lean",
    "one_or_several_of_fields": "freeze_cores/Round2_FusionCore.lean",
    "collision_readings": "freeze_cores/Round2_FusionCore.lean",
    "outcome_chance_bounds": "freeze_cores/Round2_FusionCore.lean",
    "outcome_chance_positive_iff": "freeze_cores/Round2_FusionCore.lean",
    "regroup_of_count": "freeze_cores/Round2_FusionCore.lean",
}
FD = "docs/collapse-fusion/codex_draft/CollapseFusion.lean"
DD = "docs/collapse-decay/codex_draft/CollapseDecay.lean"
SC = "docs/collapse-fusion/derive/scripts/FusionReadings.lean"
DRAFT = {  # declarations of drafts and scratch files in the working copy (paths from TR)
    "outcome_partition": FD,
    "keep_iff_unique": FD,
    "phase_sources": FD,
    "collision_total": FD,
    "modal_collision_total": FD,
    "zero_share_iff": FD,
    "fusion_totals_test": FD,
    "fusion_reweight": FD,
    "collision_channels": FD,
    "product_survival": FD,
    "fusion_share": FD,
    "decay_partition": FD,
    "decay_share": FD,
    "sole_product": FD,
    "collision_output": FD,
    "survival_product": DD,
    "no_outcome_without_totals": DD,
    "stable_iff_no_separating_option": DD,
    "decay_totals_of_conservation": DD,
    "split_share_curved": DD,
    "channel_shares": DD,
    "stable_parent": DD,
    "outcomeChance": DD,
    "incoming_complete_of_produced": SC,
    "incoming_complete_of_left": "reviews/FIX-FUSION-DEFS_work/FusionDefs.lean",
    "r1_forces_joint_complete": SC,
    "readings_agree": SC,
    "members_not_joint": SC,
    "joint_not_members": SC,
    "single_passes": SC,
}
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


def rel_from_art(rel_tr):
    """A path given from TR, written relative to the page's folder (TR\\docs\\collapse-fusion)."""
    if rel_tr.startswith("docs/collapse-fusion/"):
        return rel_tr[len("docs/collapse-fusion/"):]
    if rel_tr.startswith("docs/"):
        return "../" + rel_tr[len("docs/"):]
    return "../../" + rel_tr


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
        nonlocal problems
        name = m.group(1)
        if name not in NOT_PUBLIC:
            problems += 1
            say("PROBLEM: no local file named for " + name)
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

    def draft(m):
        nonlocal problems
        name = m.group(1)
        if name not in DRAFT:
            problems += 1
            say("PROBLEM: no draft file named for " + name)
            return "<code>%s</code>" % name
        rel = DRAFT[name]
        text = open(os.path.join(TR, rel.replace("/", os.sep)), encoding="utf-8").read()
        line = decl_line(text, name)
        if line is None:
            problems += 1
            say("PROBLEM: %s not in %s" % (name, rel))
        say("D  %-34s %s, line %s" % (name, rel, line))
        return ('<a class="dl" href="%s#L%s"><code>%s</code></a>' % (rel_from_art(rel), line, name))

    def spec(m):
        nonlocal problems
        ident = m.group(1)
        target = os.path.join(DOCS, ident, "SPEC.md")
        if not os.path.exists(target):
            problems += 1
            say("PROBLEM: no SPEC.md for " + ident)
        return '<a href="../%s/SPEC.md"><code>%s</code></a>' % (ident, ident)

    page = page.replace("{{TITLE}}", TITLE).replace("{{BUILT}}", built)
    page = page.replace("{{TAG_LP}}", REPOS["LP"][1]).replace("{{TAG_PR}}", REPOS["PR"][1])
    page = re.sub(r"\{\{L:([A-Za-z0-9_'.]+)\}\}", lean_public, page)
    page = re.sub(r"\{\{N:([A-Za-z0-9_'.]+)\}\}", lean_local, page)
    page = re.sub(r"\{\{C:([A-Za-z0-9_'.]+)\}\}", card, page)
    page = re.sub(r"\{\{K:([A-Za-z0-9_'.]+)\}\}", working, page)
    page = re.sub(r"\{\{D:([A-Za-z0-9_'.]+)\}\}", draft, page)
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
