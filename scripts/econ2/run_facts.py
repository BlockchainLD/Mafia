"""Headline facts of a 16-seed run for the design's §7.14: checks passed, price bounds, top power, federal
cases, plots, hideouts, staples, cash and investment. Usage: python3 -I run_facts.py file.json key"""
import json, re, sys
from collections import Counter
FAM = ['Manhattan', 'Bronx', 'Queens', 'Brooklyn', 'Staten Island']
ACTS = ['I', 'II', 'III', 'IV', 'V', 'VI']
runs = json.load(open(sys.argv[1]))[sys.argv[2]]
n = len(runs)
g_fail = Counter(); g_under = Counter(); abs_fail = Counter()
lo, hi, top = 9, 0, 0
fed = Counter(); st = Counter()
for r in runs:
    for name, margin, *_ in r['golden']:
        if margin <= 0: g_fail[name] += 1
        if margin < 1.5: g_under[name] += 1
    for name, ok, txt in r['checks']:
        if not ok: abs_fail[name] += 1
        if name.startswith('Prices'):
            a, b = map(float, txt.split('-')); lo = min(lo, a); hi = max(hi, b)
        if name.startswith('No family'):
            top = max(top, float(re.search(r'top ([\d.]+)%', txt).group(1)))
    for _, f, kind in r['fed_log']: fed[f] += 1
    for k, v in r['stats'].items(): st[k] += v
print(f'{n} seeds; golden seed-checks failing {sum(g_fail.values())} of {20*n}: {dict(g_fail)}')
print(f'under 1.5: {sum(g_under.values())} of {20*n}; checks with a seed under 1.5: {len(g_under)}')
print('absolute checks failing:', dict(abs_fail))
print(f'prices {lo:.2f}-{hi:.2f}; top power {top:.1f}%')
print('federal cases a run:', {f: round(fed[f] / n, 1) for f in FAM})
print('stats a run:', {k: round(v / n, 1) for k, v in st.items()})
cash = [r['cash_end'][f] for r in runs for f in FAM]; inv = [r['invested_total'][f] for r in runs for f in FAM]
pct = [r['invested_total'][f] / r['net_total'][f] for r in runs for f in FAM]
print(f'cash end ${min(cash)/1e6:.1f}-{max(cash)/1e6:.1f}M; invested ${min(inv)/1e6:.1f}-{max(inv)/1e6:.1f}M; {100*min(pct):.1f}-{100*max(pct):.1f}% of net')
mf = {f: sum(r['cash_end'][f] for r in runs) / n for f in FAM}; mi = {f: sum(r['invested_total'][f] for r in runs) / n for f in FAM}
mn = {f: sum(r['net_total'][f] for r in runs) / n for f in FAM}
for f in FAM: print(f'  {f}: net ${mn[f]/1e6:.0f}M invested ${mi[f]/1e6:.1f}M cash ${mf[f]/1e6:.1f}M')
for fld in ('heat', 'raids_yr', 'front_share', 'cap_over_demand', 'fee_share_dirty', 'bribe_share', 'plots_away', 'footholds', 'staples', 'job_price', 'heat_price'):
    row = []
    for a in ACTS:
        v = [sum(r['acts'][a][f][fld] for r in runs) / n for f in FAM]
        row.append(f'{a} {min(v):.2f}-{max(v):.2f}')
    print(fld, ' | '.join(row))
