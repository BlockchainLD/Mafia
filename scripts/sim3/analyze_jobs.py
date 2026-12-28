"""Tables for the rules for jobs (econ_out/v4/jobs*.json, 16 seeds each, to 1999), against the expansions at the design
values (exp.json), which they run on.

The rules (city4.py, the jobs dict of V4): the scores' repeat rule (each doer's count of a kind of score in a
neighborhood in a month: the second draws 1.5 times its heat, the third twice, the fourth and fifth twice and attention,
by the job's level: local, city or federal; the AI goes on to the fifth, as the player can), the skim by take
(cash 3.9%, goods 1.7%, the traits' mix; half the skimmed cash spent where the IRS sees it; skimmed goods add a tenth to
the job's heat), the made soldiers' weekly stipend in the runs of 27 December 2026 ($5 in 1931 money, a twentieth more a grade, off
standing duty; none from 28 December 2026), the
pair on a one-place contract (the partner as lookout), New York's seasons (the 13-week cycle from 1 September 1931) and
the IRS's own case on tax heat alone. The tests: the AI stopping at the third repeat (jobs_stop3), the men's time (jobs_time:
orders fill the associates' days and contracts the pairs', each job at its automated length), no skim, the IRS's old
reading, lighter kick-up floors in a war (morale), and a war's cost tally that sues for peace at two seasons of income.

    python3 -I analyze_jobs.py   -> econ_out/v4/jobs_results.md and jobs_summary.json
"""
import os, sys, json, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import analyze4 as A4
import analyze_rank as AR
import analyze_keep as AK
import analyze_exp as AE

OUT, FAM, ACTS = A4.OUT, A4.FAM, AK.ACTS
BASE, DESIGN = 'exp', 'jobs'
MAIN = [(BASE, "The expansions, without the rules for jobs"), (DESIGN, "The rules for jobs at the design values")]
TESTS = [('jobs_stop3', "Test: the AI stops at the third repeat"),
         ('jobs_time', "Test: the men's time caps their jobs"),
         ('jobs_noskim', "Test: no skim"),
         ('jobs_noirs', "Test: the IRS's own case only when tax heat leads"),
         ('jobs_morale', "Test: kick-up floors 5 points lighter in a war"),
         ('jobs_tally', "Test: sue for peace at two seasons' cost")]
SECOND = [('exp_s17', MAIN[0][1]), ('jobs_s17', MAIN[1][1]), ('jobs_stop3_s17', TESTS[0][1])]
q = AR.q
AN = [a for a, _, _ in ACTS]


def long_runs(R, first):
    """The runs where a family stays above a third of the city's power for more than 26 weeks running: (seed, family,
    the longest stretch in weeks)."""
    out = []
    for i, r in enumerate(R):
        c = [c for c in r['checks'] if c[0] == 'No family above a third for long'][0]
        L = int(c[2].split('longest ')[1].split()[0])
        if L > 26: out.append((first + i, max(r['over3'], key=r['over3'].get), L))
    return out


def passed(R):
    """Runs where a family passes a third of the city's power at all, and of them, those where it falls back within 12
    weeks every time."""
    n = back = 0
    for r in R:
        if max(r['over3'].values()) == 0: continue
        n += 1
        c = [c for c in r['checks'] if c[0] == 'No family above a third for long'][0]
        if int(c[2].split('longest ')[1].split()[0]) <= 12: back += 1
    return n, back


def paired(R, B, fn):
    """Paired by seed and family: the median of fn(run)/fn(base) - 1, with its 10th-90th percentile."""
    xs = [fn(r, f) / fn(b, f) - 1 for r, b in zip(R, B) for f in FAM if fn(b, f) > 0]
    return dict(med=st.median(xs), rng=(q(xs, .1), q(xs, .9)))


def net(r, f): return r['net_total'][f]
def crews(r, f, a): return r['acts'][a][f]['mix'].get('Crews (orders and contracts)', 0.0)


def by_act(R, B, key):
    out = []
    for a in AN:
        if key == 'crews':
            xs = [crews(r, f, a) / crews(b, f, a) - 1 for r, b in zip(R, B) for f in FAM if crews(b, f, a) > 0]
        else:
            xs = [r['acts'][a][f][key] - b['acts'][a][f][key] for r, b in zip(R, B) for f in FAM]
        out.append(st.median(xs))
    return out


def jstats(R):
    """The jobs' bookkeeping, per run (means over seeds): money in 1931 dollars, heat in points."""
    W = [r['jobs']['w4j'] for r in R]
    m = lambda k: st.mean(w[k] for w in W)
    acts = []
    for i, a in enumerate(AN):
        A = [w['acts'][i] for w in W]
        wk = st.mean(x['weeks'] for x in A)
        acts.append(dict(lam_car=st.mean(x['lam_car'] / max(1, x['weeks']) for x in A),
                         lam_truck=st.mean(x['lam_truck'] / max(1, x['weeks']) for x in A),
                         cut_c=st.mean(x['cut_contracts'] / x['contracts'] if x['contracts'] else 0 for x in A),
                         cut_o=st.mean(x['cut_orders'] / x['orders'] if x['orders'] else 0 for x in A),
                         stip_wk=st.mean(x['stipends'] / max(1, x['weeks']) / 5 for x in A),
                         skim_wk=st.mean(x['skim'] / max(1, x['weeks']) / 5 for x in A), weeks=wk))
    return dict(skim_cash=m('skim_cash') / 1e6, skim_goods=m('skim_goods') / 1e6, stipends=m('stipends') / 1e6,
                repeat_share=st.mean(w['repeat_heat'] / w['score_heat'] if w['score_heat'] else 0 for w in W),
                attention={k: st.mean(w['attention'][k] for w in W) for k in ('local', 'city', 'federal')},
                irs_own=m('irs_own'), irs_cases=st.mean(r['w4']['irs_cases'] for r in R),
                irs_joined=st.mean(r['w4']['irs_joined'] for r in R), fed_cases=st.mean(r['federal_cases'] for r in R),
                tally=m('tally_suits'), acts=acts,
                cut_c=m('cut_contracts') / m('contracts') if m('contracts') else 0.0,
                cut_o=m('cut_orders') / m('orders') if m('orders') else 0.0)


ACT_Y = [('I', 1931, 1936), ('II', 1936, 1946), ('III', 1946, 1958), ('IV', 1958, 1970), ('V', 1970, 1985), ('VI', 1985, 2000)]


def wars(R):
    """Wars a run, their median weeks and cost (both sides, $k); each side's spending on the war in weeks of its net
    for the act the war began in (median, 90th percentile, most); and each side's morale at the war's end (mean)."""
    W = [w for r in R for w in r['wars']]
    wk, mor = [], []
    for r in R:
        for w in r['wars']:
            a = next(n for n, y0, y1 in ACT_Y if y0 <= w['start'] < y1)
            for s in (w['a'], w['d']):
                if r['acts'][a][s]['net'] > 0: wk.append(w['cost'][s] / r['acts'][a][s]['net'])
                mor.append(w['morale'][s])
    return dict(n=len(W) / len(R), weeks=st.median(w['weeks'] for w in W) if W else 0,
                cost=st.median(sum(w['cost'].values()) for w in W) / 1e3 if W else 0,
                cost_wk=st.median(wk), cost_wk90=q(wk, .9), cost_wk_max=max(wk), morale=st.mean(mor),
                zero=sum(1 for m in mor if m <= 0) / len(mor))


def irs_runs(R):
    return sum(1 for r in R if r['w4']['irs_cases'] > 0)


def main():
    D = {n: A4.load(n) for n, _ in MAIN}
    assert all(D.values()), [n for n, v in D.items() if not v]
    B = D[BASE]
    rows = [(n, lab, D[n]) for n, lab in MAIN]
    for n, lab in TESTS:
        R = A4.load(n)
        if R: rows.append((n, lab, R))
    summ = {}
    L = ['# The rules for jobs', '',
         "16 seeds each, 1931 to 1999, run on 27 December 2026, on the expansions at the design values (exp.json). Money "
         "in 1931 dollars unless stated. Paired changes are by seed and family against exp, the median with the 10th to "
         "90th percentile.", '']
    L += ['## The checks', ''] + AR.CHECK_HEAD
    for n, lab, R in rows:
        c = AR.checks(R); summ[n] = dict(checks=c, endings=AK.endings(R), long=long_runs(R, 1), passed=passed(R))
        L.append(AR.check_row(lab, c))
    L += ['', '## A second sample', '', 'Seeds 17 to 32.', ''] + AR.CHECK_HEAD
    for n, lab in SECOND:
        R = A4.load(n)
        if not R: continue
        c = AR.checks(R); summ[n] = dict(checks=c, long=long_runs(R, 17), passed=passed(R)); L.append(AR.check_row(lab, c))
    L += ['', '## The runs where a family stays above a third', '',
          "Over both samples: the runs where a family passes a third of the city's power at all, those where it always "
          "falls back within 12 weeks, and each run where it stays above a third for more than 26 weeks running: its "
          "seed, the family and the longest stretch, in weeks.", '',
          '| Configuration | Runs past a third, of 32 | Back within 12 weeks | Seed, family, longest stretch |', '|---|---|---|---|']
    for (n1, lab), n2 in ((MAIN[0], 'exp_s17'), (MAIN[1], 'jobs_s17'), (TESTS[0], 'jobs_stop3_s17')):
        if n1 not in summ or n2 not in summ: continue
        a, b = summ[n1]['passed'], summ[n2]['passed']
        lr = summ[n1]['long'] + summ[n2]['long']
        L.append('| %s | %d | %d | %s |' % (lab, a[0] + b[0], a[1] + b[1],
                                           '; '.join('%d, %s, %d' % x for x in lr) if lr else 'none'))
    L += ['', '## Money and heat against exp', '',
          '| Configuration | Net over the game | Crews\' income, Act I | Act II | Act III | Act VI | Precinct heat, Act I | Act VI | Federal heat, Act VI | Cash at 1999 |',
          '|---|---|---|---|---|---|---|---|---|---|']
    for n, lab, R in rows:
        if n == BASE: continue
        p = paired(R, B, net); cr = by_act(R, B, 'crews'); h = by_act(R, B, 'heat'); fd = by_act(R, B, 'fed')
        cash = paired(R, B, AE.allcash)
        summ[n].update(net=p, crews=cr, heat=h, fed=fd, cash=cash)
        L.append('| %s | ' % lab + ('%+.1f%% (%+.1f to %+.1f) | %+.1f%% | %+.1f%% | %+.1f%% | %+.1f%% | %+.2f | %+.2f | %+.2f | %+.1f%% |' % (
            100 * p['med'], 100 * p['rng'][0], 100 * p['rng'][1], 100 * cr[0], 100 * cr[1], 100 * cr[2], 100 * cr[5],
            h[0], h[5], fd[5], 100 * cash['med'])).replace('-', '−'))
    L += ['', '## The jobs\' own numbers, a run', '',
          '| Configuration | Skimmed cash, $M | Skimmed goods, $M | Stipends, $M | Repeat heat, share of score heat | Attention: local, city, federal | Federal cases | IRS cases | Its own, on tax heat alone | Cases it joined | Runs with an IRS case | Suits on the tally |',
          '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for n, lab, R in rows:
        j = jstats(R) if n != BASE else None
        if n == BASE:
            L.append('| %s | — | — | — | — | — | %.1f | %.1f | — | %.1f | %d | — |' % (
                lab, st.mean(r['federal_cases'] for r in R), st.mean(r['w4']['irs_cases'] for r in R),
                st.mean(r['w4']['irs_joined'] for r in R), irs_runs(R)))
            summ[n].update(fed_cases=st.mean(r['federal_cases'] for r in R), irs_cases=st.mean(r['w4']['irs_cases'] for r in R),
                           irs_runs=irs_runs(R), wars=wars(R))
            continue
        summ[n].update(jobs=j, irs_runs=irs_runs(R), wars=wars(R))
        a = j['attention']
        L.append('| %s | %.2f | %.2f | %.2f | %.1f%% | %.0f, %.0f, %.0f | %.1f | %.1f | %.1f | %.1f | %d | %.1f |' % (
            lab, j['skim_cash'], j['skim_goods'], j['stipends'], 100 * j['repeat_share'], a['local'], a['city'],
            a['federal'], j['fed_cases'], j['irs_cases'], j['irs_own'], j['irs_joined'], irs_runs(R), j['tally']))
    L += ['', '## By act, at the design values and with the men\'s time', '',
          '| Act | Car thefts a month, each associate | Unguarded truck hijacks a month, each pair | A family\'s stipends a week | A family\'s skim a week | Contracts cut by the men\'s time | Orders cut |',
          '|---|---|---|---|---|---|---|']
    jd = summ[DESIGN]['jobs']; jt = summ['jobs_time']['jobs'] if summ.get('jobs_time', {}).get('jobs') else None
    for i, a in enumerate(AN):
        x = jd['acts'][i]
        L.append('| %s | %.2f | %.2f | $%.0f | $%.0f | %s | %s |' % (
            a, x['lam_car'], x['lam_truck'], x['stip_wk'], x['skim_wk'],
            ('%.0f%%' % (100 * jt['acts'][i]['cut_c'])) if jt else '—', ('%.0f%%' % (100 * jt['acts'][i]['cut_o'])) if jt else '—'))
    L += ['', '## Wars', '',
          "A side's spending on a war (its war costs, gear, ammunition and cars) in weeks of its net for the act the war "
          "began in, and its morale at the war's end (0 to 100).", '',
          "| Configuration | Wars a run | Median weeks | Median cost of a war, both sides, $k | A side's spending, weeks of its net: median (90th percentile, most) | Morale at the end, mean | Sides ending at 0 |",
          '|---|---|---|---|---|---|---|']
    for n, lab, R in rows:
        w = summ[n]['wars']
        L.append('| %s | %.1f | %.0f | %.0f | %.1f (%.1f, %.0f) | %.1f | %.0f%% |' % (
            lab, w['n'], w['weeks'], w['cost'], w['cost_wk'], w['cost_wk90'], w['cost_wk_max'], w['morale'], 100 * w['zero']))
    hb = [r['hash_end'] for r in D[DESIGN]]
    summ['_hash_jobs'] = hb
    open(os.path.join(OUT, 'jobs_results.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    json.dump(summ, open(os.path.join(OUT, 'jobs_summary.json'), 'w'), indent=1, default=str)
    print('\n'.join(L))


if __name__ == '__main__':
    main()
