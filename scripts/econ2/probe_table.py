"""Per-shop economics by site class and year (seed 1): legal mode against front mode for every shop a family
holds in its own neighborhoods. Prints medians by class and the payback of a new shop in each mode.
Classes: staple (a held staple), prime (pull >= 1.3), ordinary."""
import sys, statistics as st
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ2')
from city2 import City2, FAM, NB, STOREFRONTS, pros
YEARS = [1932.5, 1937.0, 1950.0, 1965.0, 1985.0]
c = City2(seed=1)
rows = []
for yr in YEARS:
    c.run(yr); P = pros(yr)
    for f in FAM:
        F = c.f[f]
        for n in NB:
            if c.holder[n] != f: continue
            for k in STOREFRONTS:
                s = c.shops[n].get((f, k))
                if s is None: continue
                staple = bool(s.staple)
                vL, vF, d = c._mode_values(f, n, k, yr, P, staple=staple, existing=s)
                cls = 'staple' if staple else ('prime' if c.pull[n] >= 1.3 else 'ordinary')
                price = c._shop_price(k, n, yr, staple=staple)
                rows.append(dict(y=yr, f=f, n=n, k=k, cls=cls, mode=s.mode, vL=vL, vF=vF, legal_L=d['legal_L'], legal_F=d['legal_F'],
                                 take=d['take'], heat=d['heat_cost'], raid=d['raid_F'], menL=d['men'][0], menF=d['men'][1],
                                 lauL=d['launder'][0], lauF=d['launder'][1], price=price, lam=F.lam_men))
def med(xs): return st.median(xs) if xs else float('nan')
print('Medians a week, 1931 dollars, seed 1. vL and vF are the AI\'s full values (after heat, raids, men and laundering);')
print('cash L and cash F are the money each mode brings in (legal profit, plus the take in front mode).')
print('%-7s %-9s %4s %6s | %7s %7s | %7s %7s %6s %6s %6s %6s | %6s %6s | %8s %8s' % (
    'year', 'class', 'n', 'front%', 'vL', 'vF', 'cash L', 'cash F', 'heat$', 'raid$', 'menL$', 'menF$', 'lamb', 'price', 'pb L wk', 'pb F wk'))
for yr in YEARS:
    for cls in ('ordinary', 'prime', 'staple'):
        R = [r for r in rows if r['y'] == yr and r['cls'] == cls]
        if not R: continue
        fr = sum(r['mode'] == 'F' for r in R) / len(R)
        pbL = med([r['price'] / r['legal_L'] for r in R if r['legal_L'] > 0])
        pbF = med([r['price'] / (r['legal_F'] + r['take']) for r in R if r['legal_F'] + r['take'] > 0])
        print('%-7.1f %-9s %4d %5.0f%% | %7.0f %7.0f | %7.0f %7.0f %6.0f %6.0f %6.0f %6.0f | %6.1f %6.0f | %8.0f %8.0f' % (
            yr, cls, len(R), 100 * fr, med([r['vL'] for r in R]), med([r['vF'] for r in R]), med([r['legal_L'] for r in R]),
            med([r['legal_F'] + r['take'] for r in R]), med([r['heat'] for r in R]), med([r['raid'] for r in R]),
            med([r['menL'] for r in R]), med([r['menF'] for r in R]), med([r['lam'] for r in R]), med([r['price'] for r in R]), pbL, pbF))
print('\nThe share of shops where the front brings in more cash than legal mode (before heat, raids and men):')
for yr in YEARS:
    out = []
    for cls in ('ordinary', 'prime', 'staple'):
        R = [r for r in rows if r['y'] == yr and r['cls'] == cls]
        if R: out.append('%s %.0f%%' % (cls, 100 * sum(r['legal_F'] + r['take'] > r['legal_L'] for r in R) / len(R)))
    print('  %.1f  ' % yr + ', '.join(out))
print('\nExamples (seed 1):')
for yr in YEARS:
    for (f, n, k) in [('Manhattan', 'Midtown', 'restaurant'), ('Manhattan', 'Lower East Side', 'bar'), ('Brooklyn', 'Bensonhurst', 'butcher'),
                      ('Brooklyn', 'Red Hook', 'bar'), ('Queens', 'Corona', 'candy'), ('Bronx', 'Belmont', 'restaurant'), ('Staten Island', 'Todt Hill', 'restaurant')]:
        for r in rows:
            if r['y'] == yr and r['f'] == f and r['n'] == n and r['k'] == k:
                print('  %.1f %-13s %-16s %-10s %-8s mode %s  cash L %6.0f  cash F %6.0f (take %5.0f)  heat$ %5.0f raid$ %4.0f men L/F %4.0f/%4.0f  vL %6.0f vF %6.0f' % (
                    yr, f, n, k, r['cls'], r['mode'], r['legal_L'], r['legal_F'] + r['take'], r['take'], r['heat'], r['raid'], r['menL'], r['menF'], r['vL'], r['vF']))
