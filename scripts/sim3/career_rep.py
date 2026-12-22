"""Street rep's head start (§5.3) in the career simulation: street rep earned in the prologue converts on joining,
half into respect (at most 50) and a tenth into orders of loyalty (at most 10). Street rep per successful job
outside a family is a proposal: the job's base difficulty / 9, as respect for an order."""
import sys, copy, random, statistics as st
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ')
import career as CA
from jobs import BYID
orig = CA.Player.do
def do(self, job, crew=None, scouted=False):
    ok = orig(self, job, crew, scouted)
    if ok and self.rank == 'citizen':
        self.street = min(100.0, getattr(self, 'street', 0.0) + max(1.0, BYID[job]['base'] / 9))
    return ok
CA.Player.do = do
def q(xs, a): xs = sorted(xs); return xs[int(a * (len(xs) - 1))]
rows = {'without': [], 'with': []}; reps = []; keys = None
for s in range(400):
    p = CA.prologue(random.Random(1000 + s)); rep = getattr(p, 'street', 0.0); reps.append(rep)
    for mode in ('without', 'with'):
        pp = copy.deepcopy(p)
        if mode == 'with':
            pp.respect += min(50.0, rep / 2); pp.orders += min(10, int(rep / 10))
        r = CA.climb(pp.rng, p=pp); keys = keys or sorted(r)
        rows[mode].append(r)
print('street rep at joining: median %.0f (%.0f to %.0f)' % (st.median(reps), q(reps, .1), q(reps, .9)))
for k in ('soldier_eligible', 'soldier', 'soldier_real_h', 'capo', 'capo_real_h', 'orders'):
    if k not in keys: continue
    for mode in rows:
        xs = [r[k] for r in rows[mode] if k in r]
        print(k, mode, 'median %.2f (%.2f to %.2f)' % (st.median(xs), q(xs, .1), q(xs, .9)), len(xs))
print(keys)
