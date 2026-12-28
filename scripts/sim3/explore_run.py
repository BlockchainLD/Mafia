"""The readings of the brakes the runaway test tried before it settled on its rules, four seeds a push, to 1999
(sixteen for iat_fear, tried after).
Each variant overrides the first reading (harness4.BRAKES['all']) of the named configuration.

    python3 -I -B explore_run.py run <out.json> <end> <config>:<variant>:<first seed>-<last seed> ...
    python3 -I -B explore_run.py summary <folder> <in.json> ...   -> <folder>/run_explore.md and run_explore.json
"""
import os, sys, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CW = dict(lend=1 / 3, weak=0.12, friend=30.0, strength=0.8)
CR = dict(weeks=13, weak=0.12, friend=30.0, defy=False, repeat=2, years=5.0)
CI = dict(CR, all_wars=True, coalition_too=True)
VARIANTS = {
    'cr_noserial': (dict(coalition_war=None, fed_mult=None, commission_rule=dict(CR, repeat=99)),
        "The Commission's ruling on a war without a grievance, alone"),
    'fm_cr': (dict(coalition_war=None, commission_rule=dict(CR, repeat=99)),
        'That ruling and federal heat by share'),
    'all_noserial': (dict(commission_rule=dict(CR, repeat=99)),
        "The first reading without the coalition's target"),
    'open60': (dict(coalition_war=dict(CW, friend=60.0), commission_rule=dict(CR, repeat=99)),
        "No target; the coalition open to the leader's friends below the friendship line (60)"),
    'open60_half': (dict(coalition_war=dict(CW, friend=60.0, lend=0.5), commission_rule=dict(CR, repeat=99)),
        'No target; open to friends; members lend half their men'),
    'open60_full': (dict(coalition_war=dict(CW, friend=60.0, lend=1.0), commission_rule=dict(CR, repeat=99)),
        'No target; open to friends; members lend all their men'),
    'open60_half_restore': (dict(coalition_war=dict(CW, friend=60.0, lend=0.5, restore=True),
                                 commission_rule=dict(CR, repeat=99)),
        "No target; open to friends, lending half; a coalition's war ends, all given back, once the leader is no longer its target"),
    'endrestore': (dict(commission_rule=dict(CR, repeat=99), end_restore=True),
        'No target; the two-year end gives back what each side took'),
    'impose': (dict(commission_rule=dict(CR, all_wars=True, repeat=99)),
        "No target; the Commission imposes the price of peace on a war over a grievance after a season, but not on a coalition's"),
    'impose_bar': (dict(commission_rule=dict(CR, all_wars=True, punish='bar', bar_years=10.0)),
        "Imposed peace, but not on a coalition's war; two rulings in five years bar wars without a grievance for ten years"),
    'impose_target': (dict(commission_rule=dict(CR, all_wars=True)),
        "Imposed peace, but not on a coalition's war; two rulings in five years make the family the coalition's target"),
    'impose_all': (dict(commission_rule=dict(CI, repeat=99)),
        "No target; imposed peace on every war, a coalition's too"),
    'impose_all_target': (dict(commission_rule=CI),
        "Imposed peace on every war; two rulings in five years make the family the coalition's target"),
    'iat_open': (dict(commission_rule=CI, coalition_war=dict(CW, friend=60.0, lend=0.5)),
        'As the last, the coalition open to friends and lending half'),
    'iat_r1': (dict(commission_rule=dict(CI, repeat=1)),
        "Imposed peace on every war; one ruling makes the family the coalition's target: the rules"),
    'iat_fear': (dict(commission_rule=dict(CI, repeat=1, friend_big=60.0)),
        "The rules, with no Don, its bloc included, siding with a family that holds a third (friend line 60)"),
    'fm_only': (dict(coalition_war=None, commission_rule=None),
        'Federal heat by share alone'),
    'cw_fm': (dict(commission_rule=None),
        "The coalition's war and federal heat by share"),
}
PUSH = {'all_war': 'Fighting', 'all_buy': 'Buying in', 'jobs': 'No family pushing'}


def one(args):
    name, var, seed, end = args
    import harness4 as H
    import report2 as R2
    t = time.time()
    c = H.make(name, seed, v4=VARIANTS[var][0])
    out = c.run(end)
    res = R2.summarize(c, out)
    held = {f: sum(1 for n, h in res['holders_end'].items() if h == f) for f in c.f}
    return dict(name=name, var=var, seed=seed, secs=round(time.time() - t), long3=c.long3,
                peak={f: round(v, 3) for f, v in c.peak.items()}, held=held,
                acts=sum(1 for g in res['golden'] if g[1] > 0), n_acts=len(res['golden']),
                w4r=getattr(c, 'w4r', {}), wars=len(getattr(c, 'war_log', [])))


def run(outp, end, specs):
    import multiprocessing as mp
    jobs = []
    for spec in specs:
        name, var, seeds = spec.split(':')
        a, b = (int(x) for x in seeds.split('-'))
        jobs += [(name, var, s, end) for s in range(a, b + 1)]
    with mp.Pool(4) as pool:
        res = pool.map(one, jobs, chunksize=1)
    json.dump(res, open(outp, 'w'), indent=1)


def summary(folder, files):
    from harness4 import RUN
    R = [r for p in files for r in json.load(open(p)) if r['var'] in VARIANTS]
    keys = []
    for r in R:
        k = (r['name'].rsplit('_', 1)[0], r['var'])
        if k not in keys: keys.append(k)
    order = [('all_war', v) for v in ('cr_noserial', 'fm_cr', 'all_noserial', 'open60', 'open60_half', 'open60_full',
                                       'open60_half_restore', 'endrestore', 'impose', 'impose_bar', 'impose_target',
                                       'impose_all', 'impose_all_target', 'iat_open', 'iat_r1', 'iat_fear')] + \
            [('all_buy', v) for v in ('fm_only', 'cw_fm', 'open60_half', 'open60_full', 'impose_all_target')]
    keys = [k for k in order if k in keys]
    rows, out = [], []
    for push, var in keys:
        G = [r for r in R if (r['name'].rsplit('_', 1)[0], r['var']) == (push, var)]
        def pf(r):
            return RUN[r['name']][0].get('runaway') if r['name'] in RUN else None
        n = len(G)
        own = sum(1 for r in G if pf(r) and r['long3'][pf(r)] > 26)
        anyl = sum(1 for r in G if max(r['long3'].values()) > 26)
        gone = sum(1 for r in G if pf(r) and r['held'][pf(r)] == 0)
        acts = sum(r['acts'] for r in G); at = sum(r['n_acts'] for r in G)
        fams = sorted(set(pf(r) for r in G if pf(r)))
        d = dict(push=PUSH.get(push, push), variant=var, text=VARIANTS[var][1], runs=n, pusher_long=own,
                 any_long=anyl, pusher_gone=gone, acts=acts, act_total=at, families=fams)
        out.append(d)
        pushers = n if fams else 0
        who = 'all five' if len(fams) == 5 else ', '.join(fams)
        rows.append('| %s | %s | %s | %d | %s | %d | %s | %d of %d |' % (
            d['push'], d['text'], who, n, '%d' % own if pushers else '—', anyl, '%d' % gone if pushers else '—', acts,
            at))
    J = [r for r in R if r['name'].startswith('jobs')]
    if J:
        acts = sum(r['acts'] for r in J); at = sum(r['n_acts'] for r in J)
        anyl = sum(1 for r in J if max(r['long3'].values()) > 26)
        out.append(dict(push=PUSH['jobs'], variant='every reading', runs=len(J), any_long=anyl, acts=acts, act_total=at))
        rows.append('| %s | Every reading above (%d) | — | %d | — | %d | — | %d of %d |' % (
            PUSH['jobs'], len(set(r['var'] for r in J)), len(J), anyl, acts, at))
    L = ['# The readings tried first', '', 'Four seeds a push, to 1999, and sixteen for the last fighting reading; each '
         'reading overrides the first reading of the brakes. A stretch above a third of the city\'s power longer than '
         'half a year fails the check.', '',
         '| Push | Reading | Pushing | Runs | The pusher above a third for more than half a year | Any family | '
         'The pusher ends with nothing | Act checks |', '|---|---|---|---|---|---|---|---|'] + rows
    open(os.path.join(folder, 'run_explore.md'), 'w').write('\n'.join(L) + '\n')
    json.dump(dict(rows=out, runs=R), open(os.path.join(folder, 'run_explore.json'), 'w'), indent=1, sort_keys=True)
    print('\n'.join(L))


if __name__ == '__main__':
    if sys.argv[1] == 'run': run(sys.argv[2], float(sys.argv[3]), sys.argv[4:])
    elif sys.argv[1] == 'summary': summary(sys.argv[2], sys.argv[3:])
