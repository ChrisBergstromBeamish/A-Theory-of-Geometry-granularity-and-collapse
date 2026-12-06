"""FIX-DERIVE-APART, step 7: checks on the corrected DERIVE-APART.md (and on the hand-back and the
scratch Lean's comments, when given).

    python -I -B -X utf8 fix_apart_text_checks.py <DERIVE-APART.md> <archive A> <archive B>
        <PRINCIPLES_DRAFT_v0.6.md> <DeriveApart.lean> [<handback.md>]

What it checks:
  A. every new text of the 25 corrections appears exactly once in each section that is its place
     (fix notes, the lines that begin "> **[Fix", are left out of the count);
  B. no replaced text remains outside the fix notes and section 13 (the notes and section 13's list
     of narrowings say what was claimed);
  C. no listed word appears in our own sentences: code spans and the quotations verified in D are
     left out and reported apart; the same scan on the hand-back and on the Lean's comments;
  D. every quotation of the author matches its source file in the archive exactly (whitespace runs
     read as one space, nothing else changed), and every line that names "The author (" carries
     at least one quotation from this list; the three words of the alarm are each found in their
     own message, and "far enough apart" in no message of the author's own typing;
  E. NEAREST's quotation matches PRINCIPLES v0.6 exactly.
Exit code 1 if any check fails.
"""
import os
import re
import sys

NOTE = re.compile(r"^> \*\*\[Fix")


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def sections(text):
    """Map a label (head, 0.1 .. 0.8, 0, 1, 2, 3.1 .. 3.9, 4 .. 13) to its lines, notes left out."""
    out, label = {}, "head"
    for line in text.split("\n"):
        m2 = re.match(r"^## (\d+)\.", line)
        m3 = re.match(r"^### (\d+\.\d+)", line)
        if m2:
            label = m2.group(1)
        elif m3:
            label = m3.group(1)
        elif label.split(".")[0] == "0":
            m0 = re.match(r"^(\d)\. \*\*", line)
            if m0:
                label = "0." + m0.group(1)
            elif line.startswith("**Unreviewed laws") or line.startswith("**Gate (G8)"):
                label = "0"
        if NOTE.match(line):
            continue
        out.setdefault(label, []).append(line)
    return {k: "\n".join(v) for k, v in out.items()}


# A. (correction, section label, new text): each must appear exactly once in that section.
NEW = [
    (1, "0.8", "the session's \"far enough apart\" (msg_697, 27 November 2026, to which the author answered \"Correct.\"), and the author's own \"far enough away\" (msg_685, 27 November 2026) and \"sufficiently apart\" (msg_968, 1 December 2026)"),
    (1, "8", "**\"far enough apart\": the session's sentence, not the author's.**"),
    (1, "11", "\"far enough apart\" is the session's sentence of 27 November (msg_697), which he answered \"Correct.\"; his typed words are \"far enough away\" (msg_685, 27 November) and \"sufficiently apart\" (msg_968, 1 December)"),
    (2, "1", "(Both sentences are the session's; he quoted them and answered \"Correct.\" The archive's note: \"the first paragraph is mine (the reading of his lifetimes hint that I had marked as mine); \"Correct.\" confirms it.\")"),
    (3, "2", "c5 holds it (FREEZE-GEO-DEFS 3.1 item 8, 3.2; D1 closed by C4): the slot `density : Ext → Place n → ℝ`, read from each whole's own external block, so that on M3,1 dens_z(T, x) = G.density (z none T) x; which density (‖ψ‖², or the energy density of `momentum`'s centre of energy) is NOT FIXED; the block's content is `particle-standing-waves` 3.1's (queue P1)."),
    (3, "7", "c5 holds it (FREEZE-GEO-DEFS 3.1 item 8, 3.2; D1 closed by C4): the slot `density : Ext → Place n → ℝ`, read from each whole's own external block, so that on M3,1 dens_z(T, x) = G.density (z none T) x; which density (‖ψ‖², or the energy density of `momentum`'s centre of energy) is NOT FIXED; the block's content is `particle-standing-waves` 3.1's (queue P1)."),
    (3, "3.9", "`dens` is c5's slot read along each history, dens_z(T, x) = G.density (z none T) x (FREEZE-GEO-DEFS 3.1 item 8, 3.2;"),
    (3, "11", "`dens` is c5's slot `density` (FREEZE-GEO-DEFS 3.1 item 8), which density NOT FIXED"),
    (4, "head", "the comparison lies within own histories on M3,1 (WITHIN-OWN, read on wholes: the form that freezes)"),
    (4, "0.7", "The mathematics carries that the separation comparison lies within (iv) under each candidate the SPEC lists (WITHIN-OWN, read on wholes); whether it equals (iv), that every pair with its own history is apart, is not yet shown (3.9). What freezes now is WITHIN-OWN, with `apart` an argument; `ownBoundary dens succ` is the widest comparison that meets it (`ownBoundary_withinOwn`). `apart := OwnHistories dens` would add the converse; it takes the second reading of the alarm (section 8) and is listed with it."),
    (4, "3.9", "The mathematics carries that the separation comparison lies within (iv) under each candidate the SPEC lists (WITHIN-OWN, read on wholes); whether it equals (iv), that every pair with its own history is apart, is not yet shown."),
    (4, "3.9", "What freezes now is WITHIN-OWN, with `apart` an argument; `ownBoundary dens succ` is the widest comparison that meets it (`ownBoundary_withinOwn`). `apart := OwnHistories dens` would add the converse; it takes the second reading of the alarm (section 8) and is listed with it."),
    (4, "11", "What freezes now is WITHIN-OWN read on wholes (`WithinOwnW`), with `apart` an argument"),
    (4, "10", "Founded in part. WITHIN-OWN adds no condition, but equality with (iv) adds the converse, which is not yet shown. Answer after correction 4: the converse is not frozen as shown"),
    (5, "2", "(`CheckApart.WithinOwnW g test b dens`)"),
    (5, "3.3", "(`CheckApart.candidate_own_of_withinW`)"),
    (5, "3.9", "`def WithinOwnW (g : Granularity W) (test : DomainTest) (b : Boundary W F) (dens) : Prop := ∀ y y', Complete g test y → Complete g test y' → b.apart y y' → OwnHistories dens y y'`"),
    (5, "4", "WithinOwnW g test b dens → Candidate g test b z y → Candidate g test (ownBoundary dens b.successor) z y"),
    (6, "3.4", "(`CheckApart.one_only_of_apart_empty_on_wholes`: the comparison holding of no pair of complete wholes, which is what route 1 or 2 gives)"),
    (6, "3.4", "(`CheckApart.split_zero_of_apart_empty_on_wholes`), so by D-1"),
    (6, "3.1", "On wholes (`CheckApart.one_only_of_apart_empty_on_wholes`, `CheckApart.split_zero_of_apart_empty_on_wholes`)"),
    (7, "2", "| DENS-WAVE | each whole's density is not zero wherever its wave is not zero |"),
    (7, "3.4", "so, with DENS-WAVE, every whole's density nonzero there"),
    (7, "3.4", "so, with DENS-WAVE, every whole's density vanishes only there"),
    (8, "2", "the word: DEFINITION (COL-22); the identification of a registered decay (one registered parent, two or more registered daughters) with one outcome of two or more complete wholes: UNTRACED (as OC-41 labels its own identification)"),
    (8, "3.4", "So, on DECAY-READ's identification, (i) is not the comparison on either premise set"),
    (9, "2", "OBSERVED: OC-41 [AN14] (the free-neutron decay channel as measured; the PDG neutron mean-life and decay-constant nodes; evidence at DISK-L, the beam and trapped-neutron data OUTSIDE); the sentence \"a parent at rest decays into daughters that move apart\" is AUDIT_B B-4's, quoted in X-12 (NOT FIXED)"),
    (9, "2", "OBSERVED: OC-37 (π⁺p, eleven elastic dσ/dΩ files) and the NN row (OUTSIDE); used in DERIVE-FUSION-A1"),
    (10, "3.3", "Read in the theory's words: under each of the four candidates SPEC a2 lists"),
    (10, "0.2", "So, under each of the four candidates SPEC a2 lists, a family with two daughters on one support is never a candidate"),
    (11, "3.3", "**(iv) without (ii): class (β)** (every measure, factor and map into ℝⁿ); (α) is an instance."),
    (11, "3.3", "For every measure, factor u and map ψ into ℝⁿ, every density ρ₁, and every density ρ₂ on a support disjoint from ρ₁'s whose mapped places surround ρ₁'s centre (that centre in the interior of the convex hull of ψ over ρ₂'s support), some ρ₂h with h positive and bounded on ρ₂'s support has ρ₁'s centre: DISJ holds and DIST fails"),
    (11, "3.3", "every ρ with an amount not zero over which ψ is not almost everywhere constant, ρ′ = ρ(1 + εg) with ∫g uρ dν = 0 and ∫g uρψ dν ≠ 0 has its centre moved by exactly ε∫g uρψ dν / ∫uρ dν; choose ε so that this length is positive and below ℓ; the supports overlap"),
    (12, "3.3", "The classes are classes of densities; whether a density of these classes is the density of a complete whole is not shown (c5's density NOT FIXED; Granularity's test not applied to the partner)."),
    (12, "3.8", "whether a density of these classes is the density of a complete whole is not shown (c5's density NOT FIXED; Granularity's test not applied to the partner)."),
    (13, "3.3", "A fifth separation reading stands on file: a pairing at most η (AUDIT_B B-6, MIN-1's P4b; the grain's distinguishability at η). With the pairing of the wholes' complex profiles and the density ‖ψ‖², it does not imply (iv): for every profile R e^{iS} whose wave law also holds R e^{−iS}, the two have one density at every event and the normalised pairing |∫R² e^{−2iS}| / ∫R² < 1 wherever e^{2iS} is not constant on R's support (0 for windings ±m). With the overlap of nonnegative densities it implies (iv). So \"no family with two daughters on one support is a candidate\" holds under the four, not under this reading with the complex pairing."),
    (14, "3.5", "After the grain derivation's fix, the bound holds for every two configurations of one pattern, one moment included (DERIVE-GRAIN-PREMISE 4.3 step 3; `ms25_strict` has no successor hypothesis). Two daughters of one outcome are in general two different wholes, not two placements of one pattern, and the comparison does not ask them to be distinguishable at η. For daughters that are placements of one pattern and are distinguishable at η, it gives more than ℓ(P, η) in space at one moment, on A3, A4 and CB-INSIDE: a consequence of distinguishability, which no file asks of two daughters."),
    (14, "7", "CANDIDATE: a least distance between such daughters would follow if two complete daughters of one outcome were distinguishable at their class's η (not on file)"),
    (15, "0.4", "Granularity's floor (GRN-20, MS 26), strict, which no passing step reaches (PRINCIPLES v0.6: \"no passing step meets the floor\"; CHECK-DERIVE-TICK), and NEAREST's least passing step of each packet; no least passing step of O's class is defined on file."),
    (15, "3.5", "the least passing step of each packet; no least passing step of O's class is defined on file."),
    (15, "2", "no least passing step of O's class is defined on file; 3.5"),
    (16, "3.5", "NEAREST: \"Of all the next configurations Granularity allows, the collapse takes one at the least distance d = ‖x‖ + c|t|\" (PRINCIPLES v0.6 line 72)"),
    (17, "3.6", "The premise (IMPORT, comparison side; no printed line of Einstein's is quoted for it): one metric for every observer, so that the length of each given curve is one number for every observer and an energy density converts through the matter's own velocity; separations at a moment depend, there too, on the observer's motion (B2, \"special relativity at each place\") and its moments. BRIDGE (iii) is an observer in free motion against the platform at Q, along the relative motion, where general relativity also gives a factor: the bridge, not an extension."),
    (17, "3.6", "That two observers on platforms read one given curve's length differently is a computation by the integral of f · dr (Document 6, 3.3; THEORY_COMMON 2a), not done here; so this derivation does not place a stop of the one metric, and (iv), using no length, does not touch it."),
    (17, "3.6", "The premise its mathematics does bear on is the conversion of an energy density by the matter's own velocity (section 6 item 4): with it, one support can hold for one observer and fail for another (computed); on MOVING it holds for every observer (AP-2). The burden is on that premise."),
    (17, "6", "one metric for every observer**, so that the length of each given curve is one number for every observer and an energy density converts through the matter's own velocity"),
    (17, "0.5", "The premise of general relativity this mathematics bears on is the conversion of an energy density by the matter's own velocity (IMPORT, comparison side)"),
    (17, "9", "| one metric for every observer (the length of each given curve one number for every observer; no printed line of Einstein's quoted for it);"),
    (18, "3.6", "As written it cannot be made: the least step has no value on file (E_cap,O, η_max NOT FIXED; MS 26 a floor); under the ∃ readings every registered decay meets (iii) for every observer once its daughters are registered farther apart than ħC/E, so only a reading at the event's own moment could show a dependence, and no registration on file reads it; and two observers need two registrations or a conversion, which is the premise under test. To compute first: ℓ_O for a named class and the daughters' separation at the event in two observers' units. For section 6 item 4: the observation that decides MOVING, none named on file."),
    (18, "6", "*Decides:* the observation 3.6 named cannot be made as written (3.6); to compute first: ℓ_O for a named class and the daughters' separation at the event in two observers' units"),
    (19, "3.6", "So (iv) and (i) are one relation for every observer whose factor at every event of the two histories is a real number other than zero; c5 types f complex with no value imposed (C6); where the factor is zero or not real, AP-2 as typed does not apply, and what the relation is there is not yet understood."),
    (19, "0.5", "(i) and (iv) are the same relation for every observer whose factor at every event of the two histories is a real number other than zero"),
    (20, "3.6", "(the same for O and O′ where their factors and the volume factors of their rulers each differ by a number constant on the slice; otherwise read the statement with O′'s own normalised densities)"),
    (21, "3.8", "So, on REG-PLACE (the place a registration reads is the centre of the daughter's density at that moment; UNTRACED while c5's density is NOT FIXED), every registered decay meets (ii)^∃ and (iv); and (iii)^∃, on the floor's reading, for every registered decay whose daughters are registered farther apart than ħC/E (a reading of the registrations not done here). Without REG-PLACE a density map may give all wholes proportional densities; (iv) is then empty and 3.4's argument excludes it as it excludes (i) (`ownHistories_empty_of_const`, `own_one_only_of_const`)."),
    (21, "2", "| REG-PLACE | the place a registration reads is the centre of the daughter's density at that moment |"),
    (21, "3.4", "(iv) holds of some pair of complete wholes if and only if the density map does not give all complete wholes one density up to a positive factor"),
    (22, "2", "ONE-SUPPORT is read at every event. Unless `dens` is a fixed pointwise representative (for instance continuous), or ONE-SUPPORT is read almost everywhere for the measure of the calculation, (iv) holds of two densities that differ only on a set of measure zero (`own_but_ae_equal`). Which reading is not fixed."),
    (23, "3.3", "DISJ(y, y′) ⇒ OWN(y, y′), unless both densities are zero at every event (`CheckApart.disjoint_own_either`; the exception, `CheckApart.disjoint_not_own_of_both_zero`"),
    (23, "4", "((∃ e, dens y e ≠ 0) ∨ (∃ e, dens y′ e ≠ 0)) → DisjointSupports dens y y′ → OwnHistories dens y y′"),
    (24, "12", "`docs\\geometry-where-when-what\\reviews\\CHECK-DERIVE-APART.md` and `CHECK-DERIVE-APART_work\\`"),
    (25, "10", "One distance for every observer is not general relativity's premise; its premise is one metric, and (iv) uses no length; what this derivation bears on is the conversion of an energy density (correction 17"),
]

# B. Replaced texts (the checker's "Old" words and their kin): none may remain outside the fix notes.
OLD = [
    (1, "the author's \"far enough apart\""),
    (2, "(The second sentence is the session's, quoted as he quoted it.)"),
    (3, "It is the reading FREEZE-GEO-DEFS section 5 calls D1"),
    (3, "not held by c3 or c5"),
    (3, "`dens` stays an argument until"),
    (3, "the whole's reading on M³ + M¹ (D1;"),
    (4, "The mathematics and the observations carry the separation comparison as"),
    (4, "The freeze: `apart := OwnHistories dens`"),
    (4, "**The form carried.**"),
    (4, "own histories is the form carried"),
    (4, "`apart := (ownBoundary dens succ).apart`"),
    (4, "(iv) is the part every candidate shares; it adds no condition"),
    (5, "`def WithinOwn (b : Boundary W F) (dens) : Prop :="),
    (5, "for every comparison b with WITHIN-OWN(b),"),
    (6, "(`one_only_of_apart_empty`; no premise beyond the definitions)"),
    (6, "one whole always (`one_only_of_apart_empty`)"),
    (6, "it is `split_zero_of_apart_empty` with DISJ's emptiness"),
    (7, "every whole's density nonzero at every event of the observable universe"),
    (7, "every whole's density vanishes only on a set of events of measure zero at each moment"),
    (8, "DEFINITION (the theory's reading of a decay)"),
    (8, "DECAY-READ (DEFINITION) and DECAYS-OCCUR (OBSERVED)"),
    (9, "OBSERVATIONS OC-41 [AN14]; `object-collapse` X-12"),
    (9, "`collapse-fusion` DERIVE-FUSION-A1, 0.5 and section 6"),
    (9, "X-12: a parent at rest decays into daughters that move apart"),
    (10, "every candidate on file"),
    (10, "under every candidate,"),
    (10, "stable under every candidate"),
    (11, "four general counterexample classes"),
    (12, "every whole and its partner of 3.3's class (β)"),
    (12, "every whole has partners with their own histories"),
    (14, "they are two new configurations, and neither is the old one of the other"),
    (15, "Granularity's least step (GRN-20, MS 26; NEAREST)"),
    (15, "Granularity's least passing step for O's class"),
    (15, "what Granularity's least step is about"),
    (15, "never come the least step apart"),
    (16, "the collapse takes one at the least d ="),
    (17, "one distance between two places for every observer, the length of a curve read off one metric"),
    (17, "General relativity's one distance for every observer stops holding"),
    (17, "| one distance for every observer;"),
    (18, "whose separation lies near the least step, registered by observers whose rulers differ"),
    (18, "one outcome near the least step registered by observers whose rulers differ"),
    (19, "So (iv) and (i) are one relation for every observer. "),
    (20, "(the same for O and O′, since their factors differ by a constant)"),
    (21, "So every registered decay meets (ii)^∃ and (iv), and (iii)^∃ on the stated reading."),
    (23, "for every whole y whose density is not zero at some event (`disjoint_own`)"),
    (25, "That is its premise, labelled IMPORT; where it stops holding is said"),
]

# C. Listed words (the brief's hard limits).
LISTED = [
    r"\bcount(?:s|ed|ing)?\b", r"\bevent[ -]horizons?\b", r"\bhorizons?\b", r"\bframes? at rest\b",
    r"\bfar away\b", r"\brules?\b", r"\bmass(?:es)?\b", r"\bfields?\b", r"\bpull(?:s|ed|ing)?\b",
    r"\bfirst[ -]order\b", r"\blight[ -]cones?\b", r"\bfit(?:s|ted|ting)?\b", r"\btun(?:e|es|ed|ing)\b",
    r"\bprocess(?:es|ed|ing)?\b", r"\bstages?\b", r"\brecord(?:s|ed|ing)?\b", r"\bflux(?:es)?\b",
    r"\bweights?\b", r"\bparameters?\b", r"\bwrong\b", r"\bincorrect\b", r"\bdisproves?\b",
    r"\brefutes?\b", r"\bcontradict\w*\b",
]
CODE = re.compile(r"`[^`\n]*`")

# D. Every quotation of the author in the file (and the session's words quoted beside his), each
# with the archive file that holds it. (archive key, file prefix, quotation)
QUOTES = [
    ("A", "msg_685_", "This is almost certainly collapse happening on each internal space. At some point, the internal spaces will collapse far enough away to that they will become two particles."),
    ("A", "msg_685_", "Lifetimes: collapse with flavour transitions."),
    ("A", "msg_697_", "Collapses happen again and again; each has the same chance of landing the spaces far enough apart to make two particles. That alone would give the exponential decay law, with no extra rule."),
    ("A", "msg_697_", "Collapses happen again and again; each has the same chance of landing the spaces far enough apart to make two particles."),
    ("A", "msg_697_", "the first paragraph is mine (the reading of his lifetimes hint that I had marked as mine); \"Correct.\" confirms it."),
    ("A", "msg_697_", "Correct."),
    ("A", "msg_968_", "This is just a natural result of the collapse acting on each dimension independently (but because there are no valid solutions where it acts on independent internal dimensions, it looks like it acts on internal spaces) based on what granularity allows. Some of the probabilities for the collapse of the internl space put the internal spaces sufficiently apart so that the particle is separated."),
    ("A", "msg_968_", "Some of the probabilities for the collapse of the internl space put the internal spaces sufficiently apart"),
    ("A", "msg_76_", "Collapse has to happen on the internal dimensions as well as just m3,1. Here's why...  otherwise, there is no decay (because the center of mass everything in the particle moves together."),
    ("A", "msg_76_", "otherwise, there is no decay (because the center of mass everything in the particle moves together"),
    ("A", "msg_76_", "What we'll find is that there are very few admissible options for the internal dimensions moving in different directions and forming  new particle."),
    ("A", "msg_65_", "The center is in m3,1"),
    ("A", "msg_886_", "Every part of a particles standing wave runs on the same clock because they're all at the same location in m3,1"),
    ("B", "msg_1381_", "every particle has an overlap with every other particle within the causal boundary (this includes in the past and future). That's what makes them all connected - they literally are connected in m3,1."),
    ("B", "msg_1377_", "Objects further apart have less overlap."),
    ("A", "msg_28_", "If it isn't admissible, the particles bounce away."),
    ("A", "msg_28_", "If it isn't admissible, the particles bounce away"),
]
# The alarm's three words: (word, the message whose author's typed text must hold it, whose)
ALARM = [
    ("far enough away", "msg_685_", "the author's"),
    ("far enough apart", "msg_697_", "the session's"),
    ("sufficiently apart", "msg_968_", "the author's"),
]
NEAREST = "Of all the next configurations Granularity allows, the collapse takes one at the least distance d = ‖x‖ + c|t|"


def archive_files(folder):
    out = {}
    for name in sorted(os.listdir(folder)):
        p = os.path.join(folder, name)
        if os.path.isfile(p) and name.lower().endswith(".txt"):
            out[name] = open(p, encoding="utf-8", errors="strict").read()
    return out


def scan_words(label, text, exempt):
    """Return (hits in our own sentences, exempt hits)."""
    own, ex = [], []
    t = text
    for q in sorted(exempt, key=len, reverse=True):
        for m in re.finditer(re.escape(q), t):
            for pat in LISTED:
                for w in re.finditer(pat, m.group(0), re.I):
                    ex.append(("quotation", w.group(0)))
        t = t.replace(q, " ")
    for m in CODE.finditer(t):
        for pat in LISTED:
            for w in re.finditer(pat, m.group(0), re.I):
                ex.append(("code", w.group(0)))
    t = CODE.sub(" ", t)
    for pat in LISTED:
        for w in re.finditer(pat, t, re.I):
            ln = t.count("\n", 0, w.start()) + 1
            own.append((ln, w.group(0), t[max(0, w.start() - 50):w.end() + 50].replace("\n", " ")))
    return own, ex


def main():
    md, archA, archB, principles, lean = sys.argv[1:6]
    handback = sys.argv[6] if len(sys.argv) > 6 else None
    text = open(md, encoding="utf-8").read()
    secs = sections(text)
    body = "\n".join(v for k, v in secs.items() if k != "13")
    notes = [l for l in text.split("\n") if NOTE.match(l)]
    fails = 0

    print("A. New texts, each exactly once at its place")
    for corr, lab, new in NEW:
        n = secs.get(lab, "").count(new)
        ok = n == 1
        fails += not ok
        print("  %s  correction %2d  section %-4s  found %d" % ("PASS" if ok else "FAIL", corr, lab, n))
    done = sorted({c for c, _, _ in NEW})
    print("  corrections with a checked new text: %d of 25 %s" % (len(done), "" if len(done) == 25 else sorted(set(range(1, 26)) - set(done))))
    noted = sorted({int(x) for l in notes for x in re.findall(r"\d+", l.split("]")[0])})
    print("  corrections named in a fix note: %d of 25 %s" % (len(set(noted) & set(range(1, 26))), sorted(set(range(1, 26)) - set(noted)) or ""))
    fails += len(set(range(1, 26)) - set(noted)) > 0

    print("B. Replaced texts, none outside the fix notes and section 13")
    for corr, old in OLD:
        n = body.count(old)
        ok = n == 0
        fails += not ok
        print("  %s  correction %2d  %d outside the notes  %s" % ("PASS" if ok else "FAIL", corr, n, old[:70]))
        if not ok:
            for ln, line in enumerate(text.split("\n"), 1):
                if old in line and not NOTE.match(line):
                    print("    line %d" % ln)

    A = archive_files(archA)
    B = archive_files(archB)
    arch = {"A": A, "B": B}

    print("D. Quotations of the author, each against its archive file")
    for key, prefix, q in QUOTES:
        files = [n for n in arch[key] if n.startswith(prefix)]
        in_doc = norm(text).count(norm(q))
        in_src = [n for n in files if norm(q) in norm(arch[key][n])]
        # an elided quotation ("...  ") is read as written in the archive: the archive has the dots too
        ok = in_doc >= 1 and len(in_src) >= 1
        fails += not ok
        print("  %s  %s in the file %d time(s); in %s: %s  | %s" % ("PASS" if ok else "FAIL", prefix, in_doc, key, in_src[0] if in_src else "NOT FOUND", q[:60]))
    marked = [l for l in text.split("\n") if "The author (" in l and not NOTE.match(l)]
    unc = [l for l in marked if not any(norm(q) in norm(l) for _, _, q in QUOTES)]
    fails += len(unc)
    print("  lines naming \"The author (\": %d; without a checked quotation: %d" % (len(marked), len(unc)))
    for l in unc:
        print("    UNCHECKED: " + l[:140])
    print("  the alarm's words, by source:")
    for w, prefix, whose in ALARM:
        files = [n for n in A if n.startswith(prefix)]
        src = A[files[0]] if files else ""
        typed = src.split("\n---")[0]  # the archive's note follows a line of three dashes
        ok = w in typed
        fails += not ok
        print("    %s  \"%s\" in %s (%s words)" % ("PASS" if ok else "FAIL", w, files[0] if files else "?", whose))
    # "far enough apart" is the session's: in msg_697 it stands in the paragraph quoted before "Correct."
    s697 = A[[n for n in A if n.startswith("msg_697_")][0]]
    para, _, rest = s697.partition("\nCorrect.")
    ok = "far enough apart" in para and "far enough apart" not in rest.split("\n---")[0]
    fails += not ok
    print("    %s  \"far enough apart\" stands only in the session's paragraph of msg_697, above his \"Correct.\"" % ("PASS" if ok else "FAIL"))
    for w, _, _ in ALARM:
        hitsB = [n for n in B if w in B[n]]
        print("    INFO  \"%s\" in GR-Dec 3\\chris_words: %d file(s)" % (w, len(hitsB)))

    print("E. NEAREST against PRINCIPLES v0.6")
    ptext = open(principles, encoding="utf-8").read()
    ok = NEAREST in ptext and NEAREST in text
    fails += not ok
    print("  %s  line 72 word for word" % ("PASS" if ok else "FAIL"))
    ok = "The bound is strict: no passing step meets the floor" in ptext
    fails += not ok
    print("  %s  \"no passing step meets the floor\" (line 145)" % ("PASS" if ok else "FAIL"))

    print("C. Listed words, in our own sentences")
    exempt = [q for _, _, q in QUOTES] + [
        "Every object's wave is nonzero everywhere in the observable universe, so one collapse affects every particle, past, present and future, through overlap in M3,1",
    ]
    targets = [("DERIVE-APART.md", text)]
    if handback:
        targets.append(("hand-back", open(handback, encoding="utf-8").read()))
    ltext = open(lean, encoding="utf-8").read()
    comments = "\n".join(re.findall(r"/-.*?-/", ltext, re.S) + re.findall(r"--[^\n]*", ltext))
    targets.append(("DeriveApart.lean comments", comments))
    for name, t in targets:
        own, ex = scan_words(name, t, exempt)
        fails += len(own)
        print("  %s  %s: %d in our own sentences; exempt: %d (%s)" % (
            "PASS" if not own else "FAIL", name, len(own), len(ex),
            ", ".join(sorted({"%s '%s'" % e for e in ex})) or "none"))
        for ln, w, ctx in own:
            print("    line %d  '%s'  ...%s..." % (ln, w, ctx))

    print("RESULT: %s (%d failed)" % ("ALL PASS" if fails == 0 else "FAILURES", fails))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
