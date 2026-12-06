# build.py: builds the page of `force-carrying-excitation` from its source.
# Written for BUILD-force-carrying-excitation (6 December 2026), in the place of doc3\tools\build.py,
# whose joins, Appendix C and Section 5 table were Document 3's own; this program keeps only the one
# job this page needs: every Lean name written in the source as {{L:name}} becomes its link and its
# status, from the table LEAN below, so that no address and no line number is typed by hand.
#   In:  ..\parts\page.src.html
#   Out: ..\force-carrying-excitation.html and ..\LEAN_LINKS.txt (every Lean name used, its address,
#        its status; check.py reads the clone at the tag and confirms the declaration at each line).
# A public statement links to its file at a release tag (lean-proofs at gr-site-v2.26.0,
# particle-reconstruction-lean-proofs at v1.2.0). A statement that is not public gets no link: its
# root and file are written beside it, with the words "built in the patterns root, not public".
# The source may also hold {{RING:cx,cy,n}}: the path of Figure 2's wave drawn once round a ring
# (a drawing; it carries nothing).
# Run: python -I -B -X utf8 build.py
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
SRC = os.path.join(DOC, "parts", "page.src.html")
OUT = os.path.join(DOC, "force-carrying-excitation.html")
LIST = os.path.join(DOC, "LEAN_LINKS.txt")

REPOS = {
    "lp": ("https://github.com/ChrisBergstromBeamish/lean-proofs/blob/gr-site-v2.26.0/general-relativity/",
           r"SITES\lean-proofs", "gr-site-v2.26.0",
           "general-relativity/"),
    "pr": ("https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/",
           r"SITES\particle-reconstruction-lean-proofs",
           "v1.2.0", ""),
    "loc": (None, r"LEAN\patterns\collapse\collapse-from-observation", None, ""),
}

# status keys: the words written beside each link
STATUS = {
    "REV11": ("fixed", "PROVED · reviewed (REV-11)"),
    "REV10": ("fixed", "PROVED · reviewed (REV-10)"),
    "REV13": ("fixed", "PROVED · reviewed (REV-13, read again by REV-15)"),
    "REV9": ("fixed", "PROVED · reviewed (REV-9)"),
    "REV7": ("fixed", "PROVED · reviewed (REV-7)"),
    "PEND": ("fixed", "PROVED · review pending"),
    "NOREV": ("fixed", "PROVED · no independent review on file"),
    "LOCAL": ("rp", "PROVED · built in the patterns root, not public"),
}

# name: (repo, path in the repository (or in the local root), line, status key)
LEAN = {
    "energy_rate_eq_mismatch_power": ("lp", "Proofs/General/AtOnce.lean", 216, "REV11"),
    "at_once_from_energy": ("lp", "Proofs/General/AtOnce.lean", 484, "REV11"),
    "delayed_law_breaks_energy": ("lp", "Proofs/General/AtOnce.lean", 595, "REV11"),
    "coupling_eq_mixed_deriv": ("lp", "Proofs/General/AtOnce.lean", 680, "REV11"),
    "delayed_law_leaves_no_potential_coupling": ("lp", "Proofs/General/AtOnce.lean", 1303, "REV11"),
    "delayed_law_breaks_momentum": ("lp", "Proofs/General/AtOnce.lean", 1623, "REV11"),
    "forces_sum_zero": ("lp", "Proofs/FieldEquations/Moving.lean", 165, "NOREV"),
    "momentum_conserved": ("lp", "Proofs/FieldEquations/Moving.lean", 190, "NOREV"),
    "free_amount_constant_from_conservation": ("lp", "Proofs/General/Motion.lean", 180, "REV10"),
    "free_amount_rate": ("lp", "Proofs/General/Motion.lean", 456, "PEND"),
    "moving_observer_reads": ("lp", "Proofs/General/Motion.lean", 592, "PEND"),
    "carrier_at_place": ("lp", "Proofs/General/Motion.lean", 747, "REV10"),
    "torques_sum_zero": ("lp", "Proofs/General/Motion.lean", 911, "PEND"),
    "angular_momentum_conserved": ("lp", "Proofs/General/Motion.lean", 982, "PEND"),
    "photon_momentum": ("lp", "Proofs/SR/LightInertia.lean", 48, "NOREV"),
    "free_path": ("lp", "Proofs/General/FieldEquations.lean", 1007, "REV10"),
    "light_path": ("lp", "Proofs/General/FieldEquations.lean", 1111, "REV10"),
    "light_signal_time": ("lp", "Proofs/General/FieldEquations.lean", 1844, "REV13"),
    "ray_frequency_from_crests": ("lp", "Proofs/General/FieldEquations.lean", 1924, "REV13"),
    "clockStep_from_conservation": ("lp", "Proofs/General/Clock.lean", 330, "REV10"),
    "clock_eq_exp_neg_fdr_integral_path": ("lp", "Proofs/AnyClock.lean", 138, "REV7"),
    "complete_amount": ("lp", "Proofs/General/Source.lean", 130, "REV9"),
    "odds_eq_share_of_physical_volume": ("lp", "Proofs/Odds/CurvedOdds.lean", 119, "NOREV"),
    "offset_eq": ("lp", "Proofs/Odds/CurvedOdds.lean", 306, "NOREV"),
    "delayed_force_changes_momentum": ("lp", "Proofs/HiddenStaticConstant/Damage.lean", 238, "NOREV"),
    "wholeTurn_pos_ge": ("pr", "collapse/collapse-from-observation/CollapseFromObservation/Admission.lean", 97, "NOREV"),
    "wave_exists_iff_wholeTurn": ("pr", "collapse/collapse-from-observation/CollapseFromObservation/TripsWholeTurn.lean", 219, "NOREV"),
    "pair_tests": ("pr", "internal-wave-speed/InternalWaveSpeed/SpeedFix.lean", 73, "NOREV"),
    "filtered_odds": ("loc", "CollapseFromObservation/OddsJoin.lean", 234, "LOCAL"),
    "filtered_mean": ("loc", "CollapseFromObservation/Momentum.lean", 161, "LOCAL"),
    "collapse_keeps_of_conservation": ("loc", "CollapseFromObservation/ConservationAxiom.lean", 90, "LOCAL"),
}


def link(name):
    repo, path, line, st = LEAN[name]
    base, _, _, _ = REPOS[repo]
    cls, words = STATUS[st]
    if base is None:
        return ('<code>%s</code> <span class="pill %s">%s</span> <span class="note">(%s)</span>'
                % (name, cls, words, "patterns root, " + path.split("/")[-1]))
    return ('<a class="ll" href="%s%s#L%d"><code>%s</code></a> <span class="pill %s">%s</span>'
            % (base, path, line, name, cls, words))


def ring(cx, cy, n, r0=40.0, amp=7.0, steps=144):
    """The path of a wave drawn once round a closed turn: radius r0 + amp*cos(n*theta), theta from 0 to
    a full turn, starting at the top. For a whole n the path closes on itself; for any other n its two
    ends do not meet (Figure 2; a drawing only)."""
    import math
    pts = []
    for k in range(steps + 1):
        th = 2 * math.pi * k / steps
        r = r0 + amp * math.cos(n * th)
        pts.append("%.1f %.1f" % (cx + r * math.sin(th), cy - r * math.cos(th)))
    return "M" + " L".join(pts)


def main():
    with open(SRC, encoding="utf-8") as fh:
        src = fh.read()
    src = re.sub(r"\{\{RING:([\d.]+),([\d.]+),([\d.]+)\}\}",
                 lambda m: ring(float(m.group(1)), float(m.group(2)), float(m.group(3))), src)
    used = []
    bad = []

    def rep(m):
        name = m.group(1)
        if name not in LEAN:
            bad.append(name)
            return m.group(0)
        if name not in used:
            used.append(name)
        return link(name)
    page = re.sub(r"\{\{L:([A-Za-z0-9_']+)\}\}", rep, src)
    if bad:
        print("UNKNOWN Lean names:", ", ".join(sorted(set(bad))))
        return 1
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    with open(LIST, "w", encoding="utf-8", newline="\n") as fh:
        for n in used:
            repo, path, line, st = LEAN[n]
            base = REPOS[repo][0]
            addr = (base + path + "#L%d" % line) if base else (
                "not public: the patterns root, collapse/collapse-from-observation/%s, line %d" % (path, line))
            fh.write("%s\t%s\t%s\n" % (n, STATUS[st][1], addr))
    print("built", os.path.basename(OUT), "with", len(used), "Lean names;", len(page), "characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
