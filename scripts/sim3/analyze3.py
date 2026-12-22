"""Reads econ_out/v3/<config>.json (16 seeds each) and writes econ_out/v3/results.md: the harness's checks table and
the comparisons for each 1.2 rule."""
import os, json, statistics as st
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
OUT = _ROOT + '/econ_out/v3'
FAM = ['Manhattan', 'Bronx', 'Queens', 'Brooklyn', 'Staten Island']
ACTS = ['I', 'II', 'III', 'IV', 'V', 'VI']
ORDER = ['v2', 'v3off', 'v3', 'plus3', 'crews', 'earnings', 'sabotage', 'runaway_bk', 'runaway_qn', 'runaway_bk_solo', 'runaway_qn_solo', 'stakes5f', 'stakes10', 'respect', 'ellis']
LABEL = {'v2': 'v2, recommended run', 'v3off': 'v3, every 1.2 rule off', 'v3': 'v3, the 1.2 rules as written',
         'plus3': 'v3, protection +3 difficulty an act', 'crews': 'v3, protection a tenth an act, crews 8% better an act',
         'earnings': 'v3, overthrow by earnings', 'sabotage': 'v3, overthrow with sabotage', 'runaway_bk': 'v3 + earnings, Brooklyn runs away',
         'runaway_qn': 'v3 + earnings, Queens runs away', 'runaway_bk_solo': 'v3, only Brooklyn sabotages and runs',
         'runaway_qn_solo': 'v3, only Queens sabotages and runs', 'stakes5f': 'v3, stakes at 5% a year (bought anyway)',
         'stakes10': 'v3, stakes at 10% a year', 'respect': 'v3, recruits and the chair by respect', 'ellis': 'v3, every staple can sell early'}
R = {n: json.load(open(os.path.join(OUT, n + '.json'))) for n in ORDER if os.path.exists(os.path.join(OUT, n + '.json'))}
L = []
def table(head, rows):
    L.append('| ' + ' | '.join(head) + ' |'); L.append('|' + '---|' * len(head))
    for r in rows: L.append('| ' + ' | '.join(str(x) for x in r) + ' |')
    L.append('')
def q(xs, a): xs = sorted(xs); return xs[int(round(a * (len(xs) - 1)))]
def rng(xs, fmt='%.1f'): return (fmt + ' (' + fmt + '–' + fmt + ')') % (st.median(xs), q(xs, .1), q(xs, .9))
def m3(r, f, k): return r.get('m3', {}).get(f, {}).get(k, 0.0)

# ---------------------------------------------------------------- the checks table
rows = []
for n, RR in R.items():
    gp = sum(1 for r in RR for g in r['golden'] if g[1] > 0); gt = sum(len(r['golden']) for r in RR)
    cp = sum(1 for r in RR for c in r['checks'] if c[1]); ct = sum(len(r['checks']) for r in RR)
    sink = [100 * (r['invested_total'][f] + r['spend_total'][f] - m3(r, f, 'spend: stakes')) / r['net_total'][f] for r in RR for f in FAM]
    stake = [100 * m3(r, f, 'spend: stakes') / r['net_total'][f] for r in RR for f in FAM]
    cash = [r['cash_end'][f] / 1e6 for r in RR for f in FAM]
    tk = [len(r['takeovers']) for r in RR]
    fed = [r['federal_cases'] for r in RR]
    peak = [100 * max(r['peak'].values()) for r in RR]
    o3 = [max(r['over3'].values()) for r in RR]
    rows.append([LABEL[n], '%d/%d' % (gp, gt), '%d/%d' % (cp, ct), rng(sink), rng(stake) if any(stake) else '—', rng(cash),
                 '%.1f' % st.mean(tk), '%.1f' % st.mean(fed), '%.0f%% (%d wk)' % (max(peak), max(o3))])
L.append('## The harness\'s checks, 16 seeds each\n')
table(['Configuration', 'Act checks passed', 'Other checks passed', 'Bought, % of net (median, 10th–90th)', 'Stakes, % of net',
       'Cash at 1999, $M', 'Takeovers a run', 'Federal cases a run', 'Top power share (longest above a third)'], rows)

# ---------------------------------------------------------------- protection and the union by act
def by_act(n, key):
    RR = R[n]
    return {a: sum(r['acts3'][a][f][key] for r in RR for f in FAM) / len(RR) for a in ACTS}
if 'v2' in R:
    base = by_act('v2', 'protection'); rows = []
    for n in ('v2', 'v3', 'plus3', 'crews'):
        if n not in R: continue
        p = by_act(n, 'protection')
        rows.append([LABEL[n]] + ['$%s' % format(round(p[a]), ',') for a in ('III', 'IV', 'V', 'VI')] +
                    ['%.2f' % (p[a] / base[a]) for a in ('IV', 'V', 'VI')] + ['%.2f' % (p['VI'] / p['III'])])
    L.append('## Protection a week, the five families together, by act\n')
    table(['Configuration', 'III', 'IV', 'V', 'VI', 'IV vs v2', 'V vs v2', 'VI vs v2', 'VI vs III'], rows)
if 'v3' in R:
    u = by_act('v3', 'union'); c = by_act('v3', 'club')
    L.append('## The union local and the concrete club in v3, a week, the five families together\n')
    table(['', *ACTS], [['Union local'] + ['$%s' % format(round(u[a]), ',') for a in ACTS],
                        ['Concrete club'] + ['$%s' % format(round(c[a]), ',') for a in ACTS]])
    rows = []
    for n in ('v3off', 'v3'):
        if n not in R: continue
        h = by_act(n, 'hoard'); fd = by_act(n, 'fed')
        rows.append([LABEL[n]] + ['$%sk / %.0f' % (format(round(h[a] / 1e3), ','), fd[a] / 5) for a in ('IV', 'V', 'VI')])
    L.append('## The hoard line by era: dirty cash above the line, and mean federal heat, by act\n')
    table(['Configuration', 'IV', 'V', 'VI'], rows)
    RR = R['v3']
    def share(k): return rng([100 * abs(m3(r, f, k)) / r['net_total'][f] for r in RR for f in FAM], '%.2f')
    L.append('## What v3\'s new purchases and costs take, % of net, per family\n')
    table(['Line', 'Median (10th–90th)'], [['Guns, vests and explosives', share('spend: gear')], ['Ammunition', share('spend: ammunition')],
                                         ['Cars, the Don\'s armored car among them', share('spend: cars')],
                                         ['Production\'s men and guards (a cost)', share('costs: production staff')],
                                         ['Buildings and plots (v2\'s investment)', rng([100 * r['invested_total'][f] / r['net_total'][f] for r in RR for f in FAM], '%.2f')]])
    st_b = [r['stats']['staples_bought'] for r in RR]; early = [r['w3']['early_staples'] for r in RR]
    L.append('Staples: %.1f come up early a run; the families buy %.1f a run (v2: %.1f).\n' % (
        st.mean(early), st.mean(st_b), st.mean([r['stats']['staples_bought'] for r in R['v2']]) if 'v2' in R else 0))

# ---------------------------------------------------------------- overthrow and runaway
rows = []
for n in ('v3', 'earnings', 'sabotage', 'runaway_bk', 'runaway_qn', 'runaway_bk_solo', 'runaway_qn_solo'):
    if n not in R: continue
    RR = R[n]
    who = {}
    for r in RR:
        for e in r['takeovers']: who[e[1]] = who.get(e[1], 0) + 1
    sab = [r['w3']['sabotage'] for r in RR]; exp_ = [r['w3']['exposed'] for r in RR]
    rows.append([LABEL[n], '%.1f' % st.mean(len(r['takeovers']) for r in RR),
                 ', '.join('%s %.1f' % (f, who.get(f, 0) / len(RR)) for f in FAM if who.get(f)) or '—',
                 '%.0f / %.0f' % (st.mean(sab), st.mean(exp_)) if any(sab) else '—'])
L.append('## The overthrow: takeovers a run, and by whom\n')
table(['Configuration', 'Takeovers a run', 'By family, a run', 'Sabotage acts / exposed, a run'], rows)
rows = []
for n, fam in (('v3', 'Brooklyn'), ('runaway_bk', 'Brooklyn'), ('runaway_bk_solo', 'Brooklyn'), ('sabotage', 'Brooklyn'),
               ('v3', 'Queens'), ('runaway_qn', 'Queens'), ('runaway_qn_solo', 'Queens'), ('sabotage', 'Queens')):
    if n not in R: continue
    RR = R[n]
    rows.append([LABEL[n], fam, rng([100 * r['peak'][fam] for r in RR], '%.0f') + '%', '%.0f' % max(r['over3'][fam] for r in RR),
                 '%.0f' % st.mean(r['coal'][fam] for r in RR), '%.1f' % st.mean(sum(1 for e in r['fed_log'] if e[1] == fam) for r in RR),
                 '%.1f' % st.mean(sum(1 for e in r['takeovers'] if e[1] == fam) for r in RR),
                 rng([r['cash_end'][fam] / 1e6 for r in RR])])
L.append('## A family that tries to run away\n')
table(['Configuration', 'Family', 'Peak power share', 'Most weeks above a third', 'Coalition weeks a run', 'Federal cases a run',
       'Its takeovers a run', 'Its cash at 1999, $M'], rows)

# ---------------------------------------------------------------- stakes
rows = []
for n in ('stakes5f', 'stakes10'):
    if n not in R: continue
    RR = R[n]
    sp = sum(m3(r, f, 'spend: stakes') for r in RR for f in FAM) / len(RR) / 1e6
    rt = sum(m3(r, f, 'stakes: returns') for r in RR for f in FAM) / len(RR) / 1e6
    lo = sum(m3(r, f, 'stakes: lost') for r in RR for f in FAM) / len(RR) / 1e6
    cash = sum(r['cash_end'][f] for r in RR for f in FAM) / len(RR) / 1e6
    cash0 = sum(r['cash_end'][f] for r in R['v3'] for f in FAM) / len(R['v3']) / 1e6 if 'v3' in R else float('nan')
    rows.append([LABEL[n], '%.1f' % sp, '%.1f' % rt, '%.1f' % lo, '%.0f (v3: %.0f)' % (cash, cash0)])
if rows:
    L.append('## Lansky\'s stakes: the five families together, a run, $M\n')
    table(['Configuration', 'Spent on stakes', 'Returns', 'Lost in Havana', 'Cash at 1999'], rows)

# ---------------------------------------------------------------- respect
if 'respect' in R:
    RR = R['respect']; cnt = {}
    for r in RR:
        for y, f in r['chairs'][1:]: cnt[f] = cnt.get(f, 0) + 1
    base = {}
    for r in R['v3']:
        for y, f in r['chairs'][1:]: base[f] = base.get(f, 0) + 1
    L.append('## The chair, meetings held a run, by family\n')
    table(['Configuration', *FAM], [[LABEL['v3'], *['%.1f' % (base.get(f, 0) / len(R['v3'])) for f in FAM]],
                                    [LABEL['respect'], *['%.1f' % (cnt.get(f, 0) / len(RR)) for f in FAM]]])
text = '\n'.join(L)
open(os.path.join(OUT, 'results.md'), 'w').write(text)
print(text)
