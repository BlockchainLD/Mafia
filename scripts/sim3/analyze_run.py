"""Tables for the runaway test (econ_out/v4/run_*.json and jobs_*.json, 16 seeds each, to 1999): one family at a time
pushes to run away, on the rules for jobs at the design values (jobs_r: the design run again, with the trackers).

The pushes (harness4.py, RUN): run_buy is v3's push on the purses by rank (half again the top appetite for plots and
hideouts, two buying passes, 24 hired soldiers, sabotage where it earns half the holder's take); run_war adds the war a
Don can make (§9.4): from 1931, or 1939 for run_war39, after a season at peace it declares on the family with the
fewest men among those it outnumbers by a fifth, and fights on instead of selling back what it takes.

The brakes: all_ is the first reading of the design's coalition, Commission and federal heat (§11.3, §9.4, §11.4);
rules_fw_ is the reading the test settles on, where every war that outlasts a season goes to the Commission's vote and
no Don, its bloc included, sides with a war without a grievance (friend_will 60); rules_ is the same with a bloc
backing its own in any war, and the fw_no* runs (8 seeds) take one part away each. rules_pay_war39_mn adds the
aggressor paying the price of peace for what it took (Manhattan only). run_war39 runs on 8 seeds. The new part
touches only the fighting pusher's wars, so the buying, no-pusher and dodge runs of rules_ stand for rules_fw_ too.

    python3 -I analyze_run.py [folder]   -> <folder>/run_results.md and run_summary.json (folder: econ_out/v4)
"""
from collections import Counter
import os, sys, json, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import analyze4 as A4
import analyze_rank as AR
import analyze_exp as AE

FAM = A4.FAM
CODE = dict(mn='Manhattan', bx='Bronx', qn='Queens', bk='Brooklyn', si='Staten Island')
ACTS = [('I', 1931, 1933), ('II', 1934, 1938), ('III', 1939, 1945), ('IV', 1946, 1957), ('V', 1958, 1970),
        ('VI', 1971, 1999)]
q = AR.q


BLOC = 'the rules, a bloc backing its own in any war'
SUMMARY = [('run_buy', 'Buying in', 'none'), ('all_buy', 'Buying in', 'the first reading'),
           ('rules_buy', 'Buying in', 'the rules'), ('run_war', 'Fighting', 'none'),
           ('all_war', 'Fighting', 'the first reading'), ('rules_fw_war', 'Fighting', 'the rules'),
           ('rules_war', 'Fighting', BLOC),
           ('fw_nocw_war', 'Fighting', 'the rules, no coalition war'),
           ('fw_nofm_war', 'Fighting', 'the rules, no federal heat by share'),
           ('fw_noserial_war', 'Fighting', 'the rules, no coalition target'),
           ('fw_noimpose_war', 'Fighting', 'the rules, no imposed peace'),
           ('run_war39', 'Fighting from 1939', 'none'), ('rules_fw_war39', 'Fighting from 1939', 'the rules'),
           ('rules_war39', 'Fighting from 1939', BLOC)]


def load(folder, name):
    p = os.path.join(folder, name + '.json')
    return json.load(open(p)) if os.path.exists(p) else None


def pusher(name):
    for part in name.split('_'):
        if part in CODE: return CODE[part]
    return None


def fed(r, f): return sum(1 for e in r['fed_log'] if e[1] == f and e[2] == 'federal case')


def held(r, f): return sum(1 for n, h in r['holders_end'].items() if h == f)


def away(r, f): return sum(1 for n, h in r['holders_end'].items() if h == f and AR.HOME.get(n) != f)


def act_share(r, f, a, b):
    xs = [v for k, v in r['share_y'][f].items() if a <= int(k) <= b]
    return st.mean(xs) if xs else 0.0


def stats(R, f, B):
    """The pusher f's numbers over the runs R, against the design run B, seed for seed."""
    L = [r['long3'][f] for r in R]
    acts = sum(1 for r in R for g in r['golden'] if g[1] > 0); at = sum(len(r['golden']) for r in R)
    wars = [[w for w in r['wars'] if w['a'] == f] for r in R]
    return dict(
        past=sum(1 for r in R if r['peak'][f] > 1 / 3), long=sum(1 for x in L if x > 26), n=len(R),
        long8=sum(1 for x in L[:8] if x > 26), any8=sum(1 for r in R[:8] if max(r['long3'].values()) > 26),
        acts8=sum(1 for r in R[:8] for g in r['golden'] if g[1] > 0),
        gone8=sum(1 for r in R[:8] if not any(h == f for h in r['holders_end'].values())),
        # the first 8 seeds, for the rules with a part off: the pusher's wars, the coalition's wars on it, the rulings
        # carried, shares in 1965, the family that rises in its place and the first year it holds a third
        will8=st.mean(sum(1 for w in r['wars'] if w['a'] == f and w['why'] == 'will') for r in R[:8]),
        cwon8=st.mean(sum(1 for w in r['wars'] if w['d'] == f and w['why'] == 'coalition') for r in R[:8]),
        cw2y8=sum(1 for r in R[:8] for w in r['wars'] if w['d'] == f and w['why'] == 'coalition' and w['weeks'] >= 104),
        rul8=st.mean(r.get('w4r', {}).get('carried', 0) for r in R[:8]),
        s65_8=[r['share_y'][f]['1965'] for r in R[:8]],
        o65_8=[st.median(r['share_y'][g]['1965'] for g in r['share_y'] if g != f) for r in R[:8]],
        other8=sum(1 for r in R[:8] if any(g != f and v > 26 for g, v in r['long3'].items())),
        rise8=[max((v, g) for g, v in r['long3'].items() if g != f)[1] for r in R[:8]
               if any(g != f and v > 26 for g, v in r['long3'].items())],
        first3_8=[min(int(y) for y, v in r['share_y'][f].items() if v > 1 / 3) for r in R[:8]
                  if any(v > 1 / 3 for v in r['share_y'][f].values())],
        long_med=st.median(L) / 52, long_max=max(L) / 52,
        long_run_med=st.median(x for x in L if x > 26) / 52 if any(x > 26 for x in L) else 0,
        peak=st.median(r['peak'][f] for r in R), peak_lo=q([r['peak'][f] for r in R], .1),
        peak_hi=q([r['peak'][f] for r in R], .9), peak_max=max(r['peak'][f] for r in R),
        coal=st.median(r['coal'][f] for r in R) / 52, over3=st.median(r['over3'][f] for r in R) / 52,
        fed=st.mean(fed(r, f) for r in R), fed_base=st.mean(fed(b, f) for b in B),
        wars=st.mean(len(w) for w in wars), will=st.mean(sum(1 for x in w if x['why'] == 'will') for w in wars),
        held=st.median(held(r, f) for r in R), away=st.median(away(r, f) for r in R), away_max=max(away(r, f) for r in R),
        away_runs=sum(1 for r in R if away(r, f) > 0), away_mean=st.mean(away(r, f) for r in R),
        net=st.mean(100 * (r['net_total'][f] / b['net_total'][f] - 1) for r, b in zip(R, B)),
        acts='%d/%d' % (acts, at), act_n=acts,
        by_act=[st.median(act_share(r, f, a, b) for r in R) for _, a, b in ACTS],
        any_long=sum(1 for r in R if max(r['long3'].values()) > 26),
        other=[(i + 1, g, r['long3'][g], round(r['peak'][g], 4), held(r, g), away(r, g),
                sum(1 for n, h in r['holders_end'].items() if h == g and AR.HOME.get(n) == f), r['share_y'][g]['1999'])
               for i, r in enumerate(R) for g in sorted(r['long3']) if g != f and r['long3'][g] > 26],
        other_long=sum(1 for r in R if any(g != f and v > 26 for g, v in r['long3'].items())),
        cwars=st.mean(r.get('w4r', {}).get('coalition_wars', 0) for r in R),
        rulings=st.mean(r.get('w4r', {}).get('carried', 0) for r in R),
        rul_all=st.mean(r.get('w4r', {}).get('rulings', 0) for r in R),
        repaid=st.mean(r.get('w4r', {}).get('repaid', 0) for r in R) / 1e6,
        hashes=[r['hash_end'] for r in R],
        first_long=sum(1 for r in R if [w for w in sorted(r['wars'], key=lambda w: w['start'])
                                         if w['a'] == f and w['why'] == 'will'][:1]
                       and [w for w in sorted(r['wars'], key=lambda w: w['start'])
                            if w['a'] == f and w['why'] == 'will'][0]['weeks'] > 13),
        will_lost=(st.median(w['lost'][f] for r in R for w in r['wars'] if w['a'] == f and w['why'] == 'will')
                   if any(w['a'] == f and w['why'] == 'will' for r in R for w in r['wars']) else 0,
                   st.median(w['lost'][w['d']] for r in R for w in r['wars'] if w['a'] == f and w['why'] == 'will')
                   if any(w['a'] == f and w['why'] == 'will' for r in R for w in r['wars']) else 0),
        split={k: (len(X), st.median(sum(1 for w in r['wars'] if w['a'] == f and w['why'] == 'will') for r in X),
                   st.median(r.get('w4r', {}).get('coalition_wars', 0) for r in X)) if X else (0, 0, 0)
               for k, X in (('run', [r for r in R if r['long3'][f] > 26]), ('held', [r for r in R if r['long3'][f] <= 26]))},
        share_runs={y: {g: st.median(r['share_y'][g][y] for r in R if r['long3'][f] > 26) for g in r0['share_y']}
                    for y in ('1945', '1965') for r0 in R[:1]} if any(r['long3'][f] > 26 for r in R) else {},
        share_held={y: {g: st.median(r['share_y'][g][y] for r in R if r['long3'][f] <= 26) for g in r0['share_y']}
                    for y in ('1945', '1965') for r0 in R[:1]} if any(r['long3'][f] <= 26 for r in R) else {},
        serial=st.mean(r.get('w4r', {}).get('serial', 0) for r in R),
        imposed=st.mean(r.get('w4r', {}).get('imposed', 0) for r in R),
        votes=st.mean(r.get('w4r', {}).get('imposed_votes', 0) for r in R),
        wars_city=st.mean(len(r['wars']) for r in R),
        self_fallen=sum(1 for r in R if not any(h == f for h in r['holders_end'].values())),
        fallen=sum(1 for r in R if any(g != f and not any(h == g for h in r['holders_end'].values())
                                       for g in set(AR.HOME.values()))))


def city(R):
    """No family pushing: the runs where any family stays above a third for more than half a year."""
    acts = sum(1 for r in R for g in r['golden'] if g[1] > 0); at = sum(len(r['golden']) for r in R)
    longs = sorted(((max(r['long3'].values()), max(r['long3'], key=r['long3'].get), i + 1) for i, r in enumerate(R)),
                   reverse=True)
    return dict(any_long=sum(1 for r in R if max(r['long3'].values()) > 26), n=len(R), acts='%d/%d' % (acts, at),
                act_n=acts, top=longs[0], wars=st.mean(len(r['wars']) for r in R),
                cwars=st.mean(r.get('w4r', {}).get('coalition_wars', 0) for r in R),
                fed=st.mean(len([e for e in r['fed_log'] if e[2] == 'federal case']) for r in R),
                peak=max(max(r['peak'].values()) for r in R), fallen=fallen(R),
                past=sum(1 for r in R if max(r['peak'].values()) > 1 / 3),
                force=st.mean(r['w4'].get('takeovers: force', 0) for r in R),
                away=st.mean(sum(away(r, f) for f in set(AR.HOME.values())) for r in R),
                imposed=st.mean(r.get('w4r', {}).get('imposed', 0) for r in R),
                cash=st.median(st.mean(r['cash_end'].values()) for r in R) / 1e6,
                peak_fam={f: st.median(r['peak'][f] for r in R) for f in sorted(set(AR.HOME.values()))},
                longs=[list(x) for x in longs if x[0] > 26],
                fallen_runs=sum(1 for r in R if any(not any(h == f for h in r['holders_end'].values())
                                                    for f in set(AR.HOME.values()))),
                spent=AE.family(R)['spent_rng'],
                unspent=(q([AE.allcash(r, f) / 1e6 for r in R for f in FAM], .1),
                         q([AE.allcash(r, f) / 1e6 for r in R for f in FAM], .9)),
                past_back=sum(1 for r in R if 0 < max(r['long3'].values()) <= 12),
                share={y: {f: st.median(r['share_y'][f][y] for r in R) for f in FAM} for y in ('1945', '1965')})


def fallen(R):
    """The runs where a family ends 1999 holding no neighborhood, by family."""
    out = {}
    for r in R:
        for f in sorted(set(AR.HOME.values())):
            if not any(h == f for h in r['holders_end'].values()): out[f] = out.get(f, 0) + 1
    return out


def fallen_txt(d):
    return ', '.join('%s %d' % (f, n) for f, n in sorted(d.items(), key=lambda t: -t[1])) or 'none'


def row(label, s, base=False):
    return ('| %s | %d of %d | %d | %.1f (%.1f) | %.0f%% (%.0f–%.0f%%) | %.1f | %.1f against %.1f | %s | %d (%d) | %s |'
            ' %s | %s | %s | %d |'
            % (label, s['past'], s['n'], s['long'], s['long_med'], s['long_max'], 100 * s['peak'], 100 * s['peak_lo'],
               100 * s['peak_hi'], s['coal'], s['fed'], s['fed_base'], '—' if base else '%.1f' % s['wars'],
               s['held'], s['away'], s['acts'], '—' if base else '%.1f' % s['cwars'],
               '—' if base else '%.1f' % s['rulings'], '—' if base else '%.1f' % s['imposed'], s['fallen']))


HEAD = ['| Family | Past a third | Above a third for more than half a year | Longest stretch, years: median (most) | '
        'Peak share: median (10th–90th) | Coalition, years | Federal cases, against the design run | Wars it declares |'
        ' Held at 1999 (outside its borough) | Act checks | Coalition wars on it a run | Rulings against it a run |'
        ' Peace imposed in the city a run | Runs where another family ends with nothing |',
        '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else A4.OUT
    B = load(folder, 'jobs_r')
    out = dict(base={f: stats(B, f, B) for f in FAM})
    L = ['# The runaway test', '', '16 seeds each, to 1999, on the rules for jobs at the design values. One family pushes '
         'at a time; the numbers are its own. A stretch above a third of the city\'s power longer than half a year '
         'fails the runaway check.', '']
    L += ['## The design run, no family pushing', ''] + HEAD
    for f in FAM: L.append(row(f, out['base'][f], base=True))
    for key, title in (('run_buy', 'Buying in'), ('run_war', 'Fighting too, from 1931'),
                       ('run_war39', 'Fighting too, from 1939 (8 seeds)'),
                       ('all_war', 'Fighting, against the first reading of the brakes'),
                       ('rules_fw_war', 'Fighting, against the rules'),
                       ('rules_war', 'Fighting, against the rules with a bloc backing its own in any war'),
                       ('rules_buy', 'Buying in, against the rules'),
                       ('rules_fw_war39', 'Fighting from 1939, against the rules'),
                       ('rules_war39', 'Fighting from 1939, against the rules with a bloc backing its own in any war'),
                       ('rules_pay_war39', 'Fighting from 1939, against the rules with the aggressor paying the price '
                                           'of peace for what it took'),
                       ('fw_nocw_war', 'Fighting, against the rules without the coalition\'s wars (8 seeds)'),
                       ('fw_nofm_war', 'Fighting, against the rules without federal heat by share (8 seeds)'),
                       ('fw_noserial_war', 'Fighting, against the rules without the coalition\'s target (8 seeds)'),
                       ('fw_noimpose_war', 'Fighting, against the rules without the imposed peace (8 seeds)')):
        rows = []
        for k, f in CODE.items():
            R = load(folder, '%s_%s' % (key, k))
            if R is None: continue
            s = stats(R, f, B); out['%s_%s' % (key, k)] = s
            rows.append(row(f, s))
        if rows: L += ['', '## ' + title, ''] + HEAD + rows
    # the summary: each push and its brakes, the runs where the pusher stays above a third for more than half a year
    S = []
    for key, push, brakes in SUMMARY:
        got = [(k, f, out.get('%s_%s' % (key, k))) for k, f in CODE.items()]
        if not all(x for _, _, x in got): continue
        n = sum(x['n'] for _, _, x in got)
        top = max(got, key=lambda t: t[2]['long_max'])
        acts = sum(x['act_n'] for _, _, x in got)
        S.append('| %s | %s | %s | %d of %d | %d of %d | %.1f (%s) | %d of %d | %d of %d | %d of %d |' % (
            push, brakes, ' | '.join('%d' % x['long'] for _, _, x in got), sum(x['long'] for _, _, x in got), n,
            sum(x['any_long'] for _, _, x in got), n, top[2]['long_max'], top[1], acts, 20 * n,
            sum(x['self_fallen'] for _, _, x in got), n, sum(x['fallen'] for _, _, x in got), n))
        out['summary_' + key] = dict(long=sum(x['long'] for _, _, x in got), any_long=sum(x['any_long'] for _, _, x in got),
                                     n=n, long_max=top[2]['long_max'], long_fam=top[1], act_n=acts,
                                     self_fallen=sum(x['self_fallen'] for _, _, x in got),
                                     fallen=sum(x['fallen'] for _, _, x in got),
                                     by_fam={f: x['long'] for _, f, x in got},
                                     other_long=sum(x['other_long'] for _, _, x in got),
                                     long8=sum(x['long8'] for _, _, x in got), any8=sum(x['any8'] for _, _, x in got),
                                     acts8=sum(x['acts8'] for _, _, x in got), gone8=sum(x['gone8'] for _, _, x in got),
                                     will8=st.mean(x['will8'] for _, _, x in got),
                                     cwon8=st.mean(x['cwon8'] for _, _, x in got),
                                     cw2y8=sum(x['cw2y8'] for _, _, x in got),
                                     rul8=st.mean(x['rul8'] for _, _, x in got),
                                     s65_8=st.median(v for _, _, x in got for v in x['s65_8']),
                                     o65_8=st.median(v for _, _, x in got for v in x['o65_8']),
                                     other8=sum(x['other8'] for _, _, x in got),
                                     rise8=dict(Counter(g for _, _, x in got for g in x['rise8']).most_common()),
                                     first3_8=[sum(len(x['first3_8']) for _, _, x in got),
                                               st.median(v for _, _, x in got for v in x['first3_8'])
                                               if any(x['first3_8'] for _, _, x in got) else 0],
                                     wars_city=st.mean(x['wars_city'] for _, _, x in got),
                                     imposed=st.mean(x['imposed'] for _, _, x in got),
                                     votes=st.mean(x['votes'] for _, _, x in got),
                                     serial=st.mean(x['serial'] for _, _, x in got),
                                     other=[(f,) + t for _, f, x in got for t in x['other']])
    if S:
        L[4:4] = ['## The pushes and the brakes', '', 'Each cell: the runs where the pushing family stays above a '
                  'third of the city\'s power for more than half a year, of 16 seeds a family (8 for the rules with a '
                  'part off and for fighting from 1939 as built).', '',
                  '| Push | Brakes | Manhattan | Bronx | Queens | Brooklyn | Staten Island | All | Any family above a '
                  'third for more than half a year | Longest stretch, years (pusher) | Act checks | Runs where the '
                  'pusher ends with nothing | Runs where another family ends with nothing |',
                  '|---|---|---|---|---|---|---|---|---|---|---|---|---|'] + S + ['']
    # the share by act
    L += ['', '## The pusher\'s median share of the city\'s power, by act', '',
          '| Push | Brakes | Family | ' + ' | '.join(a for a, _, _ in ACTS) + ' |', '|---|---|---|' + '---|' * len(ACTS)]
    for key, push, brakes in SUMMARY:
        for k, f in CODE.items():
            s = out.get('%s_%s' % (key, k))
            if s is None: continue
            L.append('| %s | %s | %s | %s |' % (push, brakes, f, ' | '.join('%.0f%%' % (100 * x) for x in s['by_act'])))
    # no family pushing
    rows = []
    for name, title in (('jobs_r', 'The design values'), ('jobs_r_s17', 'The design values, seeds 17 to 32'),
                        ('jobs_rules', 'The rules'), ('jobs_rules_s17', 'The rules, seeds 17 to 32'),
                        ('jobs_all', 'The first reading'),
                        ('jobs_dodge', 'Manhattan dodges its income tax'),
                        ('rules_dodge', 'Manhattan dodges, the rules'),
                        ('all_dodge', 'Manhattan dodges, the first reading')):
        R = load(folder, name)
        if R is None: continue
        c = city(R); out['city_' + name] = c
        base = load(folder, {'jobs_rules': 'jobs_r', 'jobs_rules_s17': 'jobs_r_s17'}.get(name, ''))
        if base:
            xs = [r['net_total'][f] / b['net_total'][f] - 1 for r, b in zip(R, base) for f in FAM if b['net_total'][f] > 0]
            c['net_paired'] = (st.median(xs), q(xs, .1), q(xs, .9))
        rows.append('| %s | %d of %d | %d of %d | %d weeks, %s | %.0f%% | %s | %.1f | %.1f | %.1f | %.1f | %.1f | %.1f | '
                    '%s |' % (
            title, c['past'], c['n'], c['any_long'], c['n'], c['top'][0], c['top'][1], 100 * c['peak'], c['acts'],
            c['wars'], c['cwars'], c['imposed'], c['force'], c['away'], c['fed'], fallen_txt(c['fallen'])))
    if rows:
        L += ['', '## No family pushing', '', '| Rules | Runs with a family past a third | Runs with a family above a '
              'third for more than half a year | Longest stretch, family | Top share | Act checks | Wars a run | '
              'Coalition wars a run | Peace imposed a run | Neighborhoods taken by force a run | Home neighborhoods '
              'another family holds at 1999 | Federal cases a run | Runs where a family ends holding nothing |',
              '|---|---|---|---|---|---|---|---|---|---|---|---|---|'] + rows
    # each safeguard off
    tests = sorted(n[:-5] for n in os.listdir(folder) if n.startswith('run_war_') and '_no' in n and n.endswith('.json'))
    if tests:
        L += ['', '## One safeguard off', ''] + HEAD
        for name in tests:
            R = load(folder, name)
            f = pusher(name)
            s = stats(R, f, B); out[name] = s
            L.append(row('%s (%s)' % (f, name.split('_no')[1]), s))
    open(os.path.join(folder, 'run_results.md'), 'w').write('\n'.join(L) + '\n')
    json.dump(out, open(os.path.join(folder, 'run_summary.json'), 'w'), indent=1, sort_keys=True)
    print('\n'.join(L))


if __name__ == '__main__':
    main()
