"""Robustness of the act checks: share of seed-checks under 1.5 and under 0.5 points, Manhattan's and all."""
import json, statistics as st, sys
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
D = _ROOT + '/econ_out/v2/'
for spec in sys.argv[1:]:
    fn, key = spec.split(':')[:2]
    rs = json.load(open(D + fn))[key]
    names = [g[0] for g in rs[0]['golden']]
    man = [i for i, nm in enumerate(names) if 'Manhattan' in nm]
    def cnt(idx, thr): return sum(1 for r in rs for i in idx if r['golden'][i][1] < thr)
    alli = list(range(len(names)))
    print('%-28s seeds %2d | MAN seed-checks <1.5: %2d of %d, <0.5: %2d, failing: %d | all <1.5: %3d of %d, <0.5: %3d, failing %d' % (
        key, len(rs), cnt(man, 1.5), len(man) * len(rs), cnt(man, 0.5), cnt(man, 1e-9), cnt(alli, 1.5), len(alli) * len(rs), cnt(alli, 0.5), cnt(alli, 1e-9)))
    for i in man:
        v = sorted(r['golden'][i][1] for r in rs)
        print('     %-22s p10 %.2f  median %.2f  under 1.5 in %d seeds' % (names[i], v[len(v) // 10], st.median(v), sum(1 for x in v if x < 1.5)))
