# CHECK-TH-AND-SMALL: every correction's old text must occur exactly once in the derivation.
# Also scans this check's own prose for the words the brief bars.
# Run: python -I -B -X utf8 old_text_check.py <derivation path> <check path>
import re
import sys

der = open(sys.argv[1], encoding="utf-8").read()
chk = open(sys.argv[2], encoding="utf-8").read()
olds = [
    "b1 is NARROWED to b2: h/(4T)",
    "**b1: NARROWED to b2.** Settled:",
    "**b1 (T_H): NARROWED to b2.**",
    "holds on R-OWN at every observer, with no premise beyond the one it states, and it leads;",
    "**\"Matches the second\" holds on R-OWN for every observer, with no premise beyond the one the sentence states.** It leads.",
    "and the check's paragraph 5 is shown to hold with no premise beyond the one it states (FLIGHT).",
    "It is an energy in the detector's units, a lower bound on that detector's cap only, and a specific case (S) flagged to the author there;",
    "a specific case flagged there; a lower bound only, and nothing here rests on it.",
    "so **E_cap ≥ κħ/(σ·c_P·τ_A)** from its sender's clock rate and light time (S11d).",
    "**Unreviewed laws and imports the results rest on:** TS-1, TS-2, TS-5: none beyond A2 and the literal reading (mathematics otherwise);",
    "- **With a cap** E ≤ E_cap and Q ≥ ħ, at the literal reading: every pure-time zero has |t| ≥ (π/2)·ħ/E_cap = **h/(4E_cap) =: τ_min**,",
    "The band depth E_cap,O/ε_O = T_O/τ_min,O: the window measured in least steps (S10c; JOIN-1).",
    "The band depth E_cap,O/ε_O is the window measured in least steps, T_O/τ_min,O (S10c).",
    "or on a packet's own energy E₀ = √(E² − C²‖P_k‖²) in its own frame (one number for every observer at the place; msg_1485's frame), and between places it is read through A3.2.",
    "- **A floor ℓ* on each mode's wavelength in M3** (a statement on modes, not on steps; not on file): ‖k_j‖ ≤ 2π/ℓ*, so ω_j ≤ 2πC/ℓ* for every mode on the causal boundary;",
    "| P15 | E_cap = 𝓜_max·C² | DEFINITION (msg_1247) | TS-2, TS-5, TH-2 (iii), TH-4 |",
    "E_cap is the largest own energy of a quantum (msg_1247's 𝓜_max·C²), so every element of the set is at most E_cap",
    "E_cap = 𝓜_max·C² is a defined symbol, and the formulas hold for every finite value (msg_1247);",
    "| P12 | DEPTH (`depth_on_own_clock` (D)) | PROVED for every path (EDGE-CLOCK, checked; Lean in PC2, held by `unify-gravity` UG-2); which convention is the depth: not fixed on file | TH-2 (i) |",
    "**Uses of conservation.** A3.2 (with the clock step",
    "- **(v)** For an overlap set U: shift every member so that each frequency in A's units rises by one Ω (each member by Ω/φ_l in its own units).",
    "holds members whose top frequency and own energy exceed Ω₀ and QΩ₀.",
    "So **W3's P-ID (T_H is the depth of the observer's own edge on its own clock), UNTRACED in EDGE-CLOCK, is DERIVED on R-OWN, LAST, DEPTH and FLIGHT** (CAP-SENT for the equality).",
    "So W3's P-ID (T_H the depth of O's own edge), UNTRACED in EDGE-CLOCK, is DERIVED on R-OWN with FLIGHT, and msg_317's window is it:",
    "derivable on R-OWN with LAST, DEPTH and FLIGHT (TH-2 (iii)); its UNTRACED label could point here.",
    "Without FLIGHT, T_O ≤ φ_O·τ_O still holds,",
    "msg_1478 makes another body's collapse no step of it. Without FLIGHT,",
    "- **(v) The band depth** E_cap·T_O/(κħ) = φ_O/(σ·c_P) at the edge, the inverse of the share there (S11c), as D9 has it (E_cap·s = ε at the edge for every quantum).",
    "- **On R-OWN with FLIGHT: yes at the form; its value waits on E_cap.**",
    "| UNTRACED; it is what the check's words \"a quantum that has not collapsed since one shared moment\" and msg_317's window from the start state; against it,",
    "(FLIGHT, which his window from the start states)",
    "(FLIGHT, which is what msg_317's window from the start and the check's \"a quantum that has not collapsed since one shared moment\" state)",
    "If the oldest quanta it registers have not collapsed on their way (as your T_H from the start says),",
]
bad = 0
for i, o in enumerate(olds, 1):
    n = der.count(o)
    if n != 1:
        bad += 1
    print(f"old {i:2d}: {n} occurrence(s)  {'OK' if n == 1 else 'CHECK'}  {o[:70]}")
    if o not in chk:
        print("   (not found verbatim in the check file)")
print("old texts not exactly once:", bad)

# words barred in the checker's own prose (whole words; quoted old texts excluded by removing backtick spans)
prose = re.sub(r"`[^`]*`", " ", chk)
prose = re.sub(r"\"[^\"]*\"", " ", prose)
barred = ["count", "counts", "counterexample", "account", "event horizon", "weight", "field", "fields", "pull", "fit",
          "fits", "tune", "stage", "process", "record", "records", "flux", "parameters", "first order", "mass", "matter",
          "orthogonal", "arrives", "arrive", "travels", "travel", "late", "later"]
for wd in barred:
    hits = [m.start() for m in re.finditer(r"\b" + re.escape(wd) + r"\b", prose, flags=re.I)]
    if hits:
        for h in hits:
            print(f"word '{wd}': ...{prose[max(0, h - 60):h + 40]!r}")
print("word scan done")
