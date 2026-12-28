"""Simulation v4: draft 1.3's rules on v3's city (design §13.1), which draft 1.4 keeps. Run on 24 December 2026:
harness4.py's build checks and 13 configurations of 16 seeds to 1999, with three diagnostics behind flags that are
off by default (pact_kept, war_rules, treasury_pays), which test what the runs show and are not the design's rules.

What v4 adds, each rule behind a flag in V4, its numbers in data/rules_v13.json (the draft's design values, and
the values the draft leaves open, listed there as assumptions):
- grades (§5.1, §6.3, §6.7, §7.9): soldiers I-X, capos I-V and underbosses I-II, kept as each family's shares by
  grade; ten successes on the family's work for each grade held, raised by the man above (the standing order
  RAISE); rank points times the act's weight, and command a tier above; each act from Act IV, jobs a twentieth
  harder and protection and the union a tenth. The typical job's odds (three men led by a capo) scale the crews'
  jobs, protection and the union against v2's calibration, Act I's soldier III and capo III at 72%. Each grade
  adds a twentieth to pay.
- slots (§10.2, §10.4, §5.4, §3.12): capo slots from the barracks, new wings and conquered compounds; a crew for
  each of the six home posts, the Newark crew from 1937, each neighborhood held outside the home borough (six for
  a borough held whole, which also seats four new underbosses) and each venue; twelve made men a crew; a
  neighborhood without its capo is unguarded: its protection and rackets pay half and a rival squeezes it twice
  as fast; a crew posted at a venue is out of the city.
- respect (§7.1): the Don's respect, which his acts move, less 1 for each soldier under 200, 3 for each capo under
  600 and 6 for each underboss under 1,000; a new Don at each of history's successions.
- war (§9.4, §9.2, §7.2): declared on a repeated breach of a pact by a rival the Don has raided out (the Commission
  upholding the grievance), or forced by a scenario; raids by rule, the Don's own ground first and then quick,
  quiet raids in the rival's; morale, attrition and the price of peace; the routes cut at the choke points;
  v2's fifth of gross replaced by the war's items.
- taxes (§2.4, §8.4): property tax, income tax on declared income, tax heat and the IRS's cases.
- supplies (§7.2, §5.2, §5.6): the men's food, soup kitchens and public perception's bribe price, trucking, the
  foremen's boycott until 1953, and recruiting paid upfront, double in a war.
- buildings (§10.6, §10.2): five levels, opened by act and capped by the compound's tier; the kitchen and mess
  and the decoration; new wings from tier IV.
- politics (§8.6): gifts to the mayoral campaigns; the winner's trait and the four ways the bond breaks.
- antiques (§5.9, §7.1), citizens selling shops that lose money (§2.4), the Atlantic City family's march (§3.12),
  growth towards the borough a Don trades with (§7.1) and Staten Island's runaway by sea (§11.4).
Not modeled at the family level (§15.3): health and legal status, the trait check with gear and age, hits on
Dons, attacks on compounds (so soldier slots never bind), the dock table, Commission votes, markers and
occasions, sit-down takeovers outside a peace, escorts at the crossings, factions' own plots, the hospitals'
levels, New Jersey's map and the sixth Don's own campaign.
War raids, the citizens' sales, the IRS and the end of a long war are rules of the week; the Dons' choices are
commands, as in v3, so a run replays from its command log. Money in 1931 dollars, as in v2 and v3.
"""
import os, sys, json, math, random, hashlib, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from city3 import City3, Cmd, OSet, at, odds, act_index, RULES, V3, ACT_START
from city2 import (NB, FAM, D, interp, pros, yfrac, MEN_TAKE, PRODUCTION, LOCAL, STOREFRONTS, Shop, FAMILY_BUILDINGS,
                   COMPOUND_TIERS, HUBS, LOCAL_RECRUITS_PER_NBHD, RESOURCES, GUARDS, WAGE_GUARD, HIRED_WAGE,
                   era_bribe_mult, land_index, LAND, BOROUGH_OF, BY_BOROUGH, CAR_OWNERSHIP, act_of, HOUSING, PLOT_OPENS)
from buildings import COMPOUND_BUILDINGS

RULES13 = json.load(open(os.path.join(HERE, 'data', 'rules_v13.json')))
TRAITS = ('Greedy', 'Ambitious', 'Smart', 'Steady')
TIER = ('I', 'II', 'III', 'IV', 'V')
assert all(abs(RULES13['levels']['compound'][k]['share'] - COMPOUND_BUILDINGS[k]) < 1e-9 for k in RULES13['levels']['compound'])

JOBS13 = dict(             # the rules for jobs, the design's values (27 December 2026)
    repeat='to5',          # scores' repeat rule (§8.1), counted per doer and kind each month: 'to5', the AI goes on to
                           # the fifth of a kind, as you can, and draws attention; 'stop3', a test, it stops at the
                           # third; None, no rule
    skim=dict(cash=0.039, goods=0.017, spent=0.5, goods_heat=0.10),   # the men's skim (§5.5), with the traits' mix:
                           # most men 3% of cash and 1% of goods, a Greedy man 10% and 5%, a Steady man none; half of
                           # the skimmed cash is spent where the IRS can see it, and skimmed goods add a tenth to the
                           # job's heat
    stipend=0.0,           # none: a made soldier is paid by the job (§7.9). Runs before 28 December 2026 paid
                           # 5.0 a week, in 1931 dollars, to each made soldier off standing duty
    pair=True,             # every soldier assignment takes a pair at least: a one-man contract gets a lookout (§5.4)
    time_cap=False,        # a test: the crews' jobs fit the men's time, run automated, the best value a day first
    ny_seasons=True,       # the 13-week cycle starts on 1 September, 1 December, 1 March and 1 June (§4.1)
    irs_own=True,          # the IRS opens its own case on tax heat alone (§8.4)
    peace_tally=None,      # a test: a side sues once the war has cost it this many seasons of its pre-war net (§9.4)
)
SCORES13 = {'car_theft_family': 'local', 'jewelry_heist': 'local', 'safecracking': 'local', 'payroll_robbery': 'city',
            'truck_hijack': 'city', 'truck_hijack_g': 'city', 'truck_hijack_e': 'city'}    # the scores, by attention
SKIM_KIND = dict(car_theft_family='goods', truck_hijack='goods', truck_hijack_g='goods', truck_hijack_e='goods',
                 jewelry_heist='goods', forge_stamps='goods', collections='cash', big_collections='cash',
                 racketeering='cash', safecracking='cash', payroll_robbery='cash', card_game='cash', bookmaking='cash',
                 ration_stamps='cash')
REPEAT_T = (0.0, 1.0, 2.5, 4.5, 6.5, 8.5)    # the heat of k scores of a kind in a month, in single jobs' heat (§8.1)
def repeat_total(k):
    k = min(5.0, max(0.0, k)); i = min(4, int(k))
    return REPEAT_T[i] + (REPEAT_T[i + 1] - REPEAT_T[i]) * (k - i)
ATTENTION13 = dict(local=5.0, city=3.0, federal=2.0)    # heat a month at the level a pattern of scores draws (§8.1)

def p_case(h):
    """v2's federal case curve: the weekly odds of a case at federal heat h."""
    T = RULES13['taxes']
    return max(0.0, (h - T['irs_case_base']) / T['irs_case_scale'])

V4 = dict(
    grades=True,           # grades, rank points by act, the odds of crews and rackets
    raise_policy='all',    # all | none, or {family: policy}: the standing order to raise the men who have earned it
    grade_pay=True,        # a twentieth more pay a grade
    slots=True,            # capo slots, crews, the made cap and unguarded neighborhoods
    wings=True,            # the AI builds new wings from tier IV when it needs capo slots
    venue_crews=True,      # a crew posted at each venue; a stake needs a free capo slot (by rank: none, stakes' slot)
    respect13=True,        # family respect set by the Don
    war=True,              # wars on a repeated breach; morale, attrition, peace
    war_force=(),          # forced wars: ((year, attacker, defender), ...)
    war_cost='itemized',   # itemized | fifth (v2's fifth of gross kept beside the items)
    kickup_war=0,          # points the kick-up floors stand above their defaults in a war (assumption: the treasury
                           # takes that many points more of the week's dirty net)
    routes=True,           # route cuts in a war
    taxes=True,            # property and income tax, tax heat, the IRS
    tax_dodge=(),          # families that keep the income tax instead of paying it
    food=True,             # the men's food, soup kitchens, public perception and its bribe price
    trucking=True,         # trucking costs
    boycott=True,          # the foremen's boycott until 1953
    levels=True,           # building levels
    campaigns=True,        # campaign gifts and the politicians' traits
    antiques=True,         # antiques' prestige
    citizens_sell=True,    # citizens sell shops that lose money for a year
    ac=True,               # the Atlantic City family moves north from 1978
    trade_target=True,     # a Don grows towards the borough he trades with most
    sea=None,              # None, or 'si_sea': Staten Island's runaway by sea (§11.4)
    pact_kept=False,       # a diagnostic: the AI stays out of a borough it agreed to leave, for the pact's year
    war_rules=None,        # a diagnostic: values laid over rules_v13.json's war values
    treasury_pays=(),      # a diagnostic: cost lines the treasury pays alone, not shared with the men as v2's are
    by_rank=None,          # None; dict(capo=, underboss=): §7.9's kick-up rates, with each rank's purse buying what
                           # §7.1 and §10.1 give it; or 'collapse', a check that must give v4's results exactly. With
                           # keep=dict(C=(share in Act I, rise an act) or six shares by act, U=..., cap=): each capo's
                           # and underboss's share of his week's take, after his kick-up, spent keeping up what he runs;
                           # with stakes=dict(...): Lansky's stakes by rank (§3.12), the Don taking the family's seat and
                           # posting its crew, his capos and underbosses buying its parts with their own money
    jobs=None,             # None, or the rules for jobs (§5.6, §6.1, §7.9, §8.1, §8.4): JOBS13 below, or a dict laid
                           # over it
    push=None,             # the runaway test (§11.4): None, or the war a Don can make (§9.4) for the family v3's
                           # 'runaway' names: dict(strength=, rest=, frm=): from year frm, after rest weeks at peace, it
                           # declares on the family with the fewest men among those it outnumbers strength times, and
                           # fights on instead of selling back what it takes, so the war ends at the Commission's limit
    off=(),                # the runaway test: safeguards switched off (§11.4): 'federal' (federal heat by share),
                           # 'coalition', 'span' (away efficiency and unguarded posts), 'men' (coverage), 'commission'
                           # (the two-year end of a war)
    coalition_war=None,    # the coalition as the design has it (§11.3, §9.4): None, or dict(lend=, weak=, friend=,
                           # strength=). Against a family above a third for 13 weeks, or under the Commission's sanction,
                           # each other family joins unless it is weak (power share under weak: it bandwagons) or the
                           # leader's friend (relation at friend or more: it stays out). Members at peace lend lend of
                           # their men to a member at war with the leader, sharing its losses; when the leader is at
                           # peace, the member with the most men declares on it if its men and the loans reach strength
                           # times the leader's
    commission_rule=None,  # the Commission's ruling on an unprovoked war (§9.4): None, or dict(weeks=, weak=, friend=,
                           # defy=, repeat=, years=). When a war declared without a grievance has lasted weeks, the Dons
                           # vote on the dispute. Each votes to make the aggressor give back what it took, except its
                           # friends and, when it holds a third of the city's power, the weak; the aggressor votes
                           # against. With three votes of five it complies: the war ends with all taken given back, a war
                           # lost; with defy it keeps fighting and stands sanctioned, the coalition's target, while it
                           # holds any of that ground. The repeat-th ruling against it within years sanctions it for years
                           # as the coalition's target, or with punish='bar' bars it from wars at will for bar_years.
                           # all_wars: any other war that outlasts weeks goes to the vote too, a coalition's with
                           # coalition_too, and with three votes ends on the price of peace (§9.4): the side that has
                           # lost more ground buys it all back, or cedes a neighborhood for the rest. friend_big: the
                           # friend line in a vote against a family holding a third, where fear outweighs a bloc's tie;
                           # friend_will: the friend line in a ruling on a war without a grievance (60: above any
                           # start, so no Don sides with the aggressor, its bloc included); repay: the ruling also
                           # makes the aggressor pay the other side the price of peace for what it took (§9.4)
    end_restore=False,     # the Commission's end at two years gives back what each side took, instead of leaving the
                           # war where it stands (§9.4: it "can impose peace")
    fed_mult=None,         # None, or the even share (0.2): a family's federal heat each week multiplied by its share of
                           # the city's power against it, when above (§11.4, item 1)
)
OFF13 = ('federal', 'coalition', 'span', 'men', 'commission')
OFF4 = {k: (False if isinstance(v, bool) else v) for k, v in V4.items()}
OFF4['raise_policy'] = 'none'
V3_FOR_V4 = dict(protection='none',     # 1.3's odds replace 1.2's protection readings (heat still steps by act)
                 overthrow='earnings')   # §10.4: the squeeze is won by out-earning the holder there for 13 weeks


class City4(City3):
    def __init__(self, seed=1, pv=None, v3=None, v4=None, replay=None, **kw):
        self.R13 = RULES13
        self.v4 = dict(V4); self.v4.update(v4 or {})
        if self.v4['jobs'] is not None:
            self.v4['jobs'] = dict(JOBS13, **(self.v4['jobs'] if isinstance(self.v4['jobs'], dict) else {}))
            if self.v4['jobs']['ny_seasons']: self.SPH = 5
        self.j4 = dict(lam={}, keep={}, note={}, skim={}, stip={})   # the rules for jobs' weekly state
        if self.v4['war_rules']:
            self.R13 = copy.deepcopy(RULES13); self.R13['war'].update(self.v4['war_rules'])
        self.wars = []
        self._cut = {f: None for f in FAM}
        self._expanding = None
        v3x = dict(V3_FOR_V4); v3x.update(v3 or {})
        super().__init__(seed=seed, pv=pv, v3=v3x, replay=replay, **kw)
        R = self.R13; G = R['grades']
        for s in ('war', 'campaign', 'irs'):
            self.rs[s] = random.Random('%s:%s' % (seed, s))
        for F in self.f.values(): F.posted = 0.0
        self.gr = {f: dict(s=[F.soldiers * x for x in G['start_soldier']], h=[F.hired] + [0.0] * 9,
                           c=[6.0 * x for x in G['start_capo']], u=[4.0 * x for x in G['start_underboss']])
                   for f, F in self.f.items()}
        self.policy = {f: None for f in FAM}
        self.R0 = self._rank_term(FAM[0], ACT_START[0], start=True)
        self.fac = {f: dict(jobs=1.0, rackets=1.0, odds=G['base_odds']) for f in FAM}
        self.wings = {f: 0 for f in FAM}
        self.lvl_comp = {f: {k: 1 for k in R['levels']['compound']} for f in FAM}
        self.posts = {f: dict(needed=6, slots=8, staffed=6, unguarded=[], newark=False) for f in FAM}
        self.crew_out = {f: {} for f in FAM}           # venue -> the men posted there
        self.whole = {f: [] for f in FAM}
        self.don = {f: float(R['respect']['don_start']) for f in FAM}
        self.fresh = {f: dict(s=0.0, c=0.0, u=0.0) for f in FAM}
        self.don_i = 0
        self.breach, self.raided, self.war_until, self.war_log = {}, {}, {}, []
        self.tax = {f: dict(decl=0.0, vis=0.0, dvis=0.0, due_p=0.0, due_i=0.0, unpaid=0, unpaid_p=0, heat=0.0,
                            excess=[0.0] * 4, frozen=0, paid=0.0) for f in FAM}
        self.hungry = {f: False for f in FAM}
        self.perc = {f: {b: dict(good=0.0, harm=0.0, base=(0.0 if b == f else None)) for b in BY_BOROUGH} for f in FAM}
        self.soup = {}
        self.foreman = {f: float(R['boycott']['foreman_start']) for f in FAM if f != 'Staten Island'}
        self.trade = {f: {g: 0.0 for g in FAM} for f in FAM}
        self.lvl_shop = {}
        self.lvl_prod = {f: {k: [] for k in PRODUCTION} for f in FAM}
        self.deco = {f: 0 for f in FAM}
        self.elect_i, self.gave, self.pol = 0, {}, None
        self.bond = {f: None for f in FAM}
        self.ac = dict(i=0, weeks=0, held=[], hideout=False)
        self.permit = {f: False for f in FAM}
        self.antiques = {f: [] for f in FAM}; self.act_seen = 0
        self.neg = {}
        self.ai_book = dict(forced=[])                 # the AI's own bookkeeping: not part of the state
        self.purse = {f: dict(C=[0.0, 0.0], U=[0.0, 0.0]) for f in FAM}   # the capos' and underbosses' (clean, dirty)
        self.p4 = {f: {} for f in FAM}                 # each purse's inflow, bills and purchases, by line
        self._wk = {f: dict(C=0.0, U=0.0) for f in FAM}  # each purse's take this week: its inflow less its bills
        self._wb = {f: dict(C=0.0, U=0.0) for f in FAM}  # and what it bought this week
        self._wc = {f: dict(C=0.0, U=0.0, D=0.0) for f in FAM}  # a losing week's loss, carried into the next weeks' take
        self.act4 = {f: {X: dict(take=[0.0] * 6, keep=[0.0] * 6, buy=[0.0] * 6) for X in 'CU'} for f in FAM}   # by act
        self.act_posted = {f: [0.0] * 6 for f in FAM}           # the men posted at the venues, men-weeks by act
        self._want_slot = {}                                    # a venue waiting for room to quarter its crew
        self.p4_year = {f: [] for f in FAM}; self.p4_min = {f: dict(C=0.0, U=0.0, D=0.0) for f in FAM}
        self._cw = {f: 0.6 for f in FAM}               # the crews' share of the week's income
        self._ctx = None                               # the purse a build() is paid from
        assert not (self.v4['push'] and not self.v3['runaway']), 'push needs the family v3 runaway names'
        assert all(x in OFF13 for x in self.v4['off']), self.v4['off']
        if 'coalition' in self.v4['off']: self.coalition_on = False
        self.run3 = {f: 0 for f in FAM}; self.long3 = {f: 0 for f in FAM}   # the runaway test's trackers
        self.share_y = {f: {} for f in FAM}
        self._push_next = 0.0                          # the pusher's next war, after its rest at peace
        self.sanction = {f: [] for f in FAM}           # the ground a family holds against the Commission's ruling
        self.sanction_until = {f: 0.0 for f in FAM}    # a serial aggressor's sanction
        self.ruled = {f: [] for f in FAM}              # the years of the rulings against each family
        self.w4r = dict(coalition_wars=0, rulings=0, carried=0, defied=0, serial=0, fed_added=0.0)
        if self._rank() and self._rank().get('start') == 'split':      # the starting cash held as the week's net is
            for f, F in self.f.items():                                  # (a test of the purses' empty start)
                for X in ('C', 'U'):
                    w = self._share(f, X); self.purse[f][X] = [w * F.clean, w * F.dirty]
                w = self._share(f, 'D'); F.clean *= w; F.dirty *= w
        self.w4j = dict(attention=dict(local=0.0, city=0.0, federal=0.0), skim_cash=0.0, skim_goods=0.0,
                        stipends=0.0, cut_orders=0.0, cut_contracts=0.0, orders=0.0, contracts=0.0, irs_own=0,
                        repeat_heat=0.0, score_heat=0.0, tally_suits=0,
                        acts=[dict(orders=0.0, contracts=0.0, cut_orders=0.0, cut_contracts=0.0, skim=0.0, stipends=0.0,
                                   lam_car=0.0, lam_truck=0.0, weeks=0) for _ in range(6)])
        self.w4 = dict(wars=0, raids=0, raids_won=0, peace_paid=0, peace_ceded=0, peace_forced=0, irs_cases=0,
                       irs_joined=0, seized=0, citizens_sold=0, boycott_weeks=0, campaigns=0, bonds=0, bonds_broken=0,
                       upgrades=0, wings=0, unguarded_weeks=0, hungry_weeks=0, choke_weeks=0, delay_weeks=0,
                       fair_purchases=0, soup_loads=0.0)
        if self.v4['sea']:
            S = R['runaway_si_sea']; a, b = S['family'], S['target']
            self.rel[a][b] = self.rel[b][a] = S['relation']

    # ================================================================== the week
    def step(self):
        if self.v4['fed_mult']: self._fed0 = {f: self.f[f].heat_fed for f in FAM}
        self._H0 = dict(self.H)
        self._hold0 = dict(self.holder)
        self._hide0 = {n: list(self.hideout[n]) for n in NB}
        self._cut = self._cuts(yfrac(self.week)) if self.v4['routes'] else {f: None for f in FAM}
        row = super().step()
        if self.v4['by_rank']:
            self._keep_week()
            if self.week % 52 == 0: self._rank_snapshot()
        return row

    def _rules_12(self, y, P, rec):
        skip = ('laundering: cheap capacity', 'laundering: demand', 'laundering: fees')
        self._snap = {f: dict(dirty=r['income: dirty'], costs=r['costs: total'], demand=r.get('laundering: demand', 0.0),
                              cap=r.get('laundering: cheap capacity', 0.0), war=r.get('costs: war', 0.0),
                              hoard=r.get('dirty hoard', 0.0), fed=self.f[f].heat_fed,
                              wash=sum(v for k, v in r.items() if k.startswith('laundering: ') and k not in skip))
                      for f, r in rec.items()}
        super()._rules_12(y, P, rec)
        self._rules_13(y, P, rec)

    def _rules_13(self, y, P, rec):
        v = self.v4
        self._posts(y)
        self._wages(y, P, rec)
        self._jobs_week(y, P, rec)
        if v['grades']: self._grades(y, P, rec)
        if v['slots']: self._unguarded(rec)
        if v['war']: self._war_week(y, P, rec)
        if v['routes']: self._route_losses(rec)
        if v['boycott']: self._boycott(y, P, rec)
        self._supplies(y, P, rec)
        if v['levels']: self._level_income(rec)
        if v['campaigns']: self._politics(y, rec)
        if v['ac']: self._ac_week(y, rec)
        if v['taxes']: self._taxes(y, P, rec)
        if v['citizens_sell'] and (self.week + self.SPH) % 13 == 0: self._citizens(y, P, rec)
        if v['antiques']: self._antiques(y)
        if v['respect13']: self._respect(y, rec)
        for f in FAM:
            w = self._war_of(f)
            rec[f].update({'crews needed': float(self.posts[f]['needed']), 'capo slots': float(self.posts[f]['slots']),
                           'unguarded': float(len(self.posts[f]['unguarded'])), 'posted': self.f[f].posted,
                           'grade: soldiers': self.mean_grade(f, 's'), 'grade: capos': self.mean_grade(f, 'c'),
                           'odds: jobs': self.fac[f]['odds'], 'tax heat': self.tax[f]['heat'],
                           'perception: home': self.perception(f, f), 'morale': w['morale'][f] if w else -1.0})

    # ================================================================== slots, crews and posts (§10.2, §10.4)
    def capo_slots(self, f):
        S = self.R13['slots']
        return S['capo_per_barracks'] * (S['barracks'] + self.wings[f] * S['barracks_per_wing']) + \
            S['capo_per_barracks'] * S['barracks'] * len(self.whole[f])

    def soldier_slots(self, f):
        S = self.R13['slots']; L = self.lvl_comp[f]; C = self.R13['levels']['compound']
        bk = S['barracks'] + self.wings[f] * S['barracks_per_wing']
        gained = (L['guard house'] - 1) * C['guard house']['count'] + (L['guard towers'] - 1) * C['guard towers']['count'] + \
            (L['barracks'] - 1) * bk
        return S['soldier_slots'] + S['soldier_slots_per_level'] * gained

    def extra_guards(self, f):
        """In a war the family mans every soldier slot (rules: slots.war_guards); in peace the 12 v2 pays."""
        if not self.v4['slots'] or not self._war_of(f): return 0.0
        return float(max(0, self.soldier_slots(f) - GUARDS))

    def _posts(self, y):
        S = self.R13['slots']; VC = self.R13['venue_crews']; v = self.v4
        P4 = self._parts() or {}          # by rank, a venue's crew lives at the venue, in no capo slot (stakes: slot False)
        slot_ok, men_n = P4.get('slot', True), P4.get('men', VC['men'])
        newark = v['slots'] and y >= S['newark_from'] and not (v['ac'] and 'Newark' in self.ac['held'])
        for f, F in self.f.items():
            whole = [b for b in BY_BOROUGH if b != f and all(self.holder[n] == f for n in BY_BOROUGH[b])]
            if v['slots']:
                for b in whole:
                    if b not in self.whole[f]:                 # its four underboss seats open (§10.4)
                        g = self.gr[f]; got = self._take_top(g['c'], 4.0)
                        g['u'][0] += got; self.fresh[f]['u'] += got
                        self.log.append((round(y, 2), f, 'holds %s whole: its underboss seats and its compound' % b))
            self.whole[f] = whole
            venues = []
            if v['venue_crews']:
                for s in self.stake[f]:
                    if not s.get('lost') and s['venue'] not in venues: venues.append(s['venue'])
            held = list(venues)
            if P4.get('recall') and venues and self.at_war(f, y): venues = []   # test: the crews come home for a war
            for x in [x for x in self.crew_out[f] if x not in venues]:     # a post given up: the crew comes home
                men = self.crew_out[f].pop(x)
                F.posted -= men
                F.soldiers += men * (1 - (VC['lost_with_havana'] if x == 'Havana' and x not in held else 0.0))
            for x in venues:
                if x not in self.crew_out[f]:
                    men = min(men_n, max(0.0, F.soldiers - S['venue_min_home']))
                    F.soldiers -= men; F.posted += men; self.crew_out[f][x] = men
            if not v['slots']:
                self.posts[f] = dict(needed=6, slots=8, staffed=6, unguarded=[], newark=False)
                continue
            units = []
            for b in BY_BOROUGH:
                if b == f: continue
                if b in whole: units.append('garrison:' + b)
                units += [n for n in BY_BOROUGH[b] if self.holder[n] == f]
            units.sort(key=lambda u: (0, 0.0, 0) if u.startswith('garrison:') else
                       (1, -self.inc_n[u].get(f, 0.0), NB.index(u)))
            fixed = S['home_crews'] + (len(venues) if slot_ok else 0) + (1 if newark else 0)
            slots = self.capo_slots(f)
            room = max(0, slots - fixed)
            self.posts[f] = dict(needed=fixed + len(units), slots=slots, staffed=min(fixed + len(units), slots),
                                 unguarded=[u for u in units[room:] if not u.startswith('garrison:')], newark=newark)
            if 'span' in v['off']:                     # the runaway test: every post guarded and staffed
                self.posts[f].update(staffed=fixed + len(units), unguarded=[])

    def _wages(self, y, P, rec):
        for f, F in self.f.items():
            extra = self.extra_guards(f)
            if extra: self._adj(f, rec, 'costs: guards', -extra * WAGE_GUARD * P ** 0.8, 'cost')
            posted = sum(self.crew_out[f].values())
            if posted: self._adj(f, rec, 'costs: posted crews', -posted * WAGE_GUARD * P ** 0.8, 'cost')
            J4 = self.v4['jobs']
            if J4 and J4['stipend']:            # every made soldier off standing duty draws the weekly stipend
                n = max(0.0, F.soldiers - (GUARDS + extra) - posted)
                st = n * J4['stipend'] * P ** 0.8; self.j4['stip'][f] = st; self.w4j['stipends'] += st / P
                if st: self._adj(f, rec, 'costs: stipends', -st, 'cost')

    # ================================================================== the rules for jobs (§5.6, §6.1, §8.1)
    def _ev_table(self):
        """A one-man contract gets a lookout under the pair rule: +5 to the odds, and both men paid and at risk."""
        tab = super()._ev_table()
        J4 = self.v4['jobs']
        if J4 and J4['pair']:
            import jobs as JOBS
            for j in tab:
                J = JOBS.BYID[j]
                if J['kind'] != 'contract' or len(J['slots']) != 1: continue
                skill, exp = JOBS.TYPICAL[min(J['tier'], 5)]; row = []
                for h in range(0, 101, 5):
                    pw = JOBS.power_of([(J['slots'][0], skill, 1.0, 1.0, 0.0)], J['slots'], [exp],
                                       intel=8 if J['target'] else 0, plan=5 if J['target'] else 0,
                                       heat_pen=max(0, (h - 30) / 4)) + 5
                    ps = JOBS.success(pw, J['base']); fl = JOBS.split_failure(1 - ps, J['violence'], h)
                    loss = 2 * (fl['arrest'] * JOBS.arrest_cost(J) + fl['injury'] * JOBS.COST['injury'] +
                                fl['death'] * JOBS.COST['death'])
                    row.append(ps * J['value'] - 2 * J['pay'] - loss)
                tab[j] = row
        return tab

    def _jk(self, f, j):
        return self.j4['keep'].get((f, j), 1.0) if self.v4['jobs'] else 1.0

    def _jtake(self, j):
        J4 = self.v4['jobs']
        if not (J4 and J4['skim']): return 1.0
        return 1.0 - J4['skim'][SKIM_KIND.get(j, 'cash')]

    def _jrep(self, f, j):
        """A score's heat factor from its doers' count of the kind last month (§8.1), the work spread evenly."""
        J4 = self.v4['jobs']
        if not (J4 and J4['repeat'] and j in SCORES13): return 1.0
        k = min(self.j4['lam'].get((f, j), 0.0), 3.0 if J4['repeat'] == 'stop3' else 5.0)
        return repeat_total(k) / k if k > 1.0 else 1.0

    def _jheat(self, f, j):
        J4 = self.v4['jobs']
        if not J4: return 1.0
        m = self._jrep(f, j)
        if J4['skim'] and SKIM_KIND.get(j) == 'goods': m *= 1.0 + J4['skim']['goods_heat']
        return m

    def _jnote(self, f, n, j, vol0, vol, v):
        J4 = self.v4['jobs']
        if not J4: return
        N = self.j4['note']; N[(f, j)] = N.get((f, j), 0.0) + vol0
        if J4['repeat'] and j in SCORES13 and vol > 0:
            self.j4.setdefault('where', {}).setdefault((f, j), set()).add(n)
            import jobs as JOBS
            h = vol * JOBS.BYID[j]['heat']
            self.w4j['score_heat'] += h; self.w4j['repeat_heat'] += h * (self._jrep(f, j) - 1.0)
        if J4['skim']:
            kind = SKIM_KIND.get(j, 'cash'); amt = vol * v * J4['skim'][kind]
            self.j4['skim'][(f, kind)] = self.j4['skim'].get((f, kind), 0.0) + amt

    def _pairs(self, f):
        F = self.f[f]
        free = F.soldiers + F.hired - (GUARDS + self.extra_guards(f)) - sum(self.crew_out[f].values())
        return max(1.0, free / 2.0)

    def _jobs_week(self, y, P, rec):
        """After the week's crews: the skim's heat, the repeat counts for next week, attention, and the time cap."""
        J4 = self.v4['jobs']
        if not J4: return
        import jobs as JOBS
        if not hasattr(self, '_jdays'):              # each crew job's automated length in game days, at standing heat 30
            self._jdays = {}
            for j in self.ev_table:
                J = JOBS.BYID[j]; ps = JOBS.typical_odds(J, 'typical', J['target'], False, heat=30)[0]
                self._jdays[j] = JOBS.PLAY_MIN[j] * JOBS.auto_factor(ps) * JOBS.PACE_DAYS
        # the skim: the men's cash, half of it spent where the IRS can see it; goods' heat is in _jheat
        if J4['skim']:
            for f in FAM:
                c = self.j4['skim'].pop((f, 'cash'), 0.0) * P ** 0.6; g = self.j4['skim'].pop((f, 'goods'), 0.0) * P ** 0.6
                self.w4j['skim_cash'] += c / P; self.w4j['skim_goods'] += g / P
                self.j4.setdefault('_last_skim', {})[(f, 'all')] = (c + g) / P
                if self.v4['taxes'] and c: self.tax[f]['dvis'] += J4['skim']['spent'] * c
        note = self.j4['note']; self.j4['note'] = {}
        where = self.j4.pop('where', {})
        keep = {}
        Ac = self.w4j['acts'][act_index(y)]; Ac['weeks'] += 1
        Ac['skim'] += sum(v for (g, kind), v in self.j4.get('_last_skim', {}).items())
        Ac['stipends'] += sum(self.j4['stip'].values()) / P
        for f in FAM:
            F = self.f[f]; A = max(1.0, F.associates); Pp = self._pairs(f)
            for j in self.ev_table:
                V = note.get((f, j), 0.0)
                if V <= 0: continue
                order = JOBS.BYID[j]['kind'] == 'order'
                if order: self.w4j['orders'] += V; Ac['orders'] += V
                else: self.w4j['contracts'] += V; Ac['contracts'] += V
                if J4['repeat'] and j in SCORES13:      # each doer's count of this kind in a month, the work spread evenly
                    lam = 4.33 * V / (A if order else Pp)
                    self.j4['lam'][(f, j)] = lam
                    if j == 'car_theft_family': Ac['lam_car'] += lam / 5
                    if j == 'truck_hijack': Ac['lam_truck'] += lam / 5
                    cap = 3.0 if J4['repeat'] == 'stop3' else 5.0
                    if lam > cap: keep[(f, j)] = cap / lam
                    if J4['repeat'] == 'to5' and lam > 3.0:     # a pattern in each neighborhood it worked: attention
                        for n in where.get((f, j), ()):
                            lvl = SCORES13[j]
                            if lvl == 'local' and self.H[n] >= 50: lvl = 'city'
                            if lvl == 'city' and F.heat_city >= 40: lvl = 'federal'
                            a = ATTENTION13[lvl] / 4.33 * min(1.0, (lam - 3.0) / 2.0)
                            if lvl == 'local': self.H[n] = min(100.0, self.H[n] + a)
                            elif lvl == 'city': F.heat_city += a
                            else: F.heat_fed += a
                            self.w4j['attention'][lvl] += a
            if J4['time_cap']:                     # the men's time: orders on the associates, contracts on the pairs
                for order in (True, False):
                    cap = 7.0 * (A if order else Pp)
                    jobs_ = [j for j in self.ev_table if (JOBS.BYID[j]['kind'] == 'order') == order and note.get((f, j), 0) > 0]
                    unit = {j: (1.0 if order else max(1.0, len(JOBS.BYID[j]['slots']) / 2.0)) * self._jdays[j] for j in jobs_}
                    jobs_.sort(key=lambda j: (-self.ev_at(j, 30) / unit[j], j))
                    for j in jobs_:
                        V = note[(f, j)] * keep.get((f, j), 1.0); need = V * unit[j]
                        k = min(1.0, cap / need) if need > 0 else 1.0
                        cap = max(0.0, cap - need * k)
                        if k < 1.0:
                            keep[(f, j)] = keep.get((f, j), 1.0) * k
                            self.w4j['cut_orders' if order else 'cut_contracts'] += V * (1 - k)
                            Ac['cut_orders' if order else 'cut_contracts'] += V * (1 - k)
        self.j4['keep'] = keep

    def _unguarded(self, rec):
        pay = self.R13['slots']['unguarded_pay']
        for f in FAM:
            ug = self.posts[f]['unguarded']
            if not ug: continue
            r = rec[f]
            rk = sum(v for k, v in r.items() if k.startswith('rackets') and v > 0)
            ti = sum(max(0.0, self.inc_n[n].get(f, 0.0)) for n in NB)
            self.w4['unguarded_weeks'] += len(ug)
            if ti > 0 and rk > 0:
                share = sum(max(0.0, self.inc_n[n].get(f, 0.0)) for n in ug) / ti
                self._adj(f, rec, 'rackets: unguarded', -(1 - pay) * rk * share, 'dirty')

    def _squeeze3(self, y):
        """v3's squeeze, with a rival leaning on an unguarded neighborhood twice as fast (§5.4)."""
        if not self.v4['slots']: return super()._squeeze3(y)
        O = RULES['overthrow']; mode = self.v3['overthrow']
        ug = {n for f in FAM for n in self.posts[f]['unguarded']}
        for n in NB:
            inc = self.inc_n[n]; h = self.holder[n]
            for g in list(self.hideout[n]):
                if g == h: continue
                if mode == 'earnings':
                    ok = inc.get(g, 0.0) > O['earnings_margin'] * inc.get(h, 0.0)
                else:
                    cg = sum(1 for (f, k), s in self.shops[n].items() if f == g and not s.closed)
                    ch = sum(1 for (f, k), s in self.shops[n].items() if f == h and not s.closed)
                    ok = cg > ch and inc.get(g, 0.0) > inc.get(h, 0.0)
                self.sq3[n][g] = self.sq3[n].get(g, 0) + (2 if n in ug else 1) if ok else 0
                if self.sq3[n][g] >= O['weeks']:
                    self._takeover(n, g, h, y); self.sq3[n] = {}; self.w3['takeovers3'] += 1
                    break

    # ================================================================== grades and the odds (§5.1, §6.3, §6.7)
    @staticmethod
    def _reconcile(dist, total):
        """Bring a grade distribution to `total` men: new men at grade I, losses pro rata. Returns (added, kept share)."""
        s = sum(dist)
        if total > s + 1e-9:
            dist[0] += total - s; return total - s, 1.0
        if total < s - 1e-9:
            k = total / s if s > 0 else 0.0
            for i in range(len(dist)): dist[i] *= k
            return 0.0, k
        return 0.0, 1.0

    @staticmethod
    def _take_top(dist, amount):
        got = 0.0
        for i in range(len(dist) - 1, -1, -1):
            t = min(dist[i], amount - got); dist[i] -= t; got += t
            if got >= amount - 1e-12: break
        return got

    def _promote(self, dist, rate):
        per = self.R13['grades']['per_grade']
        for i in range(len(dist) - 2, -1, -1):          # from the top down, so no man rises twice in a week
            move = dist[i] * min(1.0, rate / (per * (i + 1)))
            dist[i] -= move; dist[i + 1] += move

    def mean_grade(self, f, which):
        d = self.gr[f][which]; s = sum(d)
        return sum((i + 1) * x for i, x in enumerate(d)) / s if s > 0 else 1.0

    def _rank_term(self, f, y, start=False):
        """§6.3's rank and command for the typical job: three men led by a capo a tier above them."""
        G = self.R13['grades']; w = G['act_weight'][act_index(y)]
        if start:
            ms = sum((i + 1) * x for i, x in enumerate(G['start_soldier']))
            mc = sum((11 + i) * x for i, x in enumerate(G['start_capo']))
        else:
            g = self.gr[f]; tot = sum(g['s']) + sum(g['h'])
            ms = sum((i + 1) * (a + b) for i, (a, b) in enumerate(zip(g['s'], g['h']))) / tot if tot > 0 else 1.0
            tc = sum(g['c'])
            mc = sum((11 + i) * x for i, x in enumerate(g['c'])) / tc if tc > 0 else 11.0
        return w * (G['job_men'] * ms + mc)

    def _odds13(self, f, y):
        G = self.R13['grades']; k = max(0, act_index(y) - 2)
        m0 = G['scale'] * math.log(G['base_odds'] / (1 - G['base_odds']))
        power = G['base_difficulty'] + m0 - self.R0 + self._rank_term(f, y)
        base = odds(m0, G['scale'])
        oj = odds(power - G['base_difficulty'] * (1 + G['difficulty_step']['jobs'] * k), G['scale'])
        orr = odds(power - G['base_difficulty'] * (1 + G['difficulty_step']['rackets'] * k), G['scale'])
        return oj, orr, base

    def _grades(self, y, P, rec):
        G = self.R13['grades']
        for f, F in self.f.items():
            g = self.gr[f]
            added, kept = self._reconcile(g['s'], F.soldiers + F.posted)
            self.fresh[f]['s'] = self.fresh[f]['s'] * kept + added
            self._reconcile(g['h'], F.hired)
            short = self.posts[f]['staffed'] - sum(g['c'])
            if short > 1e-9:                               # a new crew: its capo is raised from the best soldier
                got = self._take_top(g['s'], min(short, max(0.0, F.soldiers - 10.0)))
                F.soldiers -= got; g['c'][0] += got; self.fresh[f]['c'] += got
            if (self.policy[f] or 'none') == 'all':
                ratio = self.fac[f]['odds'] / G['base_odds']
                self._promote(g['s'], G['soldier_successes_per_week'] * ratio)
                self._promote(g['h'], G['soldier_successes_per_week'] * ratio)
                self._promote(g['c'], G['capo_successes_per_week'] * ratio)
                self._promote(g['u'], G['underboss_successes_per_week'] * ratio)
            oj, orr, base = self._odds13(f, y)
            self.fac[f] = dict(jobs=oj / base, rackets=orr / base, odds=oj)
            r = rec[f]
            self._adj(f, rec, 'crews: jobs', r.get('crews: jobs', 0.0) * (oj / base - 1), 'dirty')
            self._adj(f, rec, 'rackets: protection', r.get('rackets: protection', 0.0) * (orr / base - 1), 'dirty')
            u = r.get('_union', 0.0)
            if u: self._adj(f, rec, 'singletons', u * (orr / base - 1), 'clean')
            if self.v4['grade_pay']:
                ms, mh = self.mean_grade(f, 's'), self.mean_grade(f, 'h')
                wages = ((GUARDS + self.extra_guards(f)) + sum(self.crew_out[f].values())) * WAGE_GUARD * P ** 0.8
                wages += self.j4['stip'].get(f, 0.0)
                crew_pay = G['pay_share'] * max(0.0, r.get('crews: jobs', 0.0))
                hired = F.hired * interp(HIRED_WAGE, y) * P ** 0.8
                prem = G['pay_step'] * ((ms - 1) * (wages + crew_pay) + (mh - 1) * hired)
                if prem > 0: self._adj(f, rec, 'costs: grade pay', -prem, 'cost')

    # ================================================================== family respect (§7.1)
    def fam_respect(self, f):
        if not self.v4['respect13']: return super().fam_respect(f)
        d = self.R13['respect']['deduction']; fr = self.fresh[f]
        return self.don[f] - d['soldier'] * fr['s'] - d['capo'] * fr['c'] - d['underboss'] * fr['u']

    def antique_count(self, f, y):
        yrs = self.R13['antiques']['years']
        return sum(1 for kind, made in self.antiques[f] if y >= made + yrs)

    def _respect(self, y, rec):
        Rs = self.R13['respect']; A = Rs['acts']; G = self.R13['grades']
        while self.don_i < len(Rs['don_changes']) and y >= Rs['don_changes'][self.don_i][0]:
            f = Rs['don_changes'][self.don_i][1]
            self.don[f] = float(Rs['new_don']); self.don_i += 1
            self.log.append((round(y, 2), f, 'a new Don'))
        for f in FAM:
            fr = self.fresh[f]
            rate = G['soldier_successes_per_week'] * self.fac[f]['odds'] / G['base_odds']
            weeks = (Rs['lines']['soldier'] - Rs['soldier_made_at']) / Rs['soldier_respect_per_success'] / max(1e-6, rate)
            fr['s'] *= 1 - 1 / max(1.0, weeks)
            fr['c'] *= 1 - 1 / Rs['capo_weeks_under_line']
            fr['u'] *= 1 - 1 / Rs['underboss_weeks_under_line']
        if (self.week + self.SPH) % 13 == 0 and self.week > 0:
            avg = {f: sum(F.inc13) / max(1, len(F.inc13)) for f, F in self.f.items()}
            for f in FAM:
                d = A['out_earn'] * sum(1 for g in FAM if g != f and avg[f] > avg[g])
                if self.chair == f: d += A['chair']
                d += A['prestige'] * (self.f[f].compound + self.deco[f] + self.antique_count(f, y))
                self.don[f] += d
        for f in FAM: rec[f]['respect'] = self.fam_respect(f)

    def _takeover(self, n, g, h, y, route='squeeze'):
        super()._takeover(n, g, h, y)
        self.sq3[n] = {}
        if route != 'squeeze':
            self.log[-1] = (round(y, 2), g, 'takes %s from %s by %s' % (n, h, 'force' if route == 'force' else 'a sit-down'))
        if self.v4['respect13']:
            A = self.R13['respect']['acts']
            self.don[g] += A['take_' + route]; self.don[h] += A['lost']
        self.w4['takeovers: ' + route] = self.w4.get('takeovers: ' + route, 0) + 1

    # ================================================================== pacts, breaches and fair dealing (§9.4, §5.2)
    def _defend(self, h, y, rec):
        before = {n: list(self.hideout[n]) for n in NB if self.holder[n] == h}
        super()._defend(h, y, rec)
        for n, fs in before.items():
            for g in fs:
                if g != h and g not in self.hideout[n]:
                    self.raided[(h, g)] = y            # raided out: the pact to stay out of h's borough (rules: war._pact)

    def _expand(self, f, y, P, rec):
        hide0 = {n: f in self.hideout[n] for n in NB}
        plots0 = {n: sum(1 for p in self.plots[n] if p['owner'] == f) for n in NB}
        mkt0 = {n: sum(1 for p in self.plots[n] if p['owner'] == f and p.get('market')) for n in NB}
        self._expanding = f if (self.v4['trade_target'] or self.v4['sea']) else None
        try:
            if self.v4['by_rank']:
                passes = RULES['runaway']['expand_passes'] if self.v3['runaway'] == f else 1
                for _ in range(passes): self._expand_rank(f, y, P, rec)
            else:
                super()._expand(f, y, P, rec)
        finally:
            self._expanding = None
        W = self.R13['war']
        for n in NB:
            if self.v4['food']:
                fair = sum(1 for p in self.plots[n] if p['owner'] == f and p.get('market')) - mkt0[n]
                if fair > 0:
                    self._good(f, BOROUGH_OF[n], fair * self.R13['food']['fair_purchase']); self.w4['fair_purchases'] += fair
            h = self.holder[n]
            if h == f or BOROUGH_OF[n] != h or (h, f) not in self.raided or y > self.raided[(h, f)] + W['pact_years']:
                continue
            if ((f in self.hideout[n]) and not hide0[n]) or sum(1 for p in self.plots[n] if p['owner'] == f) > plots0[n]:
                self.breach[(h, f)] = self.breach.get((h, f), 0) + 1
                self.log.append((round(y, 2), f, 'breaks its pact with %s in %s' % (h, n)))

    def invest(self, f, F, y, rec, P=None):
        """v2's building, with a shop bought from a citizen counted as a fair purchase (§5.2)."""
        base = self._invest_rank if self.v4['by_rank'] else super().invest
        if not self.v4['food'] or self.week % 2 != FAM.index(f) % 2:
            return base(f, F, y, rec, P)
        mine0 = {(n, k) for n in NB for (g, k) in self.shops[n] if g == f}
        ind0 = {n: dict(self.indep[n]) for n in NB}
        sb0 = self.stats['staples_bought']
        out = base(f, F, y, rec, P)
        for n in NB:
            for (g, k) in self.shops[n]:
                if g != f or (n, k) in mine0: continue
                if (self.stats['staples_bought'] > sb0 and self.staple.get((n, k)) == f) or self.indep[n][k] < ind0[n][k] - 1e-9:
                    self._good(f, BOROUGH_OF[n], self.R13['food']['fair_purchase']); self.w4['fair_purchases'] += 1
        return out

    def _treasury_pays(self, key):
        return key in self.v4['treasury_pays']

    def blocked(self, f, n, y):
        """pact_kept: f doesn't buy or open a hideout in the borough of a holder that raided it out within the pact's year."""
        if not self.v4['pact_kept']: return False
        h = self.holder[n]
        return (h != f and BOROUGH_OF[n] == h and (h, f) in self.raided
                and y <= self.raided[(h, f)] + self.R13['war']['pact_years'])

    def weakness(self, h):
        w = super().weakness(h)
        f = self._expanding
        if f and f != h:
            if self.v4['trade_target']:
                w *= 1 + self.R13['trade_target']['weight'] * self.trade[f].get(h, 0.0)
            if self.v4['sea']:
                S = self.R13['runaway_si_sea']
                if f == S['family'] and h == S['target']: w *= S['target_weight']
        return w

    # ================================================================== war (§9.4, §9.2)
    def _war_of(self, f):
        for w in self.wars:
            if f == w['a'] or f == w['d']: return w
        return None

    def at_war(self, f, y):
        return super().at_war(f, y) or any(f == w['a'] or f == w['d'] for w in self.wars)

    def _men(self, f):
        F = self.f[f]; return F.soldiers + F.hired

    def _morale0(self, f):
        W = self.R13['war']
        return float(W['morale_start'] + (W['kitchen'] if self.lvl_comp[f]['kitchen and mess'] >= W['kitchen_level'] else 0) +
                     (W['decoration'] if self.deco[f] >= W['decoration_level'] else 0))

    def _lose(self, f, amount):
        F = self.f[f]; tot = F.soldiers + F.hired
        if tot <= 0 or amount <= 0: return 0.0
        hs = F.hired / tot
        a = min(amount, max(0.0, F.soldiers - 10.0) + F.hired)
        F.hired = max(0.0, F.hired - a * hs); F.soldiers = max(10.0, F.soldiers - a * (1 - hs))
        return a

    def _leader_active(self, L):
        """Whether a coalition stands against L (§11.3): 13 weeks above a third, or the Commission's sanction."""
        return (self.f[L].coalition or yfrac(self.week) < self.sanction_until[L] or
                any(self.holder[n] == L for n in self.sanction[L]))

    def _members(self, L):
        """The families in the coalition against L: all but the weak, who bandwagon, and its friends, who stay out."""
        CW = self.v4['coalition_war']
        if not CW or not self._leader_active(L): return []
        return [g for g in FAM if g != L and self.last_power.get(g, 0.2) >= CW['weak'] and self.rel[g][L] < CW['friend']]

    def _lenders(self, x, o):
        """The coalition's members at peace, lending men to x, whoever it is, in a war against the leader o (§9.4):
        the men a rival sees before it declares, and the men in the fight."""
        return [g for g in self._members(o) if g != x and not self._war_of(g)]

    def _lent(self, x, o):
        CW = self.v4['coalition_war']
        return sum(CW['lend'] * self._men(g) for g in self._lenders(x, o)) if CW else 0.0

    def _lose_side(self, side, other, amount):
        """A side's loss in a fight, shared with the men lent to it by their numbers."""
        L = self._lenders(side, other) if self.v4['coalition_war'] else []
        if not L: return self._lose(side, amount)
        CW = self.v4['coalition_war']; own = self._men(side)
        parts = [(g, CW['lend'] * self._men(g)) for g in L]
        tot = own + sum(m for _, m in parts)
        if tot <= 0: return 0.0
        for g, m in parts: self._lose(g, amount * m / tot)
        return self._lose(side, amount * own / tot)

    def _fight_margin(self, w, x, o, y):
        W = self.R13['war']
        mx, mo = self._men(x) + self._lent(x, o), self._men(o) + self._lent(o, x)
        sx = mx / max(1e-6, mx + mo)
        fx = W['power_low'] + (W['power_high'] - W['power_low']) * w['morale'][x] / 100
        fo = W['power_low'] + (W['power_high'] - W['power_low']) * w['morale'][o] / 100
        rk = self._rank_term(x, y) - self._rank_term(o, y) if self.v4['grades'] else 0.0
        return W['base_power'] * (fx * sx - fo * (1 - sx)) + rk

    def _raid(self, w, x, o, y, P):
        """One raid by x on o: o's footholds in x's own ground first, then o's neighborhoods, richest first."""
        W = self.R13['war']; C = W['casualties']
        tgt = next((('foothold', n) for n in NB if self.holder[n] == x and o in self.hideout[n]), None)
        if tgt is None:
            cands = [n for n in NB if self.holder[n] == o]
            if not cands: return
            cands.sort(key=lambda n: (0 if x in self.hideout[n] else 1, -self.inc_n[n].get(o, 0.0), NB.index(n)))
            tgt = ('nbhd', cands[0])
        kind, n = tgt
        paid = self.holder[n] == x or x in self.hideout[n]          # a precinct x pays: the raid is quick and quiet
        p = odds(self._fight_margin(w, x, o, y) + (W['home_bonus'] if kind == 'foothold' else -W['home_bonus']))
        win = self.rs['war'].random() < p
        self.w4['raids'] += 1; w['raids'][x] += 1
        self.H[n] = min(100.0, self.H[n] + W['raid_heat'] * (W['quiet'] if paid else 1.0))
        if self.v4['food']: self._harm(x, BOROUGH_OF[n], self.R13['food']['war_raid_harm'])
        self.kit[x]['cars'] = max(0.0, self.kit[x]['cars'] - W['cars_lost_per_raid'])
        if win:
            self.w4['raids_won'] += 1; lx, lo = C['att_win'], C['def_lose']
            w['jobs'][x] += 1                                   # a job done against the enemy (§9.4)
            w['morale'][x] += W['enemy_job'] + W['front']; w['morale'][o] += W['property']
            if kind == 'foothold':
                self.hideout[n].discard(o); self.cooldown[(o, n)] = self.week + self.pv['hideout_cooldown']
                for key in [key for key, s in self.shops[n].items() if key[0] == o and s.mode == 'F']:
                    del self.shops[n][key]
                    if self.staple.get((n, key[1])) == o: self.staple[(n, key[1])] = 'seller'
            elif x not in self.hideout[n]:
                self.hideout[n].add(x); w['hide'][x].append(n)
            else:
                theirs = [key for key in self.shops[n] if key[0] == o]
                plots = [q for q in self.plots[n] if q['owner'] == o]
                if theirs:
                    key = theirs[0]; s = self.shops[n].pop(key); k = key[1]
                    if (x, k) not in self.shops[n]:
                        s2 = Shop(k, 'F', x, staple=s.staple); s2.age = s.age
                        self.shops[n][(x, k)] = s2; w['shops'][x].append((n, k))
                        if self.staple.get((n, k)) == o: self.staple[(n, k)] = x
                    else:
                        w['razed'][x].append((n, k))
                        if self.staple.get((n, k)) == o: self.staple[(n, k)] = 'seller'
                elif plots:
                    plots[0]['owner'] = x; w['plots'][x].append((n, plots[0]))
                cx = sum(1 for key in self.shops[n] if key[0] == x); co = sum(1 for key in self.shops[n] if key[0] == o)
                bare = co == 0 and not any(q['owner'] == o for q in self.plots[n])
                if cx > co or bare:
                    self._takeover(n, x, o, y, route='force'); w['taken'][x].append(n)
                    w['morale'][x] += W['nbhd']
        else:
            lx, lo = C['att_lose'], C['def_win']
            w['morale'][x] += W['raid_lost']
            if W.get('defend_won'): w['morale'][o] += W['defend_won']      # war_rules: a raid beaten off
        for side, loss in ((x, lx), (o, lo)):
            a = self._lose_side(side, o if side == x else x, loss); w['lost'][side] += a; w['morale'][side] += W['man'] * a

    def _war_week(self, y, P, rec):
        W = self.R13['war']
        for w in list(self.wars):
            w['weeks'] += 1
            a, d = w['a'], w['d']
            for x, o in ((a, d), (d, a)):
                nr = W['raids_per_crew'] * max(1, self.posts[x]['staffed'] - 1)
                for _ in range(int(nr) + (1 if self.rs['war'].random() < nr - int(nr) else 0)):
                    self._raid(w, x, o, y, P)
            for x in (a, d):
                m = w['morale'][x]
                rate = W['attrition'] * (0.5 if m >= W['attrition_high_at'] else 2.0 if m <= W['attrition_low_at'] else 1.0)
                lost = self._lose(x, rate * self._men(x)); w['lost'][x] += lost
                m += W['attrition_man'] * lost
                m += W['kickup_per5'] * self.v4['kickup_war'] / 5
                if self.hungry[x]: m += W['hungry']
                w['morale'][x] = min(100.0, max(0.0, m))
                if self.v4['kickup_war']:
                    s = self._snap[x]
                    self.f[x].dirty += self.v4['kickup_war'] / 100 * max(0.0, s['dirty'] + s['costs'])
                if self.v4['war_cost'] == 'itemized':
                    if not City3.at_war(self, x, y) and self._snap[x]['war']:      # v2's fifth, for a war v2 doesn't know
                        self._adj(x, rec, 'costs: war', -self._snap[x]['war'], 'cost')
                    gross = sum(val for key, val in rec[x].items() if key.startswith(('rackets', 'crews')) and val > 0)
                    self._adj(x, rec, 'costs: war (the mattresses)', -W['mattress_loss'] * gross, 'cost')
            for x in (a, d):
                w['morale'][x] = min(100.0, max(0.0, w['morale'][x]))
            CR, CW = self.v4['commission_rule'], self.v4['coalition_war']
            if CR and w['why'] == 'will' and w['weeks'] == CR['weeks'] and self._ruling(w, y, P, rec):
                continue
            if CR and CR.get('all_wars') and w['why'] != 'will' and (w['why'] != 'coalition' or CR.get('coalition_too')) \
                    and w['weeks'] == CR['weeks'] and self._impose(w, y, P, rec):
                continue
            if CW and CW.get('restore') and w['why'] == 'coalition' and not self._leader_active(d):
                self._return(w, a, d, y); self._return(w, d, a, y); self._end_war(w, None, y)
                self.w4r['coalition_ended'] = self.w4r.get('coalition_ended', 0) + 1
                self.log.append((round(y, 2), a, 'ends its coalition war on %s, each side giving back what it took' % d))
                continue
            if w['weeks'] >= W['max_weeks'] and 'commission' not in self.v4['off']:   # the Commission ends it here
                if self.v4['end_restore']:
                    self._return(w, a, d, y); self._return(w, d, a, y)
                self._end_war(w, None, y); self.w4['peace_forced'] += 1
                self.log.append((round(y, 2), a, 'the war with %s ends %s' % (
                    d, 'with what each side took given back' if self.v4['end_restore'] else 'where it stands')))

    def _bar(self, a, y):
        """The Commission's sanction on a serial aggressor: no war without a grievance for the years the rule sets.
        The AI complies; the pusher's next war at will waits for the bar's end."""
        CR = self.v4['commission_rule']; R = self.w4r
        R['barred'] = R.get('barred', 0) + 1
        self.ruled[a] = []
        if self.v4['push'] and a == self.v3['runaway']:
            self._push_next = max(self._push_next, y + CR['bar_years'])
        self.log.append((round(y, 2), a, 'is barred by the Commission from wars without a grievance'))

    def _yes(self, x, o):
        """Votes against x at the Commission in its war with o: o's, and every other Don's except x's friends and,
        when x holds a third of the city's power, the weak."""
        CR = self.v4['commission_rule']; big = self.last_power.get(x, 0.2) > 1 / 3
        fr = CR['friend_big'] if big and CR.get('friend_big') is not None else CR['friend']
        return 1 + sum(1 for g in FAM if g not in (x, o) and self.rel[g][x] < fr
                       and not (big and self.last_power.get(g, 0.2) < CR['weak']))

    def _impose(self, w, y, P, rec):
        """§9.4: a war over a grievance that outlasts a season goes to the vote too, and with three votes the
        Commission imposes peace on §9.4's terms: the side that has lost more ground buys it all back at the price of
        peace, or, if it can't pay, cedes one of its neighborhoods for the rest. True when the war ends."""
        a, d = w['a'], w['d']; R = self.w4r
        la, ld = len(self._taken(w, d, a)[0]), len(self._taken(w, a, d)[0])
        if la == ld == 0: return False
        loser, winner = (a, d) if la > ld else (d, a)
        R['imposed_votes'] = R.get('imposed_votes', 0) + 1
        if self._yes(winner, loser) < 3:
            self.log.append((round(y, 2), winner, 'the Commission does not impose peace in its war with %s' % loser))
            return False
        R['imposed'] = R.get('imposed', 0) + 1
        price, took = self._war_price(w, loser, winner, y, P)
        F = self.f[loser]; rest = [n for n in NB if self.holder[n] == loser]
        if F.clean + F.dirty >= price:
            self.issue(Cmd(self.week, loser, 'PEACE', (winner, 'pay', round(price, 2))), y, P, rec)
        elif rest:
            n = min(rest, key=lambda m: (self._nbhd_value(m, loser, y, P), NB.index(m)))
            self.issue(Cmd(self.week, loser, 'PEACE', (winner, 'cede', n)), y, P, rec)
        else:
            self._return(w, winner, loser, y); self._end_war(w, winner, y)
        self.log.append((round(y, 2), loser, 'makes peace with %s as the Commission imposes it' % winner))
        return True

    def _ruling(self, w, y, P=None, rec=None):
        """§9.4: the chair calls a meeting when an unprovoked war outlasts a season, and the Dons vote on the dispute.
        True when the war ends. With repay the aggressor also pays the other side the price of peace for what it took."""
        CR = self.v4['commission_rule']; a, d = w['a'], w['d']; R = self.w4r
        big = self.last_power.get(a, 0.2) > 1 / 3
        fr = CR['friend_big'] if big and CR.get('friend_big') is not None else CR['friend']
        if CR.get('friend_will') is not None: fr = max(fr, CR['friend_will'])
        yes = 1 + sum(1 for g in FAM if g not in (a, d) and self.rel[g][a] < fr
                      and not (big and self.last_power.get(g, 0.2) < CR['weak']))
        R['rulings'] += 1
        if yes < 3:
            self.log.append((round(y, 2), a, 'the Commission does not rule against it in its war with %s' % d))
            return False
        R['carried'] += 1
        self.ruled[a] = [t for t in self.ruled[a] if t > y - CR['years']] + [y]
        bar = len(self.ruled[a]) >= CR['repeat'] and CR.get('punish', 'target') == 'bar'
        if len(self.ruled[a]) >= CR['repeat'] and not bar:
            if self.sanction_until[a] <= y: R['serial'] += 1
            self.sanction_until[a] = y + CR['years']
            self.log.append((round(y, 2), a, 'stands sanctioned by the Commission for its wars'))
        if CR['defy']:
            R['defied'] += 1
            took = self._taken(w, a, d)[0]
            self.sanction[a] = list(dict.fromkeys(self.sanction[a] + took))
            self.log.append((round(y, 2), a, 'defies the Commission over its war with %s' % d))
            if bar: self._bar(a, y)
            return False
        if CR.get('repay'):
            price = self._war_price(w, d, a, y, P)[0]
            self._return(w, a, d, y)
            R['repaid'] = R.get('repaid', 0.0) + min(price, max(0.0, self.f[a].clean + self.f[a].dirty))
            self.issue(Cmd(self.week, a, 'PEACE', (d, 'pay', round(price, 2))), y, P, rec)
            if self._war_of(a) is w: self._return(w, d, a, y); self._end_war(w, d, y)
        else:
            self._return(w, a, d, y); self._return(w, d, a, y)
            self._end_war(w, d, y)
        self.log.append((round(y, 2), a, 'gives back what it took from %s, as the Commission rules' % d))
        if bar: self._bar(a, y)
        return True

    def _cuts(self, y):
        """§7.2: a family at war cuts its enemy's route where the route crosses its ground: a stop at a choke point,
        else a day's delay on each delivery."""
        R = self.R13['war']['routes']; cut = {f: None for f in FAM}
        for w in self.wars:
            for x, o in ((w['a'], w['d']), (w['d'], w['a'])):
                via = R.get(x, {})
                if o in via:
                    until = via[o]
                    if until is not None and y < until: cut[x] = 'choke'
                    elif cut[x] is None: cut[x] = 'delay'
        return cut

    def buy_price(self, n, r):
        if self._cut.get(n) == 'choke' and self.importer.get(r) == n:      # the import waits at the gate: the dock's price
            return self.prices[r] * (1 + 0.5 * self.dock_rate(n, 1950))
        return super().buy_price(n, r)

    def _route_losses(self, rec):
        W = self.R13['war']
        for f in FAM:
            c = self._cut[f]
            if not c: continue
            imp = sum(v for k, v in rec[f].items() if k.startswith('imports: ') and v > 0)
            if c == 'choke': self.w4['choke_weeks'] += 1
            else: self.w4['delay_weeks'] += 1
            if imp: self._adj(f, rec, 'imports: route cut', -(W['cut_choke'] if c == 'choke' else W['cut_delay']) * imp, 'clean')

    def _nbhd_cost(self, n, y, P):
        """What a neighborhood costs to buy and build into (§10.5): a plot, its housing and a hideout."""
        a = self.allowed(0, y, n) or 'rowhouses'
        return self.plot_price(n, y) + self.bld_price(a, y) + FAMILY_BUILDINGS['hideout']['price'] * P ** 0.8

    def _plot_cost(self, n, q, y):
        return self.plot_price(n, y) + (self.bld_price(q['bld'], y) if q['bld'] else 0.0)

    def _taken(self, w, o, s):
        """What o has taken from s in this war and still holds."""
        took = [n for n in w['taken'][o] if self.holder[n] == o and w['orig'][n] == s]
        shops = [(n, k) for n, k in w['shops'][o] if (o, k) in self.shops[n] and w['orig'][n] == s]
        plots = [(n, q) for n, q in w['plots'][o] if q['owner'] == o and any(q is z for z in self.plots[n])]
        hides = [n for n in w['hide'][o] if o in self.hideout[n] and self.holder[n] != o]
        return took, shops, plots, hides

    def _war_price(self, w, s, o, y, P):
        """§9.4: what o took from s, at what it would cost to buy and build, plus a season of what it earns."""
        took, shops, plots, hides = self._taken(w, o, s)
        price = sum(self._nbhd_cost(n, y, P) for n in took) + sum(self._shop_price(k, n, y) for n, k in shops)
        price += sum(self._plot_cost(n, q, y) for n, q in plots) + len(hides) * FAMILY_BUILDINGS['hideout']['price'] * P ** 0.8
        weekly = sum(max(0.0, self.inc_n[n].get(o, 0.0)) for n in took) + \
            sum(max(0.0, self._shop_week.get((n, o, k), 0.0)) for n, k in shops if n not in took) + \
            sum(max(0.0, self.rent(q['bld'], n, y)) for n, q in plots if q['bld'] and n not in took)
        return price + self.R13['war']['price_weeks'] * weekly, took

    def _nbhd_value(self, n, f, y, P):
        return self._nbhd_cost(n, y, P) + self.R13['war']['price_weeks'] * max(0.0, self.inc_n[n].get(f, 0.0))

    def _key_point(self, s):
        """The neighborhood that stands for a family's key point: its home borough's busiest (rules: war._key_point)."""
        return max(BY_BOROUGH[s], key=lambda n: (self.pull[n], -NB.index(n)))

    def _sues(self, w, s, y):
        W = self.R13['war']; o = w['d'] if s == w['a'] else w['a']
        lost = self._taken(w, o, s)[0]
        avg = sum(self.f[s].inc13) / max(1, len(self.f[s].inc13))
        J4 = self.v4['jobs']
        if J4 and J4['peace_tally'] and w['cost'][s] >= J4['peace_tally'] * 13 * max(500.0, w['base'][s]['inc']):
            self.w4j['tally_suits'] += 1
            return True
        return (len(lost) >= W['sue_nbhd'] or (len(lost) >= 1 and self._key_point(s) in lost) or
                avg < W['sue_earnings'] * w['base'][s]['inc'] or
                self.last_power.get(s, 0.2) < W['sue_power'] * w['base'][s]['share'])

    def _return(self, w, o, s, y):
        """Everything o took from s goes back."""
        took, shops, plots, hides = self._taken(w, o, s)
        for n, k in shops:
            if (s, k) not in self.shops[n]:
                sh = self.shops[n].pop((o, k)); s2 = Shop(k, sh.mode, s, staple=sh.staple); s2.age = sh.age
                self.shops[n][(s, k)] = s2
                if self.staple.get((n, k)) == o: self.staple[(n, k)] = s
        for n, q in plots: q['owner'] = s
        for n in took:
            self.holder[n] = s; self.hideout[n].discard(s)
            if any(f == o for (f, k) in self.shops[n]) or any(q['owner'] == o for q in self.plots[n]): self.hideout[n].add(o)
            else: self.hideout[n].discard(o)
            self.squeeze[n] = {}; self.sq3[n] = {}
        for n in hides:
            if self.holder[n] == s and not any(f == o for (f, k) in self.shops[n]) and not any(q['owner'] == o for q in self.plots[n]):
                self.hideout[n].discard(o)
        self._nb_counts()

    def _end_war(self, w, winner, y):
        if w in self.wars: self.wars.remove(w)
        a, d = w['a'], w['d']
        if self.v4['push'] and self.v3['runaway'] in (a, d):
            self._push_next = y + self.v4['push']['rest'] / 52
        self.war_until[(a, d)] = self.war_until[(d, a)] = y + self.R13['war']['cooldown_years']
        w['end'] = round(y, 2); w['winner'] = winner
        if winner and self.v4['respect13']:
            A = self.R13['respect']['acts']; loser = d if winner == a else a
            self.don[winner] += A['war_won']; self.don[loser] += A['war_lost']

    # ================================================================== supplies, trade and perception (§7.2, §5.2)
    def _active(self, f, b):
        for n in BY_BOROUGH[b]:
            if self.holder[n] == f or f in self.hideout[n] or any(p['owner'] == f for p in self.plots[n]) or \
                    any(key[0] == f for key in self.shops[n]):
                return True
        return False

    def perception(self, f, b):
        pc = self.perc[f][b]
        if pc['base'] is None: return 0.0
        return max(-100.0, min(100.0, pc['base'] + pc['good'] - pc['harm']))

    def _good(self, f, b, amount):
        pc = self.perc[f][b]
        if pc['base'] is None: pc['base'] = self.R13['food']['first_impression']
        pc['good'] += amount

    def _harm(self, f, b, amount):
        pc = self.perc[f][b]
        if pc['base'] is None: pc['base'] = self.R13['food']['first_impression']
        pc['harm'] += amount

    def boycotted(self, f, y):
        B = self.R13['boycott']
        if f == 'Staten Island' or y >= B['wfc'] or not self.v4['boycott']: return False
        w = self._war_of(f)
        hostile = self.rel['Staten Island'][f] <= B['distant_below'] or (w is not None and 'Staten Island' in (w['a'], w['d']))
        return hostile and self.foreman[f] < B['friendship']

    def _boycott(self, y, P, rec):
        B = self.R13['boycott']
        for f in FAM:
            if not self.boycotted(f, y): continue
            r = rec[f]; tax = r.get('docks: tax paid', 0.0)          # recorded as a cost (negative)
            if tax:
                self._adj(f, rec, 'docks: tax paid', -tax, 'cost')
                self._adj('Staten Island', rec, 'docks: waterfront tax', tax, 'dirty')
            self._adj(f, rec, 'costs: boycott', -B['markup'] * r.get('_dock_trade', 0.0), 'cost')
            self.w4['boycott_weeks'] += 1

    def _supplies(self, y, P, rec):
        T = self.R13['trucking']; Fd = self.R13['food']; v = self.v4
        loads = {f: [0.0, 0.0] for f in FAM}                 # within the borough, to another
        spend = {f: {g: 0.0 for g in FAM} for f in FAM}
        for (n, f, k), profit in self._shop_week.items():
            if profit <= 0: continue
            S = STOREFRONTS[k]; inp, frac = S['input']
            if not inp or not frac: continue
            ratio = self.buy_price(f, inp) / LOCAL[inp] if inp in RESOURCES else 1.0
            margin = 1 - frac * ratio - S['wage']
            if margin <= 0.02: continue
            rev = profit / margin
            imp = self.importer.get(inp) if inp in RESOURCES else None
            across = BOROUGH_OF[n] != f or (imp is not None and imp != f)
            loads[f][1 if across else 0] += rev * frac / (LOCAL[inp] if inp in RESOURCES else T['goods_load_value'])
            if imp is not None and imp != f: spend[f][imp] += rev * frac * ratio
        for f, F in self.f.items():
            food = Fd['per_man'] * (F.soldiers + F.hired)
            imp = self.importer.get('food')
            grown = sum(F.prod[k] * PRODUCTION[k]['out'][1] for k in ('farm', 'fishery') if k in PRODUCTION and not F.idle[k])
            own = imp == f or grown >= food
            loads[f][0 if own else 1] += food
            if v['food']:
                unit = self.buy_price(f, 'food') if imp == f else (self.prices['food'] if own else self.buy_price(f, 'food'))
                cost = food * unit
                if F.clean + F.dirty >= (1 - self._mt(f)) * cost:
                    self._adj(f, rec, 'costs: food', -cost, 'cost'); self.hungry[f] = False
                else:
                    self.hungry[f] = True; self.w4['hungry_weeks'] += 1
                if not own: spend[f][imp] += cost
            for res, q in F.build_mats.items():
                im = self.importer.get(res)
                loads[f][0 if im == f else 1] += q
                if im not in (None, f): spend[f][im] += q * self.prices.get(res, LOCAL.get(res, 0.0))
            for k, S in PRODUCTION.items():
                if F.prod[k] and S['out'][0] in RESOURCES and not F.idle[k]: loads[f][0] += F.prod[k] * S['out'][1]
            tax = -rec[f].get('docks: tax paid', 0.0)
            if tax > 0: spend[f]['Staten Island'] += tax
            if v['trucking']:
                wi, ac = loads[f]; cap = T['own_capacity']
                oa = min(cap, ac); ow = min(cap - oa, wi)
                cost = (oa * T['across'] + ow * T['within'] +
                        T['hired_mult'] * ((ac - oa) * T['across'] + (wi - ow) * T['within'])) * P ** 0.8
                self._adj(f, rec, 'costs: trucking', -cost, 'cost')
            rec[f]['loads'] = loads[f][0] + loads[f][1]
            tot = sum(spend[f].values())
            for g in FAM:
                self.trade[f][g] += ((spend[f][g] / tot if tot > 0 else 0.0) - self.trade[f][g]) / 13
        if v['food']:
            fg = 0.5 ** (1 / Fd['fade_half_life_weeks']); fh = 0.5 ** (1 / Fd['harm_half_life_weeks'])
            season = (self.week + self.SPH) % 13 == 0
            for f in FAM:
                for b, pc in self.perc[f].items():
                    active = b == f or self._active(f, b)
                    if active and pc['base'] is None: pc['base'] = Fd['first_impression']
                    pc['good'] *= fg; pc['harm'] *= fh
                    if not active and pc['base'] is not None: pc['base'] *= fh      # it fades once the family leaves
                    if season and active and any(key[0] == f for n in BY_BOROUGH[b] for key in self.shops[n]):
                        pc['good'] += Fd['fair_prices']
                d = 0.0
                for n in NB:
                    if self._hold0[n] == f: base = self.pv['bribe_base'] * (1 + self._H0[n] / 100)
                    elif f in self._hide0[n]: base = 0.5 * self.pv['bribe_base'] * (1 + self._H0[n] / 100)
                    else: continue
                    pr = self.perception(f, BOROUGH_OF[n])
                    if pr > 0 or Fd['bribe_surcharge_below_zero']:
                        d += base * Fd['bribe_discount_at_full'] * pr / 100
                if d: self._adj(f, rec, 'costs: precinct bribes', d * era_bribe_mult(y) * P ** 0.8, 'cost')
            if season: self.soup = {}

    def kit_need(self, f):
        need = super().kit_need(f)
        p = getattr(self.f[f], 'posted', 0.0)
        if p:
            need['arms'] += p; need['vests'] += p * RULES['arsenal']['vest_share']
            need['cars'] += math.ceil(p / RULES['cars']['men_per_car'])
        return need

    def eff_n(self, f, n):
        if 'span' in self.v4['off']: return 1.0
        e = super().eff_n(f, n)
        if self.v4['sea']:
            S = self.R13['runaway_si_sea']
            if f == S['family'] and BOROUGH_OF[n] == S['target'] and yfrac(self.week) < self.R13['sea']['verrazzano']:
                e *= self.R13['sea']['ferry_efficiency']
        return e

    def _cover(self, f, c):
        return 1.0 if 'men' in self.v4['off'] else c

    def _fed_size(self, f):
        return 0.0 if 'federal' in self.v4['off'] else 1.0

    def dock_rate(self, n, y):
        r = super().dock_rate(n, y)
        if self.v4['sea'] and n == self.R13['runaway_si_sea']['target']:
            r = max(r, min(self.R13['runaway_si_sea']['rate'], 0.06 if y >= D['wfc'] else 1.0))
        return r

    def recruit(self, y, rec):
        """V1's recruiting (v3's respect weighting kept) with 1.3's made cap, twelve a crew staffed, and its costs,
        paid upfront (§5.6)."""
        if not self.v4['slots']: return super().recruit(y, rec)
        O = self.R13['orders']; P = pros(y)
        bus = interp(HUBS['Bus station (Jersey City)'], y)
        air = interp(HUBS['The airport (Queens)'], y)
        hired = interp(HUBS['Hired soldiers (New Jersey; the hit bureau to 1941)'], y)
        incs = {g: max(1.0, sum(F.inc13) / max(1, len(F.inc13))) for g, F in self.f.items()}
        if self.v3['respect_recruit']:
            wt = RULES['respect']['recruit_weight']; ti = sum(incs.values())
            fr = {g: self.fam_respect(g) for g in FAM}; tr = sum(fr.values())
            incs = {g: max(1.0, ((1 - wt) * incs[g] / ti + wt * fr[g] / tr) * ti) for g in FAM}
        tot = sum(incs.values())
        war = D['war'] <= y < D['war_end']
        per_drive = O['drive_recruits'] * O['drive_odds']
        drive = (O['drive_takes'] + O['drive_pay'] * per_drive) / per_drive        # a hub recruit, upfront
        bus_cost = drive * (self.R13['ac_family']['hub_price_mult'] if self.v4['ac'] and 'Jersey City' in self.ac['held'] else 1.0)
        for n, F in self.f.items():
            sh = incs[n] / tot
            local = LOCAL_RECRUITS_PER_NBHD * sum(F.nbhd.values()) * (0.4 if war else 1.0)
            b_, a_ = bus * sh, air * (0.4 if n == 'Queens' else 0.15)
            new = local + b_ + a_
            if F.associates < 70 + 14 * sum(F.nbhd.values()):
                F.associates += new
                mult = O['war_mult'] if self.at_war(n, y) else 1.0
                cost = (local * O['local_pay'] / O['local_odds'] + b_ * bus_cost + a_ * drive) * mult * P ** 0.8
                self._adj(n, rec, 'costs: recruiting', -cost, 'cost')
            F.associates *= 1 - 0.12 / 52
            F.soldiers *= 1 - 0.05 / 52
            P4 = self._parts() or {}
            if not P4.get('slot', True):                       # the venue's crew lives there: its men are made again
                cap = self.R13['slots']['men_per_crew'] * self.posts[n]['staffed']
            elif P4.get('men') is not None:                    # test: the venue's slot, without its men
                cap = self.R13['slots']['men_per_crew'] * (self.posts[n]['staffed'] - len(self.crew_out[n]))
            else:
                cap = self.R13['slots']['men_per_crew'] * self.posts[n]['staffed'] - F.posted
            if F.soldiers < cap and F.associates > 40:
                made = min(cap - F.soldiers, 0.4 * (F.associates - 40) / 52)
                F.soldiers += made; F.associates -= made
            if (self.at_war(n, y) or F.soldiers < 40) and F.hired < 12:
                F.hired += min(hired * sh * 2, 12 - F.hired)
            elif F.hired > 0 and not self.at_war(n, y):
                F.hired *= 0.98
            rec[n]['recruits'] = new

    # ================================================================== building levels (§10.6, §10.2)
    def _sync_prod(self, f, k):
        lv = self.lvl_prod[f][k]; n = self.f[f].prod[k]
        while len(lv) < n: lv.append(1)
        while len(lv) > n: lv.remove(min(lv))

    def _level_open(self, f, L, y, compound=False):
        """May a building go from level L to L + 1 now? Inside the compound its buildings can pass the mansion's tier."""
        Lv = self.R13['levels']
        if L >= 5 or act_index(y) < Lv['opens_act'][L]: return False
        return compound or L + 1 <= self.f[f].compound + 1

    def _comp_price(self, name, L):
        """The compound building's level-1 price is its share of the price of the tier it opens at (§10.5)."""
        C = self.R13['levels']['compound'][name]; T = COMPOUND_TIERS[TIER[C['tier'] - 1]]
        fac = 1.0 if L == 1 else self.R13['levels']['price_factor'][L - 2]
        return C['share'] * T['price'] * fac, {q: x * C['share'] * fac for q, x in T['m'].items()}, fac

    def _deco_price(self, L):
        Lv = self.R13['levels']; T = COMPOUND_TIERS[TIER[Lv['decoration_tier'] - 1]]
        fac = 1.0 if L == 1 else Lv['price_factor'][L - 2]
        return Lv['decoration_share'] * T['price'] * fac, {'wood': Lv['decoration_share'] * T['m']['wood'] * fac}, fac

    def _level_income(self, rec):
        Lv = self.R13['levels']
        for f, F in self.f.items():
            d = sum(Lv['shop_profit_per_level'] * (L - 1) * max(0.0, self._shop_week.get((n, g, k), 0.0))
                    for (n, g, k), L in self.lvl_shop.items() if g == f and L > 1)
            if d: self._adj(f, rec, 'shops: levels', d, 'clean')
            e = 0.0
            for k, lv in self.lvl_prod[f].items():
                self._sync_prod(f, k)
                S = PRODUCTION[k]; res = S['out'][0]
                if res in RESOURCES and not F.idle[k]:
                    e += Lv['output_per_level'] * sum(L - 1 for L in lv) * S['out'][1] * self.prices[res]
            if e: self._adj(f, rec, 'production: levels', e, 'clean')
        if (self.week + self.SPH) % 13 == 0:
            self.lvl_shop = {key: L for key, L in self.lvl_shop.items() if (key[1], key[2]) in self.shops[key[0]]}

    # ================================================================== politics (§8.6)
    def _politics(self, y, rec):
        Pl = self.R13['politics']; E = Pl['elections']; rs = self.rs['campaign']
        if self.elect_i < len(E) and y >= E[self.elect_i]:
            givers = [f for f in FAM if (f, self.elect_i) in self.gave]
            self.pol = None; self.bond = {f: None for f in FAM}
            if givers and rs.random() < Pl['p_winner']:          # the candidate they backed wins
                self.pol = dict(trait=TRAITS[min(3, int(rs.random() * 4))], since=self.elect_i)
                for f in givers:
                    self.bond[f] = dict(gift=self.gave[(f, self.elect_i)], denied=False, wants=0.0)
                    self.w4['bonds'] += 1
            self.elect_i += 1
        if self.pol is None or (self.week + self.SPH) % 13 != 0: return self._favors(rec)
        served = [f for f in FAM if self.bond[f]]
        if not served:
            self.pol = None; return self._favors(rec)
        trait = self.pol['trait']
        for f in served:                                   # a Greedy man wants more each season; unpaid, the bond lapses
            b = self.bond[f]
            if b['wants'] > 0:
                self.bond[f] = None; self.w4['bonds_broken'] += 1
            elif trait == 'Greedy':
                b['wants'] = Pl['greedy_extra'] * b['gift']
        served = [f for f in served if self.bond[f]]
        hot = sum(self.f[f].heat_city for f in served) / max(1, len(served))
        exposed = bool(served) and rs.random() < Pl['exposure'] * max(0.5, hot / 50) * (0.5 if trait == 'Smart' else 1.0)
        turned = bool(served) and not exposed and trait == 'Ambitious' and hot >= Pl['turn_at_city_heat']
        if exposed or turned:
            talks = exposed and rs.random() < Pl['talk_p']
            for f in served:
                self.f[f].heat_city += Pl['exposure_heat']
                if talks: self.f[f].heat_fed += Pl['talk_heat']
                self.bond[f] = None; self.w4['bonds_broken'] += 1
            self.pol = None
            self.log.append((round(y, 2), ','.join(served), 'their mayor is %s' % ('exposed' + (' and talks' if talks else '') if exposed else 'turned')))
        else:
            for f in served: self.bond[f]['denied'] = self.f[f].heat_fed >= Pl['denial_at_fed_heat']
        return self._favors(rec)

    def _favors(self, rec):
        Pl = self.R13['politics']
        on = {f: bool(self.bond[f] and not self.bond[f]['denied']) for f in FAM}
        if not any(on.values()): return
        for f in FAM:
            ch = rec[f].get('costs: City Hall and judges', 0.0)
            if on[f] and ch: self._adj(f, rec, 'costs: City Hall and judges', -Pl['city_hall_cut'] * ch, 'cost')
        old = {f: rec[f].get('contracts: city', 0.0) for f in FAM}; T = sum(old.values())
        wts = {f: old[f] * (1 + (Pl['contracts_up'] if on[f] else 0.0)) for f in FAM}; tw = sum(wts.values())
        if T > 0 and tw > 0:
            for f in FAM:
                d = T * wts[f] / tw - old[f]
                if d: self._adj(f, rec, 'contracts: city', d, 'clean')

    # ================================================================== the Atlantic City family (§3.12)
    def _ac_week(self, y, rec):
        A = self.R13['ac_family']; sw = A['stage_weeks']
        if y >= A['from'] and self.ac['i'] < len(A['order']):
            self.ac['weeks'] += 1
            if not self.ac['hideout'] and self.ac['weeks'] >= sw[0] + sw[1]:
                self.ac['hideout'] = True
                self.log.append((round(y, 2), 'Atlantic City', 'opens a hideout in %s: New Jersey is no longer neutral' % A['order'][0]))
            if self.ac['weeks'] >= sum(sw):
                n = A['order'][self.ac['i']]; self.ac['held'].append(n); self.ac['i'] += 1; self.ac['weeks'] = 0
                self.log.append((round(y, 2), 'Atlantic City', 'takes ' + n))
        if 'Newark' in self.ac['held']:
            for f in FAM:
                pn = rec[f].get('special: Port Newark contract', 0.0)
                if pn: self._adj(f, rec, 'special: Port Newark contract', -A['port_newark_lost'] * pn, 'clean')

    # ================================================================== taxes and the IRS (§2.4, §8.4)
    def _property_value(self, f, y, P):
        Tx = self.R13['taxes']; val = 0.0
        for n in NB:
            for p in self.plots[n]:
                if p['owner'] != f: continue
                small = p.get('market') and self.pv['market_small'] and not (self.pv['market_full_manhattan'] and BOROUGH_OF[n] == 'Manhattan')
                val += self.plot_price(n, y) * (0.3 if small else 1.0)
            loc = 0.75 + 0.25 * land_index(n, y) / interp(LAND, y)
            val += sum(STOREFRONTS[k]['plot'] * P ** 0.8 * loc for (g, k) in self.shops[n] if g == f)
            if f in self.hideout[n] and self.holder[n] != f: val += FAMILY_BUILDINGS['hideout']['plot'] * P ** 0.8
        F = self.f[f]
        val += F.clubs * FAMILY_BUILDINGS['social_club']['plot']           # v2 prices clubs and plants flat
        val += sum(F.prod[k] * PRODUCTION[k]['plot'] for k in PRODUCTION)
        home = BY_BOROUGH[f]
        val += (Tx['compound_plots'] + self.wings[f]) * sum(self.plot_price(n, y) for n in home) / len(home)
        return val

    def _seize(self, f, y):
        best = None
        for n in NB:
            for q in self.plots[n]:
                if q['owner'] == f:
                    pr = self.plot_price(n, y)
                    if best is None or pr < best[0]: best = (pr, n, q)
        t = self.tax[f]
        if best:
            pr, n, q = best; q['owner'] = None; q['bld'] = None
            t['due_p'] = max(0.0, t['due_p'] - pr); self.w4['seized'] += 1
            self.log.append((round(y, 2), f, 'the city seizes a plot in %s for unpaid tax' % n))
        else:                                         # no bare plot: its cheapest storefront goes, plot and all, to a citizen
            shops = [(self._shop_price(k, n, y), NB.index(n), k, n) for n in NB for (g, k) in self.shops[n] if g == f]
            if shops:
                pr, i, k, n = min(shops)
                self.shops[n].pop((f, k)); self.lvl_shop.pop((n, f, k), None); self.indep[n][k] += 1.0
                if self.staple.get((n, k)) == f: self.staple[(n, k)] = 'seller'
                t['due_p'] = max(0.0, t['due_p'] - pr); self.w4['seized'] += 1
                self.log.append((round(y, 2), f, 'the city seizes its %s in %s for unpaid tax' % (k, n)))
        t['unpaid_p'] = 0

    def _cost_clean(self, f, rec, key, amount):
        """A cost after v2's week, paid in clean cash first (a tax), the treasury's share as for every cost."""
        if amount <= 0: return
        F = self.f[f]; r = rec[f]; keep = 1.0 if self._treasury_pays(key) else 1 - self._mt(f)
        r[key] = r.get(key, 0.0) - amount; r['net'] -= amount; r['costs: total'] -= amount; F.inc13[-1] -= amount
        F.clean -= keep * amount
        if F.clean < 0: F.dirty += F.clean; F.clean = 0.0
        self._men_adj(f, key, -(1 - keep) * amount, 'clean cost')
        self.m3[f][key] = self.m3[f].get(key, 0.0) - amount

    def _taxes(self, y, P, rec):
        Tx = self.R13['taxes']
        season = (self.week + self.SPH) % 13 == 0 and self.week > 0
        for f, F in self.f.items():
            t = self.tax[f]; s = self._snap[f]
            t['heat'] *= 1 - Tx['decay']
            t['heat'] += self.pv['hoard_heat'] * s['hoard'] / P                 # in v2's federal heat already
            if season:
                late = t['due_p'] + t['due_i'] > 0.5
                if late:
                    t['unpaid'] += 1; t['heat'] += Tx['unpaid_quarter']; F.heat_fed += Tx['unpaid_quarter']
                else:
                    t['unpaid'] = 0
                t['unpaid_p'] = t['unpaid_p'] + 1 if t['due_p'] > 0.5 else 0
                if t['unpaid_p'] >= Tx['seize_after_quarters']: self._seize(f, y)
                excess = max(0.0, t['vis'] - t['dvis'] - t['decl']) + t['dvis']
                h = Tx['heat_per_tenth'] * excess / (0.1 * max(Tx['declared_floor'] * 13 * P ** 0.8, t['decl']))
                t['heat'] += h; F.heat_fed += h
                t['excess'] = t['excess'][1:] + [excess]
                t['due_i'] += Tx['income'] * t['decl']
                t['due_p'] += Tx['property'] / 4 * self._property_value(f, y, P)
                t['decl'] = t['vis'] = t['dvis'] = 0.0
            if t['frozen'] > 0: t['frozen'] -= 1
            own = bool(self.v4['jobs'] and self.v4['jobs']['irs_own'])
            if own and t['heat'] >= Tx['irs_join_at'] and self.rs['irs'].random() < p_case(t['heat']):
                self._irs(f, y, P, rec, t['heat'], force='own')     # a case of the tax heat alone
            if rec[f].get('federal case'):
                self._irs(f, y, P, rec, s['fed'] / 0.7, force='join' if own else None)
            rec[f]['tax due'] = t['due_p'] + t['due_i']

    def _irs(self, f, y, P, rec, heat, force=None):
        """v2's federal case has fired at the federal heat `heat`. When tax heat is the largest part of it, the case is
        the IRS's own as often as a case of the tax heat alone would come; otherwise the IRS joins with a tax count."""
        Tx = self.R13['taxes']; t = self.tax[f]; F = self.f[f]
        if t['heat'] < Tx['irs_join_at']: return
        if force is None:
            own = t['heat'] >= Tx['irs_own_share'] * heat and self.rs['irs'].random() < p_case(t['heat']) / max(1e-9, p_case(heat))
        else:
            own = force == 'own'
            if own: self.w4j['irs_own'] += 1
        back = t['due_i'] + Tx['income'] * sum(t['excess'])
        fine = max(Tx['irs_fine_min'] * P ** 0.8, Tx['irs_fine_share'] * back)
        self._spend(f, rec, 'spend: IRS', back + fine, clean_first=True)
        t['frozen'] = Tx['bank_frozen_weeks']
        if own:
            F.fed_hit = max(getattr(F, 'fed_hit', 0), Tx['irs_fed_hit_weeks']); self.w4['irs_cases'] += 1
            self.log.append((round(y, 2), f, "the IRS's own case: back taxes, a fine, the banks frozen, the Don to prison"))
        else:
            self.w4['irs_joined'] += 1
        t['due_i'] = 0.0; t['excess'] = [0.0] * 4; t['heat'] *= 0.7
        if t['due_p'] <= 0.5: t['unpaid'] = 0

    def launder_channels2(self, f, F, y, front_cap, rent, audit):
        ch = super().launder_channels2(f, F, y, front_cap, rent, audit)
        if self.v4['taxes'] and self.tax[f]['frozen'] > 0: ch = [c for c in ch if c[0] != 'bank']
        return ch

    def _spend(self, f, rec, key, amount, clean_first):
        X = self._via(*self.SPEND_BY[key]) if key in self.SPEND_BY else 'D'
        if self.v4['taxes'] and key == 'spend: cars' and amount > 0:      # dirty cash spent where it shows
            F = self.f[f]; cl, dr = (F.clean, F.dirty) if X == 'D' else self.purse[f][X]
            self.tax[f]['dvis'] += max(0.0, amount - max(0.0, cl)) if clean_first else min(amount, max(0.0, dr))
        if X == 'D':
            super()._spend(f, rec, key, amount, clean_first)
            if self.v4['by_rank']: self._p4(f, 'D', key, amount)
            return
        p = self.purse[f][X]; a, b = (0, 1) if clean_first else (1, 0)
        take = min(amount, p[a]); p[a] -= take; p[b] -= amount - take
        rec[f][key] = rec[f].get(key, 0.0) + amount
        self.m3[f][key] = self.m3[f].get(key, 0.0) + amount
        self._p4(f, X, key, amount)

    # ================================================================== citizens and antiques (§2.4, §5.9)
    def _citizens(self, y, P, rec):
        """§2.4: a citizen whose shop loses money for a year sells, plot and all. Wages and rent move with its trade
        (§10.5); it pays the families' protection at v2's rate for each independent payer, and its property tax."""
        Tx = self.R13['taxes']; weeks = self.R13['citizens']['weeks']; pay = self.R13['slots']['unguarded_pay']
        cover = {f: rec[f].get('coverage', 0.8) for f in FAM}
        for n in NB:
            b = BOROUGH_OF[n]; nw, g, reg = self.groups(b, y); c = self.citizens_n(n, y)
            PB = P * math.exp(self.shock[b])
            loc = 0.75 + 0.25 * land_index(n, y) / interp(LAND, y)
            pres = self._present(n); tw = sum(pres.values())
            prot = 4.0 * (c / 100) ** 0.5 * PB * sum(
                cover[f] * self.eff_n(f, n) * wt / tw * (self.fac[f]['rackets'] if self.v4['grades'] else 1.0) *
                (pay if self.v4['slots'] and n in self.posts[f]['unguarded'] else 1.0) for f, wt in pres.items())
            for k, S in STOREFRONTS.items():
                ni = self.indep[n][k]
                if ni < 1.0: continue
                fams = sum(1 for key in self.shops[n] if key[1] == k)
                stp_w = 0.8 * self.pv['staple_pull'] if self.staple.get((n, k)) in ('indep', 'seller') else 0.0
                rev = S['pool'] * reg / 70 * PB * self.shop_era(k, y) * self.pull[n] * 0.8 / (0.8 * ni + stp_w + fams)
                inp, frac = S['input']
                ratio = self.prices[inp] / LOCAL[inp] if inp in RESOURCES else 1.0
                profit = rev * (1 - frac * ratio - S['wage']) - prot - Tx['property'] / 52 * S['plot'] * P ** 0.8 * loc
                if profit < 0:
                    self.neg[(n, k)] = self.neg.get((n, k), 0) + 13
                    if self.neg[(n, k)] >= weeks:
                        self.neg[(n, k)] = 0; self.w4['citizens_sold'] += 1
                        if ni - 1.0 >= S['indep'] / 3: self.indep[n][k] = ni - 1.0   # below v2's floor a new citizen takes it on
                        self.plots[n].append(dict(owner=None, bld=None, opens=y, market=y + self.pv['land_offer_weeks'] / 52))
                else:
                    self.neg.pop((n, k), None)

    def _antiques(self, y):
        i = act_index(y)
        if i <= self.act_seen: return
        keep = self.R13['antiques']['keep_per_act']
        for j in range(self.act_seen, i):
            for f in FAM:
                K = self.kit[f]
                for kind, key in (('car', 'cars'), ('gun', 'arms')):
                    for _ in range(int(keep[kind])):
                        self.antiques[f].append((kind, ACT_START[j])); K[key] = max(0.0, K[key] - 1)
        self.act_seen = i

    # ================================================================== the week's tallies, after the commands
    def _watch(self, rec):
        super()._watch(rec)
        if self.v4['fed_mult']:                     # the week's new federal heat, times its share against an even fifth
            for f in FAM:
                if rec[f].get('federal case'): continue
                F = self.f[f]; gain = F.heat_fed - 0.985 * self._fed0[f]
                m = max(1.0, self.last_power.get(f, 0.2) / self.v4['fed_mult'])
                if gain > 0 and m > 1: F.heat_fed += (m - 1) * gain; self.w4r['fed_added'] += (m - 1) * gain
        yr = int(yfrac(self.week - 1))
        for f in FAM:
            sh = rec[f].get('power share', 0.0)
            self.run3[f] = self.run3[f] + 1 if sh > 1 / 3 else 0
            self.long3[f] = max(self.long3[f], self.run3[f])
            t = self.share_y[f].setdefault(yr, [0.0, 0]); t[0] += sh; t[1] += 1
        for w in self.wars:
            for x in (w['a'], w['d']):
                r = rec[x]
                w['cost'][x] += (-r.get('costs: war', 0.0) - r.get('costs: war (the mattresses)', 0.0) +
                                 r.get('spend: gear', 0.0) + r.get('spend: ammunition', 0.0) + r.get('spend: cars', 0.0))
        if self.v4['taxes']:
            Tx = self.R13['taxes']; y = yfrac(self.week - 1)
            for f in FAM:
                t = self.tax[f]; r = rec[f]; s = self._snap[f]
                dn = max(0.0, s['dirty'] + s['costs'])
                men_need = max(0.0, s['demand'] - (1 - self._mt(f)) * dn)
                clean = max(0.0, r.get('income: clean', 0.0))
                t['decl'] += clean + s['wash'] + r.get('stakes: returns', 0.0)
                t['vis'] += sum(val for key, val in r.items() if key.startswith(tuple(Tx['visible']))) + MEN_TAKE * clean + men_need
                if y < D['lansky_swiss']: t['dvis'] += max(0.0, men_need - s['cap'])      # the men's need, unlaundered

    # ================================================================== the AI: commands only
    def issue(self, c, y, P, rec):
        if c.kind == 'STAKE':
            f = c.fam; venue, price = c.args; F = self.f[f]
            if self.v4['venue_crews'] and venue not in self.crew_out[f]:
                p = self.posts[f]
                if (self.v4['slots'] and p['staffed'] >= p['slots']) or \
                        F.soldiers < self.R13['slots']['venue_min_home'] + self.R13['venue_crews']['men']:
                    return
            if self.v4['ac'] and venue == 'Atlantic City' and not self.permit[f]:
                pr = round(self.R13['ac_family']['permission_weeks'] * max(0.0, sum(F.inc13) / max(1, len(F.inc13))), 2)
                if F.clean < pr + price: return
                super().issue(Cmd(c.week, f, 'PERMIT', (pr,)), y, P, rec)
        elif c.kind == 'PART':
            f = c.fam; venue = c.args[0]; F = self.f[f]
            if not self._can_post(f, venue): return
            if self.v4['ac'] and venue == 'Atlantic City' and not self.permit[f]:
                pr = round(self.R13['ac_family']['permission_weeks'] * max(0.0, sum(F.inc13) / max(1, len(F.inc13))), 2)
                if F.clean < pr: return
                super().issue(Cmd(c.week, f, 'PERMIT', (pr,)), y, P, rec)
        super().issue(c, y, P, rec)

    def _can_post(self, f, venue):
        """A venue needs a capo and his crew posted there, with enough men left at home, and in v4 a capo slot for them;
        by rank, with the stakes' slot False, they live at the venue (§3.12, §5.4)."""
        if not self.v4['venue_crews'] or venue in self.crew_out[f]: return True
        p = self.posts[f]; F = self.f[f]; P4 = self._parts() or {}
        return not ((self.v4['slots'] and P4.get('slot', True) and p['staffed'] >= p['slots']) or
                    F.soldiers < self.R13['slots']['venue_min_home'] + P4.get('men', self.R13['venue_crews']['men']))

    def _ai(self, wk, f, y, P, rec):
        super()._ai(wk, f, y, P, rec)
        self._ai13(wk, f, y, P, rec)

    def _ai13(self, wk, f, y, P, rec):
        v = self.v4; F = self.f[f]; i = FAM.index(f); r = rec[f]; R = self.R13
        if v['grades']:
            want = v['raise_policy'].get(f, 'all') if isinstance(v['raise_policy'], dict) else v['raise_policy']
            if self.policy[f] != want: self.issue(Cmd(wk, f, 'RAISE', (want,)), y, P, rec)
        if v['taxes'] and (wk + self.SPH) % 13 == 0 and wk > 0:
            t = self.tax[f]
            pay_i = 0.0 if f in v['tax_dodge'] else t['due_i']
            if t['due_p'] + pay_i > 0.5 and F.clean + F.dirty >= (1 - self._mt(f)) * (t['due_p'] + pay_i):
                self.issue(Cmd(wk, f, 'PAYTAX', (round(t['due_p'], 2), round(pay_i, 2))), y, P, rec)
        if v['food'] and (wk + self.SPH) % 13 == (9 + i) % 13:
            Fd = R['food']; price = self.prices['food']
            for n in NB:
                if self.holder[n] != f: continue
                b = BOROUGH_OF[n]
                if self.perception(f, b) >= 100 - Fd['soup_cap_per_season']: continue
                bill = sum(self.pv['bribe_base'] * (1 + self.H[m] / 100) * (1.0 if self.holder[m] == f else 0.5)
                           for m in BY_BOROUGH[b] if self.holder[m] == f or f in self.hideout[m]) * era_bribe_mult(y) * P ** 0.8
                worth = bill * Fd['bribe_discount_at_full'] / 100 * Fd['soup_per_load'] * Fd['fade_half_life_weeks'] / math.log(2)
                room = Fd['soup_cap_per_season'] - self.soup.get((f, n), 0)
                if room > 0 and worth >= price and self._funds(f, self._via('soup', 'U')) > 13 * room * price:
                    self.issue(Cmd(wk, f, 'SOUP', (n, room)), y, P, rec)
        if v['boycott'] and (wk + self.SPH) % 13 == (11 + i) % 13 and self.boycotted(f, y):
            B = R['boycott']; unit = B['gift'] * P ** 0.5
            gifts = math.ceil((B['friendship'] - self.foreman[f]) / B['gift_influence'])
            cost = round(gifts * unit, 2)
            if gifts > 0 and cost < 52 * B['markup'] * r.get('_dock_trade', 0.0) and F.clean + F.dirty > 2 * cost:
                self.issue(Cmd(wk, f, 'GIFT', (cost,)), y, P, rec)
        if v['campaigns']:
            self._ai_campaign(wk, f, y, P, rec)
        S4 = self._parts()
        if S4 and (wk + self.SPH) % 13 == (5 + i) % 13:
            self._ai_part(wk, f, y, P, rec, S4)
        if v['levels'] and (wk + self.SPH) % 13 == (7 + i) % 13:
            for _ in range(R['levels']['upgrades_per_quarter']):
                c = self._upgrade_choice(f, y, P, rec)
                if c is None: break
                self.issue(Cmd(wk, f, 'UPGRADE', c), y, P, rec)
        if v['wings'] and v['slots'] and (wk + self.SPH) % 13 == (8 + i) % 13 and F.compound >= R['slots']['wings_from_tier'] \
                and self.posts[f]['needed'] + self._want_slot.get(f, 0) > self.posts[f]['slots']:
            home = BY_BOROUGH[f]
            price = round(sum(self.plot_price(n, y) for n in home) / len(home) +
                          R['slots']['barracks_share_of_tier_I'] * COMPOUND_TIERS['I']['price'], 2)
            if price < 0.5 * F.clean: self.issue(Cmd(wk, f, 'WING', (price,)), y, P, rec)
        if v['war']:
            self._ai_war(wk, f, y, P, rec)

    def _ai_campaign(self, wk, f, y, P, rec):
        Pl = self.R13['politics']; E = Pl['elections']; F = self.f[f]; r = rec[f]
        if self.elect_i >= len(E): return
        ch = max(0.0, -r.get('costs: City Hall and judges', 0.0)); ct = max(0.0, r.get('contracts: city', 0.0))
        per_week = Pl['city_hall_cut'] * ch + Pl['contracts_up'] * ct
        clean_only = act_index(y) >= 4
        cash = F.clean if clean_only else F.clean + F.dirty
        e = E[self.elect_i]
        if e - 4 / 52 <= y < e and (f, self.elect_i) not in self.gave:
            nxt = E[self.elect_i + 1] if self.elect_i + 1 < len(E) else e + 4
            gift = round(Pl['gift_share'] * 52 * max(0.0, sum(F.inc13) / max(1, len(F.inc13))), 2)
            if gift > 0 and Pl['p_winner'] * 52 * (nxt - e) * per_week > gift and cash > 2 * gift:
                self.issue(Cmd(wk, f, 'CAMPAIGN', ('give', gift)), y, P, rec)
        b = self.bond[f]
        if b and b['wants'] > 0:
            left = 52 * max(0.0, E[self.elect_i] - y) * per_week
            if left > b['wants'] and cash > 2 * b['wants']:
                self.issue(Cmd(wk, f, 'CAMPAIGN', ('topup', round(b['wants'], 2))), y, P, rec)

    def _upgrade_choice(self, f, y, P, rec):
        """The quarter's upgrade: the kitchen and mess to level 2 (morale in a war), else the best-paying shop or plant
        within 150 weeks, else the decoration from tier V (prestige)."""
        Lv = self.R13['levels']; F = self.f[f]; W = self.R13['war']
        Lk = self.lvl_comp[f]['kitchen and mess']
        if Lk < W['kitchen_level'] and self._level_open(f, Lk, y, compound=True):
            price, mats, fac = self._comp_price('kitchen and mess', Lk + 1)
            if F.clean > 10 * price: return ('comp', 'kitchen and mess', Lk + 1, round(price, 2), fac)
        cst = 12 * max(500.0, -rec[f].get('costs: total', 0.0))
        budget = max(0.0, F.clean - cst) * 0.3
        best = None
        best_s = best_p = None
        for n in NB:
            for (g, k), s in self.shops[n].items():
                if g != f or s.closed: continue
                L = self.lvl_shop.get((n, f, k), 1)
                if not self._level_open(f, L, y): continue
                gain = Lv['shop_profit_per_level'] * max(0.0, self._shop_week.get((n, f, k), 0.0))
                fac = Lv['price_factor'][L - 1]; price = fac * self._shop_price(k, n, y)
                if gain > 0 and price / gain <= Lv['payback_weeks'] and (best is None or gain / price > best[0]):
                    best = (gain / price, ('shop', (n, k), L + 1, round(price, 2), fac))
                if gain > 0 and price / gain <= Lv['payback_weeks'] and (best_s is None or gain / price > best_s[0]):
                    best_s = (gain / price, ('shop', (n, k), L + 1, round(price, 2), fac))
        for k, S in PRODUCTION.items():
            res = S['out'][0]
            if not F.prod[k] or res not in RESOURCES or F.idle[k]: continue
            for j, L in enumerate(self.lvl_prod[f][k]):
                if not self._level_open(f, L, y): continue
                gain = Lv['output_per_level'] * S['out'][1] * self.prices[res]
                fac = Lv['price_factor'][L - 1]; price = fac * S['price']
                if gain > 0 and price / gain <= Lv['payback_weeks'] and (best is None or gain / price > best[0]):
                    best = (gain / price, ('prod', (k, j), L + 1, round(price, 2), fac))
                if gain > 0 and price / gain <= Lv['payback_weeks'] and (best_p is None or gain / price > best_p[0]):
                    best_p = (gain / price, ('prod', (k, j), L + 1, round(price, 2), fac))
        if self._rank():                     # each from its own purse, the better buy first
            fit = [b for b, X in ((best_s, self._via('shops', 'C')), (best_p, self._via('prod', 'U')))
                   if b and b[1][3] <= max(0.0, self._clean_of(f, X) - cst * self._scale(f, X)) * 0.3]
            if fit: return max(fit, key=lambda b: b[0])[1]
        elif best and best[1][3] <= budget: return best[1]
        L = self.deco[f]
        if F.compound >= Lv['decoration_tier'] and L < 5 and (L == 0 or self._level_open(f, L, y, compound=True)):
            price, mats, fac = self._deco_price(L + 1)
            if F.clean > 4 * price: return ('deco', None, L + 1, round(price, 2), fac)
        return None

    def _ai_war(self, wk, f, y, P, rec):
        W = self.R13['war']; w = self._war_of(f); Pu = self.v4['push']
        if w is None and Pu and f == self.v3['runaway'] and y >= max(Pu['frm'], self._push_next):
            cands = [g for g in FAM if g != f and not self._war_of(g) and
                     self._men(f) >= Pu['strength'] * (self._men(g) + self._lent(g, f))]
            if cands:
                g = min(cands, key=lambda g: (self._men(g), FAM.index(g)))
                self.issue(Cmd(wk, f, 'DECLARE', (g, 'will')), y, P, rec); return
        if w is not None and Pu and f != self.v3['runaway'] and self.v3['runaway'] in (w['a'], w['d']):
            return                                      # the pusher refuses every offer and fights on (§9.4)
        CW = self.v4['coalition_war']
        if CW and w is None:
            for L in FAM:
                if L == f or self._war_of(L): continue
                M = self._members(L)
                if f not in M: continue
                free = [g for g in M if not self._war_of(g) and y >= self.war_until.get((g, L), 0.0)]
                if not free or max(free, key=lambda g: (self._men(g), -FAM.index(g))) != f: continue
                if self._men(f) + self._lent(f, L) >= CW['strength'] * self._men(L):
                    self.issue(Cmd(wk, f, 'DECLARE', (L, 'coalition')), y, P, rec); return
        if w is None:
            for key in self.v4['war_force']:
                yr, a, d = key
                if a == f and y >= yr and key not in self.ai_book['forced'] and not self._war_of(d):
                    self.ai_book['forced'].append(key)
                    self.issue(Cmd(wk, f, 'DECLARE', (d, 'forced')), y, P, rec); return
            for g in FAM:
                if g == f or self.breach.get((f, g), 0) < W['declare_breaches'] or self._war_of(g): continue
                if y < self.war_until.get((f, g), 0.0) or self._men(f) < W['declare_strength'] * self._men(g): continue
                self.issue(Cmd(wk, f, 'DECLARE', (g, 'breach')), y, P, rec); return
            return
        o = w['d'] if f == w['a'] else w['a']
        if wk < self.ai_book.get(('offer', f, w['start']), 0) or not self._sues(w, f, y): return
        self.ai_book[('offer', f, w['start'])] = wk + W['reoffer_weeks']
        price, took = self._war_price(w, f, o, y, P)
        weeks = max(1, w['weeks'])
        rest = [n for n in NB if self.holder[n] == f]
        avg_v = sum(self._nbhd_value(n, f, y, P) for n in rest) / len(rest) if rest else 0.0
        gain = len(w['taken'][o]) / weeks * W['price_weeks'] * avg_v - W['price_weeks'] * w['cost'][o] / weeks
        F = self.f[f]
        if F.clean + F.dirty >= price:
            if price >= gain:                       # worth more than another season of war would win him
                self.issue(Cmd(wk, f, 'PEACE', (o, 'pay', round(price, 2))), y, P, rec)
        elif rest:
            n = min(rest, key=lambda m: (self._nbhd_value(m, f, y, P), NB.index(m)))
            if self._nbhd_value(n, f, y, P) >= gain:
                self.issue(Cmd(wk, f, 'PEACE', (o, 'cede', n)), y, P, rec)

    def apply(self, c, y, P, rec):
        f = c.fam; F = self.f[f]; k = c.kind; R = self.R13
        if k == 'RAISE':
            self.policy[f] = c.args[0]
        elif k == 'PAYTAX':
            pp, pi = c.args; t = self.tax[f]
            pp, pi = min(pp, t['due_p']), min(pi, t['due_i'])
            self._cost_clean(f, rec, 'costs: taxes', pp + pi)
            t['due_p'] -= pp; t['due_i'] -= pi; t['paid'] += pp + pi
            if t['due_p'] <= 0.5: t['unpaid_p'] = 0
            if t['due_p'] + t['due_i'] <= 0.5: t['unpaid'] = 0
        elif k == 'SOUP':
            n, loads = c.args
            self._spend(f, rec, 'spend: soup kitchens', loads * self.prices['food'], clean_first=False)
            self.soup[(f, n)] = self.soup.get((f, n), 0) + loads; self.w4['soup_loads'] += loads
            self._good(f, BOROUGH_OF[n], loads * R['food']['soup_per_load'])
        elif k == 'GIFT':
            B = R['boycott']
            self._spend(f, rec, 'spend: gifts', c.args[0], clean_first=False)
            self.foreman[f] += B['gift_influence'] * c.args[0] / (B['gift'] * P ** 0.5)
        elif k == 'CAMPAIGN':
            mode, amt = c.args
            self._spend(f, rec, 'spend: campaigns', amt, clean_first=act_index(y) >= 4)
            if mode == 'give': self.gave[(f, self.elect_i)] = amt; self.w4['campaigns'] += 1
            elif self.bond[f]: self.bond[f]['wants'] = 0.0
        elif k == 'UPGRADE':
            kind, key, L, price, fac = c.args
            if kind == 'shop':
                n, kk = key; mats = {q: x * fac for q, x in STOREFRONTS[kk]['m'].items()}
            elif kind == 'prod':
                kk, j = key; mats = {q: x * fac for q, x in PRODUCTION[kk]['m'].items()}
            elif kind == 'comp':
                mats = self._comp_price(key, L)[1]
            else:
                mats = self._deco_price(L)[1]
            X = {'shop': self._via('shops', 'C'), 'prod': self._via('prod', 'U')}.get(kind, 'D')
            if self._buy(f, X, mats, price, rec, 'upgrades'):
                self.w4['upgrades'] += 1
                if kind == 'shop': self.lvl_shop[(key[0], f, key[1])] = L
                elif kind == 'prod': self._sync_prod(f, key[0]); self.lvl_prod[f][key[0]][key[1]] = L
                elif kind == 'comp': self.lvl_comp[f][key] = L
                else: self.deco[f] = L
        elif k == 'WING':
            S = R['slots']
            mats = {q: x * S['barracks_share_of_tier_I'] for q, x in COMPOUND_TIERS['I']['m'].items()}
            if self.build(F, mats, c.args[0], rec, 'wings'): self.wings[f] += 1; self.w4['wings'] += 1
        elif k == 'PERMIT':
            self._spend(f, rec, 'spend: permissions', c.args[0], clean_first=True); self.permit[f] = True
        elif k == 'PART':
            venue, price, split = c.args; by = {}
            for X, amt in split:
                if X == 'D':
                    self._spend(f, rec, 'spend: stakes', amt, clean_first=True)
                else:
                    p = self.purse[f][X]; take = min(amt, p[0]); p[0] -= take; p[1] -= amt - take
                    rec[f]['spend: stakes'] = rec[f].get('spend: stakes', 0.0) + amt
                    self.m3[f]['spend: stakes'] = self.m3[f].get('spend: stakes', 0.0) + amt
                    self._p4(f, X, 'spend: stakes', amt)
                by[X] = amt
            self.stake[f].append(dict(venue=venue, price=price, y=y, by=by))
        elif k == 'DECLARE':
            g, why = c.args
            w = dict(a=f, d=g, start=round(y, 2), weeks=0, why=why, orig=dict(self.holder),
                     morale={f: self._morale0(f), g: self._morale0(g)},
                     taken={f: [], g: []}, shops={f: [], g: []}, razed={f: [], g: []}, hide={f: [], g: []},
                     plots={f: [], g: []}, raids={f: 0, g: 0}, lost={f: 0.0, g: 0.0}, cost={f: 0.0, g: 0.0},
                     jobs={f: 0.0, g: 0.0},
                     base={x: dict(inc=sum(self.f[x].inc13) / max(1, len(self.f[x].inc13)), share=self.last_power.get(x, 0.2))
                           for x in (f, g)})
            self.wars.append(w); self.war_log.append(w); self.w4['wars'] += 1
            self.breach.pop((f, g), None)
            self.rel[f][g] = self.rel[g][f] = min(self.rel[f][g], -60.0)
            if why == 'breach' and self.v4['respect13']:          # the Commission upholds the grievance
                A = R['respect']['acts']; self.don[f] += A['grievance_for']; self.don[g] += A['grievance_against']
            if why == 'will' and self.v4['respect13']:            # an unprovoked war: the grievance is the other side's
                A = R['respect']['acts']; self.don[g] += A['grievance_for']; self.don[f] += A['grievance_against']
            if why == 'coalition':                                 # the coalition's war on the leader
                self.w4r['coalition_wars'] += 1
                if self.v4['respect13']:
                    A = R['respect']['acts']; self.don[f] += A['grievance_for']; self.don[g] += A['grievance_against']
            self.log.append((round(y, 2), f, 'goes to war with %s (%s)' % (g, why)))
        elif k == 'PEACE':
            o, terms, x = c.args; w = self._war_of(f)
            if w is None or o not in (w['a'], w['d']): return
            if terms == 'pay':
                amt = min(x, max(0.0, F.clean + F.dirty))
                self._spend(f, rec, 'spend: peace', amt, clean_first=False)
                self.f[o].dirty += amt; rec[o]['peace: received'] = rec[o].get('peace: received', 0.0) + amt
                self._return(w, o, f, y); self.w4['peace_paid'] += 1
            else:
                self._return(w, o, f, y)
                if self.holder[x] == f: self._takeover(x, o, f, y, route='sitdown')
                self.w4['peace_ceded'] += 1
            self._end_war(w, o, y)
            self.log.append((round(y, 2), f, 'makes peace with %s (%s)' % (o, terms)))
        else:
            super().apply(c, y, P, rec)

    # ================================================================== purses by rank (§7.1, §7.9, §10.1)
    # by_rank: each week's net, after the bills, splits by §7.9's kick-up rates. The crews' and fronts' earnings stay
    # with the capos but for their kick-up; the rest of a neighborhood's earnings with its underboss; the underbosses
    # kick up their rate of all of it to the Don, whose take is the treasury (F.clean, F.dirty). The bills are shared
    # by earnings. Each purse buys what §10.1 gives its rank. 'collapse' is a check: every purchase the treasury's,
    # through the copied code paths, which must give v4's results exactly.
    CREW_LINES = ('rackets', 'crews', 'drugs', 'shops')          # with liquor: the crews' and fronts' earnings (§7.9)
    SPEND_BY = {'spend: gear': ('kit', 'C'), 'spend: ammunition': ('kit', 'C'), 'spend: cars': ('kit', 'C'),
                'spend: soup kitchens': ('soup', 'U')}

    def _rank(self):
        R = self.v4['by_rank']
        return R if isinstance(R, dict) else None

    # by_rank with stakes: Lansky's stakes by rank (§3.12). The Don takes the family's seat in a venue and posts a capo
    # and his crew there; from the act set, his capos and underbosses buy its parts with their own money, each in
    # proportion to what he holds above his reserve, and each draws his part of what it returns. A part's price is
    # seasons of the family's net; it returns a share of its price a year while its venue lasts, and is lost with it.
    def _parts(self):
        R = self._rank()
        return R.get('stakes') if R else None

    def _part_spare(self, f, X, rec, S4):
        reserve = S4['reserve_weeks'] * max(500.0, -rec[f].get('costs: total', 0.0)) * self._scale(f, X)
        return max(0.0, self._funds(f, X) - reserve)

    def _ai_part(self, wk, f, y, P, rec, S4):
        if act_index(y) < S4['from_act']: return
        F = self.f[f]; avg = sum(F.inc13) / max(1, len(F.inc13))
        if avg <= 0: return
        self._want_slot.pop(f, None)
        for venue, (a, b) in S4['venues'].items():
            if not (a <= y < b): continue
            if sum(1 for s in self.stake[f] if s['venue'] == venue) >= S4['max']: continue
            price = round(S4['seasons'][venue] * 13 * avg, 2)
            spare = {X: self._part_spare(f, X, rec, S4) for X in S4['who']}
            tot = sum(spare.values())
            if tot < price: continue
            if S4.get('peace') and self.at_war(f, y): return                 # test: buys in only at peace
            if S4.get('spare') is not None and venue not in self.crew_out[f] and \
                    F.soldiers < self.R13['slots']['venue_min_home'] + self.R13['venue_crews']['men'] + S4['spare']:
                continue                                                          # test: only with men to spare at home
            if not self._can_post(f, venue):
                if S4.get('wing') and self.f[f].soldiers >= self.R13['slots']['venue_min_home'] + self.R13['venue_crews']['men']:
                    self._want_slot[f] = 1                     # room for its crew first: the AI's wing rule builds it
                continue
            split = tuple((X, round(price * spare[X] / tot, 2)) for X in S4['who'] if spare[X] > 0)
            self.issue(Cmd(wk, f, 'PART', (venue, price, split)), y, P, rec)
            return

    def _world(self, y, P, rec):
        super()._world(y, P, rec)
        S4 = self._parts()
        if S4: self._parts_week(y, rec, S4)

    def _parts_week(self, y, rec, S4):
        i = act_index(y)
        for f in FAM:
            self.act_posted[f][i] += self.f[f].posted
            for s in self.stake[f]:
                if s.get('lost'): continue
                if S4.get('recall') and y < S4['venues'][s['venue']][1] and s['venue'] not in self.crew_out[f]:
                    continue                                   # test: a part returns nothing while its crew is home
                if y < S4['venues'][s['venue']][1]:
                    ret = s['price'] * S4['ret'] / 52
                    for X, amt in s['by'].items():
                        self._credit(f, X, ret * amt / s['price'], 'stakes: returns')
                    rec[f]['stakes: returns'] = rec[f].get('stakes: returns', 0.0) + ret
                    self.m3[f]['stakes: returns'] = self.m3[f].get('stakes: returns', 0.0) + ret
                elif s['venue'] in S4['lost']:
                    s['lost'] = True
                    self.m3[f]['stakes: lost'] = self.m3[f].get('stakes: lost', 0.0) + s['price']
                    for X, amt in s['by'].items(): self._p4(f, X, 'stakes: lost', amt)
                    if s['venue'] == 'Havana': self.w3['havana_lost'] += s['price']

    def _mt(self, f):
        R = self._rank()
        return MEN_TAKE if R is None else 1 - R['underboss']

    def _k02(self, f):
        R = self._rank()
        return 0.2 if R is None else R['underboss']

    def _via(self, cat, X):
        """A test: by_rank's 'only' names the kinds of purchase the purses make; the rest stay the Don's."""
        R = self._rank()
        return X if R is not None and cat in R.get('only', ('shops', 'land', 'prod', 'kit', 'soup')) else 'D'

    def _buyers(self, f):
        return ('C', 'U', 'D') if self._rank() else ('D',)

    def _share(self, f, X):
        """A purse's share of the week's net and bills: §7.9's rates on the crews' share of the week's income."""
        R = self._rank()
        if R is None: return 0.2
        c = self._cw[f]; kc, ku = R['capo'], R['underboss']
        return dict(C=(1 - kc) * c, U=1 - ku - (1 - kc) * c, D=ku)[X]

    def _scale(self, f, X):
        """v2's cash reserve (12 or 26 weeks of the family's bills, about five times the treasury's fifth of them),
        kept by each purse in proportion to its share: as many weeks of its own bills as v2's treasury kept of its
        fifth; or, with reserve='share', the family's whole reserve as v2's, split by share."""
        R = self._rank()
        return self._share(f, X) if R is not None and R.get('reserve') == 'share' else self._share(f, X) / 0.2

    def _clean_of(self, f, X):
        return self.f[f].clean if X == 'D' else self.purse[f][X][0]

    def _funds(self, f, X):
        F = self.f[f]
        return F.clean + F.dirty if X == 'D' else self.purse[f][X][0] + self.purse[f][X][1]

    def _shop_buyer(self, f, n):
        """§10.1: a capo opens storefronts on the family's own ground; in another family's, through a hideout, they
        are the Don's operation (§10.4)."""
        return self._via('shops', 'C') if self.holder[n] == f else 'D'

    def _land_buyer(self, f, n):
        """The underboss builds in his own neighborhood; plots and housing in another family's are the Don's."""
        return self._via('land', 'U') if self.holder[n] == f else 'D'

    def _club_buyer(self, f):
        return self._via('shops', 'C')                       # each capo's social club, his crew's headquarters

    def _prod_buyer(self, f):
        return self._via('prod', 'U')                        # farms, plants, carting and distributors

    def _compound_buyer(self, f):
        return 'D'

    def _p4(self, f, X, key, amount):
        d = self.p4[f]; k = X + ': ' + key; d[k] = d.get(k, 0.0) + amount
        if X != 'D':
            if key.startswith(('in: ', 'bills: ')): self._wk[f][X] += amount
            elif key.startswith(('buy: ', 'spend: ')): self._wb[f][X] += amount

    def _keep_week(self):
        """§7.9's keep: out of the week's take, after his kick-up, each capo keeps up his crew's kit and his fronts, and
        each underboss his neighborhood's buildings, at a share that rises each act (§7.14). It leaves the economy. A
        losing week costs nothing, and its loss comes off the next weeks' take first, so that a bill paid once a season,
        such as the taxes, counts against the share as a weekly one would."""
        R = self._rank(); K = R.get('keep') if R else None
        i = act_index(yfrac(self.week - 1))
        for f in FAM:
            if K and K.get('before'):            # a test: the same costs before the kick-up, the Don's take cut alike
                men = self._wk[f]['C'] + self._wk[f]['U'] + self._wc[f]['D']
                k = K['U']
                self._wc[f]['D'] = min(0.0, men)
                if men > 0:
                    amt = min(K.get('cap', 1.0), k[i] if len(k) == 6 else k[0] + k[1] * i) * R['underboss'] / (1 - R['underboss']) * men
                    F = self.f[f]; F.dirty -= amt
                    if F.dirty < 0: F.clean += F.dirty; F.dirty = 0.0
                    self._p4(f, 'D', 'keep: the family', amt)
            for X in ('C', 'U'):
                take = self._wk[f][X]; self._wk[f][X] = 0.0
                A = self.act4[f][X]; A['take'][i] += take; A['buy'][i] += self._wb[f][X]; self._wb[f][X] = 0.0
                if not K: continue
                take += self._wc[f][X]; self._wc[f][X] = min(0.0, take)
                if take <= 0: continue
                k = K[X]
                amt = min(K.get('cap', 1.0), k[i] if len(k) == 6 else k[0] + k[1] * i) * take
                p = self.purse[f][X]
                if X == 'C': p[1] -= amt; self._norm(p)                    # guns and ammunition: dirty cash first
                else: p[0] -= amt; self._norm(p, clean_first=True)         # repairs and renewal: clean cash first
                self._p4(f, X, 'keep: ' + ('kit and fronts' if X == 'C' else 'buildings'), amt); A['keep'][i] += amt

    def _norm(self, p, clean_first=False):
        if clean_first:
            if p[0] < 0: p[1] += p[0]; p[0] = 0.0
        elif p[1] < 0: p[0] += p[1]; p[1] = 0.0

    def _credit(self, f, X, amount, what):
        if X == 'D': self.f[f].clean += amount
        else: self.purse[f][X][0] += amount
        if self.v4['by_rank']: self._p4(f, X, what, amount)

    def _debit_clean(self, f, X, amount, what):
        if X == 'D': self.f[f].clean -= amount
        else: self.purse[f][X][0] -= amount
        if self.v4['by_rank']: self._p4(f, X, what, amount)

    def _buy(self, f, X, mats, price, rec, what):
        self._ctx = X
        try:
            return self.build(self.f[f], mats, price, rec, what)
        finally:
            self._ctx = None

    def build(self, F, mats, price, rec, what):
        X = self._ctx
        if X in ('C', 'U'):
            p = self.purse[F.name][X]
            if p[0] < price: return False
            p[0] -= price
            for q, m in mats.items(): F.build_mats[q] = F.build_mats.get(q, 0) + m
            rec[F.name]['invest: ' + what] = rec[F.name].get('invest: ' + what, 0) + price
            self._p4(F.name, X, 'buy: ' + what, price)
            return True
        done = super().build(F, mats, price, rec, what)
        if done and self.v4['by_rank']: self._p4(F.name, 'D', 'buy: ' + what, price)
        return done

    def _crew_line(self, key):
        return key == 'liquor' or key.startswith(self.CREW_LINES)

    def _men_week(self, f, r, mt, cn, dn, net, fee_men, washed):
        """v2's week: the men's share (all but the Don's take) goes to the capos' and underbosses' purses."""
        R = self._rank()
        if R is None: return
        F = self.f[f]
        if net < 0 and R.get('loss') == 'treasury': return     # a test: v2's rule, the men don't share a loss
        if net < 0: F.clean -= mt * net                      # v2's treasury took the men's share of a loss; the purses do
        cr = ot = 0.0
        for k, v in r.items():
            if k == 'liquor' or k.startswith(('rackets', 'crews', 'drugs')) or (k.startswith('shops: legal profit') and '(' not in k):
                cr += v
            elif (k.startswith(('singletons', 'special', 'production', 'imports', 'housing', 'contracts')) and '(' not in k) \
                    or k.startswith(('garbage', 'docks: own', 'docks: waterfront')):
                ot += v
        cr, ot = max(0.0, cr), max(0.0, ot)
        if cr + ot > 0: self._cw[f] = cr / (cr + ot)
        mc = mt * cn + washed - fee_men; md = mt * dn - washed
        fc = (1 - R['capo']) * self._cw[f] / (1 - R['underboss'])
        for X, w in (('C', fc), ('U', 1 - fc)):
            p = self.purse[f][X]; p[0] += w * mc; p[1] += w * md; self._norm(p)
            self._p4(f, X, 'in: the week', w * (mc + md))

    def _men_adj(self, f, key, d, kind):
        """A line changed after v2's week: an income goes to its earner's purse, a bill is shared by earnings."""
        R = self._rank()
        if R is None or not d: return
        if kind in ('dirty', 'clean'):
            fc = (1 - R['capo']) / (1 - R['underboss']) if self._crew_line(key) else 0.0
            tag = 'in: ' + key.split(':')[0]
        else:
            fc = (1 - R['capo']) * self._cw[f] / (1 - R['underboss'])
            tag = 'bills: ' + key
        for X, w in (('C', fc), ('U', 1 - fc)):
            if not w: continue
            p = self.purse[f][X]
            if kind in ('clean', 'clean cost'): p[0] += w * d
            else: p[1] += w * d
            self._norm(p, clean_first=(kind == 'clean cost'))
            self._p4(f, X, tag, w * d)

    def _rank_snapshot(self):
        """Each purse's cash at the end of each year, with the treasury's (the Don's)."""
        for f in FAM:
            F = self.f[f]; C, U = self.purse[f]['C'], self.purse[f]['U']
            self.p4_year[f].append((self.week, C[0] + C[1], U[0] + U[1], F.clean + F.dirty))
            for X, v in (('C', C[0] + C[1]), ('U', U[0] + U[1]), ('D', F.clean + F.dirty)):
                if v < self.p4_min[f][X]: self.p4_min[f][X] = v

    def _invest_rank(self, f, F, y, rec, P=None):
        """v2's invest() (city2.py), each purchase paid from the purse §10.1 gives it."""
        P = P or pros(y)
        act = act_of(y)
        r = rec[f]
        # shadow prices for the mode choice: a man-unit's worth of coverage, and the laundering fee saved
        cov = r.get('coverage', 0.8)
        cov_inc = sum(v for k, v in r.items() if k.startswith(('rackets', 'crews', 'drugs')))
        cit = sum(self.citizens_n(n, y) for n in NB if self.holder[n] == f)
        F.lam_men = cov_inc / max(0.05, cov) / max(1.0, cit) if cov < 0.999 else 0.0
        dem, cap = r.get('laundering: demand', 0.0), r.get('laundering: cheap capacity', 1.0)
        F.phi = 0.10 if dem > cap else (0.03 if dem > 0.8 * cap else 0.0)
        if not hasattr(self, '_cov_last'): self._cov_last = {}
        self._cov_last[f] = cov
        bud = {X: max(0.0, self._clean_of(f, X) - 12 * max(500.0, -r.get('costs: total', 0)) * self._scale(f, X)) * 0.3
               for X in self._buyers(f)}
        for k, S in PRODUCTION.items():
            res = S['out'][0]
            if res not in RESOURCES or not F.prod[k]: continue
            unit = S['upkeep'] * P ** 0.5 / S['out'][1]
            if not F.idle[k] and self.prices[res] < 0.97 * unit: F.idle[k] = 1
            elif F.idle[k] and self.prices[res] > 1.05 * unit: F.idle[k] = 0
            elif F.idle[k]:
                F.idle[k] += 1
                if F.idle[k] > 52:
                    F.prod[k] -= 1; F.idle[k] = 1 if F.prod[k] else 0; self._credit(f, self._prod_buyer(f), 0.25 * S['price'], 'production sold')
        if all(b < 500 for b in bud.values()): return
        ok = {X: b >= 500 for X, b in bud.items()}
        # storefronts every other week: build, buy a seller, or buy a staple that has come up for sale (§7.4)
        if self.week % 2 == FAM.index(f) % 2:
            best = None
            for n in NB:
                if self.holder[n] != f and f not in self.hideout[n]: continue
                for k in STOREFRONTS:
                    S = STOREFRONTS[k]
                    st = self.staple.get((n, k))
                    if st == 'seller':
                        vL, vF, _ = self._mode_values(f, n, k, y, P, staple=True)
                        price = self._shop_price(k, n, y, staple=True)
                        mine = self.shops[n].get((f, k))
                        if mine is not None:          # the staple replaces the family's own shop of its type
                            oL, oF, _ = self._mode_values(f, n, k, y, P, existing=mine)
                            gain = max(vL, vF) - max(oL, oF) + 0.8 * (oL if mine.mode == 'L' else oF) * 0
                            price -= 0.6 * self._shop_price(k, n, y)
                            sc = gain / max(1.0, price)
                        else:
                            sc = max(vL, vF) / price
                        if best is None or sc > best[0]: best = (sc, n, k, 'L' if vL >= vF else 'F', price, 'staple')
                    if (f, k) in self.shops[n]: continue
                    if S.get('licensed') and sum(1 for (g, kk) in self.shops[n] if kk == k) + (1 if st in ('indep', 'seller') else 0) + \
                            (1 if self.indep[n][k] >= 1 else 0) >= 2:
                        continue
                    seller = self.indep[n][k] > STOREFRONTS[k]['indep'] / 3 + 0.2
                    vL, vF, _ = self._mode_values(f, n, k, y, P)
                    price = self._shop_price(k, n, y, seller=seller)
                    sc = max(vL, vF) / price
                    if best is None or sc > best[0]: best = (sc, n, k, 'L' if vL >= vF else 'F', price, 'seller' if seller else 'build')
            X = self._shop_buyer(f, best[1]) if best else 'D'
            if best and best[0] > 0.012 and ok[X] and best[4] <= bud[X]:
                sc, n, k, mode, price, how = best
                if self._buy(f, X, {} if how != 'build' else STOREFRONTS[k]['m'], price, rec, 'storefronts'):
                    s = Shop(k, mode, f, staple=(how == 'staple'))
                    if how == 'staple':
                        s.age = self.pv['goodwill_weeks']; self.staple[(n, k)] = f; self.stats['staples_bought'] += 1
                        if mode == 'F': s.age = 0
                    elif how == 'seller':
                        self.indep[n][k] = max(0.0, self.indep[n][k] - 0.2)
                    self.shops[n][(f, k)] = s
                    bud[X] -= price
        X = self._club_buyer(f)
        if F.clubs < 6 and ok[X] and bud[X] > 2500 and self._buy(f, X, dict(wood=8, cement=5), 2350, rec, 'social clubs'):
            F.clubs += 1; bud[X] -= 2350
        X = self._prod_buyer(f)
        for k, res in (('timber_yard', 'wood'), ('cement_plant', 'cement'), ('steel_mill', 'steel'), ('farm', 'food')):
            S = PRODUCTION[k]
            if self.importer.get(res) == f: continue
            if k == 'timber_yard' and f not in ('Bronx', 'Staten Island', 'Queens'): continue
            unit = S['upkeep'] * P ** 0.5 / S['out'][1]
            self.premium_weeks[(f, k)] = self.premium_weeks.get((f, k), 0) + 1 if self.prices[res] > 1.15 * unit else 0
            weekly = S['out'][1] * (self.prices[res] - unit)
            if self.premium_weeks[(f, k)] >= 26 and weekly > 0 and S['price'] / weekly < 104 and ok[X] and S['price'] < bud[X] \
                    and F.prod[k] < 4 and not F.idle[k]:
                if self._buy(f, X, S['m'], S['price'], rec, 'production'):
                    F.prod[k] += 1; bud[X] -= S['price']
        if F.prod['carting'] < (4 if f == 'Staten Island' else 2) and ok[X] and bud[X] > PRODUCTION['carting']['price']:
            if self._buy(f, X, PRODUCTION['carting']['m'], PRODUCTION['carting']['price'], rec, 'production'):
                F.prod['carting'] += 1; bud[X] -= PRODUCTION['carting']['price']
        if y >= D['repeal'] and F.prod['distributor'] < 2 and ok[X] and bud[X] > PRODUCTION['distributor']['price']:
            if self._buy(f, X, PRODUCTION['distributor']['m'], PRODUCTION['distributor']['price'], rec, 'production'):
                F.prod['distributor'] += 1; bud[X] -= PRODUCTION['distributor']['price']
        if y >= D['wte'] and f != 'Staten Island' and self.dump_paid[f] > 2500 and F.prod['wte'] < 2 \
                and ok[X] and self._clean_of(f, X) > 1.3 * PRODUCTION['wte']['price']:
            if self._buy(f, X, PRODUCTION['wte']['m'], PRODUCTION['wte']['price'], rec, 'production'):
                F.prod['wte'] += 1
        want = {'I': 2, 'II': 2, 'III': 3, 'IV': 4, 'V': 4, 'VI': 5}[act]
        if F.compound < want:
            T = COMPOUND_TIERS[['I', 'II', 'III', 'IV', 'V'][F.compound]]
            cost = T['price'] * 2.5
            X = self._compound_buyer(f)
            if ok[X] and cost < self._clean_of(f, X) * 0.5 and self._buy(f, X, {k: q * 2.5 for k, q in T['m'].items()}, cost, rec, 'compound'):
                F.compound += 1


    def _expand_rank(self, f, y, P, rec):
        """v2's _expand() (city2.py), each purchase paid from the purse §10.1 gives it."""
        F = self.f[f]; pv = self.pv
        bud = {X: max(0.0, self._clean_of(f, X) - 26 * max(500.0, -rec[f].get('costs: total', 0)) * self._scale(f, X)) * 0.5
               for X in self._buyers(f)}
        if all(b < 2000 for b in bud.values()): return
        ok = {X: b >= 2000 for X, b in bud.items()}
        # 1. build or raise housing on plots already held
        for n in NB:
            X = self._land_buyer(f, n)
            for i, p in enumerate(self.plots[n]):
                if p['owner'] != f: continue
                a = self.allowed(i, y, n)
                if not a or self.RANK[a] <= self.RANK[p['bld']]: continue
                cost = self.bld_price(a, y)
                gain = self.rent(a, n, y) - (self.rent(p['bld'], n, y) if p['bld'] else 0.0)
                if gain > 0 and cost / gain < 150 and ok[X] and cost <= bud[X]:
                    if self._buy(f, X, HOUSING[a]['m'], cost, rec, 'housing'):
                        p['bld'] = a; bud[X] -= cost
        # 2. buy plots: buildable ones that pay back, and future ones while the density they will allow is cheap
        app = self.APPETITE[f] * (0.3 if F.coalition else 1.0)
        cands = []
        for n in NB:
            h = self.holder[n]
            own = h == f
            if not own and (app <= 0 or self.rel[f][h] >= 30 or self.blocked(f, n, y)): continue
            deny = own and (self.pull[n] >= 1.3 or any(p2['owner'] not in (None, f) for p2 in self.plots[n])
                            or any(g != f for g in self.hideout[n]))
            for i, p in enumerate(self.plots[n]):
                if p['owner'] is not None: continue
                o = PLOT_OPENS[i] if i < len(PLOT_OPENS) else p['opens']
                if y < o: continue                               # the city hasn't released it yet
                if not own and not p.get('market') and y < o + pv['holder_first']: continue   # the holder hears first
                if p.get('market'):                              # a citizen's plot: one door per rival; a falling holder can't outbid
                    if own:
                        if not (deny and self.weakness(f) < 1.3): continue
                    elif any(q['owner'] == f for q in self.plots[n]): continue
                small = p.get('market') and pv['market_small'] and not (pv['market_full_manhattan'] and BOROUGH_OF[n] == 'Manhattan')
                price = self.plot_price(n, y) * (0.3 if small else 1.0)
                a = self.allowed(i, y, n)
                score = None
                cost = price + self.bld_price(a, y); gain = self.rent(a, n, y)
                if gain > 0 and cost / gain <= pv['house_payback']: score = gain / cost
                if own:
                    if score is None and deny: score = 0.002      # bought to keep rivals out (§7.4)
                    if score is None: continue
                    score *= 2.0
                else:
                    if score is None: continue
                    score *= app * (1.5 if self.f[h].coalition else 1.0) * self.weakness(h)
                cands.append((score, n, i, price))
        cands.sort(reverse=True)
        bought = 0
        for score, n, i, price in cands[:3]:
            X = self._land_buyer(f, n)
            if not ok[X] or price > bud[X] * 0.6: continue
            self._debit_clean(f, X, price, 'buy: plots'); bud[X] -= price
            self.plots[n][i]['owner'] = f; self.stats['plots'] += 1; bought += 1
            rec[f]['invest: plots'] = rec[f].get('invest: plots', 0.0) + price
            a = self.allowed(i, y, n)
            if a:
                cost = self.bld_price(a, y)
                if cost <= bud[X] and self._buy(f, X, HOUSING[a]['m'], cost, rec, 'housing'):
                    self.plots[n][i]['bld'] = a; bud[X] -= cost
        # 3. a hideout where it has housing in a rival's neighborhood (§10.4, steps 2-3)
        for n in NB:
            h = self.holder[n]
            if h == f or f in self.hideout[n] or self.cooldown.get((f, n), 0) > self.week or self.blocked(f, n, y): continue
            if not any(p['owner'] == f and p['bld'] for p in self.plots[n]): continue
            cost = FAMILY_BUILDINGS['hideout']['price'] * P ** 0.8
            X = 'D'                                  # a hideout in another family's ground: the Don's operation (§10.4)
            if ok[X] and cost < bud[X] and self.rng.random() < min(0.9, app * 0.5 * self.weakness(h)):
                if self._buy(f, X, FAMILY_BUILDINGS['hideout']['m'], cost, rec, 'hideouts'):
                    self.hideout[n].add(f); bud[X] -= cost
                    self.log.append((round(y, 2), f, 'opens a hideout in ' + n))


    # ================================================================== the state hash
    def state_hash(self):
        h = hashlib.sha256(super().state_hash().encode())
        for f in FAM:
            h.update(repr((f, self.f[f].posted, self.gr[f], self.policy[f], self.don[f], self.fresh[f], self.wings[f],
                           self.posts[f], list(self.crew_out[f].items()), self.whole[f], self.tax[f], self.hungry[f],
                           sorted((b, sorted(pc.items())) for b, pc in self.perc[f].items()),
                           self.foreman.get(f), sorted(self.trade[f].items()), self.lvl_prod[f], self.deco[f],
                           self.bond[f] and sorted(self.bond[f].items()), self.permit[f], self.antiques[f],
                           sorted(self.lvl_comp[f].items()))).encode())
        h.update(repr([(w['a'], w['d'], w['weeks'], sorted(w['morale'].items()), w['taken'], w['shops'], w['hide'],
                        w['razed'], {x: [(n, q['bld']) for n, q in v] for x, v in w['plots'].items()},
                        sorted(w['lost'].items()), sorted(w['cost'].items())) for w in self.wars]).encode())
        h.update(repr((sorted(self.breach.items()), sorted(self.raided.items()), sorted(self.war_until.items()),
                       sorted(self.lvl_shop.items()), sorted(self.soup.items()), self.elect_i, sorted(self.gave.items()),
                       self.pol and sorted(self.pol.items()), sorted(self.ac.items()), sorted(self.neg.items()),
                       self.don_i, self.act_seen)).encode())
        if self._rank(): h.update(repr(sorted((f, p['C'], p['U']) for f, p in self.purse.items())).encode())
        if self.v4['jobs']: h.update(repr((sorted(self.j4['lam'].items()), sorted(self.j4['keep'].items()))).encode())
        return h.hexdigest()[:16]
