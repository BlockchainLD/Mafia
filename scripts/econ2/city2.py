"""The second economy simulation: the city neighborhood by neighborhood, with heat, bribes, raids,
laundering on demand, storefront modes, staples, plots and expansion from 1931.

It keeps the first simulation's calibrated streams (citizens, prosperity, rackets, crews' opportunities,
liquor, drugs, garbage, resources, contracts, docks, singletons and special interests) and replaces what the
review found missing. Money is in 1931 dollars. Every new number is a design value in PV2, so variants can
override it; the report labels them as such.
"""
import sys, math, random, bisect
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ')
sys.path.insert(0, _ROOT + '/scripts/econ2')
import city as V1
from city import (pros, class_mix, CLASS_LOADS, LOCAL, IMPORTER, PRICE_SPEED, PRICE_ELASTICITY, PRICE_BOUNDS,
                  CITY_BUILD_PER_CITIZEN, FOOD_PER_CITIZEN, WAR_STEEL, WAR_WOOD, BUILD_DRAW, CONTRACT_MARGIN,
                  CONTRACT_ERA, CARTING_MARGIN, DUMP_FEE_BASE, FRESH_KILLS_FEE, WTE_BURN, WTE_POWER,
                  incinerator_capacity, si_landfill_capacity, other_dumps, special_values, START_MEN, COVER,
                  MEN_TAKE, WAGE_GUARD, GUARDS, HIRED_WAGE, NIGHT_PER_FRONT, MANHATTAN_DAYTIME, PIERS,
                  NIGHT_SI_PRICE, NIGHT_SI_COST, AWAY_EFFICIENCY, MIX, FAM, SHORT)
from data import (D, interp, trade_index, act_of, era_bribe_mult, BOROUGHS, RESOURCES, IMPORT_SHARE,
                  WOOD_CASH_PREMIUM, CASH_COWS, DRUG_DEMAND, GARBAGE_PER_TRADE, CAR_OWNERSHIP,
                  CONSTRUCTION_CYCLE, HUBS, LOCAL_RECRUITS_PER_NBHD, yfrac, price_index)
import jobs as JOBS
from buildings import (STOREFRONTS, RACKETS, SINGLETONS, PRODUCTION, HOUSING, COMPOUND_TIERS, LAUNDER,
                       INDEP_OPS, CLUB_OUTLET, FAMILY_BUILDINGS)
from nbhd import (NEIGHBORHOODS, BOROUGH_OF, PULL, LAND_REL, BY_BOROUGH, STAPLES, START_PLACES, LAND,
                  BOROUGH_LAND, PLOT_OPENS)

NB = [n for _, n, _, _ in NEIGHBORHOODS]

# ------------------------------------------------------------------------------------- design values
PV2 = dict(
    # heat (§8): standing precinct heat per neighborhood, 0-100
    decay=0.04,               # share of standing heat that fades each week while the precinct is paid
    front_heat=0.02,          # standing heat a week per front, times (1 + its heat class 0-3)
    racket_heat=0.10,         # per $1,000 a week of racket take (1931 dollars at 1931 prosperity)
    drug_heat=0.25,           # per $1,000 a week of street sales
    gun_offbook=0.5,          # a gun shop run as a front sells to the family off the books: half its legal profit again
    uncovered_heat=0.8,       # a week, times the share of the holder's citizens its men don't cover
    war_heat=1.2,             # a week in each neighborhood of a family at war
    residue=0.004,            # share of a job's catalog heat that stays in the standing heat
    incident_life=0.47,       # weeks a job's own heat lingers (about 30% fades a day)
    raid_base=0.003,          # a front's weekly raid odds at heat 30, rising with the cube of heat / 30
    raid_cap=0.06,
    raid_weeks=4, raid_fine=250.0, raid_heat=2.0,
    legal_raid=0.0,           # a shop run legal is inspected, not raided
    bribe_base=40.0,          # §8.2: base x (1 + heat/100) x era, per neighborhood held; half for a hideout
    front_trade_loss=(0.05, 0.001),   # a front loses 5% of its trade, and 0.1% more per point of heat (§7.4)
    # storefront modes
    goodwill=0.25, goodwill_weeks=104,          # a legal shop's trade rises 25% over two years; a switch resets it
    staple_pull=1.6,          # a staple draws 1.6 times an ordinary shop's trade while it runs legal
    staple_price=1.5,         # and sells for 1.5 times an ordinary shop's price
    men_front=1.2, men_legal=0.3, men_staple=0.15, men_hideout=3.0,  # men-units (COVER): a front's manager is an associate
    front_launder=0.7,        # a front launders 70% of what the same shop would legally
    value_bonus=0.15,         # §7.12: a forbidding value adds 15% to legal output and cuts front heat by 15%
    switch_gain=0.15,         # a shop switches mode when the other pays 15% more
    # money
    men_clean_need=0.3,       # share of the men's dirty take they need washed (homes, cars, books)
    hoard_weeks=26,           # dirty cash above this many weeks of dirty inflow raises IRS heat
    hoard_heat=0.000004,
    hoard_wash=0.10,          # share of the hoard the treasury sends to the money man each week
    mm_fix=True,              # money sent to the money man to build always comes back clean (bug fix; False = as first run)
    shop_cover=1.0,           # coverage each shop adds by itself, as in the first simulation
    hideout_cooldown=104,     # weeks a family waits to reopen a hideout the holder raided
    # laundering levers (§7.8)
    audit=False,              # fronts, real estate and singletons wash 70% of their capacity from 1970, 50% from 1986
    volume=False,             # fronts' capacity follows their customers, not what each spends
    line=False,               # banks and the casino held to one $10,000 (nominal) deposit a week from 1970
    # plots and expansion (§10.4)
    plot_base=10000.0, plot_power=1.5, rent_power=0.5,  # a plot's price and its rent follow the land (design curves)
    house_payback=260,        # weeks within which the AI wants a new housing block on a bought plot to pay back
    holder_first=0.5,         # years a newly released plot is offered to the neighborhood's holder first
    land_market=False,        # citizens' plots come to market (estates, seized slums, shops closed by raids)
    land_rate=0.04,           # chance a quarter that a neighborhood has a plot for sale (design value)
    land_distress=1.0,        # the chance rises by this for a falling holder, and again for precinct heat of 35 or more
    land_offer_weeks=26,      # weeks a plot stays on the market before it is withdrawn
    market_small=False,       # a market plot is a small lot: a house or shopfront at rowhouse density, land at 0.3 of a plot
    market_full_manhattan=False,  # with market_small: a market plot in Manhattan keeps the neighborhood's zoning and full price
    manhattan_towers=1946.0,  # Manhattan's zoning already allowed high density: towers there from 1946
    expansion=True, expand_from=1931.5,
    hurdle=0.06,              # real yearly return a Don wants from a plot
    hideout_find=0.30,        # a holder finds a rival's hideout in a quarter
    squeeze_weeks=13,
    # Manhattan's history as mechanisms (§3.6, §11.2)
    manhattan=True,
    man_off=(),               # Manhattan's mechanisms to switch off, for the arc's ablation
    slots=3000.0,             # Costello's slot machines, a week to May 1934 (design value)
    war_steel_cut=0.4,        # the share of Manhattan's steel import it keeps in the war (design value)
    idle_sell=52,             # weeks a shop sits idle without a hideout before it is sold
    late_rackets=False,       # item 10: the concrete club and a bigger carting cartel
    shocks=True,              # weekly demand shocks by borough
)

ERA_RAID = {1931: 0.8, 1933.99: 0.8, 1934: 1.3, 1945.99: 1.3, 1946: 0.9, 1950.67: 0.9, 1950.7: 1.0,
            1970.29: 1.0, 1970.3: 1.4, 1973.9: 1.4, 1974: 1.1, 1999: 1.1}

def land_index(n, y):
    b = BOROUGH_OF[n]
    return interp(LAND, y) * interp(BOROUGH_LAND[b], y) * LAND_REL[n]

class Shop:
    __slots__ = ('k', 'mode', 'age', 'staple', 'closed', 'f', 'idle')
    def __init__(self, k, mode, f, staple=False):
        self.k, self.mode, self.f, self.staple, self.age, self.closed, self.idle = k, mode, f, staple, 0, 0, 0

class Fam:
    def __init__(self, name):
        self.name = name
        s, a = START_MEN[name]
        self.soldiers, self.associates, self.hired = float(s), float(a), 0.0
        self.prod = {k: 0 for k in PRODUCTION}; self.idle = {k: 0 for k in PRODUCTION}
        self.compound, self.clubs = 2, 4
        self.clean, self.dirty = 15000.0, 15000.0
        self.heat_fed, self.heat_city = 10.0, 10.0
        self.values = set(['no dealing at home'] if name == 'Brooklyn' else [])
        self.inc13, self.coalition, self.build_mats = [], False, {}
        self.mm = []              # money man pipeline: [weeks left, clean a week]
        self.lam_men, self.phi = 0.0, 0.0
        self.nbhd = {b: 0 for b in BOROUGHS}
        self.dirty_in13 = []

class City2(V1.City):
    SPH = 0     # the 13-week cycle's phase: 0 starts it on 6 July 1931; city4's New York seasons set 5 (1 September)

    def __init__(self, seed=1, imports=None, coalition=True, expansion=None, pv=None, force=None):
        self.pv = dict(PV2); self.pv.update(pv or {})
        if expansion is not None: self.pv['expansion'] = expansion
        self.rng = random.Random(seed)
        self.f = {n: Fam(n) for n in FAM}
        self.prices = {r: LOCAL[r] for r in RESOURCES}
        self.dump_fee = DUMP_FEE_BASE
        self.importer = dict(imports or IMPORTER)
        self.coalition_on = coalition
        self.rel = {a: {b: 0.0 for b in FAM} for a in FAM}
        for a, b in [('Manhattan', 'Bronx'), ('Queens', 'Brooklyn'), ('Manhattan', 'Staten Island')]:
            self.rel[a][b] = self.rel[b][a] = 40.0
        for a in ('Manhattan', 'Bronx'):
            for b in ('Queens', 'Brooklyn'):
                self.rel[a][b] = self.rel[b][a] = -20.0
        self.log, self.week, self.d0, self.trend = [], 0, None, None
        self.over_third = {n: 0 for n in FAM}
        self.premium_weeks, self.last_power = {}, {}
        self.dump_paid = {n: 0.0 for n in FAM}
        self.pending = {r: 0.0 for r in RESOURCES}
        self.chair, self.next_meeting = 'Manhattan', 1936.7
        # the map
        self.holder = {n: BOROUGH_OF[n] for n in NB}
        self.H = {n: 25.0 for n in NB}
        self.shops = {n: {} for n in NB}          # n -> {(f, k): Shop}
        for f, places in START_PLACES.items():
            for k, ns in places.items():
                for n in ns: self.shops[n][(f, k)] = Shop(k, 'F', f)
        self.indep = {n: {k: float(STOREFRONTS[k]['indep']) for k in STOREFRONTS} for n in NB}
        self.staple = {}                           # (n, k) -> 'closed' (not yet open), 'indep', 'seller' or a family
        for n, k, frm, sells in STAPLES:
            self.staple[(n, k)] = 'indep' if frm <= 1931.5 else 'closed'
        self.plots = {n: [dict(owner=None, bld=None) for _ in PLOT_OPENS] for n in NB}
        self.hideout = {n: set() for n in NB}
        self.squeeze = {n: {} for n in NB}         # n -> {f: weeks out-earning the holder}
        self.inc_n = {n: {} for n in NB}           # n -> {f: this week's income there}
        self.shock = {b: 0.0 for b in BOROUGHS}
        self.force = force or []                   # forced entries: (year, family, neighborhood)
        self.forced_track = {}
        self.stats = dict(raids=0, hideout_raids=0, takeovers=0, staples_bought=0, switches=0, plots=0)
        self.cooldown = {}
        self.power_hist = {}
        self.ev_table = self._ev_table()
        self._nb_counts()
        self.off = set(self.pv['man_off'])
        self.pull = dict(PULL)
        if 'prime' in self.off:
            for n in BY_BOROUGH['Manhattan']: self.pull[n] = 1.0

    def citizens(self, b, y):
        if b == 'Manhattan' and 'daytime' in self.off: return trade_index(b, y)
        return V1.City.citizens(self, b, y)

    def import_shares(self, y):
        sh = V1.City.import_shares(self, y)
        if D['war'] <= y < D['war_end']:
            sh['steel'] = 0.40 if 'war_steel' in self.off else 0.40 * self.pv['war_steel_cut']
        return sh

    # ------------------------------------------------------------------ helpers
    def _nb_counts(self):
        for F in self.f.values():
            F.nbhd = {b: 0 for b in BOROUGHS}
        for n, h in self.holder.items():
            self.f[h].nbhd[BOROUGH_OF[n]] += 1

    def _ev_table(self):
        """Each crew job's expected value before heat's price, at standing heat 0, 5, ..., 100 (§6.3's odds)."""
        tab = {}
        for j in ('car_theft_family', 'collections', 'big_collections', 'racketeering', 'truck_hijack', 'truck_hijack_g',
                  'truck_hijack_e', 'jewelry_heist', 'safecracking', 'payroll_robbery', 'card_game', 'bookmaking',
                  'ration_stamps', 'forge_stamps'):
            J = JOBS.BYID[j]; row = []
            for h in range(0, 101, 5):
                ps, fl, pw, diff = JOBS.typical_odds(J, 'typical', J['target'], False, heat=h)
                n = len(J['slots'])
                loss = n * (fl['arrest'] * JOBS.arrest_cost(J) + fl['injury'] * JOBS.COST['injury'] + fl['death'] * JOBS.COST['death'])
                row.append(ps * J['value'] - n * J['pay'] - loss)
            tab[j] = row
        return tab

    def ev_at(self, j, h):
        row = self.ev_table[j]
        h = min(100.0, max(0.0, h)); i = min(19, int(h // 5)); t = (h - 5 * i) / 5
        return row[i] + (row[i + 1] - row[i]) * t

    def citizens_n(self, n, y):
        return self.citizens(BOROUGH_OF[n], y)

    # hooks for city4's rules for jobs (§6.1, §8.1): the share of a job's volume the men have time for, the share of its
    # take that reaches the family, its heat's repeat factor, and a note of what was done; here they change nothing
    def _jk(self, f, j): return 1.0
    def _jtake(self, j): return 1.0
    def _jheat(self, f, j): return 1.0
    def _jnote(self, f, n, j, vol0, vol, v): pass
    # the runaway test's switches (sim3/city4.py, v4 'off'): here they change nothing
    def _cover(self, f, c): return c
    def _fed_size(self, f): return 1.0

    def eff_n(self, f, n):
        return 1.0 if BOROUGH_OF[n] == f else AWAY_EFFICIENCY

    def leader_eff(self, f, y):
        """Manhattan's leadership crisis (§3.6): Luciano convicted June 1936, Genovese flees January 1937,
        Costello acting until he is boss in October 1938."""
        if not self.pv['manhattan'] or f != 'Manhattan': return 1.0
        if 'leader' in self.off: return 1.0
        if D['luciano_jailed'] <= y < 1937.0: return 0.86
        if 1937.0 <= y < 1938.8: return 0.92
        return 1.0

    def city_heat_in(self, f, y):
        """City heat a week (§8.1): reform mayors, special prosecutors and scandals."""
        h = 0.0
        if D['laguardia'] <= y < D['odwyer']: h += 0.35
        if self.pv['manhattan']:
            if 1935.5 <= y < 1937.6:           # Dewey, special prosecutor
                h += 1.6 if (f == 'Manhattan' and 'dewey' not in self.off) else 0.4
            if D['kefauver'] <= y < D['kefauver_end']:
                h += 1.2 if (f == 'Manhattan' and 'kefauver' not in self.off) else 0.5
            if 1942.0 <= y < 1945.7 and f in ('Manhattan', 'Brooklyn', 'Staten Island') and not (f == 'Manhattan' and 'underworld' in self.off):
                h -= 0.3                        # Operation Underworld: the Navy eases waterfront heat
        elif D['kefauver'] <= y < D['kefauver_end']:
            h += 0.5
        if D['knapp'] <= y < D['knapp_end']: h += 0.4
        if self.at_war(f, y): h += 1.0
        return h

    def staple_of(self, n, k):
        return self.staple.get((n, k))

    def plot_price(self, n, y):
        return self.pv['plot_base'] * land_index(n, y) ** self.pv['plot_power']

    def rent(self, k, n, y):
        return HOUSING[k]['rent'] * land_index(n, y) ** self.pv['rent_power'] - HOUSING[k]['upkeep'] * pros(y) ** 0.5

    def bld_price(self, k, y):
        return (HOUSING[k]['price'] - HOUSING[k]['plot']) * pros(y) ** 0.5

    def allowed(self, i, y, n=None):
        """The building a plot allows: rowhouses until 1946, walk-ups to 1958, towers after (§10.5); towers in
        Manhattan from 1946."""
        o = PLOT_OPENS[i] if i < len(PLOT_OPENS) else self.plots[n][i]['opens']
        if y < o: return None
        if i >= len(PLOT_OPENS) and self.pv['market_small'] and not (
                self.pv['market_full_manhattan'] and n is not None and BOROUGH_OF[n] == 'Manhattan'): return 'rowhouses'
        if n is not None and BOROUGH_OF[n] == 'Manhattan' and y >= self.pv['manhattan_towers']: return 'tower'
        return 'rowhouses' if y < 1946.0 else ('walkup' if y < 1958.0 else 'tower')

    def heat_price(self, f, n, y, P):
        """What one more point of standing heat in n costs family f in all, at today's heat: its bribe, the
        raid odds on its shops there and its crews' odds there, over the point's life (1 / decay weeks)."""
        H = self.H[n]; pv = self.pv
        bribe = 0.0
        if self.holder[n] == f: bribe = pv['bribe_base'] / 100 * era_bribe_mult(y) * P ** 0.8
        elif f in self.hideout[n]: bribe = 0.5 * pv['bribe_base'] / 100 * era_bribe_mult(y) * P ** 0.8
        raid = 0.0
        dp = pv['raid_base'] * 3 * H ** 2 / 30 ** 3 * interp(ERA_RAID, y)
        for (g, k), s in self.shops[n].items():
            if g != f or s.closed: continue
            m = 1.0 if s.mode == 'F' else (0.0 if s.staple else pv['legal_raid'])
            if m: raid += m * dp * self._raid_loss(s, n, y, P)
        crew = self._crew_slope.get((f, n), 0.0)
        return (bribe + raid + crew) / pv['decay']

    def _raid_loss(self, s, n, y, P):
        v = self._shop_week.get((n, s.f, s.k), 50.0)
        return self.pv['raid_weeks'] * v + self.pv['raid_fine'] * P ** 0.8

    # ====================================================================== one week
    def step(self):
        y = yfrac(self.week); P = pros(y); pv = self.pv
        rec = {n: {} for n in FAM}
        def add(f, k, v): rec[f][k] = rec[f].get(k, 0.0) + v
        if pv['shocks']:
            for b in BOROUGHS: self.shock[b] = 0.97 * self.shock[b] + self.rng.gauss(0.0, 0.012)
        PB = {b: P * math.exp(self.shock[b]) for b in BOROUGHS}
        audit = 1.0
        if pv['audit']: audit = 1.0 if y < D['bsa'] else (0.7 if y < D['mlca'] else 0.5)
        for fy, f, n in self.force:
            if fy <= y < fy + 1 / 52 + 1e-9 and (fy, f, n) not in self.forced_track: self._force_entry(fy, f, n, y, rec)
        for n, k, frm, sells in STAPLES:
            st = self.staple[(n, k)]
            if st == 'closed' and y >= frm: self.staple[(n, k)] = 'indep'
            elif st == 'indep' and sells is not None and y >= sells: self.staple[(n, k)] = 'seller'
        for n in NB:
            for s in self.shops[n].values():
                s.age += 1
                if s.closed: s.closed -= 1
        if self.pv['land_market']:
            wk = {f: self.weakness(f) for f in FAM}
            for n in NB:
                d = 1.0 + self.pv['land_distress'] * ((wk[self.holder[n]] >= 1.3) + (self.H[n] >= 35))
                if self.rng.random() < self.pv['land_rate'] / 13 * d:
                    self.plots[n].append(dict(owner=None, bld=None, opens=y, market=y + self.pv['land_offer_weeks'] / 52))
                    self.stats['market_plots'] = self.stats.get('market_plots', 0) + 1
                self.plots[n] = [p for p in self.plots[n] if not (p.get('market') and p['owner'] is None and y > p['market'])]
        if (self.week + self.SPH) % 13 == 0:
            self._nb_counts()
            for n in NB:
                for key in [key for key, s in self.shops[n].items() if s.idle >= self.pv['idle_sell']]:
                    del self.shops[n][key]; self.indep[n][key[1]] += 0.5
                    if self.staple.get((n, key[1])) == key[0]: self.staple[(n, key[1])] = 'seller'

        # ---- men and coverage (§7.3): fronts take men, legal shops few, staples fewer
        cover = {}
        for f, F in self.f.items():
            M = (F.associates * COVER['associate'] + (F.soldiers + F.hired) * COVER['soldier'] + 6 * COVER['capo'] +
                 4 * COVER['underboss']) * (1 + COVER['club_bonus'] * min(1.0, F.clubs / 6)) * self.leader_eff(f, y)
            if getattr(F, 'fed_hit', 0) > 0: M *= 0.9; F.fed_hit -= 1
            u = nshops = 0
            for n in NB:
                for (g, k), s in self.shops[n].items():
                    if g != f: continue
                    nshops += 1
                    u += pv['men_front'] if s.mode == 'F' else (pv['men_staple'] if s.staple else pv['men_legal'])
                if f in self.hideout[n] and self.holder[n] != f: u += pv['men_hideout']
            held = [n for n in NB if self.holder[n] == f]
            cit = sum(self.citizens_n(n, y) for n in held)
            built = nshops * pv['shop_cover'] + len(held) * COVER['union']
            cover[f] = self._cover(f, min(1.0, max(0.05, (M - u + built) / max(1.0, cit))))
            rec[f]['coverage'] = cover[f]; rec[f]['men used'] = u; rec[f]['men units'] = M; rec[f]['citizens held'] = cit

        # ---- storefronts: legal trade by pull, mode, goodwill and staples; laundering capacity
        launder_cap = {f: 0.0 for f in FAM}
        food_use = 0.0
        self._shop_week = {}
        mode_ct = {f: dict(F=0, L=0, S=0, F_prime=0, L_prime=0) for f in FAM}
        for n in NB:
            b = BOROUGH_OF[n]; nw, g, reg = self.groups(b, y); H = self.H[n]
            for k, S in STOREFRONTS.items():
                fams = [(key, s) for key, s in self.shops[n].items() if key[1] == k]
                stp = self.staple.get((n, k))
                stp_w = 0.8 * pv['staple_pull'] if stp in ('indep', 'seller') else 0.0
                W_ind = 0.8 * self.indep[n][k] + stp_w
                if not fams: continue
                pool = S['pool'] * reg / 70 * PB[b] * self.shop_era(k, y) * self.pull[n]
                ws = []
                pres = self._present(n)
                for key, s in fams:
                    if key[0] not in pres: s.idle += 1; ws.append(0.0); continue
                    s.idle = 0
                    if s.closed: ws.append(0.0); continue
                    if s.mode == 'F':
                        w = 1 - (pv['front_trade_loss'][0] + pv['front_trade_loss'][1] * H)
                    else:
                        w = 1 + pv['goodwill'] * min(1.0, s.age / pv['goodwill_weeks'])
                        if s.staple: w *= pv['staple_pull']
                    ws.append(w)
                tot = W_ind + sum(ws)
                inp, frac = S['input']
                for (key, s), w in zip(fams, ws):
                    f = key[0]
                    mc = mode_ct[f]
                    if s.staple: mc['S'] += 1
                    elif s.mode == 'F': mc['F'] += 1; mc['F_prime'] += self.pull[n] >= 1.3
                    else: mc['L'] += 1; mc['L_prime'] += self.pull[n] >= 1.3
                    if w <= 0: self._shop_week[(n, f, k)] = 0.0; continue
                    rev = pool * w / tot * self.eff_n(f, n)
                    if self.f[f].values & {'no nightwork', 'no dealing at home'}: rev *= 1 + pv['value_bonus']
                    cost_in = rev * frac * (self.buy_price(f, inp) / LOCAL[inp] if inp in RESOURCES else 1.0)
                    if inp == 'food': food_use += rev * frac / LOCAL['food']
                    if (inp in RESOURCES and self.importer.get(inp) != f) or inp in ('alcohol', 'jewelry', 'guns', 'cars'):
                        add(f, '_dock_trade', cost_in * 0.5)
                    profit = rev - cost_in - rev * S['wage']
                    if k == 'gun' and s.mode == 'F':
                        add(f, 'rackets: guns off the books', pv['gun_offbook'] * max(0.0, profit)); add(f, '_n:' + n, pv['gun_offbook'] * max(0.0, profit))
                    add(f, 'shops: legal profit', profit); add(f, 'shops: revenue', rev); add(f, '_n:' + n, profit)
                    add(f, 'shops: legal profit (legal mode)' if s.mode == 'L' else 'shops: legal profit (front mode)', profit)
                    cap = rev * LAUNDER[S['launder']] * (pv['front_launder'] if s.mode == 'F' else 1.0) * audit
                    if pv['volume']: cap /= PB[b]
                    launder_cap[f] += cap
                    self._shop_week[(n, f, k)] = profit
        for f in FAM:
            for kk, v in mode_ct[f].items(): rec[f]['shops ' + kk] = float(v)

        # ---- rackets per neighborhood (dirty): fronts are the outlets; the holder runs the numbers bank and the
        # club's games and book; a rival with a hideout competes at a smaller weight
        night_bought = {f: 0.0 for f in FAM}
        racket_n = {n: 0.0 for n in NB}
        self._outlets = {}
        for n in NB:
            b = BOROUGH_OF[n]; nw, g, reg = self.groups(b, y); c = self.citizens_n(n, y)
            present = self._present(n)
            outl = {f: {} for f in present}
            for (f, k), s in self.shops[n].items():
                if f not in present or s.mode != 'F' or s.closed: continue
                for r, wgt in STOREFRONTS[k]['rackets'].items(): outl[f][r] = outl[f].get(r, 0.0) + wgt
            for f, wt in present.items():
                if wt == 1.0: outl[f]['numbers'] = outl[f].get('numbers', 0.0) + 1.0
                cl = min(1.0, self.f[f].clubs / 6) * (1.0 if wt == 1.0 else 0.5)
                for r, v in CLUB_OUTLET.items(): outl[f][r] = outl[f].get(r, 0.0) + v * cl
            self._outlets[n] = outl
            for r, R in RACKETS.items():
                if R['pool'] <= 0 or r == 'nightwork': continue
                tot_o = sum(o.get(r, 0.0) for o in outl.values())
                if tot_o <= 0: continue
                denom = tot_o + self.indep_operators(r, b, y)
                who = {'gamblers': g, 'regular': reg}[R['who']]
                base = R['pool'] * who * self.racket_era(r, y)
                for f in present:
                    o = outl[f].get(r, 0.0)
                    if o <= 0: continue
                    take = base * o / denom * cover[f] * self.eff_n(f, n) * self.leader_eff(f, y)
                    add(f, 'rackets: ' + r, take * PB[b] ** 0.5); add(f, '_n:' + n, take * PB[b] ** 0.5)
                    racket_n[n] += take
            # nightwork: each nightlife front staffs up to 15
            for f in present:
                if 'no nightwork' in self.f[f].values: continue
                fronts = sum(1 for (g_, k), s in self.shops[n].items() if g_ == f and k == 'nightlife' and s.mode == 'F' and not s.closed)
                if not fronts: continue
                share = fronts / (fronts + self.indep_operators('nightwork', b, y))
                need = fronts * NIGHT_PER_FRONT; local = nw * share
                if f != 'Staten Island':
                    bought = max(0.0, need - local); staffed = min(need, local + bought)
                else:
                    bought, staffed = 0.0, need
                take = staffed * RACKETS['nightwork']['pool'] * (c / 100) ** 0.5 * cover[f] * self.eff_n(f, n) * PB[b] ** 0.5
                night_bought[f] += bought
                add(f, 'rackets: nightwork', take); add(f, '_n:' + n, take); racket_n[n] += take / PB[b] ** 0.5
            # protection from the independents, shared by presence
            payers = sum(self.indep[n][k] for k in STOREFRONTS) / 3
            tw = sum(present.values())
            for f, wt in present.items():
                take = payers * 12.0 * (c / 100) ** 0.5 * PB[b] * cover[f] * self.eff_n(f, n) * wt / tw
                add(f, 'rackets: protection', take); add(f, '_n:' + n, take); racket_n[n] += take / PB[b] ** 0.5
        F_m = self.f['Manhattan']
        if y >= D['luciano_jailed'] and 'nightwork_ban' not in self.off: F_m.values.add('no nightwork')
        if y < D['slots_seized'] and 'slots' not in self.off: add('Manhattan', 'rackets: slot machines', pv['slots'] * cover['Manhattan'])
        for f in FAM:
            if night_bought[f]:
                add(f, 'rackets: nightwork', -night_bought[f] * NIGHT_SI_PRICE * P ** 0.5)
                add('Staten Island', 'rackets: nightworkers sold', night_bought[f] * (NIGHT_SI_PRICE - NIGHT_SI_COST) * P ** 0.5)

        # ---- crews (dirty): §6.7's opportunities at the neighborhood's heat; a tiny residue of each job's heat stays
        car = interp(CAR_OWNERSHIP, y)
        self._crew_slope = {}
        crew_heat = {n: 0.0 for n in NB}
        opps = {'car_theft_family': 5 * car, 'collections': 5, 'big_collections': 2, 'racketeering': 1.5,
                'truck_hijack': 1.0, 'truck_hijack_g': .6, 'truck_hijack_e': .15, 'jewelry_heist': .15,
                'safecracking': .2, 'payroll_robbery': .1, 'card_game': 1.0, 'bookmaking': .5}
        if D['war'] <= y < D['war_end']:
            opps['ration_stamps'] = 4; opps['forge_stamps'] = 1; opps['car_theft_family'] *= 1.6
        chop = {f: any(k == 'chop' and s.mode == 'F' for n in NB for (g, k), s in self.shops[n].items() if g == f) for f in FAM}
        self._chop = chop
        for n in NB:
            t = self.citizens_n(n, y) / 100; H = self.H[n]
            present = self._present(n); tw = sum(present.values())
            for f, wt in present.items():
                tot = slope = heat = 0.0
                vol_car = opps['car_theft_family'] * t * wt / tw * cover[f] * self.eff_n(f, n) * self._jk(f, 'car_theft_family')
                for j, o in opps.items():
                    v = self.ev_at(j, H)
                    if j == 'car_theft_family' and not chop[f]: v *= 0.5
                    if v <= 0: continue
                    vol0 = o * t * wt / tw * cover[f] * self.eff_n(f, n)
                    vol = vol0 * self._jk(f, j)
                    tot += vol * v * self._jtake(j)
                    slope += vol * max(0.0, self.ev_at(j, H) - self.ev_at(j, H + 5)) / 5 * (0.5 if j == 'car_theft_family' and not chop[f] else 1.0)
                    heat += vol * JOBS.BYID[j]['heat'] * self._jheat(f, j)
                    self._jnote(f, n, j, vol0, vol, v)
                inc = tot * P ** 0.6
                add(f, 'crews: jobs', inc); add(f, '_n:' + n, inc); add(f, '_dock_trade', 0.3 * inc)
                add(f, '_car_half', vol_car * max(0.0, self.ev_at('car_theft_family', H)) * 0.5 * P ** 0.6)
                self._crew_slope[(f, n)] = slope * P ** 0.6
                crew_heat[n] += heat * pv['residue']
        add('Staten Island', 'crews: car chain', 9 * car * 45 * P ** 0.6 * cover['Staten Island'])
        self._car_half = {f: rec[f].get('_car_half', 0.0) for f in FAM}

        # ---- liquor
        city_cases = 0.0
        if y < D['repeal']:
            for n in NB:
                f = self.holder[n]
                cases = 1.1 * self.citizens_n(n, y); city_cases += cases
                outlets = sum(1 for (g, k) in self.shops[n] if g == f and k in ('bar', 'nightlife', 'restaurant'))
                own = min(1.0, 0.35 * outlets)
                take = cases * 0.55 * (own * 26 + (1 - own) * 14) * cover[f]
                add(f, 'liquor', take); add(f, '_n:' + n, take)
                add(f, '_dock_trade', cases * 0.55 * 10.0 * 0.5)
            add('Staten Island', 'crews: Jersey corridor', 0.3 * city_cases * 4.0)
        else:
            for f, F in self.f.items():
                if F.prod['distributor']:
                    add(f, 'liquor', F.prod['distributor'] * (80 * 4.0 * P - PRODUCTION['distributor']['upkeep'] * P ** 0.6))

        # ---- drugs, per neighborhood; dealing is the most visible crime there is
        drug_heat = {n: 0.0 for n in NB}
        for drug in ('weed', 'heroin', 'cocaine'):
            dem = interp(DRUG_DEMAND[drug], y)
            street = {'weed': 700, 'heroin': 1300, 'cocaine': 1500}[drug]
            cost_full = {'weed': .45, 'heroin': .42, 'cocaine': .45}[drug]
            outlet = {'weed': 'flower', 'heroin': 'pizza', 'cocaine': 'nightlife'}[drug]
            indep_w = {'weed': 1.5, 'heroin': 1.0, 'cocaine': interp({1931: 1.0, 1974: 1.0, 1985: 3.0, 1999: 3.0}, y)}[drug]
            imp_f = CASH_COWS[drug]['imported_by']
            if drug == 'cocaine' and 'cocaine' in self.off: imp_f = None
            for n in NB:
                b = BOROUGH_OF[n]
                pool = street * self.citizens_n(n, y) / 100 * dem * P ** 0.5
                present = self._present(n)
                weights = {}
                for f, F in self.f.items():
                    wgt = 0.0
                    if f in present and not ('no dealing at home' in F.values and b == f):
                        has = any(s.mode == 'F' and not s.closed for (g, k), s in self.shops[n].items() if g == f and k == outlet)
                        wgt = present[f] * (1 + has) * cover[f] * self.eff_n(f, n)
                    if b == 'Brooklyn' and f != 'Brooklyn' and 'no dealing at home' in self.f['Brooklyn'].values:
                        wgt += 0.2 * cover[f]
                    if wgt > 0: weights[f] = wgt
                tot = sum(weights.values()) + indep_w
                for f, wgt in weights.items():
                    sales = pool * wgt / tot
                    cs = cost_full * (IMPORT_SHARE if f == imp_f else 1.0)
                    add(f, 'drugs: ' + drug, sales * (1 - cs) * 0.6); add(f, '_n:' + n, sales * (1 - cs) * 0.6)
                    add(f, '_narcotics', sales)
                    drug_heat[n] += sales / 1000 * pv['drug_heat'] / P ** 0.5
                    if f != imp_f:
                        add(f, '_dock_trade', sales * cs)
                        if imp_f: add(imp_f, 'drugs: ' + drug + ' wholesale', sales * cs * (1 - IMPORT_SHARE) * 0.8)

        # ---- garbage (the first simulation's model, by neighborhoods held)
        g_total, carted = 0.0, {}
        for f, F in self.f.items():
            loads = sum(self.citizens(b, y) * interp(GARBAGE_PER_TRADE, y) / 10 * F.nbhd[b] for b in BOROUGHS) * P ** 0.3
            g_total += loads
            capr = min(1.0, 0.55 + 0.08 * F.prod['carting'] + (0.25 if f == 'Staten Island' else 0))
            carted[f] = loads * capr
        free = (g_total if y < D['ocean_dumping_ends'] else 0.0) + incinerator_capacity(y) + other_dumps(y)
        need0 = max(0.0, g_total - free)
        tot_c = max(1.0, sum(carted.values()))
        burn = {f: min(carted[f] / tot_c * need0, WTE_BURN * self.f[f].prod['wte']) for f in FAM}
        own_need = {f: carted[f] / tot_c * need0 - burn[f] for f in FAM}
        need = sum(own_need.values()); si_cap = si_landfill_capacity(y)
        dumped = min(need, si_cap); scarcity = need / max(1.0, si_cap)
        target_fee = DUMP_FEE_BASE * (1 + 0.8 * min(3.0, scarcity)) if y < D['fresh_kills'] else FRESH_KILLS_FEE * (max(1.0, need) / 250.0) ** 0.3
        if y >= D['carting_reform']: target_fee *= 0.4
        self.dump_fee += PRICE_SPEED * (target_fee - self.dump_fee)
        cartel = 1.8 if (pv['late_rackets'] and 1946 <= y < D['carting_reform']) else 1.0
        for f in FAM:
            margin = CARTING_MARGIN * (0.3 if y >= D['carting_reform'] else 1.0) * P ** 0.5 * cartel
            add(f, 'garbage: carting', carted[f] * margin)
            paid = own_need[f] / max(1.0, need) * dumped * self.dump_fee * (P ** 0.5 if y < D['fresh_kills'] else 1.0)
            if burn[f]:
                add(f, 'production: waste-to-energy', burn[f] * WTE_POWER * P ** 0.5 - self.f[f].prod['wte'] * PRODUCTION['wte']['upkeep'] * P ** 0.5)
            self.dump_paid[f] = paid
            if f != 'Staten Island':
                add(f, 'garbage: dumping fees', -paid); add('Staten Island', 'garbage: landfill', paid)
        self.garbage = dict(total=g_total, fee=self.dump_fee)

        # ---- resources (the first simulation's market)
        pop_tot = sum(self.citizens(b, y) * (5 if b != 'New Jersey' else 4) for b in BOROUGHS)
        cyc = interp(CONSTRUCTION_CYCLE, y); low, high, infra = class_mix(y)
        units = CITY_BUILD_PER_CITIZEN * pop_tot * cyc * P ** 0.5
        dem = {r: 0.0 for r in RESOURCES}
        for cls, sh in (('low', low), ('high', high), ('infra', infra)):
            for r, q in CLASS_LOADS[cls].items(): dem[r] += units * sh * q
        for F in self.f.values():
            for r, q in F.build_mats.items(): self.pending[r] += q
            F.build_mats = {}
        fam_build = {}
        for r in RESOURCES:
            fam_build[r] = self.pending[r] * BUILD_DRAW; self.pending[r] -= fam_build[r]; dem[r] += fam_build[r]
        dem['food'] += FOOD_PER_CITIZEN * pop_tot * P ** 0.4
        if D['war'] <= y < D['war_end']: dem['steel'] += WAR_STEEL; dem['wood'] += WAR_WOOD
        if self.trend is None: self.trend = dict(dem)
        for r in RESOURCES: self.trend[r] += (dem[r] - self.trend[r]) / 52
        share = self.import_shares(y)
        local_out = {r: 0.0 for r in RESOURCES}
        for F in self.f.values():
            for k, S in PRODUCTION.items():
                r = S['out'][0]
                if r in RESOURCES and not F.idle[k]: local_out[r] += F.prod[k] * S['out'][1]
        for r in RESOURCES:
            target = LOCAL[r] * (dem[r] / max(1.0, self.trend[r])) ** PRICE_ELASTICITY * self.scarcity(r, y)
            target *= max(0.7, 1 - 0.5 * local_out[r] / max(1.0, dem[r]))
            target = LOCAL[r] * min(PRICE_BOUNDS[1], max(PRICE_BOUNDS[0], target / LOCAL[r]))
            self.prices[r] += PRICE_SPEED * (target - self.prices[r])
            p = self.prices[r]; sold = share[r] * dem[r]; imp_f = self.importer[r]
            prem = 1 + (WOOD_CASH_PREMIUM - 1) * 0.4 if r == 'wood' else 1.0
            if imp_f in self.f: add(imp_f, 'imports: ' + r, (p * prem - IMPORT_SHARE * LOCAL[r]) * sold)
            for f, F in self.f.items():
                for k, S in PRODUCTION.items():
                    if S['out'][0] == r and F.prod[k]:
                        if F.idle[k]: add(f, 'production: ' + r, -0.3 * F.prod[k] * S['upkeep'] * P ** 0.5)
                        else: add(f, 'production: ' + r, F.prod[k] * (S['out'][1] * p - S['upkeep'] * P ** 0.5))

        # ---- city contracts; with late_rackets, the concrete club's cut on high-density building (item 10)
        mats = {'infra': sum(LOCAL[r] * q for r, q in CLASS_LOADS['infra'].items()),
                'low': sum(LOCAL[r] * q for r, q in CLASS_LOADS['low'].items()),
                'high': sum(LOCAL[r] * q for r, q in CLASS_LOADS['high'].items())}
        public = units * (infra * mats['infra'] + (low * mats['low'] * 0.5 if y >= 1946 else 0.0))
        pool = CONTRACT_MARGIN * public * interp(CONTRACT_ERA, y)
        if y >= self.next_meeting:
            self.chair = max(FAM, key=lambda f: self.last_power.get(f, 0.2) + (0.02 if f == self.chair else 0))
            self.next_meeting += 5
        wts = {}
        for f, F in self.f.items():
            hall = 2.0 if (f == 'Manhattan' and y < 1961.0) else 1.5 if f == 'Manhattan' else 1.0
            wts[f] = hall * (0.5 + 0.1 * sum(F.nbhd.values())) + (0.5 if f == self.chair else 0.0)
        club = 0.0
        if pv['late_rackets'] and 1946 <= y < D['commission_trial']:
            club = 0.10 * units * high * mats['high'] * (0.5 if y < 1970 else 1.0)
        for f in FAM:
            add(f, 'contracts: city', pool * wts[f] / sum(wts.values()))
            if club:
                hw = wts[f] * (1.6 if f == 'Manhattan' else 1.0)
                add(f, 'contracts: concrete club', club * hw / sum(wts[g] * (1.6 if g == 'Manhattan' else 1.0) for g in FAM))

        # ---- the waterfront, singletons, special interests and Port Newark
        for f, F in self.f.items():
            trade = rec[f].get('_dock_trade', 0.0)
            shift = interp({1931: 1.0, 1956: 1.0, 1975: 0.4, 1999: 0.35}, y)
            tax = trade * self.dock_rate(f, y) * shift
            if f != 'Staten Island':
                add(f, 'docks: tax paid', -tax); add('Staten Island', 'docks: waterfront tax', tax)
            ownd = 700 * PIERS[f] * (self.citizens(f, y) / 100) ** 0.5 * P ** 0.5
            if y >= D['wfc']: ownd *= 0.6
            if y > 1956:
                if f in ('Manhattan', 'Brooklyn'): ownd *= interp({1956: 1.0, 1975: 0.4, 1999: 0.35}, y)
                if f == 'Staten Island': ownd *= interp({1956: 1.0, 1975: 1.8, 1999: 1.9}, y)
            add(f, 'docks: own dock', ownd)
        sv = special_values(y)
        for f, F in self.f.items():
            t = (self.citizens(f, y) / 100) ** 0.5 * P ** 0.6
            sing = sum(SINGLETONS[k]['net'] for k in ('union', 'trucking', 'hotel', 'wholesale')) * t
            if f == 'Manhattan': sing += (SINGLETONS['dealership']['net'] + SINGLETONS['taxi']['net']) * t
            if f == 'Brooklyn': sing += SINGLETONS['bank']['net'] * t
            if y >= D['haas']: sing += 200 * t * (1.5 if f == 'Manhattan' else 1.0)
            add(f, 'singletons', sing)
            launder_cap[f] += 1800 * t * audit
            for name, val in sv[f].items():
                if f == 'Manhattan' and ((name == 'Wall Street' and 'wall_street' in self.off) or (name.startswith('Broadway') and 'broadway' in self.off)): continue
                add(f, 'special: ' + name, val * P ** 0.5)
        pn = max(FAM, key=lambda f: (self.f[f].soldiers + self.f[f].hired) * (1.25 if f == 'Staten Island' else 1.0))
        add(pn, 'special: Port Newark contract', (700 if y < D['containers'] else 1400) * P ** 0.5)

        # ---- housing on the families' plots: rent follows the land (§10.1)
        for n in NB:
            for p in self.plots[n]:
                if p['owner'] and p['bld']:
                    r_ = self.rent(p['bld'], n, y)
                    add(p['owner'], 'housing: rent', r_); add(p['owner'], '_n:' + n, r_)

        # ---- costs: guards, hired men, bribes by heat, City Hall, war
        for f, F in self.f.items():
            add(f, 'costs: guards', -GUARDS * WAGE_GUARD * P ** 0.8)
            add(f, 'costs: hired soldiers', -F.hired * interp(HIRED_WAGE, y) * P ** 0.8)
            br = 0.0
            for n in NB:
                if self.holder[n] == f: br += pv['bribe_base'] * (1 + self.H[n] / 100)
                elif f in self.hideout[n]: br += 0.5 * pv['bribe_base'] * (1 + self.H[n] / 100)
            add(f, 'costs: precinct bribes', -br * era_bribe_mult(y) * P ** 0.8)
            add(f, 'costs: City Hall and judges', -400 * era_bribe_mult(y) * P ** 0.8 * (1 + F.heat_city / 100))
            if self.at_war(f, y):
                gross = sum(v for k, v in rec[f].items() if k.startswith(('rackets', 'crews', 'shops: legal profit', 'drugs', 'liquor')) and '(' not in k)
                add(f, 'costs: war', -0.2 * max(0.0, gross))

        # ---- raids on fronts: odds rise with the cube of heat; task forces with city heat (§8.1)
        era_r = interp(ERA_RAID, y)
        for n in NB:
            H = self.H[n]
            p = min(pv['raid_cap'], pv['raid_base'] * (H / 30) ** 3 * era_r)
            for (f, k), s in self.shops[n].items():
                if s.closed: continue
                m = 1.0 if s.mode == 'F' else (0.0 if s.staple else pv['legal_raid'])
                if not m: continue
                F = self.f[f]
                if self.rng.random() < p * m * (1 + F.heat_city / 50):
                    s.closed = pv['raid_weeks']
                    add(f, 'costs: raids', -pv['raid_fine'] * P ** 0.8)
                    F.associates = max(10.0, F.associates - 1)
                    self.H[n] = min(100.0, H + pv['raid_heat'])
                    self.stats['raids'] += 1; rec[f]['raids'] = rec[f].get('raids', 0) + 1
                # licences: a hot city revokes nightlife and gun-shop licences
                if k in ('nightlife', 'gun') and s.mode == 'F' and F.heat_city > 40 and \
                        self.rng.random() < 0.002 * (F.heat_city - 40) / 10:
                    s.closed = 13; rec[f]['licences revoked'] = rec[f].get('licences revoked', 0) + 1

        # ---- standing heat: posture in, decay out
        heat_in = {}
        self._heat_parts = {}
        for n in NB:
            f = self.holder[n]; F = self.f[f]
            fr = 0.0
            for (g, k), s in self.shops[n].items():
                if s.mode == 'F' and not s.closed:
                    fr += pv['front_heat'] * (1 + STOREFRONTS[k]['heat']) * (1 - pv['value_bonus'] if self.f[g].values & {'no nightwork', 'no dealing at home'} else 1.0)
            inflow = (fr + crew_heat[n] + racket_n[n] / 1000 * pv['racket_heat'] + drug_heat[n] +
                      pv['uncovered_heat'] * (1 - cover[f]) + 0.01 * F.heat_city)
            if self.at_war(f, y): inflow += pv['war_heat']
            heat_in[n] = inflow
            self._heat_parts[n] = dict(fronts=fr, crews=crew_heat[n], rackets=racket_n[n] / 1000 * pv['racket_heat'],
                                       drugs=drug_heat[n], uncovered=pv['uncovered_heat'] * (1 - cover[f]), city=0.01 * F.heat_city)
            self.H[n] = min(100.0, max(0.0, self.H[n] * (1 - pv['decay']) + inflow))
        for f, F in self.f.items():
            F.heat_city = max(0.0, F.heat_city * 0.97 + self.city_heat_in(f, y) + 0.02 * rec[f].get('_narcotics', 0.0) / 1000 / P ** 0.5)

        # ---- money: costs paid in dirty cash first; the men take four fifths pro rata; laundering on demand
        for f, F in self.f.items():
            r = rec[f]
            clean_in = sum(v for k, v in r.items() if k.startswith(('shops: legal profit', 'singletons', 'special', 'production', 'imports', 'housing', 'contracts')) and '(' not in k)
            if y >= D['repeal']: clean_in += r.get('liquor', 0.0)
            dirty_in = sum(v for k, v in r.items() if k.startswith(('rackets', 'crews', 'drugs', 'garbage', 'docks: own', 'docks: waterfront')))
            if y < D['repeal']: dirty_in += r.get('liquor', 0.0)
            costs = sum(v for k, v in r.items() if k.startswith(('costs', 'docks: tax paid')))
            dn = dirty_in + costs
            cn = clean_in + min(0.0, dn); dn = max(0.0, dn)
            # demand: the men's clean needs, then the treasury's dirty inflow and a twentieth of its stock
            mt = self._mt(f); k2 = self._k02(f)          # the men's share and the treasury's (four fifths and 0.2)
            men_need = pv['men_clean_need'] * mt * dn
            tre_want = (1 - mt) * dn + 0.05 * F.dirty
            chans = self.launder_channels2(f, F, y, launder_cap[f], r.get('housing: rent', 0.0), audit)
            cheap = [c for c in chans if c[0] != 'money man']
            mm_fee = next((c[2] for c in chans if c[0] == 'money man'), None)
            fee_men = fee_tre = 0.0
            room = [[ch, capc, rate] for ch, capc, rate in cheap]
            def wash(amount):
                fee = done = 0.0
                for c in room:
                    a = min(amount - done, c[1])
                    if a <= 0: continue
                    c[1] -= a; done += a; fee += a * c[2]
                    r['laundering: ' + c[0]] = r.get('laundering: ' + c[0], 0.0) + a
                return done, fee
            done_m, fee_men = wash(men_need)
            men_mm = 0.0
            if men_need - done_m > 0 and mm_fee is not None:
                men_mm = men_need - done_m; fee_men += men_mm * mm_fee
            # the treasury uses what cheap capacity is left
            wash_cheap, fee_tre = wash(min(tre_want, F.dirty + (1 - mt) * dn))
            # beyond cheap capacity: the money man, for what the treasury needs clean to build
            short = max(0.0, self._clean_target(f, F, y) - F.clean - k2 * cn - (wash_cheap - fee_tre) - sum(e[0] * e[1] for e in F.mm))
            tre_mm = 0.0
            if mm_fee is not None and short > 0 and F.dirty + k2 * dn - wash_cheap > 0:
                tre_mm = min(short / (1 - mm_fee), F.dirty + k2 * dn - wash_cheap)
            hoard0 = max(0.0, F.dirty - pv['hoard_weeks'] * max(100.0, sum(F.dirty_in13) / max(1, len(F.dirty_in13))))
            if pv['mm_fix']:
                if mm_fee is not None and hoard0 > 0:
                    tre_mm += min(pv['hoard_wash'] * hoard0, max(0.0, F.dirty + k2 * dn - wash_cheap - tre_mm))
                if tre_mm > 0:
                    fee_tre += tre_mm * mm_fee
                    F.mm.append([80 / 7, tre_mm * (1 - mm_fee) / (80 / 7)])
            elif mm_fee is not None and hoard0 > 0:
                tre_mm += min(pv['hoard_wash'] * hoard0, max(0.0, F.dirty + k2 * dn - wash_cheap - tre_mm))
                fee_tre += tre_mm * mm_fee
                F.mm.append([80 / 7, tre_mm * (1 - mm_fee) / (80 / 7)])
            r['laundering: money man'] = men_mm + tre_mm
            r['laundering: cheap capacity'] = sum(c[1] for c in cheap)
            r['laundering: demand'] = men_need + (1 - mt) * dn
            r['laundering: fees'] = -(fee_men + fee_tre)
            net = clean_in + dirty_in + costs - fee_men - fee_tre
            r['income: clean'] = clean_in; r['income: dirty'] = dirty_in; r['costs: total'] = costs; r['net'] = net
            # the treasury's fifth, pro rata, then its washing
            F.dirty += (1 - mt) * dn - wash_cheap - tre_mm
            F.clean += (1 - mt) * cn + wash_cheap - (fee_tre - tre_mm * (mm_fee or 0))
            if net < 0: F.clean += mt * net          # the men don't share a loss
            self._men_week(f, r, mt, cn, dn, net, fee_men, done_m + men_mm)
            payout = 0.0
            for e in F.mm:
                payout += e[1]; e[0] -= 1
            F.mm = [e for e in F.mm if e[0] > 0]
            F.clean += payout
            if F.dirty < 0: F.clean += F.dirty; F.dirty = 0.0
            F.dirty_in13 = (F.dirty_in13 + [(1 - mt) * dn])[-13:]
            hoard = max(0.0, F.dirty - pv['hoard_weeks'] * max(100.0, sum(F.dirty_in13) / len(F.dirty_in13)))
            r['dirty hoard'] = hoard
            F.heat_fed = F.heat_fed * 0.985 + 0.00005 * r.get('_narcotics', 0.0) / P + 0.0001 * (men_mm + tre_mm) / P \
                + pv['hoard_heat'] * hoard / P + self.federal_baseline(y) + (0.25 if self.at_war(f, y) else 0.0)
            if y >= D['rico']: F.heat_fed += 0.000004 * dirty_in / P
            if y >= D['mlca']: F.heat_fed += 0.000004 * (wash_cheap + tre_mm + men_need) / P
            if self.pv['manhattan'] and f == 'Manhattan' and D['valachi'] <= y < D['valachi'] + 1 and 'valachi' not in self.off: F.heat_fed += 0.3
            r['heat: federal'] = F.heat_fed; r['heat: city'] = F.heat_city
            F.inc13 = (F.inc13 + [net])[-13:]

        # ---- power and the coalition (§11.3, §11.4), federal cases
        avg = {f: sum(self.f[f].inc13) / len(self.f[f].inc13) for f in FAM}
        tot = sum(max(1.0, v) for v in avg.values())
        men = {f: self.f[f].soldiers + self.f[f].hired + 0.4 * self.f[f].associates for f in FAM}
        mtot = sum(men.values())
        for f, F in self.f.items():
            held = sum(1 for n in NB if self.holder[n] == f)
            share = 0.6 * max(1.0, avg[f]) / tot + 0.2 * men[f] / mtot + 0.2 * held / 25
            rec[f]['power share'] = share; self.last_power[f] = share
            ph = self.power_hist.setdefault(f, []); ph.append(share)
            if len(ph) > 520: del ph[0]
            self.over_third[f] = self.over_third[f] + 1 if share > 1 / 3 else 0
            F.coalition = self.coalition_on and self.over_third[f] >= 13
            F.heat_fed += 0.05 * max(0.0, share - 0.2) * 10 * (1.5 if F.coalition else 1.0) * self._fed_size(f)
            rec[f]['coalition'] = 1.0 if F.coalition else 0.0
        for f, F in self.f.items():
            if self.rng.random() < max(0.0, (F.heat_fed - 40) / 4000):
                F.clean -= 15000 * P; F.soldiers = max(10.0, F.soldiers - 3); F.heat_fed *= 0.7
                if y >= D['rico']: F.fed_hit = 26          # RICO reaches the leadership: control falls for half a year
                rec[f]['federal case'] = 1.0; self.log.append((round(y, 2), f, 'federal case'))

        # ---- the squeeze (§10.4): out-earn the holder in his own neighborhood for 13 weeks with more businesses
        for n in NB:
            inc = {f: rec[f].get('_n:' + n, 0.0) for f in FAM}
            self.inc_n[n] = inc
            h = self.holder[n]
            for g in list(self.hideout[n]):
                if g == h: continue
                cg = sum(1 for (f, k) in self.shops[n] if f == g); ch = sum(1 for (f, k) in self.shops[n] if f == h)
                if cg > ch and inc[g] > inc[h]:
                    self.squeeze[n][g] = self.squeeze[n].get(g, 0) + 1
                else:
                    self.squeeze[n][g] = 0
                if self.squeeze[n][g] >= pv['squeeze_weeks']:
                    self._takeover(n, g, h, y)
                    break

        self.recruit(y, rec)
        for f, F in self.f.items():
            self.invest(f, F, y, rec, P)
        q = (self.week + self.SPH) % 13
        for i, f in enumerate(FAM):
            if q == 2 * i + 1:
                self._review_modes(f, y, P, rec)
                if pv['expansion'] and y >= pv['expand_from']: self._expand(f, y, P, rec)
            if q == 2 * i + 2: self._defend(f, y, rec)
        for n in NB:
            fam_here = sum(1 for (f, k) in self.shops[n])
            for k in STOREFRONTS:
                have = sum(1 for (f, kk) in self.shops[n] if kk == k)
                growth = 0.002 * max(0.0, 1.0 - have)
                floor = STOREFRONTS[k]['indep'] / 3
                self.indep[n][k] = max(floor, self.indep[n][k] + growth - (0.002 if fam_here else 0.0))

        # ---- the record: heat, its price and the shop mix
        for f, F in self.f.items():
            r = rec[f]
            held = [n for n in NB if self.holder[n] == f]
            r['heat: precinct'] = sum(self.H[n] for n in held) / max(1, len(held))
            prices = [self.heat_price(f, n, y, P) for n in held]
            r['heat price: standing'] = sum(prices) / max(1, len(prices))
            fg = [pv['residue'] * self.heat_price(f, n, y, P) + pv['incident_life'] * self._crew_slope.get((f, n), 0.0) for n in held]
            r['heat price: a job'] = sum(fg) / max(1, len(fg))
            for part in ('fronts', 'crews', 'rackets', 'drugs', 'uncovered', 'city'):
                r['heat in: ' + part] = sum(self._heat_parts[n][part] for n in held) / max(1, len(held))
            r.update(y=y, cash=F.clean + F.dirty, clean=F.clean, dirty=F.dirty, soldiers=F.soldiers + F.hired,
                     associates=F.associates, neighborhoods=float(len(held)),
                     footholds=float(sum(1 for n in NB if f in self.hideout[n] and self.holder[n] != f)),
                     plots=float(sum(1 for n in NB for p in self.plots[n] if p['owner'] == f)),
                     plots_away=float(sum(1 for n in NB for p in self.plots[n] if p['owner'] == f and self.holder[n] != f)),
                     housing=float(sum(1 for n in NB for p in self.plots[n] if p['owner'] == f and p['bld'])),
                     shops=float(sum(1 for n in NB for (g, k) in self.shops[n] if g == f)))
        self.week += 1
        return dict(y=y, fam=rec, prices=dict(self.prices), H=dict(self.H), holder=dict(self.holder))

    # ====================================================================== rules and helpers (v2)
    def _mt(self, f):
        """The men's share of a week's net: v2's four fifths (a hook for v4's purses by rank)."""
        return MEN_TAKE

    def _k02(self, f):
        """The treasury's share where v2's laundering writes it as 0.2 (the same hook)."""
        return 0.2

    def _men_week(self, f, r, mt, cn, dn, net, fee_men, washed):
        """The men's share of v2's week, for a layer that keeps it (none in v2)."""
        return None

    def _present(self, n):
        h = self.holder[n]; p = {h: 1.0}
        for f in self.hideout[n]:
            if f != h: p[f] = 0.4
        return p

    def _clean_target(self, f, F, y):
        """Clean cash the treasury keeps ready to build: three months of costs and a storefront or plot."""
        return 13 * 2000 * pros(y) ** 0.8 + 6000 * pros(y) ** 0.8

    def launder_channels2(self, f, F, y, front_cap, rent, audit):
        t = (self.citizens(f, y) / 100) ** 0.5 * pros(y) ** 0.6
        bank_fee = 0.05 if y < D['bsa'] else (0.15 if y < D['mlca'] else 0.20)
        mlca = 0.05 if y >= D['mlca'] else 0.0
        bank = (2500 if f == 'Brooklyn' else 600) * t
        casino = 1500 * pros(y) ** 0.5
        if self.pv['line'] and y >= D['bsa']:
            bank = min(bank, 10000 / price_index(y)); casino = min(casino, 10000 / price_index(y))
        ch = [('bank', bank, bank_fee), ('fronts', front_cap, 0.10 + mlca)]
        ch.append(('singletons', 0.0, 0.08 + mlca))       # their capacity is counted in front_cap above
        if f == 'Bronx': ch.append(('casino', casino, 0.12 + mlca))
        if rent > 0: ch.append(('real estate', 1.5 * rent * audit, 0.10 + mlca))
        if y >= D['lansky_swiss']: ch.append(('money man', 1e12, 0.20 + mlca))
        return sorted(ch, key=lambda c: c[2])

    def _takeover(self, n, g, h, y):
        self.holder[n] = g
        self.hideout[n].discard(g)
        if any(f == h for (f, k) in self.shops[n]) or any(p['owner'] == h for p in self.plots[n]):
            self.hideout[n].add(h)                 # the old family keeps a foothold, and a grievance
        self.squeeze[n] = {}
        self.rel[g][h] -= 30; self.rel[h][g] -= 30
        self.stats['takeovers'] += 1
        self.log.append((round(y, 2), g, 'takes %s from %s by the squeeze' % (n, h)))
        self._nb_counts()

    def _defend(self, h, y, rec):
        """The holder's capos find and raid rival hideouts in their neighborhoods (§10.4, step 3)."""
        F = self.f[h]
        dens = lambda F_: (F_.soldiers + F_.hired + 0.3 * F_.associates) / max(1, sum(1 for n in NB if self.holder[n] == F_.name))
        for n in NB:
            if self.holder[n] != h: continue
            for g in list(self.hideout[n]):
                if g == h: continue
                cg = sum(1 for (f, k) in self.shops[n] if f == g); ch = sum(1 for (f, k) in self.shops[n] if f == h)
                threat = cg >= ch - 1 or self.rel[h][g] < 0
                if not threat or self.rng.random() > self.pv['hideout_find']: continue
                p = 0.5 * min(2.0, dens(F) / max(1e-6, dens(self.f[g])))
                self.H[n] = min(100.0, self.H[n] + 4)
                self.rel[h][g] -= 10; self.rel[g][h] -= 10
                if self.rng.random() < p:
                    self.hideout[n].discard(g); self.cooldown[(g, n)] = self.week + self.pv['hideout_cooldown']
                    for key in [key for key, s in self.shops[n].items() if key[0] == g and s.mode == 'F']:
                        del self.shops[n][key]
                        if self.staple.get((n, key[1])) == g: self.staple[(n, key[1])] = 'seller'
                    self.stats['hideout_raids'] += 1
                    rec[h]['hideout raids'] = rec[h].get('hideout raids', 0) + 1
                else:
                    F.soldiers = max(10.0, F.soldiers - 1)

    # ------------------------------------------------------------------ storefront values by mode
    def _shop_price(self, k, n, y, staple=False, seller=False):
        S = STOREFRONTS[k]
        loc = 0.75 + 0.25 * land_index(n, y) / interp(LAND, y)
        return S['price'] * pros(y) ** 0.8 * loc * (self.pv['staple_price'] if staple else (1.1 if seller else 1.0))

    def _mode_values(self, f, n, k, y, P, staple=False, existing=None):
        """A week's value of shop type k for family f in neighborhood n, run legal and run as a front, with heat,
        raids, men and laundering priced in (the AI's shadow prices)."""
        pv = self.pv; S = STOREFRONTS[k]; F = self.f[f]
        b = BOROUGH_OF[n]; nw, g, reg = self.groups(b, y); H = self.H[n]
        pool = S['pool'] * reg / 70 * P * self.shop_era(k, y) * self.pull[n]
        others = 0.8 * self.indep[n][k] + (0.8 * pv['staple_pull'] if self.staple.get((n, k)) in ('indep', 'seller') and not staple else 0.0)
        for (g_, kk), s in self.shops[n].items():
            if kk != k or g_ == f or s.closed: continue
            others += (1 - pv['front_trade_loss'][0] - pv['front_trade_loss'][1] * H) if s.mode == 'F' else \
                (1 + pv['goodwill'] * min(1.0, s.age / pv['goodwill_weeks'])) * (pv['staple_pull'] if s.staple else 1.0)
        if existing is not None and existing.mode == 'L':
            wL = 1 + pv['goodwill'] * min(1.0, existing.age / pv['goodwill_weeks'])
        else:
            wL = 1 + pv['goodwill'] * (1.0 if staple else 0.5)
        if staple: wL *= pv['staple_pull']
        wF = 1 - pv['front_trade_loss'][0] - pv['front_trade_loss'][1] * H
        eff = self.eff_n(f, n) * (1 + pv['value_bonus'] if F.values & {'no nightwork', 'no dealing at home'} else 1.0)
        inp, frac = S['input']
        m = 1 - frac * (self.buy_price(f, inp) / LOCAL[inp] if inp in RESOURCES else 1.0) - S['wage']
        tL = pool * wL / (others + wL) * eff; tF = pool * wF / (others + wF) * eff
        legal_L, legal_F = tL * m, tF * m
        # the front take: what its outlets add to the family's share of each racket here
        take = 0.0
        present = f in self._present(n)
        outl = self._outlets.get(n, {}).get(f) if present else None
        cov = self._cov_last.get(f, 0.8)
        if outl is not None:
            mine = dict(outl)
            if existing is not None and existing.mode == 'F' and not existing.closed:
                for r, w in S['rackets'].items(): mine[r] = mine.get(r, 0.0) - w
            for r, w in S['rackets'].items():
                R = RACKETS.get(r)
                if not R or R['pool'] <= 0 or r == 'nightwork': continue
                tot_o = sum(o.get(r, 0.0) for o in self._outlets[n].values()) - (outl.get(r, 0.0) - mine.get(r, 0.0))
                I = self.indep_operators(r, b, y)
                who = {'gamblers': g, 'regular': reg}[R['who']]
                o = mine.get(r, 0.0)
                d = (o + w) / (tot_o + w + I) - (o / (tot_o + I) if tot_o + I > 0 else 0.0)
                take += R['pool'] * who * self.racket_era(r, y) * d * cov * self.eff_n(f, n) * P ** 0.5
            if k == 'nightlife' and 'no nightwork' not in F.values:
                take += NIGHT_PER_FRONT * RACKETS['nightwork']['pool'] * (self.citizens_n(n, y) / 100) ** 0.5 * cov * P ** 0.5 \
                    - (NIGHT_PER_FRONT * 0.5 * NIGHT_SI_PRICE * P ** 0.5 if f != 'Staten Island' else 0.0)
        if k == 'chop':
            others_chop = sum(1 for n_ in NB for (g_, kk), s_ in self.shops[n_].items()
                              if g_ == f and kk == 'chop' and s_.mode == 'F' and s_ is not existing)
            if not others_chop: take += getattr(self, '_car_half', {}).get(f, 0.0)
        if k == 'gun': take += pv['gun_offbook'] * legal_F
        drug = {'flower': 'weed', 'pizza': 'heroin', 'nightlife': 'cocaine'}.get(k)
        dheat = 0.0
        if drug and present and not ('no dealing at home' in F.values and b == f):
            dem = interp(DRUG_DEMAND[drug], y)
            street = {'weed': 700, 'heroin': 1300, 'cocaine': 1500}[drug]
            dpool = street * self.citizens_n(n, y) / 100 * dem * P ** 0.5
            w0 = cov * self.eff_n(f, n); T = w0 + 1.5
            ds = dpool * (2 * w0 / (T + w0) - w0 / T)
            cs = {'weed': .45, 'heroin': .42, 'cocaine': .45}[drug] * (IMPORT_SHARE if CASH_COWS[drug]['imported_by'] == f else 1.0)
            take += ds * (1 - cs) * 0.6
            dheat = ds / 1000 * pv['drug_heat'] / P ** 0.5
        hF = pv['front_heat'] * (1 + S['heat']) * (1 - pv['value_bonus'] if F.values & {'no nightwork', 'no dealing at home'} else 1.0) + dheat
        price = self.heat_price(f, n, y, P)
        if self.holder[n] != f and f not in self.hideout[n]: price = 0.5 * price
        p_raid = min(pv['raid_cap'], pv['raid_base'] * (H / 30) ** 3 * interp(ERA_RAID, y)) * (1 + F.heat_city / 50)
        raid_F = p_raid * (pv['raid_weeks'] * (legal_F + take) + pv['raid_fine'] * P ** 0.8)
        raid_L = 0.0 if staple else pv['legal_raid'] * p_raid * (pv['raid_weeks'] * legal_L + pv['raid_fine'] * P ** 0.8)
        capL = tL * LAUNDER[S['launder']]; capF = capL * pv['front_launder'] * tF / max(1e-9, tL)
        lam, phi = F.lam_men, F.phi
        uL = pv['men_staple'] if staple else pv['men_legal']
        vL = legal_L - uL * lam + phi * capL - raid_L
        vF = legal_F + take - hF * price - pv['men_front'] * lam + phi * capF - raid_F
        return vL, vF, dict(legal_L=legal_L, legal_F=legal_F, take=take, heat=hF, heat_cost=hF * price, raid_F=raid_F,
                            men=(uL * lam, pv['men_front'] * lam), launder=(phi * capL, phi * capF))

    # ------------------------------------------------------------------ the AI: building and modes
    def invest(self, f, F, y, rec, P=None):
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
        budget = max(0.0, F.clean - 12 * max(500.0, -r.get('costs: total', 0))) * 0.3
        for k, S in PRODUCTION.items():
            res = S['out'][0]
            if res not in RESOURCES or not F.prod[k]: continue
            unit = S['upkeep'] * P ** 0.5 / S['out'][1]
            if not F.idle[k] and self.prices[res] < 0.97 * unit: F.idle[k] = 1
            elif F.idle[k] and self.prices[res] > 1.05 * unit: F.idle[k] = 0
            elif F.idle[k]:
                F.idle[k] += 1
                if F.idle[k] > 52:
                    F.prod[k] -= 1; F.idle[k] = 1 if F.prod[k] else 0; F.clean += 0.25 * S['price']
        if budget < 500: return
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
            if best and best[0] > 0.012 and best[4] <= budget:
                sc, n, k, mode, price, how = best
                if self.build(F, {} if how != 'build' else STOREFRONTS[k]['m'], price, rec, 'storefronts'):
                    s = Shop(k, mode, f, staple=(how == 'staple'))
                    if how == 'staple':
                        s.age = self.pv['goodwill_weeks']; self.staple[(n, k)] = f; self.stats['staples_bought'] += 1
                        if mode == 'F': s.age = 0
                    elif how == 'seller':
                        self.indep[n][k] = max(0.0, self.indep[n][k] - 0.2)
                    self.shops[n][(f, k)] = s
                    budget -= price
        if F.clubs < 6 and budget > 2500 and self.build(F, dict(wood=8, cement=5), 2350, rec, 'social clubs'):
            F.clubs += 1; budget -= 2350
        for k, res in (('timber_yard', 'wood'), ('cement_plant', 'cement'), ('steel_mill', 'steel'), ('farm', 'food')):
            S = PRODUCTION[k]
            if self.importer.get(res) == f: continue
            if k == 'timber_yard' and f not in ('Bronx', 'Staten Island', 'Queens'): continue
            unit = S['upkeep'] * P ** 0.5 / S['out'][1]
            self.premium_weeks[(f, k)] = self.premium_weeks.get((f, k), 0) + 1 if self.prices[res] > 1.15 * unit else 0
            weekly = S['out'][1] * (self.prices[res] - unit)
            if self.premium_weeks[(f, k)] >= 26 and weekly > 0 and S['price'] / weekly < 104 and S['price'] < budget \
                    and F.prod[k] < 4 and not F.idle[k]:
                if self.build(F, S['m'], S['price'], rec, 'production'):
                    F.prod[k] += 1; budget -= S['price']
        if F.prod['carting'] < (4 if f == 'Staten Island' else 2) and budget > PRODUCTION['carting']['price']:
            if self.build(F, PRODUCTION['carting']['m'], PRODUCTION['carting']['price'], rec, 'production'):
                F.prod['carting'] += 1; budget -= PRODUCTION['carting']['price']
        if y >= D['repeal'] and F.prod['distributor'] < 2 and budget > PRODUCTION['distributor']['price']:
            if self.build(F, PRODUCTION['distributor']['m'], PRODUCTION['distributor']['price'], rec, 'production'):
                F.prod['distributor'] += 1; budget -= PRODUCTION['distributor']['price']
        if y >= D['wte'] and f != 'Staten Island' and self.dump_paid[f] > 2500 and F.prod['wte'] < 2 \
                and F.clean > 1.3 * PRODUCTION['wte']['price']:
            if self.build(F, PRODUCTION['wte']['m'], PRODUCTION['wte']['price'], rec, 'production'):
                F.prod['wte'] += 1
        want = {'I': 2, 'II': 2, 'III': 3, 'IV': 4, 'V': 4, 'VI': 5}[act]
        if F.compound < want:
            T = COMPOUND_TIERS[['I', 'II', 'III', 'IV', 'V'][F.compound]]
            cost = T['price'] * 2.5
            if cost < F.clean * 0.5 and self.build(F, {k: q * 2.5 for k, q in T['m'].items()}, cost, rec, 'compound'):
                F.compound += 1

    def _review_modes(self, f, y, P, rec):
        """Each quarter the capos weigh every shop in both modes and switch when the other pays clearly more."""
        g = self.pv['switch_gain']
        for n in NB:
            for (f_, k), s in list(self.shops[n].items()):
                if f_ != f or s.closed: continue
                vL, vF, _ = self._mode_values(f, n, k, y, P, staple=s.staple, existing=s)
                if s.mode == 'F' and vL > vF * (1 + g) + 5:
                    s.mode = 'L'; s.age = 0 if not s.staple else s.age; self.stats['switches'] += 1
                elif s.mode == 'L' and vF > vL * (1 + g) + 5:
                    s.mode = 'F'; s.age = 0; self.stats['switches'] += 1

    # ------------------------------------------------------------------ plots, housing and footholds (§10.4)
    APPETITE = {'Queens': 1.0, 'Staten Island': 0.6, 'Manhattan': 0.5, 'Brooklyn': 0.35, 'Bronx': 0.2}
    DENSITY = {None: 0.0, 'rowhouses': 1.0, 'walkup': 1.5, 'tower': 2.5}
    RANK = {None: 0, 'rowhouses': 1, 'walkup': 2, 'tower': 3}

    def weakness(self, h):
        """§11.6: expand into whichever family is weakest in the current era. The AI reads it from the holder's power
        share now against its own last ten years: a falling family draws buyers, a rising one deters them."""
        ph = self.power_hist.get(h)
        if not ph or len(ph) < 104: return 1.0
        trail = sum(ph) / len(ph); now = sum(ph[-26:]) / 26
        return min(2.5, max(0.4, (trail / max(1e-6, now)) ** 6))

    def blocked(self, f, n, y):
        """A neighborhood f has agreed to stay out of (a hook for later layers; v2 has no pacts)."""
        return False

    def _future_type(self, i):
        o = PLOT_OPENS[i]
        return 'rowhouses' if o < 1946 else ('walkup' if o < 1958 else 'tower')

    def _expand(self, f, y, P, rec):
        F = self.f[f]; pv = self.pv
        budget = max(0.0, F.clean - 26 * max(500.0, -rec[f].get('costs: total', 0))) * 0.5
        if budget < 2000: return
        # 1. build or raise housing on plots already held
        for n in NB:
            for i, p in enumerate(self.plots[n]):
                if p['owner'] != f: continue
                a = self.allowed(i, y, n)
                if not a or self.RANK[a] <= self.RANK[p['bld']]: continue
                cost = self.bld_price(a, y)
                gain = self.rent(a, n, y) - (self.rent(p['bld'], n, y) if p['bld'] else 0.0)
                if gain > 0 and cost / gain < 150 and cost <= budget:
                    if self.build(F, HOUSING[a]['m'], cost, rec, 'housing'):
                        p['bld'] = a; budget -= cost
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
            if price > budget * 0.6: continue
            F.clean -= price; budget -= price
            self.plots[n][i]['owner'] = f; self.stats['plots'] += 1; bought += 1
            rec[f]['invest: plots'] = rec[f].get('invest: plots', 0.0) + price
            a = self.allowed(i, y, n)
            if a:
                cost = self.bld_price(a, y)
                if cost <= budget and self.build(F, HOUSING[a]['m'], cost, rec, 'housing'):
                    self.plots[n][i]['bld'] = a; budget -= cost
        # 3. a hideout where it has housing in a rival's neighborhood (§10.4, steps 2-3)
        for n in NB:
            h = self.holder[n]
            if h == f or f in self.hideout[n] or self.cooldown.get((f, n), 0) > self.week or self.blocked(f, n, y): continue
            if not any(p['owner'] == f and p['bld'] for p in self.plots[n]): continue
            cost = FAMILY_BUILDINGS['hideout']['price'] * P ** 0.8
            if cost < budget and self.rng.random() < min(0.9, app * 0.5 * self.weakness(h)):
                if self.build(F, FAMILY_BUILDINGS['hideout']['m'], cost, rec, 'hideouts'):
                    self.hideout[n].add(f); budget -= cost
                    self.log.append((round(y, 2), f, 'opens a hideout in ' + n))

    def _force_entry(self, fy, f, n, y, rec):
        """An experiment: f enters n at year fy with a plot, its housing, a hideout and two storefronts."""
        F = self.f[f]; P = pros(y); cost = 0.0
        free = [i for i, p in enumerate(self.plots[n]) if p['owner'] is None and y >= (PLOT_OPENS[i] if i < len(PLOT_OPENS) else p['opens'])]
        got_plot = bool(free)
        if free:
            i = free[0]; pr = self.plot_price(n, y); cost += pr; self.plots[n][i]['owner'] = f
            a = self.allowed(i, y, n)
            if a: c = self.bld_price(a, y); cost += c; self.plots[n][i]['bld'] = a
        hc = FAMILY_BUILDINGS['hideout']['price'] * P ** 0.8; cost += hc
        self.hideout[n].add(f)
        self._cov_last = getattr(self, '_cov_last', {})
        opts = []
        for k in STOREFRONTS:
            if (f, k) in self.shops[n] or STOREFRONTS[k].get('licensed'): continue
            vL, vF, _ = self._mode_values(f, n, k, y, P)
            pr = self._shop_price(k, n, y)
            opts.append((max(vL, vF) / pr, k, 'L' if vL >= vF else 'F', pr))
        for sc, k, mode, pr in sorted(opts, reverse=True)[:2]:
            self.shops[n][(f, k)] = Shop(k, mode, f); cost += pr
        F.clean -= cost
        self.forced_track[(fy, f, n)] = dict(cost=cost, y=y, income=0.0, pv=0.0, plot=got_plot, hideout_lost=None)

    def run(self, end=1999.99):
        out = []
        while yfrac(self.week) < end:
            row = self.step()
            for key, tr in self.forced_track.items():
                fy, f, n = key
                if tr['hideout_lost'] is None and f not in self.hideout[n] and self.holder[n] != f: tr['hideout_lost'] = round(row['y'], 2)
                inc = self.inc_n[n].get(f, 0.0)
                tr['income'] += inc
                tr['pv'] += inc / 1.05 ** (row['y'] - fy)
            out.append(row)
        return out
