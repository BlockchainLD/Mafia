"""All v2 experiments: python3 -I experiments.py NAME. Results go to econ_out/v2/NAME.json."""
import sys, json, os, time
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ2')
from report2 import run_many
OUT = _ROOT + '/econ_out/v2/'
os.makedirs(OUT, exist_ok=True)
SEEDS = [1, 2, 3, 4, 5, 6, 7, 8]
S4 = [1, 2, 3, 4]

def save(name, obj):
    json.dump(obj, open(OUT + name + '.json', 'w'), default=str)

def base():
    save('base', run_many(SEEDS))

MAN = ['slots', 'dewey', 'leader', 'nightwork_ban', 'war_steel', 'underworld', 'prime', 'daytime',
       'wall_street', 'kefauver', 'valachi', 'cocaine', 'broadway']
def ablation():
    res = {}
    for m in MAN:
        res[m] = run_many(S4, pv=dict(man_off=(m,)))
    res['all_history'] = run_many(S4, pv=dict(man_off=tuple(MAN)))
    res['late_rackets'] = run_many(S4, pv=dict(late_rackets=True))
    res['no_weakness_targeting'] = None
    save('ablation', res)

def levers():
    V = {'expansion_off': dict(expansion=False), 'audit': dict(audit=True), 'volume': dict(volume=True),
         'line': dict(line=True), 'audit_volume_line': dict(audit=True, volume=True, line=True),
         'late_rackets': dict(late_rackets=True), 'men_clean_0.2': dict(men_clean_need=0.2), 'men_clean_0.5': dict(men_clean_need=0.5),
         'decay_0.03': dict(decay=0.03), 'decay_0.05': dict(decay=0.05), 'front_heat_x2': dict(front_heat=0.04),
         'goodwill_0.4': dict(goodwill=0.4), 'men_front_2.5': dict(men_front=2.5, men_legal=0.6), 'no_shocks': dict(shocks=False)}
    res = {k: run_many(S4, pv=v) for k, v in V.items()}
    save('levers', res)

# forced entries: one family enters one neighborhood with a plot, its housing, a hideout and two storefronts
ENTRIES = [1932.0, 1935.0, 1940.0, 1946.0, 1950.0, 1958.0, 1965.0, 1971.0, 1980.0]
PAIRS = [('Queens', 'Bensonhurst'), ('Manhattan', 'Corona'), ('Brooklyn', 'Fordham'), ('Staten Island', 'Long Island City')]
def entries():
    res = {}
    for f, n in PAIRS:
        for y in ENTRIES:
            res[f'{f}|{n}|{y}'] = run_many([1, 2, 3], force=[(y, f, n)])
    save('entries', res)

if __name__ == '__main__':
    t0 = time.time()
    globals()[sys.argv[1]]()
    print(sys.argv[1], 'done in %.0f s' % (time.time() - t0))
