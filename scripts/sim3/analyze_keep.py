"""Tables for the running costs (econ_out/v4/keep*.json, 16 seeds each, to 1999), against the sinks by rank.

Out of each week's take, after his bills and kick-up, each capo pays a share for his crew's kit and his fronts, and
each underboss for his neighborhood's buildings and supply chains, at a share that rises each act; a losing week costs
nothing and its loss comes off the next weeks' take first; the money leaves the families' economy (city4.py, by_rank
with keep). by_rank's row is the sinks-by-rank run, with no running costs, and keep's row the design values.

    python3 -I analyze_keep.py   -> econ_out/v4/keep_results.md and keep_summary.json
"""
import os, sys, json, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import analyze4 as A4
import analyze_rank as AR

OUT = A4.OUT
FAM = A4.FAM
ACTS = [('I', 1931.5, 1934.0), ('II', 1934.0, 1939.0), ('III', 1939.0, 1946.0),
        ('IV', 1946.0, 1958.0), ('V', 1958.0, 1971.0), ('VI', 1971.0, 2000.0)]      # econ/data.py
DESIGN = 'keep'                     # the design values: none in Acts I and II, then 20%, 40%, 60% and 80%
MAIN = [('by_rank', "By rank, no running costs"), (DESIGN, "Running costs at the design values")]
GRID = [('keep_early10', "A tenth in Acts I and II, then the design values"),
        ('keep_50_4', "From Act I: 50%, rising 4 points an act to 70%")]
TESTS = [('keep_t_capos', "Test: as the row above, the capos alone paying"),
         ('keep_t_under', "Test: as above, the underbosses alone paying"),
         ('keep_before', "Test: the design values paid before the kick-up, so that the Don's take pays them too")]
SECOND = [('by_rank_s17', "By rank, no running costs"), (DESIGN + '_s17', "Running costs at the design values")]
PURSE = AR.PURSE
q, q3, lines = AR.q, AR.q3, AR.lines

def num(x, f='%.1f'):
    return (f % x).replace('-', '−')

def endings(R):
    return dict(paid=st.mean(r['w4']['peace_paid'] for r in R), forced=st.mean(r['w4']['peace_forced'] for r in R),
                ceded=st.mean(r['w4']['peace_ceded'] for r in R),
                squeeze=st.mean(sum(1 for t in r.get('takeovers', []) if t[1] in FAM and 'by force' not in t[2]) for r in R))

def cash(R):
    cols = {X: [r['rank']['end'][f][X] / 1e6 for r in R for f in FAM] for X in 'CUD'}
    allx = [sum(r['rank']['end'][f][X] for X in 'CUD') / 1e6 for r in R for f in FAM]
    years = [sum(r['rank']['end'][f][X] for X in 'CUD') / max(1.0, 52 * r['acts']['VI'][f]['net']) for r in R for f in FAM]
    five = st.median(sum(r['rank']['end'][f][X] for f in FAM for X in 'CUD') for r in R) / 1e6
    below = st.median([(r['rank']['end'][f]['C'] + r['rank']['end'][f]['U']) /
                       max(1.0, sum(r['rank']['end'][f][X] for X in 'CUD')) for r in R for f in FAM])
    return dict(cols=cols, all=allx, years=years, five=five, below=below)

def purse(R, X):
    take = [lines(r, f, X, 'in: ') / 1e6 for r in R for f in FAM]
    bills = [lines(r, f, X, 'bills: ') / 1e6 for r in R for f in FAM]
    keep = [lines(r, f, X, 'keep: ') / 1e6 for r in R for f in FAM]
    buys = [(lines(r, f, X, 'buy: ') + lines(r, f, X, 'spend: ')) / 1e6 for r in R for f in FAM]
    kept = [t + b for t, b in zip(take, bills)]
    spent = [100 * (k + b) / x for k, b, x in zip(keep, buys, kept) if x > 0]
    run = [100 * k / x for k, x in zip(keep, kept) if x > 0]
    end = [r['rank']['end'][f][X] / 1e6 for r in R for f in FAM]
    return dict(take=st.median(take), bills=st.median(bills), keep=st.median(keep), buys=st.median(buys),
                kept=st.median(kept), run=st.median(run), spent=st.median(spent), spent_rng=(q(spent, .1), q(spent, .9)),
                end=st.median(end))

def by_act(R, X):
    """A purse's week in each act, a family's median: its take after bills, its running costs, and what it has left
    after them and its purchases."""
    out = []
    for i, (a, y0, y1) in enumerate(ACTS):
        wk = (y1 - y0) * 52
        take = [r['rank']['acts'][f][X]['take'][i] / wk for r in R for f in FAM]
        keep = [r['rank']['acts'][f][X]['keep'][i] / wk for r in R for f in FAM]
        buy = [r['rank']['acts'][f][X]['buy'][i] / wk for r in R for f in FAM]
        left = [t - k - b for t, k, b in zip(take, keep, buy)]
        share = [100 * k / t for k, t in zip(keep, take) if t > 0]
        out.append(dict(act=a, take=st.median(take), keep=st.median(keep), buy=st.median(buy), left=st.median(left),
                        share=st.median(share)))
    return out

def paired(A, B):
    fa = {r['seed']: sum(1 for t in r['takeovers'] if 'by force' in t[2]) for r in A} if 'seed' in A[0] else None
    xa = [sum(1 for t in r['takeovers'] if 'by force' in t[2]) for r in A]
    xb = [sum(1 for t in r['takeovers'] if 'by force' in t[2]) for r in B]
    d = [b - a for a, b in zip(xa, xb)]
    return dict(mean=st.mean(d), sd=st.stdev(d), se=st.stdev(d) / len(d) ** 0.5, up=sum(1 for x in d if x > 0),
                down=sum(1 for x in d if x < 0), n=len(d))

def main():
    D = {n: A4.load(n) for n, _ in MAIN}
    assert all(D.values()), [n for n, v in D.items() if not v]
    off = A4.load('keep_t_capos')
    if off:                           # the capos' running costs change nothing but their cash: the same map, seed for seed
        assert [(r['takeovers'], r['holders_end'], r['golden'], r['checks'], r['hash_end']) for r in off] == \
            [(r['takeovers'], r['holders_end'], r['golden'], r['checks'], r['hash_end']) for r in D['by_rank']], \
            'the capos-only test moves the map'
    under, both = A4.load('keep_t_under'), A4.load('keep_50_4')
    if under and both:                # and the underbosses' alone give what both give
        assert [(r['takeovers'], r['holders_end'], r['golden'], r['checks'], r['hash_end']) for r in under] == \
            [(r['takeovers'], r['holders_end'], r['golden'], r['checks'], r['hash_end']) for r in both], \
            'the underbosses-only test differs'
    L = ['# Running costs by rank', '',
         "16 seeds each, 1931 to 1999, run on 27 December 2026. Money in millions of 1931 dollars unless stated. Ranges are "
         "the 10th to 90th percentile over families and seeds. The runs are the sinks by rank (by_rank.json), with each "
         "capo and underboss paying a share of his week's take, after his bills and his kick-up, to keep up what he runs: "
         "the capos their crews' kit and their fronts, the underbosses their neighborhoods' buildings and supply chains. "
         "The money leaves the families' economy. A losing week costs nothing, and its loss comes off the next weeks' "
         "take first.", '']
    summ = {}
    # 1. the checks
    L += ['## The checks', ''] + AR.CHECK_HEAD
    rows = [(n, lab, D[n]) for n, lab in MAIN]
    for n, lab in GRID:
        R = A4.load(n)
        if R: rows.append((n, lab, R))
    for n, lab in TESTS:
        R = A4.load(n)
        if R: rows.append((n, lab, R))
    for n, lab, R in rows:
        c = AR.checks(R); summ[n] = dict(checks=c, endings=endings(R)); L.append(AR.check_row(lab, c))
        summ[n]['over3_runs'] = [max(r['over3'].values()) for r in R]     # each run's most weeks above a third, one family
        summ[n]['fails'] = {}                                             # each other check: the seeds it fails in
        for r in R:
            for ch in r['checks']:
                if not ch[1]: summ[n]['fails'][ch[0]] = summ[n]['fails'].get(ch[0], 0) + 1
    # 2. how wars end
    L += ['', '## How wars end (a run, means)', '',
          '| Configuration | Peaces paid | Wars at the two-year limit | Ended by a cession | Squeezes |', '|---|---|---|---|---|']
    for n, lab, R in rows:
        e = summ[n]['endings']
        L.append('| %s | %.1f | %.2f | %.2f | %.2f |' % (lab, e['paid'], e['forced'], e['ceded'], e['squeeze']))
    # 3. cash at the end
    L += ['', '## Cash at 1999, by purse ($M a family)', '',
          "Years of net: the family's cash over a year of its weekly net in Act VI.", '',
          "Deepest debt: the furthest any one purse fell below nothing at the end of a year, over the families and seeds.", '',
          '| Configuration | ' + ' | '.join(PURSE.values()) + ' | All three | Years of net | All five families, median | Deepest debt |',
          '|---|---|---|---|---|---|---|---|']
    for n, lab, R in rows:
        if 'rank' not in R[0]: continue
        c = cash(R)
        low = min(r['rank']['low'][f][X] for r in R for f in FAM for X in 'CUD') / 1e6
        L.append('| %s | %s | %s | %s | %s | %s | %.0f | %s |' % (lab, q3(c['cols']['C']), q3(c['cols']['U']), q3(c['cols']['D']),
                                                       q3(c['all']), q3(c['years']), c['five'], num(low) if low < 0 else 'none'))
        summ[n]['cash'] = {X: st.median(v) for X, v in c['cols'].items()}
        summ[n]['cash'].update(all=st.median(c['all']), all_rng=(q(c['all'], .1), q(c['all'], .9)), five=c['five'],
                               years=st.median(c['years']), years_rng=(q(c['years'], .1), q(c['years'], .9)),
                               below=c['below'], low=low, **{X + '_rng': (q(v, .1), q(v, .9)) for X, v in c['cols'].items()})
    # 4. each purse over the game
    L += ['', "## The capos' and underbosses' purses over the game ($M a family, medians)", '',
          "What it keeps is its take after its bills; the running costs and the share spent (running costs and purchases) "
          "are of that.", '',
          '| Configuration | Purse | Take | Bills | Kept | Running costs | Purchases | Running costs, share | Share spent | Cash at 1999 |',
          '|---|---|---|---|---|---|---|---|---|---|']
    for n, lab, R in rows:
        if 'rank' not in R[0]: continue
        summ[n]['purse'] = {}
        for X in 'CU':
            p = purse(R, X); summ[n]['purse'][X] = p
            L.append('| %s | %s | %s | %s | %s | %s | %s | %s | %.0f%% (%.0f–%.0f%%) | %s |' % (
                lab if X == 'C' else '', PURSE[X], num(p['take']), num(p['bills']), num(p['kept']), num(p['keep']) if p['keep'] else '—',
                num(p['buys']), '%.0f%%' % p['run'] if p['keep'] else '—', p['spent'], p['spent_rng'][0], p['spent_rng'][1], num(p['end'])))
    # 4b. the family as a whole: what it spends of what it keeps after its bills, the Don's take included
    L += ['', "## The family's spending ($M a family, medians)", '',
          "All three purses: what the family keeps after its bills (the capos' and underbosses' take after their bills, "
          "and the Don's take, a tenth of the net), and the share of it spent on running costs and purchases.", '',
          '| Configuration | Kept after the bills | Running costs | Purchases | Share spent |', '|---|---|---|---|---|']
    for n, lab, R in rows:
        if 'rank' not in R[0]: continue
        kept, keep, buys, share = [], [], [], []
        for r in R:
            for f in FAM:
                k = sum(lines(r, f, X, 'in: ') + lines(r, f, X, 'bills: ') for X in 'CU') + 0.1 * r['net_total'][f]
                c = sum(lines(r, f, X, 'keep: ') for X in 'CUD')
                b = sum(lines(r, f, X, 'buy: ') + lines(r, f, X, 'spend: ') for X in 'CUD')
                kept.append(k / 1e6); keep.append(c / 1e6); buys.append(b / 1e6)
                if k > 0: share.append(100 * (c + b) / k)
        summ[n]['family'] = dict(kept=st.median(kept), keep=st.median(keep), buys=st.median(buys), spent=st.median(share),
                                 spent_rng=(q(share, .1), q(share, .9)))
        L.append('| %s | %.1f | %s | %.1f | %.0f%% (%.0f–%.0f%%) |' % (lab, st.median(kept), '%.1f' % st.median(keep)
                 if st.median(keep) else '—', st.median(buys), st.median(share), q(share, .1), q(share, .9)))
    # 5. a week by act
    L += ['', "## The capos' and underbosses' week, by act ($ a week, a family's purse, medians)", '',
          "Kept: the take after bills. Left: what stays in the purse after the running costs and purchases.", '',
          '| Purse | ' + ' | '.join('Act ' + a for a, _, _ in ACTS) + ' |', '|---|' + '---|' * len(ACTS)]
    for n in (DESIGN,):
        R = D[n]
        if 'acts' not in R[0]['rank']: continue
        summ[n]['acts'] = {}
        for X in 'CU':
            A = by_act(R, X); summ[n]['acts'][X] = A
            for key, lab in (('take', 'kept'), ('keep', 'running costs'), ('left', 'left')):
                L.append('| %s, %s | %s |' % (PURSE[X], lab, ' | '.join('{:,.0f}'.format(a[key]).replace('-', '−') for a in A)))
            L.append('| %s, running costs over kept | %s |' % (PURSE[X], ' | '.join('%.0f%%' % a['share'] for a in A)))
    # 5b. where the cash builds up: each purse at each act's end, all five families
    SNAP = ['July 1934', 'June 1939', 'June 1946', 'June 1958', 'May 1971', 'April 1999']   # week (yr − 1931) × 52's snapshot
    L += ['', "## Cash after each act ($M, all five families, medians)", '',
          "At the yearly snapshot that follows each act's end: the snapshots fall 52 weeks apart from 6 July 1931.", '',
          '| Configuration | Purse | ' + ' | '.join(SNAP) + ' |', '|---|---|' + '---|' * len(SNAP)]
    summ['act_end'] = {}
    for n, lab in MAIN:
        R = D[n]
        for i, X in enumerate('CUD'):
            row = []
            for a, yr in AR.ACT_END:
                wk = (yr - 1931) * 52; xs = []
                for r in R:
                    tot_ = 0.0
                    for f in FAM:
                        ys = [t for t in r['rank']['year'][f] if t[0] <= wk]
                        tot_ += ys[-1][1 + i] if ys else 0.0
                    xs.append(tot_)
                row.append(st.median(xs) / 1e6)
            summ['act_end']['%s %s' % (n, X)] = row
            L.append('| %s | %s | %s |' % (lab if X == 'C' else '', PURSE[X], ' | '.join(num(v) for v in row)))
    # 6. what the purses buy, by kind
    L += ['', "## What each purse buys, by kind ($M a run, all five families, medians)", '',
          '| Kind | No running costs: capos | underbosses | the Don | Design values: capos | underbosses | the Don |',
          '|---|---|---|---|---|---|---|']
    summ['kinds'] = {}
    for lab, keys in AR.KINDS:
        row = []; vals = {}
        for n, _ in MAIN:
            for X in 'CUD':
                v = st.median(sum(lines(r, f, X, k) for f in FAM for k in keys) for r in D[n]) / 1e6
                vals['%s %s' % (n, X)] = v; row.append('%.2f' % v if v else '—')
        summ['kinds'][lab] = vals
        L.append('| %s | %s |' % (lab, ' | '.join(row)))
    tot = {n: st.median(sum(lines(r, f, X, 'buy: ') + lines(r, f, X, 'spend: ') for f in FAM for X in 'CUD') for r in D[n]) / 1e6
           for n, _ in MAIN}
    L.append('| **All of it** | %.1f in all | — | — | %.1f in all | — | — |' % (tot['by_rank'], tot[DESIGN]))
    summ['bought_all'] = tot
    # 6b. why: the underbosses' ground and who takes it
    L += ['', "## Who buys the family's ground ($M a run, all five families, medians), and who wins", '',
          "The underbosses buy the plots and housing on their own ground; the Don buys on another family's (§16).", '',
          "| Configuration | Underbosses' plots | Underbosses' housing | The Don's plots on another's ground | The Don's housing there | The price of peace paid | Brooklyn's wars won a run | Brooklyn's neighborhoods at 1999, median |",
          '|---|---|---|---|---|---|---|---|']
    summ['mech'] = {}
    for n, lab in [('by_rank', MAIN[0][1]), ('keep_50_4', GRID[1][1]), ('keep_t_under', TESTS[1][1]), (DESIGN, MAIN[1][1])]:
        R = A4.load(n)
        if not R: continue
        med = lambda X, k: st.median(sum(lines(r, f, X, k) for f in FAM) for r in R) / 1e6
        bk = [sum(1 for h in r['holders_end'].values() if h == 'Brooklyn') for r in R]
        won = st.mean(sum(1 for w in r['wars'] if w.get('winner') == 'Brooklyn') for r in R)
        m = dict(U_plots=med('U', 'buy: plots'), U_housing=med('U', 'buy: housing'), D_plots=med('D', 'buy: plots'),
                 D_housing=med('D', 'buy: housing'), peace=med('D', 'spend: peace'), bk_won=won, bk_end=st.median(bk),
                 bk_ten=sum(1 for x in bk if x >= 10), bk_max=max(bk), n=len(R))
        summ['mech'][n] = m
        L.append('| %s | %.1f | %.1f | %.1f | %.1f | %.1f | %.1f | %.0f |' % (lab, m['U_plots'], m['U_housing'], m['D_plots'],
                 m['D_housing'], m['peace'], m['bk_won'], m['bk_end']))
    # 7. the second sample
    L += ['', '## A second sample: seeds 17 to 32', ''] + AR.CHECK_HEAD
    summ['second'] = {}
    S2 = {}
    for n, lab in SECOND:
        R = A4.load(n)
        if not R: continue
        S2[n] = R
        c = AR.checks(R); summ['second'][n] = dict(checks=c, endings=endings(R), over3_runs=[max(r['over3'].values()) for r in R])
        summ['second'][n]['fails'] = {}
        for r in R:
            for ch in r['checks']:
                if not ch[1]: summ['second'][n]['fails'][ch[0]] = summ['second'][n]['fails'].get(ch[0], 0) + 1
        if 'rank' in R[0]: summ['second'][n]['cash'] = dict(all=st.median(cash(R)['all']), years=st.median(cash(R)['years']))
        L.append(AR.check_row(lab, c))
    if len(S2) == 2:
        L += ['', '| Configuration | Peaces paid | Wars at the two-year limit | Ended by a cession | Squeezes | Cash at 1999, $M a family | Years of net |',
              '|---|---|---|---|---|---|---|']
        for n, lab in SECOND:
            e = summ['second'][n]['endings']; c = summ['second'][n]['cash']
            L.append('| %s | %.1f | %.2f | %.2f | %.2f | %.1f | %.1f |' % (lab, e['paid'], e['forced'], e['ceded'], e['squeeze'], c['all'], c['years']))
    # 8. paired over both samples
    if len(S2) == 2:
        A = D['by_rank'] + S2['by_rank_s17']; B = D[DESIGN] + S2[DESIGN + '_s17']
        p = paired(A, B); summ['paired'] = p
        L += ['', '## Paired, seed by seed', '',
              "- Taken by force, the design values against no running costs, over %d seeds: %s a run (sd %.1f, standard "
              "error %.1f); more in %d seeds, fewer in %d." % (p['n'], num(p['mean'], '%+.1f'), p['sd'], p['se'], p['up'], p['down'])]
    open(os.path.join(OUT, 'keep_results.md'), 'w').write('\n'.join(L) + '\n')
    json.dump(summ, open(os.path.join(OUT, 'keep_summary.json'), 'w'), indent=1, default=str)
    print('\n'.join(L))

if __name__ == '__main__':
    main()
