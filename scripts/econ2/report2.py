"""Checks and summaries for the second simulation. summarize(c, out) returns a dict; run_many runs seeds in parallel."""
import sys, statistics as st, json, multiprocessing as mp
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ')
sys.path.insert(0, _ROOT + '/scripts/econ2')
import report as R1
from city import FAM, SHORT
from data import ACTS, D, RESOURCES
ACTN = [a[0] for a in ACTS]
period, shares, GOLDEN = R1.period, R1.shares, R1.GOLDEN

def rows_in(out, s, e): return [r for r in out if s <= r['y'] < e]

def golden(out):
    act_sh = {a: shares(out, *period(a)) for a in ACTN}
    g = []
    for act, n, kind in GOLDEN:
        sh = shares(out, *period(act))[n]
        if act == 'VI*': base = shares(out, 1971.0, 1996.0)[n]
        else:
            others = [a for a in ACTN if (a, n, kind) not in GOLDEN and not (kind == 'holds' and (a + '*', n, kind) in GOLDEN)]
            base = sum(act_sh[a][n] for a in others) / len(others)
        g.append((f'{act}: {n} {kind}', 100 * ((sh - base) if kind == 'holds' else (base - sh)), 100 * sh, 100 * base))
    return g, act_sh

def other_checks(out):
    res = []
    def stream(n, key, s, e):
        rr = rows_in(out, s, e); return sum(r['fam'][n].get(key, 0) for r in rr) / len(rr)
    a, b = stream('Bronx', 'rackets: numbers', 1934.0, D['schultz_dies']), stream('Bronx', 'rackets: numbers', D['schultz_dies'], 1937.8)
    res.append(('Bronx numbers squeezed while Schultz lives', a < b, f'${a:,.0f} then ${b:,.0f}'))
    si1 = shares(out, *period('I'))['Staten Island']
    res.append(('Staten Island 10-15% in Act I', 0.10 <= si1 <= 0.15, f'{si1:.1%}'))
    pre, post = shares(out, 1945.7, 1948.3)['Staten Island'], shares(out, 1949.0, 1952.0)['Staten Island']
    res.append(('Staten Island rises with Fresh Kills', post > pre * 1.15, f'{pre:.1%} then {post:.1%}'))
    run, longest, worst = {n: 0 for n in FAM}, 0, 0
    for r in out:
        for n in FAM:
            p = r['fam'][n]['power share']; worst = max(worst, p)
            run[n] = run[n] + 1 if p > 1 / 3 else 0; longest = max(longest, run[n])
    res.append(('No family above a third for long', longest <= 26, f'top {worst:.1%}, longest {longest} wk'))
    peak = {'wood': 'I', 'cement': 'IV', 'steel': 'III', 'food': 'III'}
    for r_, act in peak.items():
        means = {a: st.mean(x['prices'][r_] for x in rows_in(out, *period(a))) for a in ACTN}
        res.append((f'{r_} dearest in Act {act}', max(means, key=means.get) == act, max(means, key=means.get)))
    lo = min(min(x['prices'][r_] / RESOURCES[r_]['local'] for x in out) for r_ in RESOURCES)
    hi = max(max(x['prices'][r_] / RESOURCES[r_]['local'] for x in out) for r_ in RESOURCES)
    res.append(('Prices off their bounds', lo > 0.62 and hi < 2.4, f'{lo:.2f}-{hi:.2f}'))
    return res

def per_act(out, key, fam=None, agg='mean'):
    """Mean (or yearly sum) of a record key by act, for one family or the sum over families."""
    res = {}
    for a in ACTN:
        rr = rows_in(out, *period(a))
        fams = [fam] if fam else FAM
        tot = sum(sum(r['fam'][n].get(key, 0.0) for n in fams) for r in rr)
        res[a] = tot / len(rr) * (52 if agg == 'year' else 1)
    return res

GROSS = ('shops: legal profit', 'singletons', 'special', 'production', 'imports', 'housing', 'contracts', 'liquor',
         'rackets', 'crews', 'drugs', 'garbage', 'docks: own', 'docks: waterfront')

def gross_of(r):
    return sum(v for k, v in r.items() if isinstance(v, float) and k.startswith(GROSS) and '(' not in k and v > 0)

def summarize(c, out):
    g, act_sh = golden(out)
    res = dict(golden=g, checks=[list(x) for x in other_checks(out)],
               shares={a: {n: 100 * v for n, v in act_sh[a].items()} for a in ACTN}, stats=dict(c.stats),
               federal_cases=sum(1 for e in c.log if 'federal' in e[2]),
               takeovers=[e for e in c.log if 'takes' in e[2]])
    A = {}
    for a in ACTN:
        rr = rows_in(out, *period(a)); d = {}
        for n in FAM:
            fr = [r['fam'][n] for r in rr]
            m = lambda k: sum(x.get(k, 0.0) for x in fr) / len(fr)
            gross = sum(gross_of(x) for x in fr) / len(fr)
            dirty = m('income: dirty')
            F_, L_, S_ = m('shops F'), m('shops L'), m('shops S')
            Fp, Lp = m('shops F_prime'), m('shops L_prime')
            d[n] = dict(net=m('net'), gross=gross, heat=m('heat: precinct'), heat_price=m('heat price: standing'),
                        job_price=m('heat price: a job'), bribes=-m('costs: precinct bribes'), bribe_share=-m('costs: precinct bribes') / gross,
                        raids_yr=m('raids') * 52, fronts=F_, legal=L_, staples=S_,
                        front_share=F_ / max(1e-9, F_ + L_ + S_),
                        prime_front_share=Fp / max(1e-9, Fp + Lp), other_front_share=(F_ - Fp) / max(1e-9, F_ - Fp + L_ - Lp),
                        fees=-m('laundering: fees'), fee_share_dirty=-m('laundering: fees') / max(1.0, dirty),
                        cap_over_demand=m('laundering: cheap capacity') / max(1.0, m('laundering: demand')),
                        money_man_share=m('laundering: money man') / max(1.0, m('laundering: demand')),
                        cash=m('cash'), dirty_stock=m('dirty'), clean_share=m('income: clean') / max(1.0, m('income: clean') + dirty),
                        coverage=m('coverage'), fed=m('heat: federal'), city=m('heat: city'),
                        plots=m('plots'), plots_away=m('plots_away'), housing=m('housing'), footholds=m('footholds'),
                        neighborhoods=m('neighborhoods'), rent=m('housing: rent'), rent_share=m('housing: rent') / max(1.0, gross),
                        legal_profit_L=m('shops: legal profit (legal mode)'), legal_profit_F=m('shops: legal profit (front mode)'),
                        invest=sum(sum(v for k, v in x.items() if k.startswith('invest')) for x in fr) / len(fr))
        A[a] = d
        for n in FAM:
            mix = {}
            for lab, pre in R1.STREAMS:
                mix[lab] = sum(sum(v for k, v in r['fam'][n].items() if isinstance(v, float) and k.startswith(pre) and '(' not in k
                                   and not k.startswith(('laundering: amount', 'laundering: demand', 'laundering: cheap', 'laundering: money man', 'laundering: bank',
                                                         'laundering: fronts', 'laundering: singletons', 'laundering: casino', 'laundering: real estate')))
                               for r in rr) / len(rr)
            d[n]['mix'] = mix
    res['acts'] = A
    res['cash_end'] = {n: out[-1]['fam'][n]['cash'] for n in FAM}
    res['invested_total'] = {n: sum(sum(v for k, v in r['fam'][n].items() if k.startswith('invest')) for r in out) for n in FAM}
    res['net_total'] = {n: sum(r['fam'][n]['net'] for r in out) for n in FAM}
    res['forced'] = {f'{k[0]}|{k[1]}|{k[2]}': v for k, v in c.forced_track.items()}
    res['holders_end'] = dict(c.holder)
    res['fed_log'] = [e for e in c.log if 'federal' in e[2]]
    res['hideout_log'] = [e for e in c.log if 'hideout' in e[2]]
    return res

def _one(args):
    seed, pv, force, end = args
    from city2 import City2
    c = City2(seed=seed, pv=pv, force=force)
    out = c.run(end)
    return summarize(c, out)

def run_many(seeds, pv=None, force=None, end=1999.99, procs=4):
    with mp.Pool(min(procs, len(seeds))) as pool:
        return pool.map(_one, [(s, pv or {}, force, end) for s in seeds])

def brief(results, label=''):
    """A compact printout over seeds: golden margins (min / mean), checks passed, Manhattan's shares."""
    print('==', label, '(%d seeds)' % len(results))
    names = [x[0] for x in results[0]['golden']]
    fails = 0
    for i, nm in enumerate(names):
        ms = [r['golden'][i][1] for r in results]
        fails += sum(1 for m in ms if m <= 0)
        if 'Manhattan' in nm or min(ms) <= 0.3:
            print('  %-28s min %5.2f mean %5.2f' % (nm, min(ms), st.mean(ms)))
    print('  golden failures over all seeds: %d of %d' % (fails, len(names) * len(results)))
    for j, ck in enumerate(results[0]['checks']):
        ok = sum(1 for r in results if r['checks'][j][1])
        print('  %-36s %d/%d  e.g. %s' % (ck[0], ok, len(results), results[0]['checks'][j][2]))
    print('  Manhattan share by act:', ' '.join('%s %.1f' % (a, st.mean(r['shares'][a]['Manhattan'] for r in results)) for a in ACTN))
    print('  takeovers per run: %.1f  federal cases per run: %.1f  hideout raids %.0f  raids %.0f' % (
        st.mean(len(r['takeovers']) for r in results), st.mean(r['federal_cases'] for r in results),
        st.mean(r['stats']['hideout_raids'] for r in results), st.mean(r['stats']['raids'] for r in results)))

if __name__ == '__main__':
    seeds = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else [1, 2, 3, 4]
    res = run_many(seeds)
    json.dump(res, open(_ROOT + '/econ_out/v2_base.json', 'w'), default=str)
    brief(res, 'v2 base')
    r = res[0]['acts']
    print('\nseed 1 by act (H, heat price, job price, bribe share, raids/yr, front share prime/other, fee share, cap/dem, rent share, plots away, footholds):')
    for a in ACTN:
        print(a, ' | '.join('%s H%4.1f $%4.0f j%4.1f b%.3f r%3.0f f%.2f/%.2f fee%.3f c/d%.2f rent%.3f pa%.0f fh%.0f' % (
            SHORT[n], d['heat'], d['heat_price'], d['job_price'], d['bribe_share'], d['raids_yr'], d['prime_front_share'],
            d['other_front_share'], d['fee_share_dirty'], d['cap_over_demand'], d['rent_share'], d['plots_away'], d['footholds'])
            for n, d in r[a].items()))
