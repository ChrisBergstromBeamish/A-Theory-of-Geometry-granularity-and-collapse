"""File checks for DERIVE-SHARE-M.md: every quotation of the author found word for word in the
archive; every quotation of a file found in that file; the brief's words not written in our own
sentences. Run: python -I -B -X utf8 verify_file.py
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DOC = (HERE.parent / "DERIVE-SHARE-M.md").read_text(encoding="utf-8")
ARC = pathlib.Path(r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12")
TR = pathlib.Path(r"TR")
AX = pathlib.Path(r"LEAN\patterns\reports\unified\axioms_premises")
G = pathlib.Path(r"LEAN\gemini\Proofs")
ok_all = True


def found(label, text, path):
    global ok_all
    src = pathlib.Path(path).read_text(encoding="utf-8")
    norm = lambda t: re.sub(r"\s+", " ", t)
    ok = text in src or norm(text) in norm(src)  # files wrap lines
    ok_all = ok_all and ok
    print(("FOUND   " if ok else "MISSING ") + f"{label}: {text[:90]}")


# The author's words.
m139 = ARC / "msg_139_2026-11-17_answers_option_a_photon_frame_far_observer_ruler_granularity.txt"
lines = m139.read_text(encoding="utf-8").splitlines()[2:9]
block = [l[2:] for l in DOC.splitlines() if l.startswith("> ")]
ok = block[:7] == lines
ok_all = ok_all and ok
print(("FOUND   " if ok else "MISSING ") + "msg_139, lines 3 to 9, word for word, as the block quotation")
found("msg_137", "We'll show that planks constant is constant in this frame of reference, but get's more and more granular compared to someone else's frame of reference which is constant throughout the thought experiment.",
      ARC / "msg_137_2026-11-17_please_do_it_gc1_infinite_redshift_planck_cosmology_fdr_matches_gr_charge_reduces_to_gr.txt")
found("msg_137 (part)", "constant in this frame of reference, but get's more and more granular compared to someone else's frame",
      ARC / "msg_137_2026-11-17_please_do_it_gc1_infinite_redshift_planck_cosmology_fdr_matches_gr_charge_reduces_to_gr.txt")
m1228 = next(ARC.glob("msg_1228_*"))
found("msg_1228", "We already showed this, it's just f dot dr.", m1228)
for q in ["It's what the math says", "Planck's constant stays the same in every frame"]:
    found("msg_139 (part)", q, m139)

# Files quoted.
found("SPEC a8", "(T1; Claude: special relativity at a place): whether each mode carries the same action |b_j|² for observers in relative motion at a place, for a general mode; on file SR-L26 for light along the motion and the platforms' case. It may stop, and says where.",
      TR / "docs/collapse-minimum-step/SPEC.md")
found("SPEC F.1", "the moving observer's own least step of the same packet on SHARE-M (UNTRACED) only", TR / "docs/collapse-minimum-step/SPEC.md")
SO = TR / "docs/object-granularity/derive/DERIVE-STEP-OBS.md"
found("STEP-OBS 9.1", "whether each mode of a packet carries the same action |b_j|² for observers in relative motion at a place. It holds exactly when each mode's energy and frequency change by the same factor under the change of observer", SO)
found("CHECK 11.1 (as quoted in STEP-OBS)", "it holds when, for every mode, the moving observer's reading of the mode's energy changes by the same factor as its frequency, γ(1 − βC⟨n, k_j⟩/ω_j).", SO)
found("STEP-OBS A3", "In relative motion it is one number exactly when SR-L26's scale is 1", SO)
found("STEP-OBS 5.4", "On SHARE-M that reader reads the packet's energy γE", SO)
found("STEP-OBS 4.5", "in motion, SR-L26's scale or SHARE-M", SO)
SEC = AX / "SECONDARY_AXIOMS_v0.6.md"
found("(L)", "The laws read in each frame have the same form, with the same constants", SEC)
found("GR's A2", "in a small freely falling laboratory special relativity holds", SEC)
SR = G / "SR/FromConservation.lean"
found("SR-L26", "one constant in both frames exactly when `lam = 1`", SR)
found("A-2", "in each, the premises hold in the same form, with the same constants and the same body functions", SR)
found("L4", 'L4 says "with one constant in every frame"', pathlib.Path(r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\sr_from_conservation\DERIVE_SR1.md"))
OG = AX / "OBJECT_GRANULARITY_v0.1.md"
found("GRN-26 clause", "a moving boosted energy is not the local phase rate times Q", OG)
found("GRN-26 relation", "H_t/ω_t = Q", OG)
found("SpeedFix", "the centre equations of inertia §M (2), H = sΩ, P = sk, E = sw", pathlib.Path(r"LEAN\patterns\internal-wave-speed\InternalWaveSpeed\SpeedFix.lean"))
found("CHECK quote of SR-L16 per body", "Labels: the energy\n`E₀ γ` and the momentum", G / "General/CircumstancesCounterexamples.lean")

# The brief's words, in our own sentences (block quotation of the author and Lean code excluded).
own = []
for l in DOC.splitlines():
    if l.startswith("> "):
        continue
    l = re.sub(r"`[^`]*`", "", l)
    l = re.sub(r'The author \([^)]*\): "[^"]*"', "", l)
    own.append(l)
own = "\n".join(own)
words = [r"\bcount(s|ed|ing)?\b", r"\bevent horizons?\b", r"\bhorizons?\b", r"\bframes? at rest\b", r"\bfar away\b",
         r"\brules?\b", r"\bmass(es|ive)?\b", r"\bfields?\b", r"\bpull(s|ed|ing)?\b", r"\bfirst order\b",
         r"\blight[ -]cones?\b", r"\bfit(s|ted|ting)?\b", r"\btun(e|es|ed|ing)\b", r"\bprocess(es|ed|ing)?\b",
         r"\bstages?\b", r"\brecord(s|ed|ing)?\b", r"\bflux(es)?\b", r"\bweights?\b", r"\bweighted\b",
         r"\bparameters?\b", r"\bwrong\b", r"\bincorrect\b", r"\bdisproves?\b", r"\brefutes?\b",
         r"\bcontradicts?\b", r"\bcontradiction\b"]
hits = []
for wd in words:
    for mt in re.finditer(wd, own, flags=re.IGNORECASE):
        hits.append((wd, own[max(0, mt.start() - 40): mt.end() + 40].replace("\n", " ")))
print(f"the brief's words in our own sentences: {len(hits)}")
for h in hits:
    print("  ", h)
ok_all = ok_all and not hits
print("ALL FOUND, NO WORD" if ok_all else "NOT ALL")
