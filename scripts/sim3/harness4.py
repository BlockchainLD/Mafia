"""The harness for simulation v4 (design §13.1 and §14): the build checks (smoke and det) and the analysis runs, run
on 24 December 2026 (analyze4.py writes their tables), with three diagnostics that are not the design's rules, and
the sinks by rank, run on 26 December 2026 (analyze_rank.py writes their tables).

    python3 -I harness4.py smoke                -> econ_out/v4/smoke.json: a quarter with every rule on, the weekly
                                                   jobs that feed morale, unit calls of every module, and v4 with
                                                   every rule off against v3 for two years
    python3 -I harness4.py det                  -> econ_out/v4/determinism.json: the same seed in two processes with
                                                   different string hashing, and the command replay, to 1936
    python3 -I harness4.py run [config ...]     -> econ_out/v4/<config>.json: the analysis runs (all but the
                                                   diagnostics and the sinks by rank when no config is named)
    python3 -I harness4.py run17 config ...     -> econ_out/v4/<config>_s17.json: the same over seeds 17 to 32, a
                                                   second sample
"""
import os, sys, json, time, copy, traceback, subprocess, multiprocessing as mp
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, _ROOT + '/scripts/econ2')
sys.path.insert(0, _ROOT + '/scripts/econ')
from harness import REC, hash_any
OUT = _ROOT + '/econ_out/v4'
SEEDS = list(range(1, 17))
WAR_CHOKE = ((1935.0, 'Bronx', 'Queens'),)          # before the Triborough: the Hell Gate choke (§7.2)
WAR_DELAY = ((1960.0, 'Queens', 'Brooklyn'),)       # many crossings: a day's delay
CONFIGS = {                                         # (v3 settings, v4 settings); v3's always start from V3_FOR_V4
    'v3base': (None, None),                         # City3 itself, with v4's v3 settings
    'v4off': ({}, 'OFF4'),
    'v4': ({}, {}),
    'grades_none': ({}, dict(raise_policy='none')),
    'war_choke': ({}, dict(war_force=WAR_CHOKE)),
    'war_delay': ({}, dict(war_force=WAR_DELAY)),
    'war_fifth': ({}, dict(war_force=WAR_DELAY, war_cost='fifth')),
    'war_kickup': ({}, dict(war_force=WAR_DELAY, kickup_war=10)),
    'tax_dodge': ({}, dict(tax_dodge=('Manhattan',))),
    'no_campaigns': ({}, dict(campaigns=False)),
    'ac_off': ({}, dict(ac=False)),
    'si_sea': (dict(runaway='Staten Island'), dict(sea='si_sea')),
    'stakes': (dict(stakes=0.10), {}),
}
TREASURY_LINES = ('costs: taxes', 'costs: trucking', 'costs: food', 'costs: grade pay', 'costs: recruiting',
                  'costs: war (the mattresses)', 'costs: boycott')   # the family's own bills (§7.1), paid without the men
MORALE_ALT = dict(defend_won=4.0, man=-1.0)     # a raid beaten off worth a raid won (a job and a front); a man lost -1
DIAGNOSTICS = {                                 # not the design's rules: tests of what the runs show
    'pact_kept': ({}, dict(pact_kept=True)),
    'morale_alt': ({}, dict(war_rules=MORALE_ALT)),
    'treasury_pays': ({}, dict(treasury_pays=TREASURY_LINES)),
}
CONFIGS.update(DIAGNOSTICS)
RANK = {                                        # the sinks by rank (run on 26 December 2026): §7.9's kick-up rates,
    # each rank's purse buying what §7.1 and §10.1 give it, the family's starting cash split the same way
    'by_rank': ({}, dict(by_rank=dict(capo=0.20, underboss=0.10, start='split'))),
    'by_rank_fifth': ({}, dict(by_rank=dict(capo=0.20, underboss=0.20, start='split'))),   # the Don's take a fifth
    'rank_check': ({}, dict(by_rank='collapse')),   # a check: through the purse code, it must give v4's results
    # tests, each changing one thing
    'by_rank_empty': ({}, dict(by_rank=dict(capo=0.20, underboss=0.10))),                  # the purses start empty
    'by_rank_fifth_empty': ({}, dict(by_rank=dict(capo=0.20, underboss=0.20))),
    'fifth_shops': ({}, dict(by_rank=dict(capo=0.20, underboss=0.20, only=('shops',)))),   # one kind of purchase
    'fifth_land': ({}, dict(by_rank=dict(capo=0.20, underboss=0.20, only=('land', 'prod')))),   # each
    'fifth_kit': ({}, dict(by_rank=dict(capo=0.20, underboss=0.20, only=('kit', 'soup')))),
    'fifth_none': ({}, dict(by_rank=dict(capo=0.20, underboss=0.20, only=()))),            # or none
    'fifth_none_loss': ({}, dict(by_rank=dict(capo=0.20, underboss=0.20, only=(), loss='treasury'))),   # v2's loss
    'by_rank_reserve': ({}, dict(by_rank=dict(capo=0.20, underboss=0.10, start='split', reserve='share'))),   # the
                                                    # family's reserve as v2's in all, split by share
}
def _keep(c, u, cap=0.9, **kw):
    return ({}, dict(by_rank=dict(capo=0.20, underboss=0.10, start='split', keep=dict(C=c, U=u, cap=cap), **kw)))
KEEP = {                                        # running costs (27 December 2026): each capo's and underboss's share
    # of his week's take, after his bills and kick-up, spent keeping up what he runs, a losing week's loss carried into
    # the next weeks; (share in Act I, rise an act) or six shares by act. 'keep' is the design's values (§7.9, §7.14)
    'keep': _keep([0, 0, 0.2, 0.4, 0.6, 0.8], [0, 0, 0.2, 0.4, 0.6, 0.8]),
    'keep_early10': _keep([0.1, 0.1, 0.2, 0.4, 0.6, 0.8], [0.1, 0.1, 0.2, 0.4, 0.6, 0.8]),   # a tenth in Acts I and II
    'keep_50_4': _keep((0.50, 0.04), (0.50, 0.04)),                            # from Act I, 50% rising to 70%
    # what drives the takeovers: one thing changed from keep_50_4 in each
    'keep_t_capos': _keep((0.50, 0.04), (0.0, 0.0)),                           # the capos alone pay
    'keep_t_under': _keep((0.0, 0.0), (0.50, 0.04)),                           # the underbosses alone pay
    # and one changed from keep: the same shares before the kick-up, so that the Don's take pays them too
    'keep_before': ({}, dict(by_rank=dict(capo=0.20, underboss=0.10, start='split', keep=dict(
        C=[0, 0, 0.2, 0.4, 0.6, 0.8], U=[0, 0, 0.2, 0.4, 0.6, 0.8], cap=0.9, before=True)))),
}
RANK.update(KEEP)
VENUES = {'Havana': (1937.0, 1959.0), 'Las Vegas': (1946.95, 1979.5), 'Atlantic City': (1978.4, 2100.0)}
def _exp(seasons=(4, 8, 16), mx=4, ret=0.02, from_act=2, who=('C', 'U'), lv_end=1979.5, reserve_weeks=52, wing=False,
         crews=True, slot=False, men=None, peace=False, spare=None, recall=False):
    V = dict(VENUES); V['Las Vegas'] = (1946.95, lv_end)
    S = dict(seasons=dict(zip(VENUES, seasons)), max=mx, ret=ret, from_act=from_act, who=tuple(who), venues=V,
             lost=tuple(x for x in ('Havana', 'Las Vegas') if V[x][1] < 2100), reserve_weeks=reserve_weeks, wing=wing)
    if not slot: S['slot'] = False              # the design: a venue's crew lives at the venue, in no capo slot at home,
    #                                             and the family makes or hires its men again (§3.12, §5.4)
    if men is not None: S['men'] = men          # test: the men a venue's crew takes from home
    if peace: S['peace'] = True                 # test: the AI buys in only at peace
    if spare is not None: S['spare'] = spare    # test: the AI posts a new crew only with this many men to spare
    if recall: S['recall'] = True               # test: a venue's crew comes home for a war, its parts idle
    v3, v4 = KEEP['keep']
    return (dict(v3), dict(by_rank=dict(v4['by_rank'], stakes=S), **({} if crews else dict(venue_crews=False))))
EXP = {                                         # the expansions sized (27 December 2026): Lansky's stakes by rank on
    # 'keep'. The Don takes the family's seat in a venue and posts a capo and his crew there, who live at the venue;
    # from Act III his capos and underbosses buy the parts with what they hold above a year of their bills. A part
    # costs seasons of the family's net (Havana, Las Vegas, Atlantic City), up to four a venue, and returns a share of
    # its price a year; Havana's are lost in 1959 and Las Vegas's in 1979. 'exp' is the design's values (§3.12, §5.4,
    # §7.14, §11.5); the tests change one thing each. The exp_slot tests put the venue's crew in one of the family's
    # capo slots, as the draft had it, and try the AI habits that did not undo what that slot did to the map.
    'exp': _exp(),
    'exp_r4': _exp(ret=0.04),                   # a part returns 4% a year
    'exp_lv_kept': _exp(lv_end=2100.0),         # Las Vegas's parts are never lost
    'exp_small': _exp(seasons=(3, 3, 3), mx=3), # the size the draft had: three seasons a part, three a venue
    'exp_don': _exp(who=('D',)),                # the Don's take alone buys the parts
    'exp_act1': _exp(from_act=0),               # the men buy in from Act I
    'exp_nocrew': _exp(crews=False),            # no crew posted at a venue
    'exp_slot': _exp(slot=True),                # the venue's crew in one of the family's capo slots
    'exp_slot_nomen': _exp(slot=True, men=0),   # the capo slot, but no men from home
    'exp_slot_wing': _exp(slot=True, wing=True),        # with the slot, the AI builds a wing to quarter the crew
    'exp_slot_peace': _exp(slot=True, peace=True),      # with the slot, the AI buys in only at peace
    'exp_slot_spare': _exp(slot=True, spare=24),        # with the slot, a new crew only with two crews to spare
    'exp_slot_recall': _exp(slot=True, recall=True),    # with the slot, the crew comes home for a war
}
RANK.update(EXP)
def _jobs(kw=None, **v4):
    v3, x = EXP['exp']
    return (dict(v3), dict(x, jobs=dict(kw or {}), **v4))
JOBS = {                                        # the rules for jobs (27 December 2026) on 'exp': the scores' repeat rule,
    # the men's skim by take, the pair rule, New York's seasons and the IRS's own case. The runs of 27 December 2026 also
    # paid the soldiers' stipend, which the design dropped on 28 December: to replay them, set jobs=dict(stipend=5.0).
    # 'jobs' is the design's values (§4.1, §5.5, §6.1, §7.9, §8.1, §8.4); the tests change one thing each
    'jobs': _jobs(),                            # the AI goes on to the fifth score of a kind in a month, drawing attention
    'jobs_stop3': _jobs(dict(repeat='stop3')),  # the AI stops at the third score of a kind in a month
    'jobs_time': _jobs(dict(time_cap=True)),    # the crews' jobs fit the men's time, run automated
    'jobs_noskim': _jobs(dict(skim=None)),      # no skim
    'jobs_noirs': _jobs(dict(irs_own=False)),   # the IRS only joins a federal case, as before
    'jobs_morale': _jobs(kickup_war=-5),        # in a war the Don lowers the floors 5 points: +1 morale a week
    'jobs_tally': _jobs(dict(peace_tally=2)),   # a side sues once the war has cost it two seasons of its pre-war net
}
RANK.update(JOBS)
FAMS = (('mn', 'Manhattan'), ('bx', 'Bronx'), ('qn', 'Queens'), ('bk', 'Brooklyn'), ('si', 'Staten Island'))
PUSH = dict(strength=1.2, rest=13, frm=1931.0)
def _run(fam, war=False, frm=1931.0, off=()):
    v3, x = JOBS['jobs']
    return (dict(v3, runaway=fam), dict(x, push=dict(PUSH, frm=frm) if war else None, off=tuple(off)))
RUN = {                                         # the runaway test (28 December 2026) on 'jobs': one family pushes.
    # run_buy: v3's push, now on the purses: half again the top appetite for plots and hideouts, two buying passes, 24
    # hired soldiers and sabotage where it earns half the holder's take. run_war: that, and the war a Don can make
    # (§9.4): from 1931 (run_war39: from 1939, a player's earliest Don seat), after a season at peace, it declares on the
    # family with the fewest men among those it outnumbers by a fifth, and fights on instead of selling back what it
    # takes. The _no tests switch off one safeguard (§11.4) each; 'jobs_no' ones do it with no family pushing
    'jobs_r': JOBS['jobs'],                     # the design run again, with the trackers the test reads
}
for k, fam in FAMS:
    RUN['run_buy_' + k] = _run(fam)
    RUN['run_war_' + k] = _run(fam, war=True)
    RUN['run_war39_' + k] = _run(fam, war=True, frm=1939.0)
    for sg in ('federal', 'coalition', 'span', 'men', 'commission'):
        RUN['run_war_%s_no%s' % (k, sg)] = _run(fam, war=True, off=(sg,))
for sg in ('federal', 'coalition', 'span', 'men', 'commission'):
    v3, x = JOBS['jobs']
    RUN['jobs_no' + sg] = (dict(v3), dict(x, off=(sg,)))
# the safeguards as the design writes them, where the simulation had a stand-in (design values): the coalition fights
# (§11.3, §9.4), the Commission rules on an unprovoked war a season in (§9.4), federal heat multiplied by share (§11.4)
CW = dict(lend=1 / 3, weak=0.12, friend=30.0, strength=0.8)
CR = dict(weeks=13, weak=0.12, friend=30.0, defy=False, repeat=2, years=5.0)
BRAKES = dict(cw=dict(coalition_war=CW), cr=dict(commission_rule=CR), fm=dict(fed_mult=0.2),
              both=dict(coalition_war=CW, commission_rule=CR),
              all=dict(coalition_war=CW, commission_rule=CR, fed_mult=0.2),
              defy=dict(coalition_war=CW, commission_rule=dict(CR, defy=True), fed_mult=0.2))
# the rules as first set: every war that outlasts a season goes to the vote, and a war over a grievance, a
# coalition's war among them, ends on the price of peace (§9.4); then each part off in turn (the parts off the report
# gives are the fw_ ones below)
CWR = CW
CP = dict(CR, all_wars=True, coalition_too=True, repeat=1)
BRAKES.update(rules=dict(coalition_war=CWR, commission_rule=CP, fed_mult=0.2),
              rules_nocw=dict(commission_rule=CP, fed_mult=0.2),
              rules_nofm=dict(coalition_war=CWR, commission_rule=CP),
              rules_noserial=dict(coalition_war=CWR, commission_rule=dict(CP, repeat=99), fed_mult=0.2),
              rules_noimpose=dict(coalition_war=CWR, commission_rule=dict(CP, all_wars=False, coalition_too=False),
                                  fed_mult=0.2),
              # the rules the test settles on: as rules, but the friend line in a ruling on a war without a grievance is
              # 60, above any family's start, so no Don, its bloc included, sides with the aggressor (the push from 1939
              # called for it)
              rules_fw=dict(coalition_war=CWR, commission_rule=dict(CP, friend_will=60.0), fed_mult=0.2),
              # and the ruling makes the aggressor pay the price of peace for what it took
              rules_pay=dict(coalition_war=CWR, commission_rule=dict(CP, friend_will=60.0, repay=True), fed_mult=0.2))
# the rules the test settles on, each part off in turn
CPF = dict(CP, friend_will=60.0)
BRAKES.update(fw_nocw=dict(commission_rule=CPF, fed_mult=0.2),
              fw_nofm=dict(coalition_war=CWR, commission_rule=CPF),
              fw_noserial=dict(coalition_war=CWR, commission_rule=dict(CPF, repeat=99), fed_mult=0.2),
              fw_noimpose=dict(coalition_war=CWR, commission_rule=dict(CPF, all_wars=False, coalition_too=False),
                               fed_mult=0.2))
for b, kw in BRAKES.items():
    v3, x = JOBS['jobs']
    RUN['jobs_' + b] = (dict(v3), dict(x, **kw))              # no family pushing
    for k, fam in FAMS:
        v3, x = RUN['run_war_' + k]
        RUN['%s_war_%s' % (b, k)] = (dict(v3), dict(x, **kw))  # the fighting push
        v3, x = RUN['run_buy_' + k]
        RUN['%s_buy_%s' % (b, k)] = (dict(v3), dict(x, **kw))  # the buying push
        v3, x = RUN['run_war39_' + k]
        RUN['%s_war39_%s' % (b, k)] = (dict(v3), dict(x, **kw))  # the fighting push from 1939
# the worst case without a pusher: a rival's fall, when Manhattan dodges its income tax (§8.4), without and with the brakes
v3, x = JOBS['jobs']
RUN['jobs_dodge'] = (dict(v3), dict(x, tax_dodge=('Manhattan',)))
for b, kw in BRAKES.items():
    RUN[b + '_dodge'] = (dict(v3), dict(x, tax_dodge=('Manhattan',), **kw))
RANK.update(RUN)
CONFIGS.update(RANK)

def make(name, seed, **over):
    from city3 import City3
    from city4 import City4, OFF4, V3_FOR_V4
    v3, v4 = CONFIGS[name]
    if v4 is None: return City3(seed=seed, pv=REC, v3=dict(V3_FOR_V4, **(v3 or {})))
    v4 = OFF4 if v4 == 'OFF4' else v4
    return City4(seed=seed, pv=REC, v3=dict(v3, **over.get('v3', {})), v4=dict(v4, **over.get('v4', {})),
                 replay=over.get('replay'))

def wars_brief(c):
    return [dict(a=w['a'], d=w['d'], start=w['start'], end=w.get('end'), winner=w.get('winner'), why=w['why'],
                 weeks=w['weeks'], raids=w['raids'], lost=w['lost'], taken=w['taken'], cost=w['cost'],
                 jobs=w.get('jobs'), morale=w['morale']) for w in getattr(c, 'war_log', [])]

# ---------------------------------------------------------------- the analysis runs
def one(args):
    name, seed, end = args
    import report2 as R2
    from city2 import FAM
    t = time.time()
    c = make(name, seed)
    out = c.run(end)
    res = R2.summarize(c, out)
    res['secs'] = round(time.time() - t, 1)
    res['hash_end'] = hash_any(c)
    res.update(m3=c.m3, w3=c.w3, peak=c.peak, over3=c.over3, coal=c.coal, chairs=c.chairs)
    if hasattr(c, 'long3'):                     # the runaway test's trackers
        res.update(long3=c.long3, share_y={f: {str(k): round(t[0] / t[1], 5) for k, t in sorted(c.share_y[f].items())}
                                           for f in FAM})
    if hasattr(c, 'w4r'): res['w4r'] = c.w4r
    res['cmds'] = {}
    for x in c.cmds: res['cmds'][x.kind] = res['cmds'].get(x.kind, 0) + 1
    if hasattr(c, 'w4'):
        res.update(w4=c.w4, wars=wars_brief(c), tax={f: dict(paid=c.tax[f]['paid'], heat=c.tax[f]['heat']) for f in FAM},
                   don=c.don, wings=c.wings, deco=c.deco, antiques={f: len(c.antiques[f]) for f in FAM},
                   grades={f: dict(s=c.mean_grade(f, 's'), c=c.mean_grade(f, 'c'), u=c.mean_grade(f, 'u')) for f in FAM},
                   perception={f: {b: c.perception(f, b) for b in c.perc[f]} for f in FAM})
    if getattr(c, 'w4j', None) is not None and c.v4.get('jobs') is not None:
        res['jobs'] = dict(w4j=c.w4j, lam={'%s|%s' % k: v for k, v in c.j4['lam'].items()})
    if hasattr(c, 'purse') and c.v4.get('by_rank'):
        res['rank'] = dict(end={f: dict(C=sum(c.purse[f]['C']), U=sum(c.purse[f]['U']), D=c.f[f].clean + c.f[f].dirty,
                                    C_clean=c.purse[f]['C'][0], U_clean=c.purse[f]['U'][0]) for f in FAM},
                           lines=c.p4, year=c.p4_year, low=c.p4_min, crew_share=c._cw, acts=c.act4)
        if c._parts():
            res['rank']['parts'] = {f: [dict(venue=s['venue'], price=s['price'], y=round(s['y'], 2), lost=bool(s.get('lost')),
                                              by=s.get('by', {})) for s in c.stake[f]] for f in FAM}
            res['rank']['posted'] = c.act_posted
    return res

def run(names, end=1999.99, seeds=SEEDS, suffix=''):
    os.makedirs(OUT, exist_ok=True)
    with mp.Pool(4) as pool:
        for name in names:
            t = time.time()
            res = pool.map(one, [(name, s, end) for s in seeds])
            json.dump(res, open(os.path.join(OUT, name + suffix + '.json'), 'w'))
            print(name + suffix, 'done in', round(time.time() - t), 's', flush=True)

# ---------------------------------------------------------------- build checks
def smoke(weeks=13):
    from city2 import FAM, NB, BY_BOROUGH, yfrac, pros
    from city3 import City3, Cmd
    from city4 import City4, OFF4, V3_FOR_V4, p_case
    res = dict(errors=[], weeks=weeks)
    t = time.time()
    c = make('v4', 1)
    rows = [c.step() for _ in range(weeks)]
    res['secs'] = round(time.time() - t, 1)
    y = yfrac(c.week - 1); P = pros(y); rec = rows[-1]['fam']
    keys = ('crews needed', 'capo slots', 'unguarded', 'posted', 'grade: soldiers', 'grade: capos', 'odds: jobs', 'tax heat',
            'perception: home', 'respect', 'loads', 'tax due', 'costs: food', 'costs: trucking', 'costs: recruiting',
            'costs: grade pay', 'costs: precinct bribes', 'crews: jobs', 'income: clean', 'income: dirty', 'net')
    res['last_week'] = {f: {k: round(rec[f].get(k, 0.0), 3) for k in keys} for f in FAM}
    res['cmds'] = {}
    for x in c.cmds: res['cmds'][x.kind] = res['cmds'].get(x.kind, 0) + 1
    res['w4'] = dict(c.w4)

    units = res['units'] = {}
    def unit(name, fn):
        try:
            v = fn()
            units[name] = v if isinstance(v, (int, float, str, bool, type(None), list, dict, tuple)) else repr(v)
        except Exception:
            res['errors'].append(dict(unit=name, tb=traceback.format_exc()[-1500:]))
    f, g = 'Brooklyn', 'Queens'
    unit('p_case(60)', lambda: round(p_case(60.0), 6))
    unit('capo_slots', lambda: {x: c.capo_slots(x) for x in FAM})
    unit('soldier_slots', lambda: {x: c.soldier_slots(x) for x in FAM})
    unit('extra_guards (peace)', lambda: {x: c.extra_guards(x) for x in FAM})
    unit('rank_term at start (R0)', lambda: round(c.R0, 3))
    unit('odds13 (jobs, rackets, base)', lambda: [round(v, 4) for v in c._odds13(f, y)])
    unit('odds13 in Act VI, same men', lambda: [round(v, 4) for v in c._odds13(f, 1975.0)])
    unit('fam_respect', lambda: {x: round(c.fam_respect(x), 2) for x in FAM})
    unit('perception', lambda: {x: round(c.perception(x, x), 2) for x in FAM})
    unit('boycotted', lambda: {x: c.boycotted(x, y) for x in FAM})
    unit('property_value', lambda: {x: round(c._property_value(x, y, P)) for x in FAM})
    unit('nbhd_cost', lambda: {n: round(c._nbhd_cost(n, y, P)) for n in BY_BOROUGH[f]})
    unit('key_point', lambda: {x: c._key_point(x) for x in FAM})
    unit('kit_need', lambda: c.kit_need(f))
    unit('level_open (Act I, II)', lambda: [c._level_open(f, 1, y), c._level_open(f, 1, 1935.0), c._level_open(f, 1, 1935.0, True)])
    unit('kitchen level-2 price', lambda: [round(v, 2) if isinstance(v, float) else v for v in c._comp_price('kitchen and mess', 2)[::2]])
    unit('decoration level-1 price', lambda: [round(c._deco_price(1)[0], 2), c._deco_price(1)[1]])
    unit('upgrade_choice (Act I: none)', lambda: c._upgrade_choice(f, y, P, rec))
    unit('trade shares', lambda: {x: {k: round(v, 3) for k, v in c.trade[x].items() if v > 0.001} for x in FAM})
    unit('morale at a war start', lambda: {x: c._morale0(x) for x in FAM})

    def war_case(force, weeks_=8):
        d = copy.deepcopy(c); d.v4['war_force'] = force
        yr, a, b = force[0]
        while yfrac(d.week) < yr: d.step()
        for _ in range(weeks_): d.step()
        w = d._war_of(a) or (d.war_log[-1] if d.war_log else None)
        return dict(declared=bool(d.war_log), cut=dict(d._cut), raids=w and w['raids'], lost=w and w['lost'],
                    taken=w and w['taken'], morale=w and {k: round(v, 1) for k, v in w['morale'].items()},
                    jobs=w and {k: round(v, 1) for k, v in w['jobs'].items()}, w4={k: d.w4[k] for k in ('raids', 'raids_won', 'choke_weeks', 'delay_weeks')},
                    sues={x: d._sues(w, x, yfrac(d.week - 1)) for x in (a, b)} if w in d.wars else None,
                    price={x: round(d._war_price(w, x, b if x == a else a, yfrac(d.week - 1), pros(yfrac(d.week - 1)))[0])
                           for x in (a, b)} if w in d.wars else None)
    unit('war: Bronx on Queens in 1935 (the choke)', lambda: war_case(WAR_CHOKE))

    def peace_case():
        d = copy.deepcopy(c); d.v4['war_force'] = ((1931.8, f, g),)
        for _ in range(4): d.step()
        for _ in range(6): r = d.step()['fam']
        w = d._war_of(f); yy = yfrac(d.week - 1); PP = pros(yy)
        before = dict(holder=sum(1 for n in NB if d.holder[n] == g), cash=round(d.f[g].clean + d.f[g].dirty))
        price, took = d._war_price(w, g, f, yy, PP)
        d.apply(Cmd(d.week - 1, g, 'PEACE', (f, 'pay', round(price, 2))), yy, PP, r)
        return dict(price=round(price), took=took, before=before, after=dict(holder=sum(1 for n in NB if d.holder[n] == g),
                    cash=round(d.f[g].clean + d.f[g].dirty)), at_war=bool(d._war_of(f)), until=d.war_until.get((f, g)))
    unit('peace: Queens pays Brooklyn', peace_case)

    def tax_case():
        d = copy.deepcopy(c); t = d.tax[f]
        t['heat'] = 50.0; t['due_i'] = 1000.0; t['excess'] = [2000.0] * 4
        r = {x: dict(v) for x, v in rows[-1]['fam'].items()}; r[f]['federal case'] = 1.0
        d._snap[f]['fed'] = 0.7 * 60.0
        cash0 = d.f[f].clean + d.f[f].dirty
        d._irs(f, y, P, r, 60.0)
        joined = dict(cash_paid=round(cash0 - d.f[f].clean - d.f[f].dirty), frozen=t['frozen'], heat=round(t['heat'], 2), w4=(d.w4['irs_cases'], d.w4['irs_joined']))
        d2 = copy.deepcopy(c); t2 = d2.tax[f]; t2['unpaid_p'] = 3; t2['due_p'] = 50.0
        d2.week = 26; d2._taxes(y, P, {x: dict(v) for x, v in rows[-1]['fam'].items()})
        return dict(irs=joined, seized=d2.w4['seized'], seize_log=[e for e in d2.log if 'seizes' in e[2]], channels=[x[0] for x in d.launder_channels2(f, d.f[f], y, 100.0, 0.0, 1.0)])
    unit('taxes: the IRS and a seizure', tax_case)

    def politics_case():
        d = copy.deepcopy(c); E = d.R13['politics']['elections']; r = rows[-1]['fam']
        d.gave[(f, 0)] = 500.0; d.gave[(g, 0)] = 400.0
        d.rs['campaign'].seed(3)
        d._politics(E[0], r)
        out = dict(pol=d.pol, bonds={x: d.bond[x] for x in (f, g)})
        while d.week % 13 != 12: d.week += 1
        d.week += 1
        d._politics(E[0] + 0.25, r)
        out['after a season'] = dict(pol=d.pol, bonds={x: d.bond[x] for x in (f, g)})
        return out
    unit('politics: an election and a season', politics_case)

    def ac_case():
        d = copy.deepcopy(c); r = rows[-1]['fam']
        for i in range(60): d._ac_week(1978.5 + i / 52, r)
        return dict(d.ac)
    unit('the Atlantic City family, 60 weeks from 1978.5', ac_case)

    def antiques_case():
        d = copy.deepcopy(c); d._antiques(1946.5); return dict(count={x: len(d.antiques[x]) for x in FAM}, at_1972=d.antique_count(f, 1972.0))
    unit('antiques to Act IV', antiques_case)

    def respect_case():
        d = copy.deepcopy(c); r = rows[-1]['fam']; d._respect(1932.0, r); return dict(don=d.don, new_don_i=d.don_i)
    unit('respect: the first succession', respect_case)

    def whole_case():
        d = copy.deepcopy(c)
        for n in BY_BOROUGH['Bronx']: d.holder[n] = 'Manhattan'
        d._posts(y); return dict(posts=d.posts['Manhattan'], slots=d.capo_slots('Manhattan'), u=d.gr['Manhattan']['u'])
    unit('a borough held whole', whole_case)

    def citizens_case():
        d = copy.deepcopy(c); r = rows[-1]['fam']
        for i in range(4):
            d.week = 13 * (i + 1); d._citizens(y, P, r)
        return dict(sold=d.w4['citizens_sold'], losing=len(d.neg))
    unit('citizens: a year of quarters', citizens_case)

    def commands_case():
        d = copy.deepcopy(c); r = rows[-1]['fam']; out = {}
        d.f[f].clean += 50000.0
        pr, mats, fac = d._comp_price('kitchen and mess', 2)
        d.apply(Cmd(d.week, f, 'UPGRADE', ('comp', 'kitchen and mess', 2, round(pr, 2), fac)), y, P, r)
        out['kitchen'] = d.lvl_comp[f]['kitchen and mess']; out['morale0'] = d._morale0(f)
        d.apply(Cmd(d.week, f, 'WING', (5000.0,)), y, P, r); out['wings'] = d.wings[f]; out['capo_slots'] = d.capo_slots(f)
        n = next(m for m in NB if d.holder[m] == f)
        d.apply(Cmd(d.week, f, 'SOUP', (n, 5)), y, P, r); out['perception'] = round(d.perception(f, f), 2)
        d.apply(Cmd(d.week, f, 'GIFT', (500.0,)), y, P, r); out['foreman'] = round(d.foreman[f], 2)
        d.apply(Cmd(d.week, f, 'CAMPAIGN', ('give', 300.0)), y, P, r); out['gave'] = d.gave.get((f, d.elect_i))
        d.tax[f]['due_p'] = 40.0; d.tax[f]['due_i'] = 60.0
        d.apply(Cmd(d.week, f, 'PAYTAX', (40.0, 60.0)), y, P, r); out['tax paid'] = d.tax[f]['paid']
        d.f[f].clean += 500000.0; d.f[f].soldiers = max(d.f[f].soldiers, 60.0)     # the permission is 13 weeks' earnings
        d.issue(Cmd(d.week, f, 'STAKE', ('Atlantic City', 1000.0)), y, P, r); out['permit'] = d.permit[f]
        out['stakes'] = [s['venue'] for s in d.stake[f]]; d._posts(y); out['posted'] = d.f[f].posted
        return out
    unit('commands: UPGRADE, WING, SOUP, GIFT, CAMPAIGN, PAYTAX, STAKE with PERMIT', commands_case)

    # v4 with every rule off against v3 (with v4's v3 settings), week by week
    a = City3(seed=1, pv=REC, v3=dict(V3_FOR_V4)); b = City4(seed=1, pv=REC, v4=dict(OFF4))
    diff = None
    for wk in range(104):
        ra = a.step()['fam']; rb = b.step()['fam']
        ha, hb = City3.state_hash(a), City3.state_hash(b)
        rd = [(x, k) for x in FAM for k, v in ra[x].items()
              if isinstance(v, (int, float)) and (k not in rb[x] or abs(v - rb[x][k]) > 1e-9)]
        if ha != hb or rd:
            diff = dict(week=wk, hashes=[ha, hb], records=rd[:10]); break
    res['v4off_vs_v3'] = dict(weeks=104, same=diff is None, first_difference=diff, hash_v3=City3.state_hash(a),
                              hash_v4off=City3.state_hash(b), hash_any=[hash_any(a), hash_any(b)])
    os.makedirs(OUT, exist_ok=True)
    json.dump(res, open(os.path.join(OUT, 'smoke.json'), 'w'), indent=1, default=repr)
    print(json.dumps(dict(secs=res['secs'],
                          cmds=res['cmds'], errors=[e['unit'] for e in res['errors']], v4off_vs_v3=res['v4off_vs_v3']['same']), indent=1))
    return res

DET_SNIPPET = r'''
import sys, json
sys.path.insert(0, %r)
from harness4 import make
from harness import hash_any
name, seed, end = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
c = make(name, seed)
c.run(end)
print(json.dumps(dict(hash=hash_any(c), state=c.state_hash(), trace=c.trace, log=[list(e) for e in c.log][:60])))
'''

def det(seeds=(1, 2), end=1936.0):
    """The same seed in two processes with different string hashing; and v4's command replay. A short span."""
    res = dict(end=end, cross_process={}, replay={})
    code = DET_SNIPPET % HERE
    for name in ('v4', 'war_choke'):
        for s in seeds:
            got = []
            for hs in ('1', '2'):
                env = dict(os.environ, PYTHONHASHSEED=hs)
                p = subprocess.run([sys.executable, '-s', '-c', code, name, str(s), str(end)], env=env, cwd=HERE,
                                   capture_output=True, text=True, timeout=900)
                if p.returncode: raise SystemExit(p.stderr[-2000:])
                got.append(json.loads(p.stdout))
            same = got[0]['state'] == got[1]['state'] and got[0]['trace'] == got[1]['trace']
            res['cross_process']['%s seed %d' % (name, s)] = dict(same=same, states=[x['state'] for x in got],
                                                                  first_log_difference=None if same else next(
                                                                      ([u, v] for u, v in zip(got[0]['log'], got[1]['log']) if u != v), None))
            print(name, s, 'same' if same else 'DIFFERENT', flush=True)
    for name in ('v4', 'war_choke'):
        for s in seeds:
            a = make(name, s); a.run(end)
            b = make(name, s, v3=dict(ai=False), replay=a.cmds); b.run(end)
            same = a.trace == b.trace and a.state_hash() == b.state_hash()
            first = next((i for i, (x, y) in enumerate(zip(a.trace, b.trace)) if x != y), None)
            kinds = {}
            for x in a.cmds: kinds[x.kind] = kinds.get(x.kind, 0) + 1
            res['replay']['%s seed %d' % (name, s)] = dict(same=same, commands=len(a.cmds), kinds=kinds, hashes=len(a.trace),
                                                           first_difference=first, wars=len(a.war_log))
            print('replay', name, s, 'same' if same else 'DIFFERENT at %s' % first, flush=True)
    os.makedirs(OUT, exist_ok=True)
    json.dump(res, open(os.path.join(OUT, 'determinism.json'), 'w'), indent=1)

if __name__ == '__main__':
    if sys.argv[1] == 'smoke': smoke()
    elif sys.argv[1] == 'det': det()
    elif sys.argv[1] == 'run': run(sys.argv[2:] or [n for n in CONFIGS if n not in DIAGNOSTICS and n not in RANK])
    elif sys.argv[1] == 'run17': run(sys.argv[2:], seeds=list(range(17, 33)), suffix='_s17')
    elif sys.argv[1] == 'run8': run(sys.argv[2:], seeds=list(range(1, 9)))      # half the seeds, for the parts off
