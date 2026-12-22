"""Act-by-act tables for the design's §7.14 from a 16-seed run: each family's net a week, its share of the
five families' net, and where the money comes from as a share of the five families' gross.
Usage: python3 -I act_tables.py file.json key"""
import json, sys
FAM = ['Manhattan', 'Bronx', 'Queens', 'Brooklyn', 'Staten Island']
ACTS = ['I', 'II', 'III', 'IV', 'V', 'VI']
path, key = sys.argv[1], sys.argv[2]
runs = json.load(open(path))[key]
n = len(runs)
print(f'{key}: {n} seeds')
print('Net a week (1931 dollars) and share of the five families net, mean of seeds')
for a in ACTS:
    nets = {f: sum(r['acts'][a][f]['net'] for r in runs) / n for f in FAM}
    tot = sum(nets.values())
    print(a, ' | '.join(f'{f[:3]} ${nets[f]:,.0f} ({100*nets[f]/tot:.1f}%)' for f in FAM))
streams = list(runs[0]['acts']['I']['Manhattan']['mix'].keys())
cost = 'Costs, dock tax and laundering fees'
print('\nWhere the money comes from, share of the five families gross (costs as a negative share)')
rows = {s: [] for s in streams}
for a in ACTS:
    agg = {s: 0.0 for s in streams}
    for r in runs:
        for f in FAM:
            for s, v in r['acts'][a][f]['mix'].items(): agg[s] += v
    gross = sum(v for s, v in agg.items() if s != cost)
    for s in streams: rows[s].append(100 * agg[s] / gross)
for s in streams:
    print(f'{s:40s}', ' '.join(f'{x:5.1f}' for x in rows[s]))
black = [rows['Crews (orders and contracts)'][i] + rows['Rackets'][i] + rows['Liquor'][i] + rows['Drugs'][i] for i in range(6)]
print('black market', ' '.join(f'{x:5.1f}' for x in black))
for fld in ('rent_share', 'heat', 'front_share', 'cap_over_demand', 'fee_share_dirty', 'raids_yr', 'bribe_share', 'clean_share'):
    print(fld, ' '.join(f"{a}:" + '/'.join(f"{sum(r['acts'][a][f][fld] for r in runs)/n:.2f}" for f in FAM) for a in ACTS))
