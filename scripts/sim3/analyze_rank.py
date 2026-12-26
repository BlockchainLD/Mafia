"""Tables for the sinks by rank (econ_out/v4/by_rank*.json and the tests, 16 seeds each, to 1999), against v4.

Each week's net, after the bills, splits by §7.9's kick-up rates: a capo keeps his crews' and fronts' earnings but for
his kick-up, an underboss the rest of his neighborhood's earnings but for his, and the Don's take is the treasury. Each
purse buys what §7.1 and §10.1 give its rank (city4.py, by_rank). v4's column is the check run (rank_check.json): v4
through the same purse code with every purchase the treasury's, which gives v4's results seed for seed (asserted below
on the end hashes) and records what the treasury bought, by kind.

    python3 -I analyze_rank.py   -> econ_out/v4/rank_results.md and rank_summary.json
"""
import os, sys, json, statistics as st, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import analyze4 as A4

OUT = A4.OUT
FAM = A4.FAM
MAIN = [('rank_check', "v4: the treasury buys everything", None),
        ('by_rank', "By rank, at §7.9's default rates (capo 20%, underboss 10%)", 0.10),
        ('by_rank_fifth', "By rank, the underboss's rate at 20% (the Don's take a fifth, as v4's treasury)", 0.20)]
TESTS = [('by_rank_empty', "At the default rates, the purses starting empty"),
         ('by_rank_fifth_empty', "At a fifth, the purses starting empty"),
         ('fifth_shops', "At a fifth, the capos buying only their shops and clubs"),
         ('fifth_land', "At a fifth, the underbosses buying only their land and production"),
         ('fifth_kit', "At a fifth, the purses buying only guns, armor, cars and soup kitchens"),
         ('fifth_none', "At a fifth, the purses buying nothing"),
         ('fifth_none_loss', "As above, with v2's rule that the treasury bears a losing week"),
         ('by_rank_reserve', "At the default rates, the family's reserve as v4's in all, split by share")]
SECOND = [('v4_s17', "v4"), ('by_rank_s17', "By rank, at §7.9's default rates"),
          ('by_rank_reserve_s17', "At the default rates, the family's reserve as v4's in all, split by share")]
PURSE = {'C': "Capos' purses", 'U': "Underbosses' purses", 'D': "The Don's treasury"}
ACT_END = [('I', 1934), ('II', 1939), ('III', 1946), ('IV', 1958), ('V', 1971), ('VI', 2000)]   # snapshots at New Year
KINDS = [('Storefronts', ('buy: storefronts',)), ('Housing', ('buy: housing',)), ('Plots', ('buy: plots',)),
         ('Production', ('buy: production',)), ('Social clubs', ('buy: social clubs',)), ('Hideouts', ('buy: hideouts',)),
         ('Compound and wings', ('buy: compound', 'buy: wings')), ('Building levels', ('buy: upgrades',)),
         ('Guns, armor and ammunition', ('spend: gear', 'spend: ammunition')), ('Cars', ('spend: cars',)),
         ('Soup kitchens', ('spend: soup kitchens',)), ('The price of peace', ('spend: peace',)),
         ('Campaigns', ('spend: campaigns',)), ("The IRS's back taxes and fines", ('spend: IRS',))]
HOME = A4.HOME

def q(xs, a):
    xs = sorted(xs); return xs[int(round(a * (len(xs) - 1)))]

def q3(xs, f='%.1f'):
    return ((f + ' (' + f + '–' + f + ')') % (st.median(xs), q(xs, .1), q(xs, .9))).replace('-', '−')

def lines(r, f, X, pre):
    return sum(v for k, v in r['rank']['lines'][f].items() if k.startswith(X + ': ' + pre))

def checks(R):
    gp = sum(1 for r in R for g in r['golden'] if g[1] > 0); gt = sum(len(r['golden']) for r in R)
    cp = sum(1 for r in R for c in r['checks'] if c[1]); ct = sum(len(r['checks']) for r in R)
    force = [sum(1 for t in r['takeovers'] if 'by force' in t[2]) for r in R]
    held = [sum(1 for n, h in r['holders_end'].items() if HOME.get(n) and h != HOME[n]) for r in R]
    return dict(act='%d/%d' % (gp, gt), act_n=gp, other='%d/%d' % (cp, ct), wars=st.mean(len(r['wars']) for r in R),
                force=st.mean(force), force_rng=(min(force), max(force)), held=st.mean(held), held_max=max(held),
                over3=sum(sum(r['over3'].values()) for r in R), coal=sum(sum(r['coal'].values()) for r in R),
                peace=st.median(sum(r['m3'][f].get('spend: peace', 0.0) for f in FAM) for r in R) / 1e6,
                unguarded=st.mean(r['w4'].get('unguarded_weeks', 0) for r in R))

def check_row(lab, c):
    return '| %s | %s | %s | %.0f | %.1f (%d–%d) | %.1f (%d) | %d | %d | %.1f |' % (
        lab, c['act'], c['other'], c['wars'], c['force'], c['force_rng'][0], c['force_rng'][1], c['held'], c['held_max'],
        c['over3'], c['coal'], c['peace'])

CHECK_HEAD = ['| Configuration | Act checks | Other checks | Wars a run | Taken by force a run (range) | Held by another family at 1999, a run (most) | Weeks above a third, 16 runs | Coalition weeks | The price of peace paid, $M a run |',
              '|---|---|---|---|---|---|---|---|---|']

def main():
    D = {n: A4.load(n) for n, _, _ in MAIN}
    assert all(D.values()), [n for n, v in D.items() if not v]
    v4 = A4.load('v4')
    assert [r['hash_end'] for r in D['rank_check']] == [r['hash_end'] for r in v4], 'the check run is not v4'
    L = ['# The sinks by rank', '',
         "16 seeds each, 1931 to 1999, run on 26 December 2026. Money in millions of 1931 dollars. Ranges are the 10th to "
         "90th percentile over families and seeds, unless stated. Each week's net, after the bills, splits by §7.9's "
         "kick-up rates: a capo keeps his crews' and fronts' earnings but for his kick-up, an underboss the rest of his "
         "neighborhood's earnings and the capos' kick-ups but for his own, and the Don's take is the treasury. Each purse "
         "buys what §7.1 and §10.1 give its rank. The family's starting cash is split the same way. v4's rows are its "
         "check run, which gives v4's results seed for seed.", '']
    summ = {}
    # 1. the checks
    L += ['## The checks', ''] + CHECK_HEAD
    for n, lab, _ in MAIN:
        c = checks(D[n]); summ[n] = dict(checks=c); L.append(check_row(lab, c))
    # 2. cash at the end, by purse
    L += ['', '## Cash at 1999, by purse ($M a family)', '',
          '| Configuration | ' + ' | '.join(PURSE.values()) + ' | All three | All five families, median |', '|---|---|---|---|---|---|']
    for n, lab, ku in MAIN:
        R = D[n]
        if ku is None:
            cash = [r['cash_end'][f] / 1e6 for r in R for f in FAM]
            five = st.median(sum(r['cash_end'].values()) for r in R) / 1e6
            L.append('| %s | — | — | %s | %s | %.0f |' % (lab, q3(cash), q3(cash), five))
            summ[n]['cash'] = dict(D=st.median(cash), all=st.median(cash), all5=five, D_rng=(q(cash, .1), q(cash, .9)))
            continue
        cols = {X: [r['rank']['end'][f][X] / 1e6 for r in R for f in FAM] for X in 'CUD'}
        allx = [sum(r['rank']['end'][f][X] for X in 'CUD') / 1e6 for r in R for f in FAM]
        five = st.median(sum(r['rank']['end'][f][X] for f in FAM for X in 'CUD') for r in R) / 1e6
        L.append('| %s | %s | %s | %s | %s | %.0f |' % (lab, q3(cols['C']), q3(cols['U']), q3(cols['D']), q3(allx), five))
        summ[n]['cash'] = {X: st.median(v) for X, v in cols.items()}
        summ[n]['cash'].update(all=st.median(allx), all5=five, all_rng=(q(allx, .1), q(allx, .9)),
                               **{X + '_rng': (q(v, .1), q(v, .9)) for X, v in cols.items()},
                               below=st.median([(r['rank']['end'][f]['C'] + r['rank']['end'][f]['U']) /
                                                max(1.0, sum(r['rank']['end'][f][X] for X in 'CUD')) for r in R for f in FAM]))
    # 3. each purse over the game
    L += ['', "## Each purse over the game ($M a family, medians)", '',
          "The take is the purse's share of each week's earnings; the bills, its share of the family's bills; what it "
          "buys, its purchases; and the share spent, what it buys over what it keeps after its bills. The Don's take is "
          "after the bills already.", '',
          '| Configuration | Purse | Take | Bills | Buys | Share spent | Cash at 1999 |', '|---|---|---|---|---|---|---|']
    for n, lab, ku in MAIN:
        R = D[n]; summ[n]['purse'] = {}
        for X in ('CUD' if ku is not None else 'D'):
            if X == 'D':
                take = [(ku or 0.2) * r['net_total'][f] / 1e6 for r in R for f in FAM]; bills = [0.0] * len(take)
            else:
                take = [(lines(r, f, X, 'in: ') + lines(r, f, X, 'production sold')) / 1e6 for r in R for f in FAM]
                bills = [lines(r, f, X, 'bills: ') / 1e6 for r in R for f in FAM]
            buys = [(lines(r, f, X, 'buy: ') + lines(r, f, X, 'spend: ')) / 1e6 for r in R for f in FAM]
            share = [100 * b / (t + bl) for b, t, bl in zip(buys, take, bills) if t + bl > 0]
            end = [(r['rank']['end'][f][X] if ku is not None else r['cash_end'][f]) / 1e6 for r in R for f in FAM]
            L.append('| %s | %s | %.1f | %s | %.1f | %.0f%% | %.1f |' % (
                n, PURSE[X], st.median(take), '%.1f' % st.median(bills) if X != 'D' else '—', st.median(buys),
                st.median(share), st.median(end)))
            summ[n]['purse'][X] = dict(take=st.median(take), bills=st.median(bills), buys=st.median(buys),
                                       share=st.median(share), share_rng=(q(share, .1), q(share, .9)), end=st.median(end))
    # 4. what each purse buys, by kind
    L += ['', "## What each purse buys, by kind ($M a run, all five families, medians)", '',
          '| Kind | v4 treasury | By rank: capos | underbosses | the Don | At a fifth: capos | underbosses | the Don |',
          '|---|---|---|---|---|---|---|---|']
    summ['kinds'] = {}
    for lab, keys in KINDS:
        row = []; vals = {}
        v4s = st.median(sum(lines(r, f, 'D', k) for f in FAM for k in keys) for r in D['rank_check']) / 1e6
        row.append('%.2f' % v4s if v4s else '—'); vals['v4'] = v4s
        for n in ('by_rank', 'by_rank_fifth'):
            for X in 'CUD':
                v = st.median(sum(lines(r, f, X, k) for f in FAM for k in keys) for r in D[n]) / 1e6
                vals['%s %s' % (n, X)] = v; row.append('%.2f' % v if v else '—')
        summ['kinds'][lab] = vals
        L.append('| %s | %s |' % (lab, ' | '.join(row)))
    tot = {n: st.median(sum(lines(r, f, X, 'buy: ') + lines(r, f, X, 'spend: ') for f in FAM for X in 'CUD') for r in D[n]) / 1e6
           for n in ('rank_check', 'by_rank', 'by_rank_fifth')}
    L.append('| **All of it** | %.1f | %s | — | — | %s | — | — |' % (tot['rank_check'], '%.1f in all' % tot['by_rank'], '%.1f in all' % tot['by_rank_fifth']))
    summ['bought_all'] = tot
    # 5. cash by act
    L += ['', "## Cash at each act's end ($M, all five families, medians)", '',
          '| Configuration | Purse | ' + ' | '.join(a for a, _ in ACT_END) + ' |', '|---|---|' + '---|' * len(ACT_END)]
    summ['acts'] = {}
    for n, lab, ku in MAIN:
        R = D[n]
        for i, X in enumerate('CUD'):
            if ku is None and X != 'D': continue
            row = []
            for a, yr in ACT_END:
                wk = (yr - 1931) * 52; xs = []
                for r in R:
                    tot_ = 0.0
                    for f in FAM:
                        ys = [t for t in r['rank']['year'][f] if t[0] <= wk]
                        tot_ += ys[-1][1 + i] if ys else 0.0
                    xs.append(tot_)
                row.append(st.median(xs) / 1e6)
            summ['acts']['%s %s' % (n, X)] = row
            L.append('| %s | %s | %s |' % (n, PURSE[X], ' | '.join('%.1f' % v for v in row)))
    # 6. clean cash and debt
    L += ['', '## Clean cash and debt', '']
    for n, lab, ku in MAIN[1:]:
        R = D[n]
        cfr = [r['rank']['end'][f]['C_clean'] / r['rank']['end'][f]['C'] for r in R for f in FAM if r['rank']['end'][f]['C'] > 0]
        ufr = [r['rank']['end'][f]['U_clean'] / r['rank']['end'][f]['U'] for r in R for f in FAM if r['rank']['end'][f]['U'] > 0]
        low = {X: min(r['rank']['low'][f][X] for r in R for f in FAM) for X in 'CUD'}
        crew = [r['rank']['crew_share'][f] for r in R for f in FAM]
        L.append("- **%s:** clean cash is %s of the capos' purses and %s of the underbosses' at 1999 (median); the lowest any "
                 "purse stood at a year's end: capos %.1f, underbosses %.1f, the Don %.1f ($M); the crews' share of the last "
                 "week's income %s." % (n, '%.0f%%' % (100 * st.median(cfr)), '%.0f%%' % (100 * st.median(ufr)),
                                        low['C'] / 1e6, low['U'] / 1e6, low['D'] / 1e6, q3(crew, '%.2f')))
        summ[n]['clean'] = dict(C=st.median(cfr), U=st.median(ufr), low=low, crew=st.median(crew))
    # 7. the tests
    L += ['', '## The tests', '', "Each changes one thing from the runs above, and what the purses don't buy the Don does; v4's row is repeated for comparison.", ''] + CHECK_HEAD
    L.append(check_row(MAIN[0][1], summ['rank_check']['checks']))
    summ['tests'] = {}
    for n, lab in TESTS:
        R = A4.load(n)
        if not R: continue
        c = checks(R); summ['tests'][n] = c
        if 'rank' in R[0]:
            c['cash'] = {X: st.median(r['rank']['end'][f][X] / 1e6 for r in R for f in FAM) for X in 'CUD'}
        L.append(check_row(lab, c))
    # 8. a second sample
    L += ['', '## A second sample: seeds 17 to 32', ''] + CHECK_HEAD
    summ['second'] = {}
    for n, lab in SECOND:
        R = A4.load(n)
        if not R: continue
        c = checks(R); summ['second'][n] = c
        if 'rank' in R[0]:
            c['cash'] = {X: st.median(r['rank']['end'][f][X] / 1e6 for r in R for f in FAM) for X in 'CUD'}
        else:
            c['cash'] = dict(D=st.median(r['cash_end'][f] / 1e6 for r in R for f in FAM))
        L.append(check_row(lab, c))
    open(os.path.join(OUT, 'rank_results.md'), 'w').write('\n'.join(L) + '\n')
    json.dump(summ, open(os.path.join(OUT, 'rank_summary.json'), 'w'), indent=1, default=str)
    print('\n'.join(L))

if __name__ == '__main__':
    main()
