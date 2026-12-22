"""Review experiments on the economy simulation: robustness across seeds, the margins of the act checks,
structural variants, laundering capacity, treasuries and prices. Writes econ_out/review/*.json and a pickle
of one baseline run's weekly streams for offline what-if analysis. Not part of the game's numbers.
"""
import sys, json, pickle, statistics as st
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ')
from multiprocessing import Pool

OUT = _ROOT + '/econ_out/review/'
NET_PREFIXES = ('shops: legal', 'singletons', 'special', 'production', 'imports', 'housing', 'contracts', 'liquor',
                'rackets', 'crews', 'drugs', 'garbage', 'docks', 'costs', 'laundering: fees')


def compact(out):
    """Weekly records reduced to the keys that make up net, plus net, power, cash and a few counters."""
    rows = []
    for r in out:
        fam = {}
        for n, d in r['fam'].items():
            fam[n] = {k: v for k, v in d.items() if isinstance(v, float) and (k.startswith(NET_PREFIXES) or k in (
                'net', 'power share', 'cash', 'spending: surplus', 'invest: expansion', 'income: dirty', 'income: clean',
                'federal case', 'coalition', 'coverage', 'heat: federal', 'laundering: amount'))
                      and not k.startswith('laundering rate')}
        rows.append(dict(y=r['y'], fam=fam, prices=r['prices']))
    return rows


def summarize(c, out):
    import report
    from city import FAM
    from data import ACTS, D
    acts = [a[0] for a in ACTS]
    res = {}
    # the act checks with their margins (share points; positive = passes)
    act_sh = {a: report.shares(out, *report.period(a)) for a in acts}
    g = []
    for act, n, kind in report.GOLDEN:
        sh = report.shares(out, *report.period(act))[n]
        if act == 'VI*':
            base = report.shares(out, 1971.0, 1996.0)[n]
        else:
            others = [a for a in acts if (a, n, kind) not in report.GOLDEN and
                      not (kind == 'holds' and (a + '*', n, kind) in report.GOLDEN)]
            base = sum(act_sh[a][n] for a in others) / len(others)
        m = (sh - base) if kind == 'holds' else (base - sh)
        g.append([f'{act}: {n} {kind}', 100 * m, 100 * sh, 100 * base])
    res['golden'] = g
    res['checks'] = [[name, bool(ok), detail] for name, ok, detail in report.checks(out, c)[0]]
    res['shares'] = {a: {n: 100 * v for n, v in act_sh[a].items()} for a in acts}
    res['net'] = {a: {n: report.mean_net(out, n, *report.period(a)) for n in FAM} for a in acts}
    # the black market's share of gross, by act
    blk = {}
    for a in acts:
        s, e = report.period(a)
        rows = [r for r in out if s <= r['y'] < e]
        black = gross = 0.0
        for r in rows:
            for n in FAM:
                for k, v in r['fam'][n].items():
                    if not isinstance(v, float) or not k.startswith(NET_PREFIXES) or k.startswith(('costs', 'docks: tax paid', 'laundering')):
                        continue
                    gross += v
                    if k.startswith(('crews', 'rackets', 'drugs')) or (k == 'liquor' and r['y'] < D['repeal']):
                        black += v
        blk[a] = 100 * black / gross
    res['black'] = blk
    res['maxpower'] = 100 * max(max(r['fam'][n]['power share'] for r in out) for n in FAM)
    res['log'] = c.log
    # treasuries in weeks of net, and the 2% drain on anything above a year's income
    tre, drain = {}, {}
    for a in acts:
        s, e = report.period(a)
        rows = [r for r in out if s <= r['y'] < e]
        cash = sum(sum(r['fam'][n]['cash'] for n in FAM) for r in rows) / len(rows)
        net = sum(sum(r['fam'][n]['net'] for n in FAM) for r in rows) / len(rows)
        tre[a] = cash / net
        drain[a] = sum(sum(r['fam'][n].get('spending: surplus', 0.0) for n in FAM) for r in rows) / len(rows) / net
    res['treasury_weeks'] = tre
    res['drain_share_of_net'] = drain
    res['expansion_attempts'] = getattr(c, 'attempts', 0)
    res['expansion_spend'] = sum(sum(r['fam'][n].get('invest: expansion', 0.0) for n in FAM) for r in out)
    res['coalition_weeks'] = sum(1 for r in out for n in FAM if r['fam'][n].get('coalition'))
    return res


# ---------------------------------------------------------------- variants applied inside a fresh worker
def apply_variant(v):
    import city, buildings, data
    if not v: return
    kind, f = v
    if kind == 'prosperity':
        city.PROSPERITY = {y: 1 + (p - 1) * f for y, p in city.PROSPERITY.items()}
    elif kind == 'daytime':
        city.MANHATTAN_DAYTIME = {y: 1 + (m - 1) * f for y, m in city.MANHATTAN_DAYTIME.items()}
    elif kind == 'cover':
        city.COVER['associate'] *= f; city.COVER['soldier'] *= f
    elif kind == 'import_share':
        city.IMPORT_SHARE = f
    elif kind == 'men_take':
        city.MEN_TAKE = f
    elif kind == 'price_speed':
        city.PRICE_SPEED = f
    elif kind == 'no_drain':
        pass   # handled offline from the recorded drain
    elif kind == 'aggressive':
        attempt, mult = f
        orig_random = None
        def expand(self, y, rec, attempt=attempt, mult=mult):
            from city import FAM, AWAY_EFFICIENCY, pros, BOROUGHS, STOREFRONTS
            power = {n: max(0.01, self.last_power.get(n, 0.2)) for n in FAM}
            order = list(FAM); self.rng.shuffle(order)
            for a in order:
                A = self.f[a]
                if A.clean < 40000 * pros(y) or power[a] < 0.21 or self.rng.random() > attempt: continue
                best = None
                for t in FAM:
                    T = self.f[t]
                    if t == a or sum(T.nbhd.values()) < 2 or power[a] < power[t]: continue
                    for b in BOROUGHS:
                        if not T.nbhd[b]: continue
                        dfn = 3.0 if b == t else 1.0
                        if b == t == 'Staten Island': dfn *= 1.5
                        if b == a: dfn *= 0.6
                        value = self.citizens(b, y) * (1.0 if b == a else AWAY_EFFICIENCY)
                        score = value * (power[a] / power[t]) / dfn
                        if best is None or score > best[0]: best = (score, t, b, dfn)
                if not best: continue
                score, t, b, dfn = best
                away = sum(v for bb, v in A.nbhd.items() if bb != a)
                T = self.f[t]
                dens = lambda F_: (F_.soldiers + F_.hired + 0.3 * F_.associates) / max(1, sum(F_.nbhd.values()))
                p = mult * 0.06 * min(2.0, power[a] / power[t]) * min(2.0, dens(A) / dens(T)) / dfn * (0.6 ** away) \
                    * (0.3 if A.coalition else 1.0) * (1.5 if T.coalition else 1.0)
                A.clean -= 15000 * pros(y)
                rec[a]['invest: expansion'] = rec[a].get('invest: expansion', 0) + 15000 * pros(y)
                self.attempts = getattr(self, 'attempts', 0) + 1
                if self.rng.random() < p:
                    T.nbhd[b] -= 1; A.nbhd[b] += 1
                    for k in STOREFRONTS:
                        if T.shops[b][k] > T.nbhd[b]:
                            T.shops[b][k] -= 1
                            if self.rng.random() < 0.5 and A.shops[b][k] < A.nbhd[b]: A.shops[b][k] += 1
                            else: self.indep[b][k] += 0.2
                    self.rel[a][t] -= 30; self.rel[t][a] -= 30
                    self.log.append((round(y, 2), a, 'takes a neighborhood in %s from %s' % (b, t)))
        city.City.expand = expand
    elif kind == 'head_start':
        pass   # applied to the City object after it is made


def worker(job):
    seed, expansion, variant, keep = job
    apply_variant(variant)
    import city
    rec_ch = []
    if keep == 'launder':
        orig = city.City.launder_channels
        def lc(self, n, F, y, front_cap, rent):
            ch = orig(self, n, F, y, front_cap, rent)
            rec_ch.append((self.week, n, [(a, b, r) for a, b, r in ch]))
            return ch
        city.City.launder_channels = lc
    c = city.City(seed=seed, expansion=expansion)
    if variant and variant[0] == 'head_start':
        fam, extra = variant[1]            # e.g. ('Manhattan', {'Brooklyn': 2, 'Bronx': 2})
        for b, k in extra.items():
            c.f[b].nbhd[b] -= k; c.f[fam].nbhd[b] += k
            for s in c.f[b].shops[b]:
                c.f[b].shops[b][s] = min(c.f[b].shops[b][s], c.f[b].nbhd[b])
    out = c.run(1999.99)
    res = summarize(c, out)
    res['job'] = [seed, expansion, variant]
    if keep == 'compact':
        res['compact'] = compact(out)
    if keep == 'launder':
        res['channels'] = rec_ch
        res['dirty'] = [{n: r['fam'][n]['income: dirty'] for n in r['fam']} for r in out]
        res['years'] = [r['y'] for r in out]
    return res


def main(which):
    import os
    os.makedirs(OUT, exist_ok=True)
    jobs = []
    if which == 'seeds':
        jobs = [(s, e, None, 'compact' if (s == 1 and not e) else None) for s in range(1, 21) for e in (False, True)]
    elif which == 'variants':
        V = [None, ('prosperity', 0.75), ('prosperity', 1.25), ('daytime', 0.0), ('daytime', 0.5), ('daytime', 1.5),
             ('cover', 0.75), ('cover', 1.25), ('import_share', 0.5), ('import_share', 0.7), ('men_take', 0.7),
             ('men_take', 0.9), ('price_speed', 0.05), ('price_speed', 0.2)]
        jobs = [(s, False, v, None) for v in V for s in (1, 2)]
    elif which == 'aggressive':
        V = [('aggressive', (0.15, 1.0)), ('aggressive', (0.6, 1.0)), ('aggressive', (0.6, 3.0)), ('aggressive', (1.0, 5.0))]
        jobs = [(s, True, v, None) for v in V for s in range(1, 9)]
    elif which == 'runaway':
        V = [('head_start', ('Manhattan', {'Brooklyn': 2, 'Bronx': 2})),
             ('head_start', ('Staten Island', {'Brooklyn': 2, 'Queens': 2})),
             ('head_start', ('Brooklyn', {'Queens': 2, 'Staten Island': 2, 'Bronx': 1}))]
        jobs = [(s, e, v, None) for v in V for s in (1, 2, 3) for e in (False, True)]
    elif which == 'launder':
        jobs = [(1, False, None, 'launder')]
    with Pool(4, maxtasksperchild=1) as pool:
        results = pool.map(worker, jobs)
    if which == 'seeds':
        for r in results:
            if 'compact' in r:
                pickle.dump(r.pop('compact'), open(OUT + 'baseline_seed1_off.pkl', 'wb'))
    if which == 'launder':
        pickle.dump(results[0], open(OUT + 'launder_seed1_off.pkl', 'wb'))
        results[0].pop('channels'); results[0].pop('dirty'); results[0].pop('years')
    json.dump(results, open(OUT + which + '.json', 'w'))
    print(which, len(results), 'runs')


if __name__ == '__main__':
    main(sys.argv[1])
