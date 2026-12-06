"""FIX-DERIVE-SHARE-M: file checks of the fixed DERIVE-SHARE-M.md (and of the hand-back, if present).

Confirms: (1) every new text of the 20 corrections stands, as many times as the places the check
names (once, except two texts the check puts at two places each); (2) no replaced text remains
(an old text that is the start of its own new text is looked for after the new texts are taken out);
(3) every correction has a note at its place; (4) every new text from the check is the checker's
words, found in CHECK-DERIVE-SHARE-M.md; (5) no word of the brief's list in our own sentences;
(6) every quotation exact at its source; (7) the Lean: names, signatures quoted, the build, the
compile log. Run: python -I -B -X utf8 verify_fix.py
"""
import hashlib
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
TR = pathlib.Path(r"TR")
DOCP = HERE.parent / "DERIVE-SHARE-M.md"
DOC = DOCP.read_text(encoding="utf-8")
BEFORE = (HERE.parent / "DERIVE-SHARE-M.md.before_fix").read_text(encoding="utf-8")
CHECK = (TR / "docs/collapse-minimum-step/reviews/CHECK-DERIVE-SHARE-M.md").read_text(encoding="utf-8")
HANDBACK = TR / "reviews/FIX-DERIVE-SHARE-M_HANDBACK.md"
ARC = pathlib.Path(r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12")
AX = pathlib.Path(r"LEAN\patterns\reports\unified\axioms_premises")
G = pathlib.Path(r"LEAN\gemini\Proofs")
ML = pathlib.Path(r"LEAN\patterns\.lake\packages\mathlib\Mathlib")
LEAN = HERE / "ShareM.lean"
LOG = HERE / "ShareM_fix_compile.log"
FIXCOPY = pathlib.Path(r"LEAN\patterns_codex2\fix_share_m\ShareM_fix.lean")
CHKLEAN = pathlib.Path(r"LEAN\patterns_codex2\check_share_m\CheckShareM.lean")

ok_all = True


def report(ok, label):
    global ok_all
    ok_all = ok_all and ok
    print(("OK      " if ok else "FAILED  ") + label)


assert hashlib.sha256((HERE.parent / "DERIVE-SHARE-M.md.before_fix").read_bytes()).hexdigest() == \
    "abd4e1e4169dc8793e0b44b8a125992094d30dc66a96d00e13ac490d424bb03b"

# ---------------------------------------------------------------------------------------------
# (1) to (4): the corrections. Each entry: (number, kind, old or anchor, new, expected number of places).
# kind "replace": new stands at that number of places; old stands nowhere once every new text is taken out.
# kind "insert": anchor followed by new stands once (the anchor is kept, as the check says "add").
# kind "add": new stands at that number of places (a row or a line the check adds; no old text).
# ---------------------------------------------------------------------------------------------
C = []
C.append((1, "replace", "**, exactly (γ cancels).",
          "**, exactly (γ cancels). The identity is the Lean (`share_split_identity`); the quotient is one division by the reader's frequency, in Lean as `share_quotient_form` (CHECK-DERIVE-SHARE-M, C1).", 1))
C.append((2, "replace", "So CB-INSIDE with ω_j > 0 is exactly the class on which a′_j is defined for every reader.",
          "So CB-INSIDE with ω_j > 0 is exactly the class on which a′_j is defined for every reader (the converse by hand: a mode beyond is read at frequency zero by the reader along k_j at β = ω_j/(C‖k_j‖), and a mode with k_j = 0, ω_j = 0 by every reader).", 1))
C.append((3, "replace", "**R5 (SM-2, the whole; the hint's mathematics; in Lean).**",
          "**R5 (SM-2, the whole, where the hint points; the constant is (L)'s, the same in every reader's units; in Lean).**", 1))
C.append((3, "replace", "automatic under MOM-SPLIT",
          "automatic under MOM-SPLIT when ∫‖p_j‖/ω_j dμ is finite, as for every packet of finitely many modes", 2))
C.append((4, "add", None,
          "INDEX | Every reader at the place reads the packet over the same mode index and mode measure μ (as `pairing_boost`'s P, P′ : Packet μ); a mode's action |b_j|² is a density with respect to μ | DEFINITION (as SO) | R3 to R9", 1))
C.append((4, "add", None,
          "INTEG | ∫‖p_j − a_jk_j‖/ω_j dμ finite (every finite packet) | HYPOTHESIS (mathematics) | R6 (the vector measure M), REG-A under MOM-SPLIT", 1))
C.append((4, "add", None,
          "POS | P3 per mode in every reader's units: every reader reads each mode at an energy that is not negative; under MOM-SPLIT exactly ‖p_j‖ ≤ E_j/C (`every_reader_nonneg_iff_inside` on (p_j, E_j/C)) | as P3 | CB-INSIDE (section 12), SM-3b's class, the boundary result", 1))
C.append((5, "replace", "Under MOM-SPLIT, for every packet with every ω_j > 0 and CB-INSIDE, by 4.2 item 1:",
          "Under MOM-SPLIT, for every packet with every ω_j > 0, CB-INSIDE and ∫‖d_j‖/ω_j dμ finite (INTEG), read over the same mode index and measure by every reader (INDEX), by 4.2 item 1:", 1))
C.append((5, "replace", "Under MOM-SPLIT, for every packet with ω_j > 0 and CB-INSIDE:",
          "Under MOM-SPLIT, for every packet with ω_j > 0, CB-INSIDE, INTEG and INDEX:", 1))
C.append((6, "replace", "(any positive ω(V), k(V) = ωV/C², any action density with ∫a = nħ)",
          "(any positive ω(V), k(V) = ωV/C², any action density with ∫a = nħ and ‖a(V)V + C²D(V)‖ ≤ C·a(V) at every V, for instance a(V) ≥ C²‖D(V)‖/(C − ‖V‖), every ψ scaled to meet it: without that bound some reader reads some mode at a negative action, which no packet carries; CHECK-DERIVE-SHARE-M K6e, K6f)", 1))
C.append((6, "replace", "every divergence-free departure keeps every whole",
          "every divergence-free departure supported inside the open ball, with the action bound of 4.4, keeps every whole", 1))
C.append((7, "replace", "(check S13: the integrand is the divergence of Φ_v·D,",
          "(check S13: the integrand is C² times the divergence of Φ_v·D,", 1))
C.append((8, "insert", "Modes sharing a read velocity: only their sum is fixed (check S12: opposite departures keep the whole exactly).",
          " Modes on the causal boundary sharing a read velocity: each departure is zero. POS gives 2a_j⟨k_j, d_j⟩ + ‖d_j‖² ≤ 0, so their departures all point inward and add to zero only when each is zero (CHECK-DERIVE-SHARE-M C3 `boundary_group_db` with C6 `whole_kept_per_read_velocity`). For every mode measure almost every boundary mode carries DB (by hand: div M = 0 leaves M no component normal to the sphere ‖V‖ = C, and that component is ≤ 0 at every boundary mode, zero only where D_j = 0).", 1))
C.append((8, "insert", "**every mode whose read velocity no other mode shares carries DB and SHARE-M**;",
          " every mode on the causal boundary carries DB and SHARE-M, whether or not it shares its read velocity (POS);", 1))
C.append((8, "replace", "SR-L26 with SR-L25 is the instance along the motion.",
          "SR-L26 with SR-L25 is the instance along the motion; for every boundary mode of a complete packet DB is derived, with no premise on light (R6).", 1))
C.append((9, "replace", "MODE-REST follows from L-4 (reversing the axes) when that observer's momentum of the mode is fixed by its reading of the mode alone (MODE-LOCAL, UNTRACED).",
          "MODE-REST follows from (L) applied to that observer with its distance axes reversed (L-4's text in SECONDARY_AXIOMS v0.6 is the even and odd form of the change's coefficients under v ↦ −v, which this step does not use) when that observer's momentum of the mode is fixed by its reading of the mode alone (MODE-LOCAL, UNTRACED).", 1))
C.append((9, "replace", "MODE-REST from L-4: the rest reader and the rest reader with its distance axes reversed read the mode alike",
          "MODE-REST from (L) on the rest reader with its distance axes reversed: the two read the mode alike", 1))
C.append((9, "insert", "[by hand, on MODE-LOCAL]",
          " An observation on file bears on MODE-LOCAL's second clause: parity in beta decay (`ATTRIBUTES_BY_SPACE_v0.1.md` line 54, item 13, spin with flavour). Read with the axes reversed a spin is unchanged and a momentum is reversed, so for a mode whose attributes name a direction of M³ this step does not go through; whether they do is not defined (the angle between two spaces is not yet defined).", 1))
C.append((9, "replace", "MODE-REST from L-4 (R7)", "MODE-REST from (L) on a reader with reversed axes (R7)", 2))
C.append((10, "replace", "for almost every mode of every complete packet in one distance coordinate whose modes have pairwise different read velocities (SM-2 with SM-3, on AXW, (L), EXIST-ALL, MOM-SPLIT), and for every strictly inside mode on MODE-REST.",
          "for almost every mode of every complete packet in one distance coordinate whose modes have pairwise different read velocities (that class meets `hdb`, which asks every mode, only after the null set of modes off DB is taken out of the packet; an almost-everywhere form of `hdb` is not in Lean), for every mode on the causal boundary of every complete packet of finitely many modes (SM-2 with SM-3, on AXW, K-X.7, CAL, (L), EXIST-ALL, MOM-SPLIT, INDEX, INTEG, POS), and for every strictly inside mode on MODE-REST.", 1))
C.append((11, "replace", "becomes: the whole action of every complete packet is one number for every reader at the place (SM-2, with no premise on light and none on momentum), and each mode's action exactly on DB (SM-1). Stronger, and independent of SR-L26's readings (O-LIGHT, L4).",
          "becomes: ħ is one number for every reader at the place by (L)'s \"with the same constants\" (AXIOM of the core); the whole action of every complete packet is one number for every reader at the place (SM-2, on AXW, K-X.7, CAL, (L), EXIST-ALL and REG-A: no premise on light, and none on momentum when REG-A stands in place of MOM-SPLIT); each mode's action exactly on DB (SM-1). Independent of SR-L26's readings (O-LIGHT, L4); stronger for the whole; for ħ itself the basis moves from SR-L26 with SR-L25 to an axiom.", 1))
C.append((12, "replace", "for the readers moving across the wave vectors of a P∥ packet, SHARE-M needs only that each mode's momentum lies along the packet's line of wave vectors (section 5 item 7)",
          "for the reader moving along e (⟨e, k_j⟩ = 0 for every mode), SHARE-M holds exactly when ⟨e, p_j⟩ = 0 for every mode; for every reader moving across the packet's line, exactly when each mode's momentum lies along that line (section 5 item 7)", 1))
C.append((12, "replace", "SHARE-M needs only that each mode's momentum lies along that line (check S10)",
          "SHARE-M holds exactly when each mode's momentum lies along that line, and for one such reader moving along e exactly when ⟨e, p_j⟩ = 0 (check S10)", 1))
C.append((13, "replace", "(a) The constant, and the whole number of every complete packet, are the same for every reader at a place: derived (SM-2: AXW with (L) and continuity), not assumed for each quantum.",
          "(a) The constant is the same for every reader at a place by (L)'s clause \"with the same constants\" (an AXIOM of the core, as it is special relativity's) and on every platform clock (R2, DERIVED); the whole number of every complete packet is then the same for every reader at the place: derived (SM-2: AXW in every reader's units with (L), EXIST-ALL, K-X.7, CAL and continuity), not assumed for each quantum.", 1))
C.append((13, "replace", "Here it separates into two: the constant and the whole number of every complete packet are the same for every reader (R2, R5),",
          "Here it separates into two: the constant is the same for every reader at a place by (L) (AXIOM) and on every platform clock (R2, DERIVED), and the whole number of every complete packet is the same for every reader at the place (R5, DERIVED);", 1))
C.append((14, "replace", "*Special relativity:* the laws and their constants are the same in every frame in uniform relative motion, and for each quantum E = ħω and p = ħk hold in every such frame:",
          "*Special relativity with the quantum relations:* the laws and their constants are the same in every frame in uniform relative motion (special relativity), and for each quantum E = ħω (Planck, Einstein) and p = ħk (de Broglie) hold in every such frame, carried from the premise that energy and momentum are the generators of translations in time and in space with one constant ħ (classically, the conserved quantities of a translation-invariant action, which give each plane-wave mode the momentum (E/ω)k; named from memory, IMPORT):", 1))
C.append((14, "replace", "For the modes outside the derived classes, the burden is on the clause, which assigns them DB with no derivation.",
          "For the modes outside the derived classes, the burden is on the premise that carries the clause in established physics, energy and momentum as the generators of translations with one ħ (or a translation-invariant action); none of the three objects carries such a generator or such an action here.", 1))
C.append((15, "replace", "*What would decide:* for a packet complete only as a whole, two observers in relative motion at a place each register an indexed mode's energy and frequency: the clause requires one factor mode by mode; the mathematics here allows, on SM-3's class, factors that differ mode by mode with departures of zero divergence. No such observation is on file.",
          "*What would decide:* one reading suffices, since DB in one reading is DB in every reading at the place (`db_preserved`) and DB is SHARE-M for every reader (SM-1 (iii)): an observer registers, for an indexed mode, its momentum, wave vector, energy and frequency, and tests p_j = (E_j/ω_j)k_j; on SM-3's class, the packet's whole momentum against ∫a_jk_j dμ, which differ by ∫ω_jD_j dμ, not zero wherever the frequency varies across the departure's support. Observations of this kind exist for packets of one quantum (named from memory, not read at their sources): the de Broglie wavelength of electrons of known momentum (Davisson and Germer, 1927; G. P. Thomson, 1927), and for light the momentum of one quantum in Compton scattering (1923) and the radiation pressure of a beam (Nichols and Hull, 1903). None is on file; for SM-3's class no observation is named.", 1))
C.append((16, "replace", "In our sentences his frame is an observer, on a platform or in uniform motion at a place, and Planck's constant is the unit s = ħ of the standing-wave axiom (AN-1).",
          "In his setup the frames are \"the photon's frame, meaning observer B at the photon's position, updated continuously\" and \"the far observer's frame\" (the archive's header: question 2 was the two frames): observers at different places along the photon's path, whose case is R2 and R8's chains. Reading \"every frame\" also for observers in relative motion at one place is this derivation's choice of where to look, not his setup. Planck's constant is the unit s = ħ of the standing-wave axiom (AN-1).", 1))
C.append((17, "replace", "Told: your hint \"Planck's constant stays the same in every frame\" (msg_139) is what the mathematics gives for the whole: with the standing-wave axiom's whole numbers in every observer's units, a whole number cannot change as the observer's speed changes continuously, so every observer at a place reads the same action for every complete packet.",
          "Told: in the setup of your hint (msg_139: observer B at the photon's position and the far observer, at different places), every mode's action is the same number for observers on platforms (derived: A3.2 with the clock step). For observers in relative motion at one place, with Planck's constant the same in every observer's units (an axiom of the core, (L)), the whole action of every complete packet is the same for every observer: a whole number cannot change as the observer's speed changes continuously.", 1))
C.append((17, "replace", "that is derived for every mode of a complete packet of finitely many modes that move at pairwise different read velocities,",
          "that is derived for every mode of a complete packet of finitely many modes that move at pairwise different read velocities, and for every mode of light (on the causal boundary) of every complete packet,", 1))
C.append((18, "replace", "(NEW, GENERAL: every mode measure; by hand with checks S11 to S14; Lean to write, pure mathematics, For Codex)",
          r"(NEW, GENERAL: every mode measure; by hand with checks S11 to S14; SM-3a proved in the check's scratch, `whole_kept_per_read_velocity` with `partial_fractions_zero` and `partial_fractions_grouped` (`LEAN\patterns_codex2\check_share_m\CheckShareM.lean`), to be carried into the library by the Lean writer; SM-3b to write, with the action bound of 4.4)", 1))
C.append((18, "add", None, "`share_quotient_form` (C1)", 1))
C.append((18, "add", None, "`boundary_group_db` (C3)", 1))
C.append((18, "replace", "SM-3a, SM-3b to state.", "SM-3a from the check's statement; SM-3b to state with the action bound.", 1))
C.append((19, "replace", "(ρ_ω, ω_j ≠ 0)",
          "(ρ_ω, ω_j ≠ 0; the substitution into `planck_fixes_scale` also needs ρ_E ≠ 0, its `hD`, and at ρ_E = 0 the statement holds at once)", 1))
C.append((20, "replace", "For a mode on the causal boundary, whether its momentum is E_j/C along its motion (on file only as SR-L26's reading).",
          "For a mode on the causal boundary of a packet that is not complete, whether its momentum is E_j/C along its motion (on file only as SR-L26's reading); for every boundary mode of a complete packet it is derived (R6, correction 8 of the check).", 1))
C.append((20, "replace", "(shared read velocities; a continuous mode measure with more than one distance coordinate)",
          "(strictly inside modes that share a read velocity; a continuous mode measure with more than one distance coordinate, departures supported inside the open ball)", 1))

stripped = DOC
for _, kind, old, new, _ in C:
    if kind != "insert":
        stripped = stripped.replace(new, "")
for _, kind, old, new, _ in C:
    if kind == "insert":
        stripped = stripped.replace(old + new, "")

print("== (1) to (4): the 20 corrections ==")
for n, kind, old, new, cnt in C:
    if kind == "insert":
        k = DOC.count(old + new)
        report(k == 1, f"correction {n} (add after the kept text): found {k}x: {new.strip()[:60]}")
    else:
        k = DOC.count(new)
        report(k == cnt, f"correction {n} new text: found {k}x (expected {cnt}): {new[:60]}")
    if kind == "replace":
        if not new.startswith(old) or True:
            r = stripped.count(old)
            report(r == 0, f"correction {n} old text remaining: {r}x: {old[:60]}")
        report(old in BEFORE, f"correction {n} old text was in the text before the fix")
    if kind == "insert":
        report(old in BEFORE, f"correction {n} kept text was in the text before the fix")
    words = new.strip()
    report(words in CHECK or words.rstrip(";").rstrip(".") in CHECK,
           f"correction {n}: the checker's words (found in CHECK-DERIVE-SHARE-M.md)")
report("Strengthened, told:" in DOC and "Every mode on the causal boundary of every complete packet carries DB and SHARE-M, with no premise on light" in DOC,
       "correction 8 (d): section 11's 'Strengthened, told' gains the boundary line")
for n in range(1, 21):
    k = len(re.findall(r"\*\(?Fix " + str(n) + r"\b", DOC)) + len(re.findall(r"Fix " + str(n) + r"\b", DOC))
    report(k >= 1, f"correction {n}: a note at its place ({k} mention(s) of 'Fix {n}')")
report(DOC.count("with no derivation") == 0, "the straw figure 'with no derivation' removed")
occ = [m.start() for m in re.finditer(r"hint's mathematics", DOC)]
report(len(occ) == 3 and all("claimed" in DOC[max(0, i - 120): i] for i in occ),
       "'the hint's mathematics' stands only inside the three notes that say what was claimed")

# ---------------------------------------------------------------------------------------------
print("== the check's lists carried in word for word ==")
sec6 = CHECK.split("## 6. Objections, each with the place that answers it")[1].split("**Searches**")[0]
items6 = re.findall(r"^\d+\. (.+)$", sec6, flags=re.M)
report(len(items6) == 12, f"the check's section 6 has 12 objections ({len(items6)})")
for i, it in enumerate(items6):
    report(f"{17 + i}. {it}" in DOC, f"objection {17 + i} carried word for word: {it[:50]}")
sec7 = CHECK.split("## 7. What is not yet understood (exact)")[1].split("## 8. For the author")[0]
items7 = re.findall(r"^\d+\. (.+)$", sec7, flags=re.M)
report(len(items7) == 3, f"the check's section 7 has 3 items ({len(items7)})")
for i, it in enumerate(items7):
    report(f"{1 + i}. {it}" in DOC, f"not yet understood, item {1 + i} carried word for word: {it[:50]}")

# ---------------------------------------------------------------------------------------------
print("== (5) the brief's words ==")
WORDS = [r"\bcount(s|ed|ing)?\b", r"\bevent horizons?\b", r"\bhorizons?\b", r"\bframes? at rest\b", r"\bfar away\b",
         r"\brules?\b", r"\bmass(es|ive)?\b", r"\bfields?\b", r"\bpull(s|ed|ing)?\b", r"\bfirst order\b",
         r"\blight[ -]cones?\b", r"\bfit(s|ted|ting)?\b", r"\btun(e|es|ed|ing)\b", r"\bprocess(es|ed|ing)?\b",
         r"\bstages?\b", r"\brecord(s|ed|ing)?\b", r"\bflux(es)?\b", r"\bweights?\b", r"\bweighted\b",
         r"\bparameters?\b", r"\bwrong\b", r"\bincorrect\b", r"\bdisproves?\b", r"\brefutes?\b",
         r"\bcontradicts?\b", r"\bcontradiction\b"]


def own_sentences(text):
    out = []
    for line in text.splitlines():
        if line.startswith("> "):
            continue  # the author's block quotation
        line = re.sub(r"`[^`]*`", "", line)  # code and file names
        out.append(line)
    return "\n".join(out)


def word_hits(text):
    hits = []
    for wd in WORDS:
        for mt in re.finditer(wd, text, flags=re.IGNORECASE):
            hits.append((wd, text[max(0, mt.start() - 40): mt.end() + 40].replace("\n", " ")))
    return hits


h = word_hits(own_sentences(DOC))
report(not h, f"DERIVE-SHARE-M.md: the brief's words in our own sentences: {len(h)}")
for x in h:
    print("   ", x)
# The author's quoted words (his, not ours): the block quotation, shown apart.
hq = word_hits("\n".join(l for l in DOC.splitlines() if l.startswith("> ")))
print(f"        (in the author's block quotation, his words, shown apart: {len(hq)})")
lean_text = LEAN.read_text(encoding="utf-8")
docstrings = re.findall(r"Fixed after CHECK-DERIVE-SHARE-M.*?-/", lean_text, flags=re.S) + \
    re.findall(r"/-! # CHECK-DERIVE-SHARE-M: the checker's statements, carried in.*?-/", lean_text, flags=re.S)
report(len(docstrings) == 2, "the fix's two Lean docstrings found")
h = word_hits(own_sentences("\n".join(docstrings)))
report(not h, f"the fix's Lean docstrings: the brief's words: {len(h)}")
if HANDBACK.exists():
    HB = HANDBACK.read_text(encoding="utf-8")
    h = word_hits(own_sentences(HB))
    report(not h, f"FIX-DERIVE-SHARE-M_HANDBACK.md: the brief's words in our own sentences: {len(h)}")
    for x in h:
        print("   ", x)
    sec8 = CHECK.split("## 8. For the author")[1].split("## 9. Files")[0].strip()
    report(sec8 in HB, "hand-back: the check's sentence for the author, word for word")
    report("generators of translations" in HB and "none is on file" in HB,
           "hand-back: one sentence on the physics item 8 correction")
else:
    print("        (hand-back not yet written)")

# ---------------------------------------------------------------------------------------------
print("== (6) quotations exact at their sources ==")


def found(label, text, path, doc=DOC):
    src = pathlib.Path(path).read_text(encoding="utf-8")
    norm = lambda t: re.sub(r"\s+", " ", t)
    ok = (text in src or norm(text) in norm(src)) and text in doc
    report(ok, f"{label}: {text[:80]}")


m139 = ARC / "msg_139_2026-11-17_answers_option_a_photon_frame_far_observer_ruler_granularity.txt"
lines = m139.read_text(encoding="utf-8").splitlines()
block = [l[2:] for l in DOC.splitlines() if l.startswith("> ")]
report(len(lines) == 9 and lines[1] == "" and block == lines[2:9],
       "msg_139 in full: the block quotation is lines 3 to 9 of the archive file, character for character (line 1 the header, line 2 empty)")
for q in ["It's what the math says", "Planck's constant stays the same in every frame",
          "the photon's frame, meaning observer B at the photon's position, updated continuously",
          "the far observer's frame"]:
    found("msg_139 (part)", q, m139)
m137 = ARC / "msg_137_2026-11-17_please_do_it_gc1_infinite_redshift_planck_cosmology_fdr_matches_gr_charge_reduces_to_gr.txt"
found("msg_137", "We'll show that planks constant is constant in this frame of reference, but get's more and more granular compared to someone else's frame of reference which is constant throughout the thought experiment.", m137)
found("msg_137 (part)", "constant in this frame of reference, but get's more and more granular compared to someone else's frame", m137)
found("msg_1228", "We already showed this, it's just f dot dr.", next(ARC.glob("msg_1228_*")))
found("SPEC a8", "(T1; Claude: special relativity at a place): whether each mode carries the same action |b_j|² for observers in relative motion at a place, for a general mode; on file SR-L26 for light along the motion and the platforms' case. It may stop, and says where.", TR / "docs/collapse-minimum-step/SPEC.md")
found("SPEC F.1", "the moving observer's own least step of the same packet on SHARE-M (UNTRACED) only", TR / "docs/collapse-minimum-step/SPEC.md")
SO = TR / "docs/object-granularity/derive/DERIVE-STEP-OBS.md"
found("STEP-OBS 9.1", "whether each mode of a packet carries the same action |b_j|² for observers in relative motion at a place. It holds exactly when each mode's energy and frequency change by the same factor under the change of observer", SO)
found("CHECK 11.1 (as quoted in STEP-OBS)", "it holds when, for every mode, the moving observer's reading of the mode's energy changes by the same factor as its frequency, γ(1 − βC⟨n, k_j⟩/ω_j).", SO)
found("STEP-OBS A3", "In relative motion it is one number exactly when SR-L26's scale is 1", SO)
found("STEP-OBS 5.4", "On SHARE-M that reader reads the packet's energy γE", SO)
found("STEP-OBS 4.5", "in motion, SR-L26's scale or SHARE-M", SO)
SEC = AX / "SECONDARY_AXIOMS_v0.6.md"
found("(L)", "The laws read in each frame have the same form, with the same constants", SEC)
found("(L)'s clause", "with the same constants", SEC)
found("GR's A2", "in a small freely falling laboratory special relativity holds", SEC)
found("L-4's row", "reversing the axes", SEC)
SR = G / "SR/FromConservation.lean"
found("SR-L26", "one constant in both frames exactly when `lam = 1`", SR)
found("A-2", "in each, the premises hold in the same form, with the same constants and the same body functions", SR)
found("L4", "with one constant in every frame", pathlib.Path(r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\sr_from_conservation\DERIVE_SR1.md"))
OG = AX / "OBJECT_GRANULARITY_v0.1.md"
found("GRN-26 clause", "a moving boosted energy is not the local phase rate times Q", OG)
found("GRN-26 relation", "H_t/ω_t = Q", OG)
found("SpeedFix", "the centre equations of inertia §M (2), H = sΩ, P = sk, E = sw", pathlib.Path(r"LEAN\patterns\internal-wave-speed\InternalWaveSpeed\SpeedFix.lean"))
attr = (AX / "ATTRIBUTES_BY_SPACE_v0.1.md").read_text(encoding="utf-8").splitlines()
report("13 parity violation in beta decay (spin; flavour)" in attr[53],
       "ATTRIBUTES_BY_SPACE_v0.1.md line 54: item 13, parity violation in beta decay (spin; flavour)")
dt = (ML / "MeasureTheory/Integral/DivergenceTheorem.lean").read_text(encoding="utf-8").splitlines()
bt = (ML / "Analysis/BoxIntegral/DivergenceTheorem.lean").read_text(encoding="utf-8").splitlines()
report(dt[266].startswith("theorem integral_divergence_of_hasFDerivAt_off_countable "), "Mathlib DivergenceTheorem.lean:267")
report(dt[313].startswith("theorem integral_divergence_of_hasFDerivAt_off_countable_of_equiv"), "Mathlib DivergenceTheorem.lean:314 (_of_equiv)")
report(dt[550].startswith("theorem integral2_divergence_prod_of_hasFDerivAt "), "Mathlib DivergenceTheorem.lean:551")
report(bt[261].startswith("theorem hasIntegral_GP_divergence_of_forall_hasDerivWithinAt"), "Mathlib BoxIntegral DivergenceTheorem.lean:262")
alldiv = []
for p in ML.rglob("*.lean"):
    for line in p.read_text(encoding="utf-8").splitlines():
        m = re.search(r"\b(theorem|lemma) (\S*[Dd]ivergence\S*)", line)
        if m:
            alldiv.append((p.relative_to(ML).as_posix(), m.group(2)))
files = sorted({f for f, _ in alldiv})
report(files == ["Analysis/BoxIntegral/DivergenceTheorem.lean", "MeasureTheory/Integral/DivergenceTheorem.lean"],
       f"every divergence theorem of Mathlib is in the two box files ({len(alldiv)} lines naming one; files: {files})")

# ---------------------------------------------------------------------------------------------
print("== (7) the Lean ==")
norm = lambda t: re.sub(r"\s+", " ", t)
for name in ["share_quotient_form", "boundary_group_db", "partial_fractions_zero", "partial_fractions_grouped",
             "ker_inner_ne_top", "whole_kept_per_read_velocity", "c2_least_step_motion_on_db_nonempty",
             "c7_db_iff_rest_hyp", "c7_whole_hyp", "p41_pass"]:
    report(re.search(r"theorem " + name + r"\b", lean_text) is not None, f"Lean: theorem {name} in ShareM.lean")
for name in ["P41", "boosted41"]:
    report(re.search(r"def " + name + r"\b", lean_text) is not None or re.search(r"abbrev " + name + r"\b", lean_text) is not None,
           f"Lean: definition {name} in ShareM.lean")
for sig in ["bu n γ β p e / bu n γ β k w - a = -⟪(β * C) • n, p - a • k⟫ / (C * w - ⟪(β * C) • n, k⟫)",
            "‖a j • (w j • U) + w j • D j‖ ≤ a j * w j",
            "(hC : 0 < C) (D V : ι → E) (h : ∀ v : E, ‖v‖ < C → ∑ j, ⟪v, D j⟫ / (1 - ⟪v, V j⟫ / C ^ 2) = 0) : ∀ W : E, ∑ j ∈ Finset.univ.filter (fun j => V j = W), D j = 0"]:
    report(norm(sig) in norm(lean_text) and sig in DOC, f"Lean signature quoted in the cards: {sig[:60]}")
lb = LEAN.read_bytes()
cb = CHKLEAN.read_bytes()
k1 = b"namespace MinimumScale.MS.StepObs.ShareM.Check"
report(lb[lb.index(k1):] == cb[cb.index(k1):], "the check's statements carried in byte for byte (from its namespace to the end)")
before = (HERE / "ShareM.lean.before_fix").read_bytes()
k2 = b"namespace MinimumScale.MS.StepObs"
seg_new = lb[lb.index(k2): lb.index(b"\n/-! # CHECK-DERIVE-SHARE-M")]
seg_old = before[before.index(k2):]
report(seg_new.replace(b"\r\n", b"\n").count(b"Fixed after CHECK-DERIVE-SHARE-M") == 1, "the derivation's part: one docstring paragraph added")
strip_fix = re.sub(rb"\r\n\r\nFixed after CHECK-DERIVE-SHARE-M.*?(?=\r\n-/)", b"", seg_new, flags=re.S)
report(strip_fix == seg_old, "the derivation's statements and proofs unchanged (byte for byte without the added paragraph)")
report(FIXCOPY.read_bytes() == lb, "the compiled copy fix_share_m\\ShareM_fix.lean is the same bytes as scripts_share_m\\ShareM.lean")
log = LOG.read_text(encoding="utf-8")
ents = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", log)
std = [e for e in ents if norm(e[1]).strip() == "propext, Classical.choice, Quot.sound"]
report(len(ents) == 60 and len(std) == 60, f"compile log: {len(ents)} axiom lines, {len(std)} the three standard axioms only")
report(sum(1 for e in ents if ".Check." in e[0]) == 9 and sum(1 for e in ents if ".ShareM." in e[0] and ".Check." not in e[0]) == 12,
       "compile log: 39 base, 12 derivation, 9 check")
report("error" not in log.lower() and "sorry" not in log.lower() and log.rstrip().endswith("EXIT 0"),
       "compile log: exit 0, no error, no sorry")
report(log.count("warning:") == 3 and all("deprecated" in l for l in log.splitlines() if "warning:" in l),
       "compile log: three warnings, each a deprecation")

print("ALL CONFIRMED" if ok_all else "NOT ALL CONFIRMED")
