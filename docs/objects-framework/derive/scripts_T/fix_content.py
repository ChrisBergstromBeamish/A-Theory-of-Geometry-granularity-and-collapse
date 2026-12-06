"""Self-check corrections to DERIVE-T.md (before CHECK-T): a cross-reference, the exact wording of where
two families' moments part (the tilt of the moments, ∇w ≠ 0), the frame of M-4's split, and the step of
DT-6 from SYM to T_A + k. Each old text must occur exactly once.

Run: python -I -B -X utf8 fix_content.py <path to DERIVE-T.md>
"""
import sys

path = sys.argv[1]
text = open(path, encoding="utf-8").read()
pairs = [
    ("its premise at this step is stated in words, on the comparison side (section 10).",
     "its premise at this step is stated in words, on the comparison side (section 14)."),
    ("The observation of DT-10 (iii) decides it, member by member.",
     "The observation of DT-10 (f) decides it, member by member."),
    ("its moments differ from the platforms' by w, |∇w|² = (1 − f²)/(C²f⁴), at every place where the integral of f · dr from infinite distance is not zero, and at no other.",
     "its moments tilt against the platforms' moments (∇w ≠ 0, |∇w|² = (1 − f²)/(C²f⁴)) at every place where the integral of f · dr from infinite distance is not zero, and only there."),
    ("**The two times part at every place where the integral of f · dr from infinite distance is not zero**, by the offset w;",
     "**The moments of the two times tilt against each other (∇w ≠ 0) at every place where the integral of f · dr from infinite distance is not zero, and only there**; the offset between them is w;"),
    ("M-4's split (SR-P) gives, for an observer moving at u relative to the platform at its place, the moments of its family as τ − u·ξ/(C²F) = constant in the platform's step (τ, ξ). In the platform's clock and rulers (dτ_p = f dT_A, dl the ruler step) the family's moments are dT_A = u·dl/(C²f).",
     "M-4's split (SR-P) gives, for an observer moving at u relative to the platform at its place, the moments of its family as τ − u·ξ/(C²F) = constant, with τ the platform's clock and ξ the family's own grid step; with the platform's ruler step dl = ξ + τu this is dτ_p = u·dl/C², so in A's time (dτ_p = f dT_A) the family's moments are dT_A = u·dl/(C²f) (local Lorentz split, F = 1 − |u|²/C²; no formula of general relativity)."),
    ("On SYM, yes: SYM makes the shift of T_A carry each moment of T_C to a moment of T_C, so the moments of T_C are the translates of one surface, T_C = φ(T_A + k) with k a function of the place alone;",
     "On SYM, yes: SYM makes the shift of T_A carry each moment of T_C to a moment of T_C; T_C increases along every platform's worldline and, with CONN, every moment meets each of them once, so each moment is the set T_A = h_s(x) over the places and the shift gives h_s = h_{s₀} + constant: the moments of T_C are the translates of one surface, T_C = φ(T_A + k) with k = −h_{s₀} a function of the place alone;"),
    ("RL-1408 limits the difference between the free family's time and the platforms' time to ‘near L’. It holds at every place where the integral of f · dr from infinite distance is not zero (DT-2 (iv)); no place is singled out.",
     "RL-1408 limits the difference between the free family's time and the platforms' time to ‘near L’. Their moments tilt against each other at every place where the integral of f · dr from infinite distance is not zero, and only there (DT-2 (iv)); no place is singled out."),
    ("is the platforms' member, which differs from the free family's at every place where the integral of f · dr from infinite distance is not zero (DT-2 (iv)).",
     "is the platforms' member, whose moments tilt against the free family's at every place where the integral of f · dr from infinite distance is not zero (DT-2 (iv))."),
    ("9. ‘The free observers' time differs from the platforms' time only near L.’ DT-2 (iv): at every place where the integral of f · dr from infinite distance is not zero.",
     "9. ‘The free observers' time differs from the platforms' time only near L.’ DT-2 (iv): their moments tilt against each other at every place where the integral of f · dr from infinite distance is not zero, and only there."),
    ("(A3.2 with M-4: an energy at rest with a member enters A's units at γ f).",
     "(A3.2 with M-4's docstring, not one of its conjuncts: an energy at rest with a member enters A's units at γ f; special relativity at a place, IMPORT reduced)."),
]
for old, new in pairs:
    n = text.count(old)
    if n != 1:
        print(f"SKIP ({n}): {old[:80]}")
        continue
    text = text.replace(old, new)
    print(f"done: {old[:80]}")
open(path, "w", encoding="utf-8").write(text)
