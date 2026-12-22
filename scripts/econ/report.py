"""Checks and tables for the city simulation: runs several seeds and writes econ_out/city_report.md.

Every check compares the run with a rule or a target the design states (§7, §11.1, §11.2, §11.4).
"""
import sys, statistics as st
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ')
from city import City, FAM, SHORT, pros
from data import ACTS, RESOURCES, D, price_index

OUT = _ROOT + '/econ_out/'
ACT_NAMES = [a[0] for a in ACTS]

STREAMS = [  # report groups: (label, key prefixes)
    ('Crews (orders and contracts)', ('crews',)),
    ('Rackets', ('rackets',)),
    ('Storefronts (legal profit)', ('shops: legal',)),
    ('Liquor', ('liquor',)),
    ('Drugs', ('drugs',)),
    ('Imports and production', ('imports', 'production')),
    ('Special interests', ('special',)),
    ('City contracts', ('contracts',)),
    ('Singletons and own docks', ('singletons', 'docks: own')),
    ('Housing rent', ('housing',)),
    ('Garbage and the waterfront tax', ('garbage', 'docks: waterfront')),
    ('Costs, dock tax and laundering fees', ('costs: guards', 'costs: hired', 'costs: precinct', 'costs: City',
                                            'costs: war', 'docks: tax paid', 'laundering: fees')),
]

# §11.2: who holds the cards (above its own mean share) and who is squeezed (below), by act or period
GOLDEN = [
    ('I', 'Bronx', 'holds'), ('I', 'Staten Island', 'squeezed'),
    ('II', 'Manhattan', 'squeezed'),
    ('III', 'Brooklyn', 'holds'), ('III', 'Queens', 'holds'), ('III', 'Manhattan', 'squeezed'),
    ('IV', 'Queens', 'holds'), ('IV', 'Manhattan', 'holds'), ('IV', 'Bronx', 'squeezed'), ('IV', 'Brooklyn', 'squeezed'),
    ('IV*', 'Staten Island', 'holds'),
    ('V', 'Queens', 'holds'), ('V', 'Manhattan', 'holds'), ('V', 'Staten Island', 'holds'),
    ('V', 'Bronx', 'squeezed'), ('V', 'Brooklyn', 'squeezed'),
    ('VI', 'Manhattan', 'holds'), ('VI', 'Queens', 'holds'), ('VI', 'Bronx', 'squeezed'),
    ('VI*', 'Staten Island', 'squeezed'),
]
PERIODS = {'IV*': (1948.3, 1958.0, 'IV from Fresh Kills (April 1948)'), 'VI*': (1996.0, 2000.0, 'VI after the carting reform (1996)')}

def period(act):
    if act in PERIODS: return PERIODS[act][:2]
    for a, s, e in ACTS:
        if a == act: return s, e

def run_seed(seed, **kw):
    c = City(seed=seed, **kw)
    return c, c.run(1999.99)

def mean_net(out, n, s, e):
    rows = [r for r in out if s <= r['y'] < e]
    return sum(r['fam'][n]['net'] for r in rows) / len(rows)

def shares(out, s, e):
    rows = [r for r in out if s <= r['y'] < e]
    tot = {n: sum(r['fam'][n]['net'] for r in rows) for n in FAM}
    T = sum(tot.values())
    return {n: tot[n] / T for n in FAM}

def stream_mix(out, n, s, e):
    rows = [r for r in out if s <= r['y'] < e]
    gross = {}
    for lab, pre in STREAMS:
        gross[lab] = sum(sum(v for k, v in r['fam'][n].items() if k.startswith(pre) and not k.startswith('laundering: amount')
                             and isinstance(v, float)) for r in rows) / len(rows)
    return gross

def checks(out, c):
    res = []
    act_sh = {a: shares(out, *period(a)) for a in ACT_NAMES}
    mean_sh = {n: sum(act_sh[a][n] for a in ACT_NAMES) / len(ACT_NAMES) for n in FAM}
    # a family holds the cards when its share beats its share in the acts where it doesn't; it is squeezed when
    # its share falls below its share in the acts where it isn't. VI* compares 1996-99 with 1971-96.
    for act, n, kind in GOLDEN:
        sh = shares(out, *period(act))[n]
        if act == 'VI*':
            base = shares(out, 1971.0, 1996.0)[n]
        else:
            others = [a for a in ACT_NAMES if (a, n, kind) not in GOLDEN and not (kind == 'holds' and (a + '*', n, kind) in GOLDEN)]
            base = sum(act_sh[a][n] for a in others) / len(others)
        ok = sh > base if kind == 'holds' else sh < base
        res.append((f'§11.2 {act}: {n} {kind}', ok, f'{sh:.1%} against {base:.1%} in its other acts'))
    # Bronx numbers under Schultz (1934 to October 1935) against the two years after
    def stream(n, key, s, e):
        rows = [r for r in out if s <= r['y'] < e]
        return sum(r['fam'][n].get(key, 0) for r in rows) / len(rows)
    a, b = stream('Bronx', 'rackets: numbers', 1934.0, D['schultz_dies']), stream('Bronx', 'rackets: numbers', D['schultz_dies'], 1937.8)
    res.append(('§11.2 II: the Bronx numbers squeezed while Schultz lives', a < b, f'${a:,.0f} a week, then ${b:,.0f}'))
    # Staten Island weak early, rising with Fresh Kills
    si1 = act_sh['I']['Staten Island']
    res.append(('Staten Island 10-15% of the city in Act I', 0.10 <= si1 <= 0.15, f'{si1:.1%}'))
    pre, post = shares(out, 1945.7, 1948.3)['Staten Island'], shares(out, 1949.0, 1952.0)['Staten Island']
    res.append(('Staten Island rises with Fresh Kills (1948)', post > pre * 1.15, f'{pre:.1%} before, {post:.1%} after'))
    # power: no family above a third for long (§11.4)
    worst = max(max(r['fam'][n]['power share'] for r in out) for n in FAM)
    run, longest = {n: 0 for n in FAM}, 0
    for r in out:
        for n in FAM:
            run[n] = run[n] + 1 if r['fam'][n]['power share'] > 1 / 3 else 0
            longest = max(longest, run[n])
    res.append(('No family above a third of the power for long (§11.4)', longest <= 26,
                f'highest share {worst:.1%}; longest run above a third {longest} weeks'))
    # prices inside their bounds, and each resource's dearest act where §11.1 puts its demand peak
    peak = {'wood': 'I', 'cement': 'IV', 'steel': 'III', 'food': 'III'}
    for r_, act in peak.items():
        means = {a: st.mean(x['prices'][r_] for x in out if period(a)[0] <= x['y'] < period(a)[1]) for a in ACT_NAMES}
        top = max(means, key=means.get)
        res.append((f'§11.1 {r_} dearest in Act {act}', top == act,
                     ', '.join(f'{a} ${means[a]:.0f}' for a in ACT_NAMES)))
    lo = min(min(x['prices'][r_] / RESOURCES[r_]['local'] for x in out) for r_ in RESOURCES)
    hi = max(max(x['prices'][r_] / RESOURCES[r_]['local'] for x in out) for r_ in RESOURCES)
    res.append(('Prices stay off their bounds (0.6 and 2.5 times local cost)', lo > 0.62 and hi < 2.4, f'{lo:.2f} to {hi:.2f}'))
    # laundering fees within the design's 5-30%
    rates = set()
    for x in out:
        for n in FAM:
            for k, v in x['fam'][n].items():
                if k.startswith('laundering rate: '): rates.add((k[17:], round(v, 3)))
    lo_r, hi_r = min(v for _, v in rates), max(v for _, v in rates)
    res.append(('Laundering fees within 5-30% (§7.8)', lo_r >= 0.05 and hi_r <= 0.30, f'{lo_r:.0%} to {hi_r:.0%}'))
    # treasury: cash held in weeks of net, late in each act
    return res, act_sh, mean_sh

def special_bonus(out, n, s, e):
    rows = [r for r in out if s <= r['y'] < e]
    return sum(sum(v for k, v in r['fam'][n].items() if k.startswith('special') and 'Port Newark' not in k) for r in rows) / len(rows)

def fmt_table(head, rows):
    s = '| ' + ' | '.join(head) + ' |\n|' + '|'.join('---' for _ in head) + '|\n'
    for r in rows: s += '| ' + ' | '.join(str(x) for x in r) + ' |\n'
    return s

def main(seeds=(1, 2, 3, 4, 5)):
    allres, nets, shs, mixes, outs = [], [], [], [], []
    for sd in seeds:
        c, out = run_seed(sd)
        res, act_sh, mean_sh = checks(out, c)
        allres.append(res); shs.append(act_sh); outs.append((c, out))
        nets.append({a: {n: mean_net(out, n, *period(a)) for n in FAM} for a in ACT_NAMES})
    md = ['# City simulation report', '', f'Seeds: {", ".join(map(str, seeds))}. Money in 1931 dollars a week.', '']
    md.append('## Checks'); md.append('')
    rows = []
    for i, (name, _, _) in enumerate(allres[0]):
        passed = sum(1 for res in allres if res[i][1])
        rows.append((name, f'{passed}/{len(seeds)}', allres[0][i][2]))
    md.append(fmt_table(['Check', 'Seeds passing', 'Seed 1'], rows))
    md.append('## Family net by act (mean of seeds)'); md.append('')
    rows = []
    for a in ACT_NAMES:
        rows.append([a] + [f'${st.mean(x[a][n] for x in nets):,.0f}' for n in FAM] +
                    [f'{st.mean(x[a][n] for x in shs):.0%}' for n in FAM])
    md.append(fmt_table(['Act'] + [SHORT[n] for n in FAM] + [SHORT[n] + ' share' for n in FAM], rows))
    c, out = outs[0]
    # expansion off: the economy alone
    off, spec = [], []
    for sd in seeds:
        cc, oo = run_seed(sd, expansion=False)
        off.append(checks(oo, cc)[0])
        spec.append({a: {n: special_bonus(oo, n, *period(a)) for n in FAM} for a in ACT_NAMES})
    md.append('## The same checks with the AI expansion off (the economy alone)'); md.append('')
    md.append(fmt_table(['Check', 'Seeds passing'], [(off[0][i][0], f'{sum(1 for x in off if x[i][1])}/{len(seeds)}') for i in range(len(off[0]))]))
    md.append('## Special-interest balance (expansion off, mean of seeds)'); md.append('')
    md.append("Each family's special-interest bonus a week (Port Newark excluded), against the five families' average in the act."); md.append('')
    rows = []
    for a in ACT_NAMES:
        v = {n: st.mean(x[a][n] for x in spec) for n in FAM}
        m = st.mean(v.values())
        rows.append([a] + [f'${v[n]:,.0f} ({v[n] / m - 1:+.0%})' for n in FAM] + [f'{max(abs(v[n] / m - 1) for n in FAM):.0%}'])
    md.append(fmt_table(['Act'] + [SHORT[n] for n in FAM] + ['Widest gap'], rows))
    md.append('## Other measures (seed 1)'); md.append('')
    rows = []
    for a in ACT_NAMES:
        s, e = period(a)
        rs = [x for x in out if s <= x['y'] < e]
        wk = st.mean(x['fam'][n]['cash'] / max(1.0, st.mean(y['fam'][n]['net'] for y in rs)) for x in rs[-4:] for n in FAM)
        fee = st.mean(x['garbage']['fee'] for x in rs)
        land = st.mean(x['fam']['Staten Island'].get('garbage: landfill', 0) for x in rs)
        con = st.mean(sum(x['fam'][n].get('contracts: city', 0) for n in FAM) for x in rs)
        lr = st.mean(-x['fam'][n].get('laundering: fees', 0) / max(1.0, x['fam'][n].get('laundering: amount', 0)) for x in rs for n in FAM)
        pw = max(x['fam'][n]['power share'] for x in rs for n in FAM)
        rows.append([a, f'{wk:.0f}', f'${fee:.1f}', f'${land:,.0f}', f'${con:,.0f}', f'{lr:.1%}', f'{pw:.1%}'])
    md.append(fmt_table(['Act', 'Treasury (weeks of net)', 'Landfill fee a load', "Staten Island's landfill take",
                         'City contracts (all)', 'Laundering fee paid', 'Highest power share'], rows))
    chairs = []
    for x in out:
        for n in FAM:
            if x['fam'][n].get('chair') and (not chairs or chairs[-1][1] != n): chairs.append((round(x['y'], 1), n))
    md.append('Chair holders: ' + ', '.join(f'{n} from {y}' for y, n in chairs) + '.'); md.append('')
    wte = {n: max(x['fam'][n].get('production', 0) for x in out) for n in FAM}
    md.append(f"Waste-to-energy plants built: {sum(c.f[n].prod['wte'] for n in FAM)} ("
              + ', '.join(f"{n} {c.f[n].prod['wte']}" for n in FAM if c.f[n].prod['wte']) + ').'); md.append('')
    md.append('## Where the money comes from (seed 1, $ a week)'); md.append('')
    for a in ACT_NAMES:
        s, e = period(a)
        rows = []
        mixes = {n: stream_mix(out, n, s, e) for n in FAM}
        for lab, _ in STREAMS:
            rows.append([lab] + [f'${mixes[n][lab]:,.0f}' for n in FAM])
        rows.append(['Net'] + [f'${mean_net(out, n, s, e):,.0f}' for n in FAM])
        md.append(f'### Act {a}'); md.append('')
        md.append(fmt_table(['Stream'] + [SHORT[n] for n in FAM], rows))
    md.append('## Prices by act (seed 1, mean $ a load)'); md.append('')
    rows = []
    for r_ in RESOURCES:
        rows.append([r_, f"${RESOURCES[r_]['local']:.0f}"] + [f"${st.mean(x['prices'][r_] for x in out if period(a)[0] <= x['y'] < period(a)[1]):.0f}" for a in ACT_NAMES])
    md.append(fmt_table(['Resource', 'Local cost'] + ACT_NAMES, rows))
    md.append('## Territory changes (all seeds)'); md.append('')
    moves = [(i + 1, y, n, what) for i, (cc, _) in enumerate(outs) for y, n, what in cc.log if 'takes' in what]
    for sd, y, n, what in moves: md.append(f'- Seed {seeds[sd - 1]}, {y}: {n} {what}')
    if not moves: md.append('- None.')
    md.append('')
    fc = {}
    for _, (cc, _) in enumerate(outs):
        for y, n, what in cc.log:
            if what == 'federal case': fc[(n, int(y // 10 * 10))] = fc.get((n, int(y // 10 * 10)), 0) + 1
    md.append('## Federal cases (all seeds, by decade)'); md.append('')
    decs = sorted({d for _, d in fc})
    md.append(fmt_table(['Family'] + [f'{d}s' for d in decs], [[n] + [fc.get((n, d), 0) for d in decs] for n in FAM]))
    open(OUT + 'city_report.md', 'w').write('\n'.join(md))
    return allres, nets, shs

if __name__ == '__main__':
    seeds = tuple(int(a) for a in sys.argv[1:]) or (1, 2, 3)
    allres, nets, shs = main(seeds)
    for i, (name, _, detail) in enumerate(allres[0]):
        print(f"{sum(1 for r in allres if r[i][1])}/{len(allres)}  {name}: {detail}")
    for a in ACT_NAMES:
        print(a, ' '.join(f"{SHORT[n]} {st.mean(x[a][n] for x in nets):7.0f} ({st.mean(x[a][n] for x in shs):.0%})" for n in FAM))
