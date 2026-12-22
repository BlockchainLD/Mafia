"""Heat by source and act (seed 1): weekly heat added per held neighborhood, by source, and the standing level."""
import sys, statistics as st
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ2')
from city2 import City2, FAM
c = City2(seed=1); out = c.run(1999.99)
ACTS = [('I', 1931.5, 1934), ('II', 1934, 1939), ('III', 1939, 1946), ('IV', 1946, 1958), ('V', 1958, 1971), ('VI', 1971, 2000)]
parts = sorted({k for r in out for f in FAM for k in r['fam'][f] if k.startswith('heat in: ')})
print('Heat added a week per held neighborhood, by source (seed 1); then precinct heat and the bribe bill a week')
for f in FAM:
    print('\n==', f)
    for p in parts + ['heat: precinct', 'costs: precinct bribes', 'raids']:
        vals = []
        for a, s, e in ACTS:
            rr = [r['fam'][f].get(p, 0.0) for r in out if s <= r['y'] < e]
            vals.append(sum(rr) / len(rr) * (52 if p == 'raids' else 1))
        print('  %-24s' % p.replace('heat in: ', 'in: ') + ' '.join('%8.2f' % v for v in vals))
