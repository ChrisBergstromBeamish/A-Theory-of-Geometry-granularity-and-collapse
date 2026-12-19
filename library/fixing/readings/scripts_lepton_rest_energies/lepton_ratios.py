from fractions import Fraction as F
from decimal import Decimal, getcontext
getcontext().prec = 60

def sig(fr, n=12):
    d = Decimal(fr.numerator) / Decimal(fr.denominator)
    return format(d.normalize() if False else d, '.%dg' % n), format(d, '.40g')

me = F('0.51099895069')
mmu = F('105.6583755')
mtau = F('1776.93')
mtau_db = F('1776.93246513409')  # the database's stored value field (float printed)

print('Q5, printed digits, exact fractions:')
r1 = mmu / me
r2 = mtau / me
print('  mmu/me  =', r1, '=', sig(r1))
print('  mtau/me =', r2, '=', sig(r2))
print('  mtau/mmu =', sig(mtau / mmu))
print('With the database value field of tau, 1776.93246513409:')
print('  mtau_db/me =', sig(mtau_db / me))

print('Conversion products of the Group printed numbers:')
u = F('931.49410372')
e_u = F(5485799090441, 10**16)
mu_u = F('0.1134289257')
print('  e_u =', sig(e_u, 16))
print('  e_u * u =', sig(e_u * u, 16))
print('  mu_u * u =', sig(mu_u * u, 16))
print('  mu_u / e_u =', sig(mu_u / e_u, 16))

print('Which tau measurements the average leans on most (1/sigma^2, sigma = mean of +/- totals, from database err+ err-):')
rows = [
 ('ADACHI 2023C Belle II', 0.13601470508735444, 0.13601470508735444),
 ('ABLIKIM 2014D BESIII', 0.1562049935181331, 0.17691806012954134),
 ('ANASHIN 2023A KEDR', 0.22671568097509268, 0.2420743687382041),
 ('BAI 1996 BES', 0.3080584360149873, 0.2701851217221259),
 ('BELOUS 2007 Belle', 0.3733630940518894, 0.3733630940518894),
 ('AUBERT 2009AK BaBar', 0.4272001872658765, 0.4272001872658765),
 ('ANASTASSOV 1997 CLEO', 1.4422205101855958, 1.4422205101855958),
 ('ABBIENDI 2000A OPAL', 1.886796226411321, 1.886796226411321),
 ('ALBRECHT 1992M ARGUS', 2.778488797889961, 2.778488797889961),
 ('BACINO 1978B DELCO', 3.0, 4.0),
]
tot = sum(1 / ((a + b) / 2) ** 2 for _, a, b in rows)
for n, a, b in rows:
    s = (a + b) / 2
    w = 1 / s ** 2
    print('  %-24s sigma=%.6f  1/sigma^2=%.4f  share=%.4f' % (n, s, w, w / tot))
