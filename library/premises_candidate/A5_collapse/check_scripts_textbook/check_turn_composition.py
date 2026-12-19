# Codex's B3: turns_i of a joined path = turns_i(first) + turns_i(second) + chi_i,
# chi_i = 1 exactly when the last nonzero sign of the first part and the first nonzero sign
# of the second part both exist and differ (P2's M4 definition of a turn).
# Exhaustive check on one coordinate, steps in {-1, 0, +1}, parts of length 0 to 5.
# Run: python -I -B -X utf8 check_turn_composition.py
import itertools

def turns(steps):
    signs = [s for s in steps if s != 0]
    return sum(1 for a, b in zip(signs, signs[1:]) if a != b)

def chi(first, second):
    a = [s for s in first if s != 0]
    b = [s for s in second if s != 0]
    return 1 if (a and b and a[-1] != b[0]) else 0

checked = 0
bad = 0
for n in range(0, 6):
    for m in range(0, 6):
        for s1 in itertools.product((-1, 0, 1), repeat=n):
            for s2 in itertools.product((-1, 0, 1), repeat=m):
                checked += 1
                if turns(list(s1) + list(s2)) != turns(s1) + turns(s2) + chi(s1, s2):
                    bad += 1
print("pairs of step sequences checked:", checked, "failures:", bad)
# an instance where the endpoint composition fails for a turn factor tau != 1:
s1, s2 = (1,), (-1,)
print("one step +1 then one step -1: turns =", turns(s1 + s2), "; separately", turns(s1), "+", turns(s2),
      "; so the joined path carries tau^1 that the product of the two parts does not")
