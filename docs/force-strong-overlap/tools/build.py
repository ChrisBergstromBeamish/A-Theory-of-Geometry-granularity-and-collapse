# build.py: joins ..\parts\ into ..\force-strong-overlap.html.
# Adapted from GR-Dec 3\doc3\tools\build.py (Document 3's builder) for the index document
# force-strong-overlap (BUILD WAVE 1, 6 December 2026); doc3 is not changed. What it does:
#   1. reads the parts p00 ... p10 in their order;
#   2. fills {{BUILT}} with the local time of the build (the machine's clock, PST);
#   3. fills {{L:name}} with a link to the public Lean file at its release tag, after reading the
#      line in the local clone at that tag (git show TAG:PATH) and finding the declaration there;
#   4. fills {{F:name}} with a link to the index repository's working copy of a frozen statement
#      (TR\freeze_cores\...), after finding the declaration at the line;
#   5. marks the author's quoted words: The author (DATE): "WORDS" -> the words in <span class="aq">;
#   6. writes the page and ..\BUILD_LOG.txt.
# Fails (exit 1) when a link cannot be verified or a placeholder is left.
# Run: python -I -B -X utf8 build.py
import datetime
import html
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\force-strong-overlap
TR = os.path.dirname(os.path.dirname(ART))       # TR
PARTS = os.path.join(ART, "parts")
PAGE = os.path.join(ART, "force-strong-overlap.html")
LOG = os.path.join(ART, "BUILD_LOG.txt")

CLONES = {
    "G": (r"SITES\lean-proofs", "gr-site-v2.26.0",
          "general-relativity/", "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/gr-site-v2.26.0/general-relativity/"),
    "P": (r"SITES\particle-reconstruction-lean-proofs", "v1.2.0",
          "", "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"),
}
CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
LEAN = {
    "odds_eq_share_of_physical_volume": ("G", "Proofs/Odds/CurvedOdds.lean", 119),
    "odds_gt_flat_iff": ("G", "Proofs/Odds/CurvedOdds.lean", 198),
    "at_once_from_energy": ("G", "Proofs/General/AtOnce.lean", 484),
    "delayed_law_breaks_energy": ("G", "Proofs/General/AtOnce.lean", 595),
    "bridge_between_two_places": ("G", "Proofs/General/Scale.lean", 432),
    "complete_amount": ("G", "Proofs/General/Source.lean", 130),
    "fixed_amount_conserved_iff_fdr_zero": ("G", "Proofs/General/Circumstances.lean", 419),
    "eps_add": ("P", "Patterns/Finite/Algebra.lean", 240),
    "complete_cancellation": ("P", "quarks/Quarks/Up/Colour.lean", 1139),
    "free_separation_work": ("P", "quarks/Quarks/Up/Colour.lean", 438),
    "free_separation_closed": ("P", "quarks/Quarks/Up/Colour.lean", 1435),
    "electric_colour_joint_only": ("P", CFO + "DomainWaves.lean", 190),
    "colour_line_sign": ("P", CFO + "DomainWaves.lean", 176),
    "dSpace_imp_dJoint": ("P", CFO + "DomainReadings.lean", 68),
}
FROZEN = {
    "distinct_own": ("freeze_cores/Round3_ApartCore.lean", 91),
    "oneSupport_factor": ("freeze_cores/Round3_ApartCore.lean", 106),
    "not_candidate_of_one_supportW": ("freeze_cores/Round3_ApartCore.lean", 212),
}
# theorems proved in a checked draft whose text stands in a frozen file of the index repository (the file is
# frozen as a row of definitions; these theorems are proved in it and are not part of that row)
WORKING = {
    "share_centre_eq_whole_centre": ("docs/object-geometry/derive/FreezeGeoDefs.lean", 77),
    "overlap_factorizes": ("docs/object-geometry/derive/FreezeGeoDefs.lean", 134),
}
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure)\s+([^\s:({\[]+)")
OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def at_tag(key, path):
    clone, tag, prefix, _url = CLONES[key]
    r = subprocess.run(["git", "-C", clone, "show", "%s:%s%s" % (tag, prefix, path)],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        return None
    return r.stdout.replace("\r", "").split("\n")


def main():
    bad = 0
    names = sorted(f for f in os.listdir(PARTS) if re.match(r"p\d\d_.*\.html$", f))
    page = "".join(open(os.path.join(PARTS, f), encoding="utf-8").read() for f in names)
    say("parts:", ", ".join(names))
    built = datetime.datetime.now().strftime("%A %d %B %Y, %H:%M PST").replace(" 0", " ")
    page = page.replace("{{BUILT}}", built)
    say("built:", built)

    cache = {}

    def lean_link(m):
        nonlocal bad
        name = m.group(1)
        if name not in LEAN:
            say("FAIL no entry for {{L:%s}}" % name)
            bad += 1
            return m.group(0)
        key, path, line = LEAN[name]
        if (key, path) not in cache:
            cache[(key, path)] = at_tag(key, path)
        lines = cache[(key, path)]
        d = DECL.match(lines[line - 1]) if lines and 0 < line <= len(lines) else None
        if not d or d.group(2) != name:
            say("FAIL %s: line %d of %s at %s does not declare it" % (name, line, path, CLONES[key][1]))
            bad += 1
        url = CLONES[key][3] + path + "#L%d" % line
        return '<a class="ll" href="%s"><code>%s</code></a>' % (html.escape(url, quote=True), name)

    def frozen_link(m):
        nonlocal bad
        name = m.group(1)
        if name not in FROZEN:
            say("FAIL no entry for {{F:%s}}" % name)
            bad += 1
            return m.group(0)
        path, line = FROZEN[name]
        full = os.path.join(TR, path.replace("/", os.sep))
        lines = open(full, encoding="utf-8").read().replace("\r", "").split("\n") if os.path.isfile(full) else []
        d = DECL.match(lines[line - 1]) if 0 < line <= len(lines) else None
        if not d or d.group(2) != name:
            say("FAIL %s: line %d of %s does not declare it" % (name, line, path))
            bad += 1
        rel = "../../" + path
        return '<a class="lf" href="%s"><code>%s</code></a> (frozen, line %d)' % (rel, name, line)

    def working_link(m):
        nonlocal bad
        name = m.group(1)
        if name not in WORKING:
            say("FAIL no entry for {{W:%s}}" % name)
            bad += 1
            return m.group(0)
        path, line = WORKING[name]
        full = os.path.join(TR, path.replace("/", os.sep))
        lines = open(full, encoding="utf-8").read().replace("\r", "").split("\n") if os.path.isfile(full) else []
        d = DECL.match(lines[line - 1]) if 0 < line <= len(lines) else None
        if not d or d.group(2) != name:
            say("FAIL %s: line %d of %s does not declare it" % (name, line, path))
            bad += 1
        rel = "../../" + path
        return '<a class="lw" href="%s"><code>%s</code></a> (%s, line %d)' % (rel, name, path.split("/")[-1], line)

    page = re.sub(r"\{\{L:([A-Za-z0-9_']+)\}\}", lean_link, page)
    page = re.sub(r"\{\{F:([A-Za-z0-9_']+)\}\}", frozen_link, page)
    page = re.sub(r"\{\{W:([A-Za-z0-9_']+)\}\}", working_link, page)
    n_ll = page.count('class="ll"')
    n_lf = page.count('class="lf"')
    say("Lean links at release tags: %d; frozen statements linked: %d" % (n_ll, n_lf))

    # the author's quoted words
    page, n_aq = re.subn(r'(The author \([^)]*\):\s*)"([^"<>]+)"', r'\1"<span class="aq">\2</span>"', page)
    say("author's quotations marked: %d (plus those marked in the parts: %d)" % (n_aq, page.count('class="aq"') - n_aq))

    left = re.findall(r"\{\{[^}]*\}\}", page)
    if left:
        say("FAIL placeholders left:", ", ".join(sorted(set(left))))
        bad += 1
    with open(PAGE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    say("wrote", PAGE, "(%d bytes)" % len(page.encode("utf-8")))
    say("PROBLEMS", bad)
    with open(LOG, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
