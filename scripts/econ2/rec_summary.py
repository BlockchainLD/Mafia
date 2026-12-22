"""Extra tables for a 16-seed run (the report's §10): field ranges across families by act at two decimals,
city totals of plots by act, rival hideouts opened a year, and federal cases by decade.
Usage: python3 -I rec_summary.py file.json key"""
import json, re, sys
from collections import Counter
FAM = ['Manhattan', 'Bronx', 'Queens', 'Brooklyn', 'Staten Island']
ACTS = [('I', 1931.5, 1934), ('II', 1934, 1939), ('III', 1939, 1946), ('IV', 1946, 1958), ('V', 1958, 1971), ('VI', 1971, 2000)]
MAN = {'Lower East Side', 'Financial District', 'Midtown', "Hell's Kitchen", 'East Harlem'}
runs = json.load(open(sys.argv[1]))[sys.argv[2]]; n = len(runs)
mean = lambda a, f, k: sum(r['acts'][a][f][k] for r in runs) / n
for k in ('bribe_share', 'fee_share_dirty', 'rent_share', 'clean_share', 'money_man_share'):
    print(f'{k:16s}', ' | '.join(f"{a} {100*min(mean(a, f, k) for f in FAM):.1f}-{100*max(mean(a, f, k) for f in FAM):.1f}%" for a, *_ in ACTS))
for k in ('plots', 'plots_away', 'footholds'):
    print(f'{k:16s} city total', ' | '.join(f"{a} {sum(mean(a, f, k) for f in FAM):.1f}" for a, *_ in ACTS))
opened = Counter(); man = Counter()
for r in runs:
    for y, f, txt in r['hideout_log']:
        m = re.match(r'opens a hideout in (.+)', txt)
        if not m: continue
        for a, s, e in ACTS:
            if s <= y < e:
                opened[a] += 1; man[a] += m.group(1) in MAN
print('rival hideouts opened a year', ' | '.join(f"{a} {opened[a]/n/(e-s):.1f} (Manhattan {man[a]/n/(e-s):.1f})" for a, s, e in ACTS))
dec = Counter(int(y // 10 * 10) for r in runs for y, f, kind in r['fed_log'])
print('federal cases by decade, all runs:', dict(sorted(dec.items())), 'earliest', min(y for r in runs for y, *_ in r['fed_log']))
