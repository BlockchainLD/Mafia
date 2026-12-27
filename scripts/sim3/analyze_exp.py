"""Tables for the expansions (econ_out/v4/exp*.json, 16 seeds each, to 1999), against the running costs by rank.

Lansky's stakes by rank (city4.py, by_rank with stakes set): the Don takes the family's seat in a venue and posts a capo
and his crew there, who live at the venue: they take no capo slot at home, and the family makes or hires their men
again. From Act III his capos and underbosses buy the parts with what they hold above a year of their bills, each
taking his part of the returns. A part costs seasons of the family's net, by venue, up to four a venue, and returns a
share of its price a year while the venue lasts; Havana's parts are lost in 1959 and Las Vegas's in 1979. keep's row is
the running costs at the design values, with no stakes, and exp's row the expansions at the design values. The
exp_slot tests put the venue's crew in one of the family's capo slots, as the draft had it.

    python3 -I analyze_exp.py   -> econ_out/v4/exp_results.md and exp_summary.json
"""
import os, sys, json, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import analyze4 as A4
import analyze_rank as AR
import analyze_keep as AK
import importlib.util
_spec = importlib.util.spec_from_file_location('econ_data', os.path.join(HERE, '..', 'econ', 'data.py'))
ED = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(ED)      # the CPI table, from its saved source

OUT, FAM, ACTS = A4.OUT, A4.FAM, AK.ACTS
BASE, DESIGN = 'keep', 'exp'
MAIN = [(BASE, "Running costs, no stakes"), (DESIGN, "The expansions at the design values")]
TESTS = [('exp_slot', "Test: the venue's crew in a capo slot"),
         ('exp_r4', "Test: a part returns 4% a year"),
         ('exp_lv_kept', "Test: Las Vegas's parts are never lost"),
         ('exp_small', "Test: three seasons a part, three a venue"),
         ('exp_don', "Test: the Don's take alone buys the parts"),
         ('exp_act1', "Test: the men buy in from Act I"),
         ('exp_nocrew', "Test: no crew posted at a venue")]
SLOT = [('exp_slot', "The crew in a capo slot"),
        ('exp_slot_nomen', "The slot, but no men leave"),
        ('exp_slot_wing', "The slot, and the AI builds a wing for the crew"),
        ('exp_slot_peace', "The slot, and the AI buys in only at peace"),
        ('exp_slot_spare', "The slot, and a new crew only with two crews to spare"),
        ('exp_slot_recall', "The slot, and the crew comes home for a war")]
SECOND = [(BASE + '_s17', MAIN[0][1]), (DESIGN + '_s17', MAIN[1][1]), ('exp_slot_s17', TESTS[0][1]),
          ('exp_slot_nomen_s17', "Test: the capo slot, but no men leave"), ('exp_nocrew_s17', TESTS[-1][1])]
VEN = ('Havana', 'Las Vegas', 'Atlantic City')
PURSE = AR.PURSE
q, q3, lines, num = AR.q, AR.q3, AR.lines, AK.num
CPI = lambda y: ED.CPI[int(y)] / ED.CPI[1931]


def allcash(r, f):
    return sum(r['rank']['end'][f][X] for X in 'CUD')


def taken(R, B):
    """Paired by seed and family: the share of the cash the run without stakes ends with that this run doesn't."""
    xs = [1 - allcash(r, f) / allcash(b, f) for r, b in zip(R, B) for f in FAM if allcash(b, f) > 0]
    return dict(med=st.median(xs), rng=(q(xs, .1), q(xs, .9)))


def longest(r):
    """The longest stretch, in weeks, that any family stayed above a third of the city's power in a run."""
    ch = [c for c in r['checks'] if c[0] == 'No family above a third for long'][0]
    return int(ch[2].split('longest ')[1].split()[0])


def cessions(R, first_seed):
    """The neighborhoods ceded at a sit-down to end a war: (seed, year, the family that ceded it)."""
    out = []
    for i, r in enumerate(R):
        for t in r['takeovers']:
            if 'by a sit-down' in t[2]:
                out.append((first_seed + i, t[0], t[2].split(' from ')[1].split(' by a sit-down')[0]))
    return out


def permits(R):
    """Atlantic City's permission: the families that paid it, of all, and the median paid ($M)."""
    v = [lines(r, f, 'D', 'spend: permissions') / 1e6 for r in R for f in FAM]
    paid = [x for x in v if x > 0]
    return dict(paid=len(paid), of=len(v), med=st.median(paid) if paid else 0.0)


def stakes(R):
    """A family's stakes over the game, from its parts: medians over families and seeds, $M."""
    out = dict(parts=[], put=[], back=[], lost=[], held=[], net=[], men=[], posted={}, wings=[])
    for r in R:
        P = r['rank'].get('parts')
        for f in FAM:
            ps = P[f] if P else []
            put = sum(p['price'] for p in ps)
            back = sum(lines(r, f, X, 'stakes: returns') for X in 'CUD')
            lost = sum(lines(r, f, X, 'stakes: lost') for X in 'CUD')
            out['parts'].append(len(ps)); out['put'].append(put / 1e6); out['back'].append(back / 1e6)
            out['lost'].append(lost / 1e6); out['held'].append(sum(p['price'] for p in ps if not p['lost']) / 1e6)
            out['net'].append((put - back) / 1e6); out['wings'].append(r['wings'][f])
            if put > 0: out['men'].append(sum(v for p in ps for X, v in p['by'].items() if X in 'CU') / put)
    return dict(parts=st.mean(out['parts']), put=st.median(out['put']), back=st.median(out['back']),
                lost=st.median(out['lost']), held=st.median(out['held']), net=st.median(out['net']),
                net_rng=(q(out['net'], .1), q(out['net'], .9)), put_rng=(q(out['put'], .1), q(out['put'], .9)),
                men=st.median(out['men']) if out['men'] else 0.0, wings=st.mean(out['wings']))


def venues(R, ret):
    """By venue: parts a family (mean), the year of a family's first (median), a part's price ($M, median, in 1931
    dollars and in dollars of the year it was bought), what a family put in, lost and still holds at 1999."""
    out = {}
    for v in VEN:
        n, first, price, day, put, lost, held, years, fourth = [], [], [], [], [], [], [], [], []
        for r in R:
            for f in FAM:
                ps = [p for p in r['rank']['parts'][f] if p['venue'] == v]
                n.append(len(ps)); put.append(sum(p['price'] for p in ps) / 1e6)
                lost.append(sum(p['price'] for p in ps if p['lost']) / 1e6)
                held.append(sum(p['price'] for p in ps if not p['lost']) / 1e6)
                if ps: first.append(min(p['y'] for p in ps))
                if len(ps) >= 4: fourth.append(sorted(p['y'] for p in ps)[3])
                for p in ps:
                    price.append(p['price'] / 1e6); day.append(p['price'] * CPI(p['y']) / 1e6)
        out[v] = dict(n=st.mean(n), first=st.median(first) if first else None, price=st.median(price) if price else 0,
                      day=st.median(day) if day else 0, put=st.median(put), lost=st.median(lost), held=st.median(held),
                      none=sum(1 for x in n if x == 0), fam=len(n), full=len(fourth),
                      fourth=st.median(fourth) if fourth else None, fourth_max=max(fourth) if fourth else None)
    return out


def posted(R):
    """Men posted at the venues, a family's mean a week, by act."""
    out = []
    for i, (a, y0, y1) in enumerate(ACTS):
        wk = (y1 - y0) * 52
        out.append(st.mean(r['rank']['posted'][f][i] / wk for r in R for f in FAM))
    return out


def sinks(R):
    """Where a family's money goes over the game, $M a family, medians: the running costs, the stakes (put in less
    returned), the purchases, the price of peace and the rest the Don spends."""
    run, stake, buys, peace, don = [], [], [], [], []
    for r in R:
        for f in FAM:
            run.append(sum(lines(r, f, X, 'keep: ') for X in 'CUD') / 1e6)
            st_ = sum(lines(r, f, X, 'spend: stakes') for X in 'CUD') - sum(lines(r, f, X, 'stakes: returns') for X in 'CUD')
            stake.append(st_ / 1e6)
            buys.append(sum(lines(r, f, X, 'buy: ') for X in 'CUD') / 1e6 +
                        sum(lines(r, f, X, 'spend: ') for X in 'CU') / 1e6 - sum(lines(r, f, X, 'spend: stakes') for X in 'CU') / 1e6)
            peace.append(lines(r, f, 'D', 'spend: peace') / 1e6)
            don.append((lines(r, f, 'D', 'spend: ') - lines(r, f, 'D', 'spend: peace') - lines(r, f, 'D', 'spend: stakes')) / 1e6)
    return dict(run=st.median(run), stake=st.median(stake), buys=st.median(buys), peace=st.median(peace), don=st.median(don),
                stake_first=sum(1 for a, b, c in zip(stake, buys, run) if a > b) / len(stake))


def family(R):
    """All three purses: what the family keeps after its bills, and the share of it spent on running costs, purchases
    and the stakes less their returns."""
    kept, share = [], []
    for r in R:
        for f in FAM:
            k = sum(lines(r, f, X, 'in: ') + lines(r, f, X, 'bills: ') for X in 'CU') + 0.1 * r['net_total'][f]
            c = sum(lines(r, f, X, 'keep: ') for X in 'CUD')
            b = sum(lines(r, f, X, 'buy: ') + lines(r, f, X, 'spend: ') for X in 'CUD')
            back = sum(lines(r, f, X, 'stakes: returns') for X in 'CUD')
            kept.append(k / 1e6)
            if k > 0: share.append(100 * (c + b - back) / k)
    return dict(kept=st.median(kept), spent=st.median(share), spent_rng=(q(share, .1), q(share, .9)))


def main():
    D = {n: A4.load(n) for n, _ in MAIN}
    assert all(D.values()), [n for n, v in D.items() if not v]
    rows = [(n, lab, D[n]) for n, lab in MAIN]
    for n, lab in TESTS:
        R = A4.load(n)
        if R: rows.append((n, lab, R))
    L = ['# The expansions by rank', '',
         "16 seeds each, 1931 to 1999, run on 27 December 2026. Money in millions of 1931 dollars unless stated. Ranges are "
         "the 10th to 90th percentile over families and seeds. The runs are the running costs at the design values "
         "(keep.json), with Lansky's stakes bought by rank: the Don takes the family's seat in a venue and posts a capo and "
         "his crew there, who live at the venue, in no capo slot at home, and from Act III his capos and underbosses buy "
         "the parts with what they hold above a year of their bills. A part costs seasons of the "
         "family's net (Havana 4, Las Vegas 8, Atlantic City 16), up to four a venue, and returns 2% of its price a year "
         "while the venue lasts; Havana's parts are lost in 1959 and Las Vegas's in 1979.", '']
    summ = {}
    # 1. the checks
    L += ['## The checks', ''] + AR.CHECK_HEAD
    for n, lab, R in rows:
        c = AR.checks(R); summ[n] = dict(checks=c, endings=AK.endings(R)); L.append(AR.check_row(lab, c))
        summ[n]['over3_runs'] = [max(r['over3'].values()) for r in R]
        summ[n]['fails'] = {}
        for r in R:
            for ch in r['checks']:
                if not ch[1]: summ[n]['fails'][ch[0]] = summ[n]['fails'].get(ch[0], 0) + 1
        summ[n]['unguarded'] = st.mean(r['w4']['unguarded_weeks'] for r in R)
        summ[n]['takeovers'] = st.mean(r['stats']['takeovers'] for r in R)
    # 1b. the runaways: runs where a family stays above a third of the city's power for more than 26 weeks running
    L += ['', "## The runs where a family stays above a third", '',
          "Each run that fails the check that no family stays above a third of the city's power for long (more than 26 "
          "weeks running): its seed, the family, and its weeks above a third over the game, with the longest stretch.", '',
          '| Configuration | Runs that fail | Seed, family, weeks |', '|---|---|---|']
    def runaway_rows(R, first_seed):
        out = []
        for i, r in enumerate(R):
            if any(ch[0] == 'No family above a third for long' and not ch[1] for ch in r['checks']):
                f = max(r['over3'], key=r['over3'].get)
                out.append((first_seed + i, f, r['over3'][f], longest(r)))
        return out
    SL = {}
    for n, lab in SLOT:
        R = A4.load(n)
        if R: SL[n] = (lab, R)
    seen = set()
    for n, lab, R in rows + [(n, 'Test: ' + v[0][0].lower() + v[0][1:], v[1]) for n, v in SL.items()]:
        if n in seen: continue
        seen.add(n)
        ra = runaway_rows(R, 1); summ.setdefault(n, {})['runaways'] = ra
        summ[n]['longest'] = [longest(r) for r in R]
        summ[n]['cessions'] = cessions(R, 1)
        L.append('| %s | %d | %s |' % (lab, len(ra), '; '.join('%d, %s, %d (%d running)' % x for x in ra) if ra else '—'))
    # 1c. the capo slot: what it does to the map, and the AI habits tried against it
    L += ['', "## The venue's crew in a capo slot", '',
          "As the draft had it: the venue's crew takes one of the family's eight capo slots, so the family's first "
          "neighborhood held outside its home borough goes without a capo unless it builds a wing, and posted men count "
          "against its soldiers. Wings: built a family over the game, mean. Unguarded weeks: as below. Weeks above a "
          "third: over the 16 runs.", '',
          '| Configuration | Act checks | Taken by force a run | Held by another family at 1999, a run | Wings a family | '
          'Unguarded weeks | Weeks above a third | Runs that fail |', '|---|---|---|---|---|---|---|---|']
    for n, lab, R in [(BASE, MAIN[0][1], D[BASE]), (DESIGN, MAIN[1][1], D[DESIGN])] + [(n, v[0], v[1]) for n, v in SL.items()]:
        c = AR.checks(R); summ.setdefault(n, {})
        summ[n].setdefault('checks', c); summ[n]['wings'] = st.mean(r['wings'][f] for r in R for f in FAM)
        summ[n]['unguarded'] = st.mean(r['w4']['unguarded_weeks'] for r in R)
        L.append('| %s | %d/320 | %.1f | %.1f | %.2f | %.1f | %d | %d |' % (
            lab, c['act_n'], c['force'], c['held'], summ[n]['wings'], summ[n]['unguarded'], c['over3'],
            len(runaway_rows(R, 1))))
    # 2. how wars end
    L += ['', '## How wars end (a run, means)', '',
          "Unguarded weeks: the weeks a neighborhood held outside the home borough had no capo, summed over the "
          "neighborhoods.", '',
          '| Configuration | Peaces paid | Wars at the two-year limit | Ended by a cession | Squeezes | Unguarded weeks |',
          '|---|---|---|---|---|---|']
    for n, lab, R in rows:
        e = summ[n]['endings']
        L.append('| %s | %.1f | %.2f | %.2f | %.2f | %.1f |' % (lab, e['paid'], e['forced'], e['ceded'], e['squeeze'],
                                                            summ[n]['unguarded']))
    # 3. cash at the end
    L += ['', '## Cash at 1999, by purse ($M a family)', '',
          "Years of net: the family's cash over a year of its weekly net in Act VI. Taken: the share of the cash the run "
          "without stakes ends with, family by family and seed by seed, that this run doesn't. Deepest debt: the furthest "
          "any one purse fell below nothing at the end of a year, over the families and seeds.", '',
          '| Configuration | ' + ' | '.join(PURSE.values()) + ' | All three | Years of net | All five families, median | Taken | Deepest debt |',
          '|---|---|---|---|---|---|---|---|---|']
    for n, lab, R in rows:
        c = AK.cash(R)
        low = min(r['rank']['low'][f][X] for r in R for f in FAM for X in 'CUD') / 1e6
        t = taken(R, D[BASE]) if n != BASE else None
        L.append('| %s | %s | %s | %s | %s | %s | %.0f | %s | %s |' % (
            lab, q3(c['cols']['C']), q3(c['cols']['U']), q3(c['cols']['D']), q3(c['all']), q3(c['years']), c['five'],
            ('%.0f%% (%.0f–%.0f%%)' % (100 * t['med'], 100 * t['rng'][0], 100 * t['rng'][1])).replace('-', '−') if t else '—',
            num(low) if low < 0 else 'none'))
        summ[n]['cash'] = {X: st.median(v) for X, v in c['cols'].items()}
        summ[n]['cash'].update(all=st.median(c['all']), all_rng=(q(c['all'], .1), q(c['all'], .9)), five=c['five'],
                               years=st.median(c['years']), years_rng=(q(c['years'], .1), q(c['years'], .9)),
                               below=c['below'], low=low, taken=t)
    # 4. the stakes, a family
    L += ['', "## The parts over the game ($M a family, medians)", '',
          "Put in: the parts' prices. Returned: what the parts paid back. Net: put in less returned, the money that left "
          "the family. Held: the price of the parts still held at 1999. The men's share: of what was put in, the share "
          "the capos and underbosses paid.", '',
          '| Configuration | Parts a family, mean | Put in | Returned | Lost | Held at 1999 | Net | The men\'s share | Wings built a family, mean |',
          '|---|---|---|---|---|---|---|---|---|']
    for n, lab, R in rows:
        s = stakes(R); summ[n]['stakes'] = s; summ[n]['permit'] = permits(R)
        if n != BASE: summ[n]['venues'] = venues(R, None)
        if n == BASE:
            L.append('| %s | — | — | — | — | — | — | — | %.2f |' % (lab, s['wings'])); continue
        L.append('| %s | %.1f | %s | %s | %s | %s | %s (%s–%s) | %.0f%% | %.2f |' % (
            lab, s['parts'], num(s['put']), num(s['back']), num(s['lost']), num(s['held']), num(s['net']),
            num(s['net_rng'][0]), num(s['net_rng'][1]), 100 * s['men'], s['wings']))
    # 5. by venue at the design values
    L += ['', "## The parts by venue, at the design values (a family)", '',
          "A part's price is the median over all parts bought, in 1931 dollars and in dollars of the year it was bought.", '',
          '| Venue | Parts sold | Parts a family, mean | First part, median year | A part, $M | A part, $M of its day | Put in, $M | Lost, $M | Held at 1999, $M | Families without one |',
          '|---|---|---|---|---|---|---|---|---|---|']
    V = venues(D[DESIGN], 0.02); summ['venues'] = V
    OPEN = {'Havana': '1939–1959', 'Las Vegas': '1947–1979', 'Atlantic City': 'from 1978'}
    for v in VEN:
        x = V[v]
        L.append('| %s | %s | %.1f | %s | %.2f | %.2f | %.1f | %.1f | %.1f | %d of %d |' % (
            v, OPEN[v], x['n'], '%.0f' % x['first'] if x['first'] else '—', x['price'], x['day'], x['put'], x['lost'],
            x['held'], x['none'], x['fam']))
    # 6. where the money goes
    L += ['', "## Where a family's money goes over the game ($M a family, medians)", '',
          "Running costs: the capos' and underbosses'. The parts: put in less returned. Purchases: what the three purses "
          "buy outright, with the capos' and underbosses' spending on ammunition, gear, cars and soup kitchens. The Don's "
          "other spending: the IRS, campaigns and permissions. Parts first: the share of families and seeds where the "
          "parts come to more than the purchases.", '',
          '| Configuration | Running costs | The parts | Purchases | The price of peace | The Don\'s other spending | Parts first |',
          '|---|---|---|---|---|---|---|']
    for n, lab, R in rows:
        k = sinks(R); summ[n]['sinks'] = k
        L.append('| %s | %.1f | %s | %.1f | %.1f | %.1f | %s |' % (lab, k['run'], '%.1f' % k['stake'] if n != BASE else '—',
                 k['buys'], k['peace'], k['don'], '%.0f%%' % (100 * k['stake_first']) if n != BASE else '—'))
    # 7. the family's spending
    L += ['', "## The family's spending ($M a family, medians)", '',
          "All three purses: what the family keeps after its bills, and the share of it spent on running costs, purchases "
          "and the parts less their returns.", '',
          '| Configuration | Kept after the bills | Share spent |', '|---|---|---|']
    for n, lab, R in rows:
        F = family(R); summ[n]['family'] = F
        L.append('| %s | %.1f | %.0f%% (%.0f–%.0f%%) |' % (lab, F['kept'], F['spent'], F['spent_rng'][0], F['spent_rng'][1]))
    # 8. the men posted
    L += ['', "## Men posted at the venues (a family's mean a week, by act)", '',
          '| Configuration | ' + ' | '.join('Act ' + a for a, _, _ in ACTS) + ' |', '|---|' + '---|' * len(ACTS)]
    for n, lab, R in rows:
        if n == BASE or 'posted' not in R[0]['rank']: continue
        p = posted(R); summ[n]['posted'] = p
        L.append('| %s | %s |' % (lab, ' | '.join('%.1f' % x for x in p)))
    # 9. cash after each act
    SNAP = ['July 1934', 'June 1939', 'June 1946', 'June 1958', 'May 1971', 'April 1999']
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
    # 10. the second sample
    L += ['', '## A second sample: seeds 17 to 32', ''] + AR.CHECK_HEAD
    summ['second'] = {}
    S2 = {}
    for n, lab in SECOND:
        R = A4.load(n)
        if not R: continue
        S2[n] = R
        c = AR.checks(R)
        summ['second'][n] = dict(checks=c, endings=AK.endings(R), over3_runs=[max(r['over3'].values()) for r in R],
                                 fails={}, unguarded=st.mean(r['w4']['unguarded_weeks'] for r in R))
        for r in R:
            for ch in r['checks']:
                if not ch[1]: summ['second'][n]['fails'][ch[0]] = summ['second'][n]['fails'].get(ch[0], 0) + 1
        cc = AK.cash(R)
        summ['second'][n]['cash'] = dict(all=st.median(cc['all']), years=st.median(cc['years']))
        summ['second'][n]['runaways'] = runaway_rows(R, 17)
        summ['second'][n]['longest'] = [longest(r) for r in R]
        summ['second'][n]['cessions'] = cessions(R, 17)
        L.append(AR.check_row(lab, c))
    B2 = S2.get(BASE + '_s17')
    if B2:
        for n in S2:
            if n != BASE + '_s17':
                summ['second'][n]['taken'] = taken(S2[n], B2)
                summ['second'][n]['stakes'] = stakes(S2[n])
        L += ['', '| Configuration | Peaces paid | Wars at the two-year limit | Ended by a cession | Squeezes | Cash at 1999, $M a family | Years of net | Taken | Runs that fail the runaway check |',
              '|---|---|---|---|---|---|---|---|---|']
        for n, lab in SECOND:
            if n not in S2: continue
            e = summ['second'][n]['endings']; c = summ['second'][n]['cash']; t2 = summ['second'][n].get('taken')
            L.append('| %s | %.1f | %.2f | %.2f | %.2f | %.1f | %.1f | %s | %d |' % (
                lab, e['paid'], e['forced'], e['ceded'], e['squeeze'], c['all'], c['years'],
                '%.0f%%' % (100 * t2['med']) if t2 else '—', len(summ['second'][n]['runaways'])))
    # 11. paired over both samples, against the run without stakes
    if B2:
        L += ['', '## Paired, seed by seed, over both samples', '',
              "Against the run without stakes, seed by seed: the change in neighborhoods taken by force a run, and in home "
              "neighborhoods another family holds at 1999.", '',
              '| Configuration | Seeds | Taken by force (standard error) | More, fewer | Home neighborhoods held at 1999 (standard error) | Runs that fail the runaway check |',
              '|---|---|---|---|---|---|']
        summ['paired_all'] = {}
        ha_ = lambda r: sum(1 for nb, h in r['holders_end'].items() if AR.HOME.get(nb) and h != AR.HOME[nb])
        A = D[BASE] + B2
        for n, lab in [(DESIGN, MAIN[1][1]), ('exp_slot', TESTS[0][1]), ('exp_slot_nomen', "Test: the capo slot, but no men leave"),
                       ('exp_nocrew', TESTS[-1][1])]:
            R1 = D[DESIGN] if n == DESIGN else A4.load(n)
            if not R1 or (n + '_s17') not in S2: continue
            Bn = R1 + S2[n + '_s17']
            p = AK.paired(A, Bn)
            d = [ha_(b) - ha_(a) for a, b in zip(A, Bn)]
            ph = dict(mean=st.mean(d), se=st.stdev(d) / len(d) ** 0.5, n=len(d))
            fails = len(runaway_rows(R1, 1)) + len(summ['second'][n + '_s17']['runaways'])
            summ['paired_all'][n] = dict(force=p, held=ph, fails=fails)
            L.append('| %s | %d | %s (%.1f) | %d, %d | %s (%.1f) | %d of %d |' % (
                lab, p['n'], num(p['mean'], '%+.1f'), p['se'], p['up'], p['down'], num(ph['mean'], '%+.1f'), ph['se'],
                fails, p['n']))
        fails_base = len(runaway_rows(D[BASE], 1)) + len(summ['second'][BASE + '_s17']['runaways'])
        summ['paired_all'][BASE] = dict(fails=fails_base)
        L += ['', "Without stakes, %d of %d runs fail the runaway check." % (fails_base, len(A))]
        summ['paired'] = summ['paired_all'].get(DESIGN, {}).get('force')
        summ['paired_held'] = summ['paired_all'].get(DESIGN, {}).get('held')
    open(os.path.join(OUT, 'exp_results.md'), 'w').write('\n'.join(L) + '\n')
    json.dump(summ, open(os.path.join(OUT, 'exp_summary.json'), 'w'), indent=1, default=str)
    print('\n'.join(L))


if __name__ == '__main__':
    main()
