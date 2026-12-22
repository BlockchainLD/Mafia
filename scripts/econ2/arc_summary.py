"""Summarize land-market and Manhattan variants: failures, Manhattan's margins, rent, hideouts, plots away.
Usage: python3 -I arc_summary.py file.json:key[:label] ..."""
import json, statistics as st, sys
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ2')
from nbhd import NEIGHBORHOODS
BOR = {n: b for b, n, *_ in NEIGHBORHOODS}
FAM = ['Manhattan', 'Bronx', 'Queens', 'Brooklyn', 'Staten Island']
SH = {'Manhattan': 'MAN', 'Bronx': 'BRX', 'Queens': 'QNS', 'Brooklyn': 'BKN', 'Staten Island': 'SI'}
ACTN = ['I', 'II', 'III', 'IV', 'V', 'VI']
ACTS = [('I', 1931.5, 1934), ('II', 1934, 1939), ('III', 1939, 1946), ('IV', 1946, 1958), ('V', 1958, 1971), ('VI', 1971, 2000)]
D = _ROOT + '/econ_out/v2/'
for spec in sys.argv[1:]:
    parts = spec.split(':'); fn, key = parts[0], parts[1]; label = parts[2] if len(parts) > 2 else key
    data = json.load(open(D + fn)); rs = data if key == '-' else data[key]
    names = [g[0] for g in rs[0]['golden']]
    g = {nm: (min(r['golden'][i][1] for r in rs), st.mean(r['golden'][i][1] for r in rs), sum(r['golden'][i][1] <= 0 for r in rs)) for i, nm in enumerate(names)}
    fails = sum(v[2] for v in g.values()); under = sum(1 for v in g.values() if v[0] < 1.5)
    print('\n== %s (%d seeds): failures %d of %d; checks with a seed under 1.5: %d of 20' % (label, len(rs), fails, 20 * len(rs), under))
    print('   failing: ' + ', '.join('%s x%d' % (nm, v[2]) for nm, v in g.items() if v[2]))
    print('   Manhattan ' + ' '.join('%4.1f' % st.mean(r['shares'][a]['Manhattan'] for r in rs) for a in ACTN) + ' | margins min/mean ' +
          ' '.join('%s %.2f/%.2f' % (nm.split(':')[0], v[0], v[1]) for nm, v in g.items() if 'Manhattan' in nm))
    print('   shares: ' + ' | '.join('%s ' % SH[f] + ' '.join('%4.1f' % st.mean(r['shares'][a][f] for r in rs) for a in ACTN) for f in FAM))
    hid, allh = [], []
    for a, s, e in ACTS:
        hid.append(sum(1 for r in rs for (y, f, t) in r['hideout_log'] if s <= y < e and t.startswith('opens a hideout') and BOR[t.split(' in ')[1]] == 'Manhattan' and f != 'Manhattan') / len(rs) / (e - s))
        allh.append(sum(1 for r in rs for (y, f, t) in r['hideout_log'] if s <= y < e and t.startswith('opens a hideout')) / len(rs) / (e - s))
    print('   rival hideouts opened a year, in Manhattan: ' + ' '.join('%.2f' % v for v in hid) + ' | citywide: ' + ' '.join('%.1f' % v for v in allh))
    print('   plots away by act: ' + ' '.join('%.1f' % sum(st.mean(r['acts'][a][f]['plots_away'] for r in rs) for f in FAM) for a in ACTN) +
          ' | footholds: ' + ' '.join('%.1f' % sum(st.mean(r['acts'][a][f]['footholds'] for r in rs) for f in FAM) for a in ACTN))
    print('   rent share IV/V/VI: ' + ' '.join('%.3f' % st.mean(st.mean(r['acts'][a][f]['rent_share'] for r in rs) for f in FAM) for a in ['IV', 'V', 'VI']) +
          ' (VI by family ' + ' '.join('%s %.3f' % (SH[f], st.mean(r['acts']['VI'][f]['rent_share'] for r in rs)) for f in FAM) + ')')
    print('   front share by act: ' + ' '.join('%.2f' % st.mean(st.mean(r['acts'][a][f]['front_share'] for r in rs) for f in FAM) for a in ACTN))
    print('   hideout raids %.0f, police raids %.0f, federal cases %.1f, takeovers %.2f, market plots %.0f, top power %.1f%%' % (
        st.mean(r['stats']['hideout_raids'] for r in rs), st.mean(r['stats']['raids'] for r in rs), st.mean(r['federal_cases'] for r in rs),
        st.mean(len(r['takeovers']) for r in rs), st.mean(r['stats'].get('market_plots', 0) for r in rs),
        max(float(r['checks'][3][2].split('top ')[1].split('%')[0]) for r in rs)))
    print('   cash end $M ' + ' '.join('%s %.1f' % (SH[f], st.mean(r['cash_end'][f] for r in rs) / 1e6) for f in FAM) +
          ' | invested $M ' + ' '.join('%s %.1f' % (SH[f], st.mean(r['invested_total'][f] for r in rs) / 1e6) for f in FAM))
    for i, nm in enumerate(names):
        vals = [r['golden'][i][1] for r in rs]
        if min(vals) < 1.0: print('   low seeds  %-28s ' % nm + ' '.join('%5.2f' % v for v in vals))
