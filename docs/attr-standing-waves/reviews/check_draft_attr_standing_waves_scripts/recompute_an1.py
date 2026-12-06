"""Recompute AN-1's numbers that the draft's `hbarSI` docstring and `shared_action_unit` carry.

CHECK-DRAFT-ATTR-STANDING-WAVES, 4 December 2026. Standard library only (decimal, 80 digits).
Run: python -I -B -X utf8 recompute_an1.py

Sources (read at their lines, not retyped from memory):
- h = 6.62607015e-34 J s exactly (SI defining value; ANCHORS_v0.2.md AN-1, I2, IMPORT).
- Millikan routes for s_Q in 1e-27 erg s: 1.04549264 (published charge, no uncertainty given)
  and 1.04587872 (drops 1-57, sodium slope) with propagated uncertainty 0.00568 (AN-1).
- Millikan 1916 printed h values: 6.569 and 6.584 (1e-27 erg s) (AN-1).
AN-1 prints: 0.86093497799148987475 %, 0.82432485874311616493 % below hbar;
differences 0.0090791776461563912624 and 0.0086930976461563912624; ratio 1.5304749377035900110;
times 2 pi 6.5690239944123968199 and 6.5714498065957927146; printed-h percentages
0.86129709930704551928 % and 0.63491857236072274303 %; hbar = 1.0545718176461563912624280033.
"""
from decimal import Decimal as D, getcontext

getcontext().prec = 80


def arctan_inv(x: int) -> D:
    """arctan(1/x) by its series, at the context precision."""
    x = D(x)
    x2 = x * x
    term = D(1) / x
    total = term
    n = 1
    sign = -1
    eps = D(10) ** (-(getcontext().prec + 5))
    while True:
        term = term / x2
        t = term / (2 * n + 1)
        if t < eps:
            break
        total += sign * t
        sign = -sign
        n += 1
    return total


PI = 4 * (4 * arctan_inv(5) - arctan_inv(239))  # Machin

h = D("6.62607015")            # x 1e-34 J s, or x 1e-27 erg s (exact)
hbar = h / (2 * PI)
r1 = D("1.04549264")
r2 = D("1.04587872")
u2 = D("0.00568")

printed = {
    "hbar (x1e-27 erg s)": (hbar, "1.0545718176461563912624280033"),
    "pct below hbar, published charge": (100 * (1 - r1 / hbar), "0.86093497799148987475"),
    "pct below hbar, sodium slope": (100 * (1 - r2 / hbar), "0.82432485874311616493"),
    "hbar - r1": (hbar - r1, "0.0090791776461563912624"),
    "hbar - r2": (hbar - r2, "0.0086930976461563912624"),
    "(hbar - r2)/0.00568": ((hbar - r2) / u2, "1.5304749377035900110"),
    "2 pi r1": (2 * PI * r1, "6.5690239944123968199"),
    "2 pi r2": (2 * PI * r2, "6.5714498065957927146"),
    "pct below h, printed 6.569": (100 * (1 - D("6.569") / h), "0.86129709930704551928"),
    "pct below h, printed 6.584": (100 * (1 - D("6.584") / h), "0.63491857236072274303"),
}

ok_all = True
for name, (value, an1) in printed.items():
    digits = len(an1.replace(".", "").lstrip("0"))
    shown = f"{value:.{len(an1.split('.')[1])}f}"
    # compare at AN-1's shown digits, by rounding our value to the same decimal places
    ok = shown == an1
    ok_all &= ok
    print(f"{name:38s} ours {shown}  AN-1 {an1}  {'MATCH' if ok else 'DIFFERS'}  ({digits} sig. digits compared)")
print("pi (first 50 digits):", f"{PI:.50f}")
print("ALL MATCH" if ok_all else "SOME DIFFER")
