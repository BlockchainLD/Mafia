"""Tables for simulation v4's analysis runs (econ_out/v4/<config>.json, 16 seeds each, to 1999).

    python3 -I analyze4.py [config ...]   -> econ_out/v4/results.md and a summary on stdout
"""
import os, sys, json, statistics as st, collections
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file

OUT = _ROOT + '/econ_out/v4'
FAM = ['Manhattan', 'Bronx', 'Queens', 'Brooklyn', 'Staten Island']
HOME = {}
for f, ns in {'Manhattan': ['Lower East Side', 'Financial District', 'Midtown', "Hell's Kitchen", 'East Harlem'],
              'Bronx': ['Belmont', 'Fordham', 'Hunts Point', 'Morrisania', 'Riverdale'],
              'Queens': ['Ridgewood', 'Long Island City', 'Corona', 'North Beach', 'Ozone Park'],
              'Brooklyn': ['Bensonhurst', 'Red Hook', 'Downtown', 'Williamsburg', 'Brownsville'],
              'Staten Island': ['Todt Hill', 'St. George', 'Port Richmond', 'Tottenville', 'Fresh Kills']}.items():
    for n in ns: HOME[n] = f
ORDER = ['v3base', 'v4off', 'v4', 'grades_none', 'war_choke', 'war_delay', 'war_fifth', 'war_kickup', 'tax_dodge',
         'no_campaigns', 'ac_off', 'si_sea', 'stakes',
         'pact_kept', 'morale_alt', 'treasury_pays']          # the last three are diagnostics, not the design's rules

LABEL = {'v3base': 'v3, with v4\'s v3 readings', 'v4off': 'v4, every 1.3 rule off', 'v4': 'v4, the 1.3 rules as written',
         'grades_none': 'No raising of men', 'war_choke': 'A war at the Hell Gate choke (the Bronx on Queens, 1935)',
         'war_delay': 'A war of delays (Queens on Brooklyn, 1960)', 'war_fifth': 'That war, with v2\'s fifth of gross kept',
         'war_kickup': 'That war, with kick-ups 10 points above their floors', 'tax_dodge': 'Manhattan dodges the income tax',
         'no_campaigns': 'No campaign gifts', 'ac_off': 'No Atlantic City family', 'si_sea': 'Staten Island\'s runaway by sea',
         'stakes': 'Lansky\'s stakes at 10% a year', 'pact_kept': 'Diagnostic: the AI keeps its pacts',
         'morale_alt': 'Diagnostic: a raid beaten off counts as one won, a man lost 1',
         'treasury_pays': 'Diagnostic: the treasury pays its bills alone'}

def load(name):
    p = os.path.join(OUT, name + '.json')
    return json.load(open(p)) if os.path.exists(p) else None

def med(xs):
    xs = [x for x in xs if x is not None]
    return st.median(xs) if xs else None

def rng(xs):
    xs = [x for x in xs if x is not None]
    return (min(xs), max(xs)) if xs else (None, None)

def q(xs, a):
    xs = sorted(xs); return xs[int(round(a * (len(xs) - 1)))]

def q3(xs, f='%.1f'):
    return ((f + ' (' + f + '–' + f + ')') % (st.median(xs), q(xs, .1), q(xs, .9))).replace('-', '−')

def M(x):        # millions
    return '—' if x is None else '%.1f' % (x / 1e6)

def fmt_rng(xs, f=M):
    a, b = rng(xs); return '%s (%s–%s)' % (f(med(xs)), f(a), f(b))

def m3(r, f, key):
    return r.get('m3', {}).get(f, {}).get(key, 0.0)

def summary(name, R):
    s = dict(name=name, seeds=len(R), secs=med([r.get('secs') for r in R]))
    s['cash_end'] = [sum(r['cash_end'].values()) for r in R]
    s['cash_fam'] = {f: [r['cash_end'][f] for r in R] for f in FAM}
    s['net'] = [sum(r['net_total'].values()) for r in R]
    s['invested'] = [sum(r['invested_total'].values()) for r in R]
    keys = collections.Counter()
    for r in R:
        for f in FAM:
            for k in r.get('m3', {}).get(f, {}): keys[k] += 1
    s['m3'] = {k: [sum(m3(r, f, k) for f in FAM) for r in R] for k in keys}
    w4 = [r.get('w4', {}) for r in R]
    s['w4'] = {k: [x.get(k, 0) for x in w4] for k in sorted({k for x in w4 for k in x})}
    wars = [r.get('wars', []) for r in R]
    s['wars_n'] = [len(w) for w in wars]
    allw = [w for ws in wars for w in ws]
    s['wars_all'] = allw
    s['moved'] = [sum(1 for n, h in r['holders_end'].items() if HOME.get(n) and h != HOME[n]) for r in R]
    s['takeovers'] = [len(r.get('takeovers', [])) for r in R]
    s['force'] = [sum(1 for t in r.get('takeovers', []) if 'by force' in t[2]) for r in R]
    s['squeeze'] = [sum(1 for t in r.get('takeovers', []) if t[1] in FAM and 'by force' not in t[2]) for r in R]
    s['peak'] = {f: [r['peak'][f] for r in R] for f in FAM}
    s['over3'] = [sum(r['over3'].values()) for r in R]
    s['coal'] = [sum(r['coal'].values()) for r in R]
    s['checks'] = collections.defaultdict(list)
    for r in R:
        for name_, ok, note in r.get('checks', []): s['checks'][name_].append(ok)
    s['golden'] = collections.defaultdict(list)
    for r in R:
        for g in r.get('golden', []): s['golden'][g[0]].append(g[1])
    s['shares'] = {a: {f: [r['shares'][a][f] for r in R] for f in FAM} for a in R[0]['shares']}
    s['fed'] = [r.get('federal_cases', 0) for r in R]
    s['tax_paid'] = [sum(v['paid'] for v in r['tax'].values()) if 'tax' in r else 0 for r in R]
    s['grades'] = {k: [st.mean(r['grades'][f][k] for f in FAM) for r in R if 'grades' in r] for k in ('s', 'c', 'u')}
    s['cap6'] = [st.mean(r['acts']['VI'][f]['cap_over_demand'] for f in FAM) for r in R]
    s['fees6'] = [st.mean(r['acts']['VI'][f]['fee_share_dirty'] for f in FAM) for r in R]
    s['cmds'] = {k: [r.get('cmds', {}).get(k, 0) for r in R] for k in sorted({k for r in R for k in r.get('cmds', {})})}
    return s

def wars_table(s):
    W = s['wars_all']
    if not W: return None
    by_dec = collections.Counter(int(w['start'] // 10 * 10) for w in W)
    both0 = sum(1 for w in W if all(v <= 5 for v in w['morale'].values()))
    win100 = sum(1 for w in W if max(w['morale'].values()) >= 95)
    lost = [sum(w['lost'].values()) for w in W]
    taken = [sum(len(v) for v in w['taken'].values()) for w in W]
    return dict(per_run=med(s['wars_n']), rng=rng(s['wars_n']), weeks=med([w['weeks'] for w in W]),
                weeks_max=max(w['weeks'] for w in W), lost=med(lost), both0=both0 / len(W), win100=win100 / len(W),
                att_win=sum(1 for w in W if w.get('winner') == w['a']) / len(W),
                none_win=sum(1 for w in W if w.get('winner') is None) / len(W),
                taken=sum(taken) / s['seeds'], by_dec={k: v / s['seeds'] for k, v in sorted(by_dec.items())},
                why=collections.Counter(w['why'] for w in W), cost=med([sum(w['cost'].values()) for w in W]))

def main(names):
    names = names or [n for n in ORDER if os.path.exists(os.path.join(OUT, n + '.json'))]
    S = {n: summary(n, load(n)) for n in names if load(n)}
    L = ['# Simulation v4: analysis runs', '',
         '16 seeds each, 1931 to 1999. Money in millions of 1931 dollars; medians across seeds, with the range.', '']
    L += ['## The checks, as in v3', '', 'Ranges are the 10th to 90th percentile over families and seeds.', '',
          '| Configuration | Act checks | Other checks | Bought, % of net | Taxes, % of net | Cash at 1999, $M | Wars a run | Taken by force a run (held at 1999) | Squeezes and sit-downs, 16 runs | Federal cases a run | Top power share (weeks above a third, 16 runs) |',
          '|---|---|---|---|---|---|---|---|---|---|---|']
    for n, s in S.items():
        R = load(n)
        gp = sum(1 for r in R for g in r['golden'] if g[1] > 0); gt = sum(len(r['golden']) for r in R)
        cp = sum(1 for r in R for c in r['checks'] if c[1]); ct = sum(len(r['checks']) for r in R)
        spend = lambda r, f: sum(v for k, v in r['m3'][f].items() if k.startswith('spend: ') and k not in ('spend: stakes', 'spend: IRS'))
        bought = [100 * (r['invested_total'][f] + spend(r, f)) / r['net_total'][f] for r in R for f in FAM]
        taxes = [100 * (0.0 - r['m3'][f].get('costs: taxes', 0.0)) / r['net_total'][f] for r in R for f in FAM]
        cash = [r['cash_end'][f] / 1e6 for r in R for f in FAM]
        L.append('| %s | %d/%d | %d/%d | %s | %s | %s | %.1f | %.1f (%.1f) | %d | %.1f | %.0f%% (%d) |' % (
            LABEL.get(n, n), gp, gt, cp, ct, q3(bought), q3(taxes), q3(cash), st.mean(s['wars_n']), st.mean(s['force']), st.mean(s['moved']),
            sum(s['squeeze']), st.mean(s['fed']), 100 * max(max(v) for v in s['peak'].values()), sum(s['over3'])))
    L.append('')
    L += ['## Money at the end, and where it went', '',
          '| Config | Cash at end, all five | Net earned | Invested | Taxes paid | Trucking | Food | Grade pay | War (mattresses) | Peace | Campaigns |',
          '|---|---|---|---|---|---|---|---|---|---|---|']
    for n, s in S.items():
        g = lambda k: s['m3'].get(k, [0] * s['seeds'])
        L.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
            n, fmt_rng(s['cash_end']), M(med(s['net'])), M(med(s['invested'])), M(med(s['tax_paid'])),
            M(-med(g('costs: trucking'))), M(-med(g('costs: food'))), M(-med(g('costs: grade pay'))),
            M(-med(g('costs: war (the mattresses)'))), M(med(g('spend: peace'))), M(med(g('spend: campaigns')))))
    L += ['', '## Cash at the end by family', '', '| Config | ' + ' | '.join(FAM) + ' |', '|---|' + '---|' * len(FAM)]
    for n, s in S.items():
        L.append('| %s | %s |' % (n, ' | '.join(fmt_rng(s['cash_fam'][f]) for f in FAM)))
    L += ['', '## Wars', '', '| Config | Wars a run | Weeks (median, max) | Men lost a war | Both sides end at morale 5 or less | A side ends at 95+ | Attacker wins | Ends with no winner | Neighborhoods taken in wars, a run |',
          '|---|---|---|---|---|---|---|---|---|']
    for n, s in S.items():
        t = wars_table(s)
        if not t: L.append('| %s | 0 | — | — | — | — | — | — | — |' % n); continue
        L.append('| %s | %.0f (%d–%d) | %.0f, %d | %.0f | %.0f%% | %.0f%% | %.0f%% | %.0f%% | %.1f |' % (
            n, t['per_run'], t['rng'][0], t['rng'][1], t['weeks'], t['weeks_max'], t['lost'], 100 * t['both0'],
            100 * t['win100'], 100 * t['att_win'], 100 * t['none_win'], t['taken']))
    L += ['', '## Ground and power', '', '| Config | Neighborhoods held by another family at the end | Takeovers a run | Highest peak share | Weeks over a third | Coalitions | Federal cases |',
          '|---|---|---|---|---|---|---|']
    for n, s in S.items():
        pk = max(max(v) for v in s['peak'].values())
        L.append('| %s | %s | %s | %.1f%% | %d | %d | %s |' % (n, fmt_rng(s['moved'], lambda x: '%.0f' % x),
                 fmt_rng(s['takeovers'], lambda x: '%.0f' % x), 100 * pk, sum(s['over3']), sum(s['coal']),
                 fmt_rng(s['fed'], lambda x: '%.0f' % x)))
    L += ['', '## The act checks (§11.2), seeds passing', '']
    names_ = sorted({k for s in S.values() for k in s['checks']})
    L += ['| Check | ' + ' | '.join(S) + ' |', '|---|' + '---|' * len(S)]
    for k in names_:
        L.append('| %s | %s |' % (k, ' | '.join('%d/%d' % (sum(S[n]['checks'][k]), len(S[n]['checks'][k])) if k in S[n]['checks'] else '—' for n in S)))
    L += ['', '## The squeeze checks (golden), median margin in points', '']
    gn = sorted({k for s in S.values() for k in s['golden']})
    L += ['| Check | ' + ' | '.join(S) + ' |', '|---|' + '---|' * len(S)]
    for k in gn:
        L.append('| %s | %s |' % (k, ' | '.join('%.1f' % med(S[n]['golden'][k]) if k in S[n]['golden'] else '—' for n in S)))
    L += ['', '## Laundering, grades and the rest', '', '| Config | Act VI capacity over need | Act VI fees, share of dirty | Soldier grade at end | Capo grade | Underboss grade | Upgrades | IRS cases (own, joined) | Bonds broken |',
          '|---|---|---|---|---|---|---|---|---|']
    for n, s in S.items():
        w = s['w4']; g = s['grades']
        L.append('| %s | %s | %s | %s | %s | %s | %s | %s, %s | %s |' % (
            n, fmt_rng(s['cap6'], lambda x: '%.1f' % x), '%.1f%%' % (100 * med(s['fees6'])),
            '%.1f' % med(g['s']) if g['s'] else '—', '%.1f' % med(g['c']) if g['c'] else '—', '%.1f' % med(g['u']) if g['u'] else '—',
            '%.0f' % med(w.get('upgrades', [0])), '%.0f' % med(w.get('irs_cases', [0])), '%.0f' % med(w.get('irs_joined', [0])),
            '%.0f' % med(w.get('bonds_broken', [0]))))
    L += ['', '## Shares of city power by act (median, %)', '']
    for n, s in S.items():
        L += ['**%s**' % n, '', '| Act | ' + ' | '.join(FAM) + ' |', '|---|' + '---|' * len(FAM)]
        for a, d in s['shares'].items():
            L.append('| %s | %s |' % (a, ' | '.join('%.1f' % med(d[f]) for f in FAM)))
        L.append('')
    open(os.path.join(OUT, 'results.md'), 'w').write('\n'.join(L) + '\n')
    json.dump({n: dict(wars=wars_table(s), m3={k: med(v) for k, v in s['m3'].items()}, w4={k: med(v) for k, v in s['w4'].items()},
                       cash_end=med(s['cash_end']), net=med(s['net']), invested=med(s['invested']), tax=med(s['tax_paid']),
                       moved=med(s['moved']), takeovers=med(s['takeovers']), cmds={k: med(v) for k, v in s['cmds'].items()})
               for n, s in S.items()}, open(os.path.join(OUT, 'results_summary.json'), 'w'), indent=1, default=str)
    print('\n'.join(L[:60]))

if __name__ == '__main__':
    main(sys.argv[1:])
