"""The balancing harness for simulation v3 (design §13.1 and §14): runs each configuration over 16 seeds and
saves what the checks need; `det` runs the determinism and replay checks.

    python3 -I harness.py run [config ...]     -> econ_out/v3/<config>.json
    python3 -I harness.py det                  -> econ_out/v3/determinism.json
"""
import os, sys, json, time, hashlib, subprocess, multiprocessing as mp
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, _ROOT + '/scripts/econ2')
sys.path.insert(0, _ROOT + '/scripts/econ')
OUT = _ROOT + '/econ_out/v3'
REC = dict(land_market=True, land_rate=0.02, market_small=True, market_full_manhattan=True, war_steel_cut=0.2)  # v2's recommended run
OFF = dict(hoard_era=False, early_staples=False, protection='none', union_follows=False, club=False, fed_union=False,
           prod_staff=False, gear=False, respect=False)
CONFIGS = {
    'v2': None,
    'v3off': OFF,
    'v3': {},
    'plus3': dict(protection='plus3'),
    'crews': dict(protection='crews'),
    'earnings': dict(overthrow='earnings'),
    'sabotage': dict(overthrow='sabotage'),
    'runaway_bk': dict(overthrow='earnings', runaway='Brooklyn'),
    'runaway_qn': dict(overthrow='earnings', runaway='Queens'),
    'runaway_bk_solo': dict(overthrow='sabotage', sab_all=False, runaway='Brooklyn'),
    'runaway_qn_solo': dict(overthrow='sabotage', sab_all=False, runaway='Queens'),
    'stakes5f': dict(stakes=0.05, stakes_force=True),
    'stakes10': dict(stakes=0.10),
    'respect': dict(respect_recruit=True, chair_by='respect'),
    'ellis': dict(ellis_all=True),
}
SEEDS = list(range(1, 17))

def hash_any(c):
    """A state hash that sorts what v2 keeps in sets, so it reads v2 and v3 alike."""
    h = hashlib.sha256()
    for f, F in c.f.items():
        h.update(repr((f, F.clean, F.dirty, F.soldiers, F.hired, F.associates, F.heat_fed)).encode())
    h.update(repr([(n, c.holder[n], sorted(c.hideout[n]), c.H[n]) for n in sorted(c.holder)]).encode())
    return h.hexdigest()[:16]

def one(args):
    name, seed, end = args
    import report2 as R2
    from city2 import City2, FAM
    from city3 import City3
    t = time.time()
    v3 = CONFIGS[name]
    c = City2(seed=seed, pv=REC) if v3 is None else City3(seed=seed, pv=REC, v3=v3)
    out = c.run(end)
    res = R2.summarize(c, out)
    res['secs'] = round(time.time() - t, 1)
    acts = {}
    for a in R2.ACTN:
        rr = R2.rows_in(out, *R2.period(a))
        acts[a] = {f: dict(protection=sum(r['fam'][f].get('rackets: protection', 0.0) for r in rr) / len(rr),
                           union=sum(r['fam'][f].get('_union', 0.0) for r in rr) / len(rr),
                           club=sum(r['fam'][f].get('rackets: concrete club', 0.0) for r in rr) / len(rr),
                           fed=sum(r['fam'][f].get('heat: federal', 0.0) for r in rr) / len(rr),
                           hoard=sum(r['fam'][f].get('dirty hoard', 0.0) for r in rr) / len(rr),
                           share=sum(r['fam'][f].get('power share', 0.0) for r in rr) / len(rr),
                           respect=sum(r['fam'][f].get('respect', 0.0) for r in rr) / len(rr)) for f in FAM}
    res['acts3'] = acts
    res['spend_total'] = {f: sum(sum(v for k, v in r['fam'][f].items() if k.startswith('spend:')) for r in out) for f in FAM}
    res['hash_end'] = hash_any(c)
    if v3 is not None:
        res.update(m3=c.m3, w3=c.w3, peak=c.peak, over3=c.over3, coal=c.coal, chairs=c.chairs,
                   cmds={k: sum(1 for x in c.cmds if x.kind == k) for k in ('KIT', 'HIRE', 'STAKE', 'SABOTAGE')})
    else:
        pk = {f: max(r['fam'][f].get('power share', 0.0) for r in out) for f in FAM}
        res.update(peak=pk, over3={f: sum(1 for r in out if r['fam'][f].get('power share', 0.0) > 1 / 3) for f in FAM},
                   coal={f: sum(1 for r in out if r['fam'][f].get('coalition')) for f in FAM})
    return res

def run(names, end=1999.99):
    os.makedirs(OUT, exist_ok=True)
    with mp.Pool(4) as pool:
        for name in names:
            t = time.time()
            res = pool.map(one, [(name, s, end) for s in SEEDS])
            json.dump(res, open(os.path.join(OUT, name + '.json'), 'w'))
            print(name, 'done in', round(time.time() - t), 's', flush=True)

DET_SNIPPET = r'''
import sys, json
sys.path.insert(0, %r)
from harness import REC, hash_any
which, seed, end = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
if which == 'v2':
    from city2 import City2
    c = City2(seed=seed, pv=REC)
else:
    from city3 import City3
    c = City3(seed=seed, pv=REC, v3=dict(overthrow='sabotage', stakes=0.10, runaway='Brooklyn'))
c.run(end)
print(json.dumps(dict(hash=hash_any(c), trace=getattr(c, 'trace', None),
                      log=[list(e) for e in c.log if 'takes' in e[2] or 'hideout' in e[2]][:40])))
'''

def det(seeds=(1, 2, 3), end=1975.0):
    """Same seed in two processes with different string hashing; and v3's command replay."""
    from city3 import City3
    res = dict(cross_process={}, replay={})
    code = DET_SNIPPET % HERE
    for which in ('v2', 'v3'):
        for s in seeds:
            got = []
            for hs in ('1', '2'):
                env = dict(os.environ, PYTHONHASHSEED=hs)
                p = subprocess.run([sys.executable, '-s', '-c', code, which, str(s), str(end)], env=env, cwd=HERE,
                                   capture_output=True, text=True, timeout=900)
                if p.returncode: raise SystemExit(p.stderr[-2000:])
                got.append(json.loads(p.stdout))
            same = got[0]['hash'] == got[1]['hash']
            res['cross_process']['%s seed %d' % (which, s)] = dict(same=same, hashes=[g['hash'] for g in got],
                                                                    first_log_difference=None if same else next(
                                                                        ([a, b] for a, b in zip(got[0]['log'], got[1]['log']) if a != b), None))
            print(which, s, 'same' if same else 'DIFFERENT', flush=True)
    v3 = dict(overthrow='sabotage', stakes=0.10, runaway='Brooklyn')
    for s in seeds:
        a = City3(seed=s, pv=REC, v3=v3); a.run(end)
        b = City3(seed=s, pv=REC, v3=dict(v3, ai=False), replay=a.cmds); b.run(end)
        same = a.trace == b.trace
        first = next((i for i, (x, y) in enumerate(zip(a.trace, b.trace)) if x != y), None)
        res['replay']['seed %d' % s] = dict(same=same, commands=len(a.cmds), hashes=len(a.trace), first_difference=first)
        print('replay', s, 'same' if same else 'DIFFERENT at %s' % first, flush=True)
    json.dump(res, open(os.path.join(OUT, 'determinism.json'), 'w'), indent=1)

if __name__ == '__main__':
    if sys.argv[1] == 'run': run(sys.argv[2:] or list(CONFIGS))
    elif sys.argv[1] == 'det': det()
