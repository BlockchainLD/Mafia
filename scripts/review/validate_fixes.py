"""Validate the economy review's proposed fixes that the first simulation can test directly.

T1  The nominal $10,000 reporting line in 1931 dollars.
T2  The cash drain removed: treasuries and the act checks.
T3  Manhattan's net -10% in Acts II-III and +5% in IV-VI, with full feedback (investment, power, expansion).
T4  The laundering levers, on the recorded channel capacities of one run.
T5  The bribe arithmetic behind "a point of heat costs about $13".
Writes econ_out/review/validate.json.
"""
import sys, json, time, pickle, collections, types
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ')
from multiprocessing import Pool
from data import price_index, era_bribe_mult

S = _ROOT + '/'
OUT = S + 'econ_out/review/'
SRC = open(S + 'scripts/econ/city.py', encoding='utf-8').read()

def variant(reps, name):
    """city.py with exact, unique text replacements, loaded as its own module."""
    src = SRC
    for old, new in reps:
        assert src.count(old) == 1, (name, old[:60], src.count(old))
        src = src.replace(old, new)
    m = types.ModuleType(name)
    m.__file__ = name + '.py'
    exec(compile(src, name, 'exec'), m.__dict__)
    return m

DRAIN = ("            if surplus > 0:                                   # estates, lifestyles, lawyers, payoffs\n"
         "                F.clean -= 0.02 * surplus; r['spending: surplus'] = 0.02 * surplus\n")
MONEY = "        # ---- money: clean and dirty, laundering, the men's take, heat\n"
INCOME = ('shops: legal', 'singletons', 'special', 'production', 'imports', 'housing', 'contracts', 'liquor',
          'rackets', 'crews', 'drugs', 'garbage', 'docks: own', 'docks: waterfront')
MAN_HOOK = MONEY.replace('        # ----', "        _m = MAN_MULT(y)\n        if _m != 1.0:\n"
                         "            for _k in list(rec['Manhattan']):\n"
                         "                if _k.startswith(%r): rec['Manhattan'][_k] *= _m\n        # ----" % (INCOME,))

def man_mult(y):
    if 1934.0 <= y < 1946.0: return 0.90
    if y >= 1946.0: return 1.05
    return 1.0

def run(args):
    kind, seed, expansion = args
    import report, review_runs
    if kind == 'base':
        mod = variant([], 'city_base')
    elif kind == 'nodrain':
        mod = variant([(DRAIN, '')], 'city_nodrain')
    elif kind == 'manhattan':
        mod = variant([(MONEY, MAN_HOOK)], 'city_man'); mod.MAN_MULT = man_mult
    elif kind == 'nodrain_manhattan':
        mod = variant([(DRAIN, ''), (MONEY, MAN_HOOK)], 'city_nd_man'); mod.MAN_MULT = man_mult
    t0 = time.time()
    c = mod.City(seed=seed, expansion=expansion)
    out = c.run(1999.99)
    s = review_runs.summarize(c, out)
    # treasuries: cash in weeks of the act's mean net, at the act's last year, and the end
    tre = {}
    for a, s0, e0 in [('I', 1931.5, 1934.0), ('II', 1934.0, 1939.0), ('III', 1939.0, 1946.0), ('IV', 1946.0, 1958.0),
                      ('V', 1958.0, 1971.0), ('VI', 1971.0, 2000.0)]:
        rows = [r for r in out if s0 <= r['y'] < e0]
        late = [r for r in rows if r['y'] >= e0 - 1.0]
        tre[a] = {n: (sum(r['fam'][n]['cash'] for r in late) / len(late)) / max(1.0, sum(r['fam'][n]['net'] for r in rows) / len(rows))
                  for n in mod.FAM}
    end_cash = {n: out[-1]['fam'][n]['cash'] for n in mod.FAM}
    kept = sum(sum(max(0.0, 0.2 * r['fam'][n]['net']) for n in mod.FAM) for r in out)
    invested = sum(sum(v for k, v in r['fam'][n].items() if k.startswith('invest: ')) for r in out for n in mod.FAM)
    drained = sum(sum(r['fam'][n].get('spending: surplus', 0.0) for n in mod.FAM) for r in out)
    takes = [x for x in c.log if 'takes' in x[2]]
    return dict(kind=kind, seed=seed, expansion=expansion, secs=time.time() - t0, golden=s['golden'],
                checks=s['checks'], treasury_weeks=tre, end_cash=end_cash, kept=kept, invested=invested,
                drained=drained, takes=len(takes), shares=s['shares'])

def t1():
    out = {}
    for y in (1970.8, 1971.0, 1975.0, 1980.0, 1986.8, 1990.0, 1999.0):
        out[str(y)] = 10000 / price_index(y)
    return out

def t4():
    from city import pros
    d = pickle.load(open(OUT + 'launder_seed1_off.pkl', 'rb'))
    years, dirty = d['years'], d['dirty']
    ACTS = [('I', 1931.5, 1934.0), ('II', 1934.0, 1939.0), ('III', 1939.0, 1946.0), ('IV', 1946.0, 1958.0),
            ('V', 1958.0, 1971.0), ('VI', 1971.0, 2000.0)]
    FAM = ['Manhattan', 'Bronx', 'Queens', 'Brooklyn', 'Staten Island']
    def act(y):
        for a, s, e in ACTS:
            if s <= y < e: return a
        return 'VI'
    def cap(y, chans, lever):
        tot = 0.0
        for name, c, fee in chans:
            if name == 'money man': continue
            if 'line' in lever and name in ('bank', 'casino') and y >= 1970.8:
                c = min(c, 10000 / price_index(y))          # one reportable-size deposit a week, nominal
            if 'audit' in lever and name in ('fronts', 'real estate', 'singletons'):
                c *= 1.0 if y < 1970.8 else (0.7 if y < 1986.8 else 0.5)
            if 'volume' in lever and name == 'fronts':
                c /= pros(y)                                 # grows with customers, not with what each spends
            if 'bank70' in lever and name == 'bank' and y >= 1970.8: c *= 0.3
            if 'all30' in lever and name != 'bank' and y >= 1986.8: c *= 0.7
            tot += c
        return tot
    res = {}
    for lever in ('as run', 'line', 'audit', 'volume', 'bank70+all30', 'line+audit', 'line+volume', 'line+audit+volume'):
        acc = collections.defaultdict(lambda: [0.0, 0.0])
        for w, n, chans in d['channels']:
            if w >= len(years): continue
            y = years[w]
            acc[(act(y), n)][0] += cap(y, chans, lever); acc[(act(y), n)][1] += dirty[w][n]
        res[lever] = {a: {n: acc[(a, n)][0] / acc[(a, n)][1] for n in FAM} for a, _, _ in ACTS}
    return res

def t5():
    out = {}
    for decay in (0.02, 0.03, 0.04, 0.05):
        per_point_week = 40 / 100
        out[str(decay)] = {era: per_point_week * m / decay for era, m in
                           (('Tammany 0.7', 0.7), ('normal 1.0', 1.0), ('La Guardia 1.5', 1.5), ('Knapp 1.6', 1.6))}
    return out

if __name__ == '__main__':
    jobs = [('base', 1, False), ('nodrain', 1, False), ('manhattan', 1, False), ('nodrain_manhattan', 1, False)]
    jobs += [(k, s, True) for k in ('base', 'nodrain', 'manhattan') for s in range(1, 9)]
    with Pool(8) as p:
        runs = p.map(run, jobs)
    res = dict(t1=t1(), t4=t4(), t5=t5(), runs=runs)
    json.dump(res, open(OUT + 'validate.json', 'w'), indent=1, default=float)
    print('T1 $10,000 nominal in 1931 dollars:', {k: round(v) for k, v in res['t1'].items()})
    print('T5 bribe cost of one point of heat ($ of 1931, P=1):', {k: {e: round(v, 1) for e, v in d.items()} for k, d in res['t5'].items()})
    print('T4 cheap capacity / dirty income')
    for lever, d in res['t4'].items():
        print(f'  {lever:20s}', ' | '.join(f"{a} " + ' '.join(f'{d[a][n]:.2f}' for n in d[a]) for a in ('IV', 'V', 'VI')))
    for r in runs:
        g = r['golden']; fails = [x[0] for x in g if x[1] <= 0]
        man = {x[0].split(':')[0]: round(x[1], 2) for x in g if 'Manhattan' in x[0]}
        oth = [x[1] for x in g if 'Manhattan' not in x[0]]
        ch = [x[0] for x in r['checks'] if not x[1]]
        print(f"{r['kind']:18s} s{r['seed']} exp={int(r['expansion'])} {r['secs']:5.1f}s takes {r['takes']} "
              f"MAN {man} min-other {min(oth):.2f} fails {len(fails)} {fails[:4]} other-fails {ch[:3]}")
        print('     treasury weeks', {a: round(sum(v.values()) / 5) for a, v in r['treasury_weeks'].items()},
              'end cash $M', round(sum(r['end_cash'].values()) / 1e6, 1), 'kept $M', round(r['kept'] / 1e6, 1),
              'invested $M', round(r['invested'] / 1e6, 1), 'drained $M', round(r['drained'] / 1e6, 1))
