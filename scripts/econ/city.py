"""The city at level 1, run by the five AI families week by week from 6 July 1931 to 1999.

Headless: no player. Money in 1931 dollars. Each borough's five neighborhoods are alike in
citizens and trade; what differs is who holds them and what stands in them. Streams are kept
apart so the report can show where each family's money comes from in each act.
"""
import sys, math, random
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ')
from data import (D, interp, trade_index, act_of, era_bribe_mult, FAMILIES, BOROUGHS, RESOURCES,
                  IMPORT_SHARE, WOOD_CASH_PREMIUM, CASH_COWS, DRUG_DEMAND, GAMBLING_DEMAND, BOOK_DEMAND,
                  GARBAGE_PER_TRADE, CAR_OWNERSHIP, CONSTRUCTION_CYCLE, HUBS, LOCAL_RECRUITS_PER_NBHD, yfrac)
from jobs import BYID, ev
from buildings import (STOREFRONTS, RACKETS, SINGLETONS, PRODUCTION, HOUSING, COMPOUND_TIERS, LAUNDER,
                       INDEP_OPS, CLUB_OUTLET)

FAM = FAMILIES
SHORT = {'Manhattan': 'MAN', 'Bronx': 'BRX', 'Queens': 'QNS', 'Brooklyn': 'BKN', 'Staten Island': 'SI'}
MIX = {b: (1, 2, 7) for b in BOROUGHS}          # nightworkers, gamblers, regular per 10 citizens (§7.3)
MIX['Bronx'] = (1, 4, 5)
MIX['Staten Island'] = (3, 2, 5)

# real spending per citizen, 1931 = 1 (design curve: the Depression's trough, the war, the boom)
PROSPERITY = {1931: 1.0, 1932: .88, 1933: .85, 1935: .93, 1937: 1.0, 1938: .95, 1940: 1.05, 1942: 1.2,
              1944: 1.35, 1946: 1.35, 1950: 1.45, 1955: 1.65, 1960: 1.8, 1965: 2.0, 1970: 2.2, 1975: 2.25,
              1980: 2.4, 1985: 2.6, 1990: 2.75, 1995: 2.85, 1999: 3.1}
def pros(y): return interp(PROSPERITY, y)

# ---------------------------------------------------------------- resource markets (§7.2, §7.7)
LOCAL = {r: RESOURCES[r]['local'] for r in RESOURCES}
IMPORTER = {'food': 'Brooklyn', 'wood': 'Bronx', 'steel': 'Manhattan', 'cement': 'Queens'}
PRICE_SPEED = 0.10        # each week a price closes a tenth of the gap to the price supply and demand set
PRICE_ELASTICITY = 1.0    # that price = the cost of making a load locally x (demand / supply)
PRICE_BOUNDS = (0.6, 2.5)
INDEP_SUPPLY = 0.35       # the independents' producers, as a share of each week's demand
CLASS_MIX = [  # (year, low, high, infrastructure): what the city builds
    (1931, .62, .28, .10), (1933.9, .55, .25, .20), (1934, .38, .22, .40), (1941.9, .38, .22, .40),
    (1942, .25, .15, .60), (1945.7, .25, .15, .60), (1946, .28, .27, .45), (1954, .24, .32, .44),
    (1964, .12, .48, .40), (1972, .10, .52, .38), (1999, .10, .55, .35)]
CLASS_LOADS = {'low': dict(wood=.62, cement=.38), 'high': dict(steel=.45, cement=.55),
               'infra': dict(cement=.72, steel=.28)}
CITY_BUILD_PER_CITIZEN = 0.20    # units of building a week per citizen at the cycle's peak
FOOD_PER_CITIZEN = 0.10          # loads a week for shops, kitchens and markets
WAR_STEEL = 120                  # loads a week the war takes, 1942-45
WAR_WOOD = 45                    # and wood for crates, barracks and decks
BUILD_DRAW = 0.06                # share of the families' unbuilt materials drawn each week (about 4 months on average)
CONTRACT_MARGIN = 0.20           # the contractors' profit on public building, as a share of its materials
CONTRACT_ERA = {1931: 1.0, 1933.99: 1.0, 1934: 0.4, 1945.99: 0.4, 1946: 1.2, 1950.67: 1.0, 1970.29: 1.0, 1970.3: 0.7,
                1974: 1.0, 1985.1: 1.0, 1985.15: 0.5, 1999: 0.5}   # Tammany, La Guardia, O'Dwyer, Knapp, the Commission Trial

def class_mix(y):
    for a, b in zip(CLASS_MIX, CLASS_MIX[1:]):
        if a[0] <= y <= b[0]:
            t = (y - a[0]) / (b[0] - a[0]) if b[0] > a[0] else 0
            return tuple(a[i] + (b[i] - a[i]) * t for i in (1, 2, 3))
    return CLASS_MIX[-1][1:]

# ---------------------------------------------------------------- garbage (§7.11)
CARTING_MARGIN = 5.0     # $ a load the carter keeps on commercial garbage
DUMP_FEE_BASE = 2.0      # $ a load to the landfill's holder, rising with scarcity
FRESH_KILLS_FEE = 16.0   # $ a load at Fresh Kills in 1948, rising with the volume
WTE_BURN, WTE_POWER = 120, 30.0   # loads a week a waste-to-energy plant burns; $ of power sold per load
def incinerator_capacity(y):   # loads a week the city burns: 21 plants at the 1937 peak, 9 closed in the war
    return interp({1931: 55, 1937: 85, 1941.9: 85, 1942: 50, 1946: 55, 1960: 50, 1975: 30, 1989: 8, 1990: 0, 1999: 0}, y)
def si_landfill_capacity(y):   # Staten Island's dumps, growing in steps; Fresh Kills from April 1948
    if y >= D['fresh_kills']: return 3000
    return interp({1931: 20, 1935.9: 20, 1936: 35, 1940.9: 35, 1941: 55, 1948: 55}, y)
def other_dumps(y):            # the other boroughs' own dumps (Corona's ash dumps among them), closing by the 1950s
    return interp({1931: 75, 1934.4: 75, 1934.6: 110, 1937: 115, 1938.5: 95, 1942: 95, 1946: 85, 1948.2: 75,
                   1948.4: 45, 1955: 20, 1965: 5, 1999: 0}, y)

# ---------------------------------------------------------------- special interests (§7.6): weekly bonus
def special_values(y):
    v = {b: {} for b in FAM}
    v['Manhattan']['Wall Street'] = interp({1931: 1600, 1933: 1300, 1937: 1500, 1945: 1900, 1956: 2600, 1966: 3000, 1974: 2600,
                                            1982: 2900, 1990: 3600, 1999: 4300}, y)
    v['Manhattan']['Fulton Fish Market'] = 800 if y < 1968.5 else 300
    if y >= D['broadway']: v['Manhattan']['Broadway and Times Square'] = 1200
    v['Bronx']['Bronx Zoo'] = interp({1931: 1000, 1950: 1100, 1970: 1200, 1999: 1300}, y)
    v['Bronx']['The casino'] = interp({1931: 1500, 1946: 1600, 1957: 1900, 1970: 2000, 1978.3: 2000, 1978.5: 1700, 1999: 1700}, y)
    v['Queens']['The airport'] = (250 if y < D['lga_opens'] else 1600) + (700 if y >= D['idlewild'] else 0) + \
        (interp({1940: 0, 1960: 250, 1975: 600, 1999: 800}, y) if y >= 1940 else 0)
    v['Queens']['Aqueduct'] = 2200 if y < D['lga_opens'] else (1200 if y < D['otb'] else 900)
    if D['fair1'] - 1.0 <= y < D['fair1']: v['Queens']["World's Fair"] = 900
    if D['fair1'] <= y < D['fair1_end']: v['Queens']["World's Fair"] = 2000
    if D['fair2'] - 1.0 <= y < D['fair2_end']: v['Queens']["World's Fair"] = 900
    v['Brooklyn']['Atlantic Avenue'] = interp({1931: 2500, 1941.9: 2500, 1942: 2000, 1945.7: 2000, 1946: 2600, 1956: 2700, 1970: 2400, 1999: 2300}, y)
    if D['war'] <= y < D['war_end']: v['Brooklyn']['Navy Yard'] = 900
    v['Staten Island']['The Ferry'] = interp({1931: 2500, 1964.8: 2500, 1965: 1000, 1999: 1000}, y)
    if y >= D['fresh_kills']: v['Staten Island']['Fresh Kills (capacity)'] = 700
    if y >= 1965: v['Staten Island']['The Verrazzano link'] = 900
    return v

# ---------------------------------------------------------------- the families on the first day
START_MEN = {'Manhattan': (56, 110), 'Bronx': (34, 85), 'Queens': (44, 80), 'Brooklyn': (48, 95), 'Staten Island': (46, 85)}
START_SHOPS = {   # storefront types each family holds in its own neighborhoods on the first day (count of 5)
    'Manhattan': dict(bar=5, nightlife=2, candy=3, restaurant=2, chop=1),
    'Bronx': dict(candy=4, barber=4, bar=2, restaurant=2, furniture=1),
    'Queens': dict(bar=3, restaurant=1, butcher=1, grocery=1),
    'Brooklyn': dict(grocery=3, butcher=2, barber=2, nightlife=1, restaurant=1, pizza=1),
    'Staten Island': dict(bar=2, nightlife=1, restaurant=1, chop=1),
}
START_VALUES = {'Brooklyn': {'no dealing at home'}}
COVER = dict(associate=1.2, soldier=3.0, capo=10.0, underboss=10.0, shop=1.0, union=5.0, club_bonus=0.33)
MEN_TAKE = 0.80           # share of a week's net paid out to the men (their earnings and lifestyles)
WAGE_GUARD = 22.0         # $ a week for a man on standing duty
GUARDS = 12
HIRED_WAGE = {1931: 30, 1936.9: 30, 1937: 20, 1938: 26, 1940.9: 26, 1941: 45, 1945.6: 45, 1946: 32, 1999: 32}   # by supply (§5.6)
NIGHT_PER_FRONT = 15
MANHATTAN_DAYTIME = {1931: 1.15, 1946: 1.2, 1958: 1.35, 1971: 1.45, 1999: 1.5}   # its commuters' trade (design curve)
PIERS = {'Manhattan': 1.5, 'Bronx': 0.5, 'Queens': 0.5, 'Brooklyn': 3.0, 'Staten Island': 1.0}   # working piers held
NIGHT_SI_PRICE, NIGHT_SI_COST = 9.0, 9.0 * IMPORT_SHARE   # a nightworker-week bought from Staten Island
AWAY_EFFICIENCY = 0.8     # a neighborhood outside the home borough, run by an acting underboss

class Family:
    def __init__(self, name):
        self.name = name
        s, a = START_MEN[name]
        self.soldiers, self.associates, self.hired = float(s), float(a), 0.0
        self.nbhd = {b: 0 for b in BOROUGHS}; self.nbhd[name] = 5
        self.shops = {b: {k: 0 for k in STOREFRONTS} for b in BOROUGHS}
        for k, n in START_SHOPS[name].items(): self.shops[name][k] = n
        self.prod = {k: 0 for k in PRODUCTION}
        self.idle = {k: 0 for k in PRODUCTION}
        self.housing = {k: 0 for k in HOUSING}
        self.compound = 2
        self.clubs = 4
        self.clean, self.dirty = 15000.0, 15000.0
        self.heat_fed, self.heat_local = 10.0, 25.0
        self.values = set(START_VALUES.get(name, set()))
        self.inc13 = []
        self.coalition = False
        self.build_mats = {}

class City:
    def __init__(self, seed=1, imports=None, coalition=True, expansion=True):
        self.rng = random.Random(seed)
        self.f = {n: Family(n) for n in FAM}
        self.prices = {r: LOCAL[r] for r in RESOURCES}
        self.dump_fee = DUMP_FEE_BASE
        self.indep = {b: {k: float(STOREFRONTS[k]['indep']) for k in STOREFRONTS} for b in BOROUGHS}
        self.staples = {b: {k: (0.5 if STOREFRONTS[k]['indep'] >= 2 else 0.25) for k in STOREFRONTS} for b in BOROUGHS}
        self.importer = dict(imports or IMPORTER)
        self.coalition_on, self.expansion_on = coalition, expansion
        self.rel = {a: {b: 0.0 for b in FAM} for a in FAM}
        for a, b in [('Manhattan', 'Bronx'), ('Queens', 'Brooklyn'), ('Manhattan', 'Staten Island')]:
            self.rel[a][b] = self.rel[b][a] = 40.0
        for a in ('Manhattan', 'Bronx'):
            for b in ('Queens', 'Brooklyn'):
                self.rel[a][b] = self.rel[b][a] = -20.0
        self.log, self.week, self.d0 = [], 0, None
        self.trend = None
        self.over_third = {n: 0 for n in FAM}
        self.premium_weeks = {}
        self.last_power = {}
        self.dump_paid = {n: 0.0 for n in FAM}
        self.pending = {r: 0.0 for r in RESOURCES}
        self.chair, self.next_meeting = 'Manhattan', 1936.7

    def citizens(self, b, y):
        return trade_index(b, y) * (interp(MANHATTAN_DAYTIME, y) if b == 'Manhattan' else 1.0)
    def groups(self, b, y):
        c = self.citizens(b, y); nw, g, r = MIX[b]
        return c * nw / 10, c * g / 10, c * r / 10
    def eff(self, n, b): return 1.0 if b == n else AWAY_EFFICIENCY

    # ====================================================================== one week
    def step(self):
        y = yfrac(self.week)
        P = pros(y)
        rec = {n: {} for n in FAM}
        def add(n, k, v): rec[n][k] = rec[n].get(k, 0.0) + v

        # ---- coverage (§7.3): the share of a family's citizens its men and buildings control
        cover = {}
        for n, F in self.f.items():
            cit = sum(F.nbhd[b] * self.citizens(b, y) for b in BOROUGHS)
            men = (F.associates * COVER['associate'] + (F.soldiers + F.hired) * COVER['soldier'] +
                   6 * COVER['capo'] + 4 * COVER['underboss']) * (1 + COVER['club_bonus'] * min(1.0, F.clubs / 6))
            built = sum(sum(F.shops[b].values()) for b in BOROUGHS) * COVER['shop'] + sum(F.nbhd.values()) * COVER['union']
            cover[n] = min(1.0, (men + built) / max(1.0, cit))
            rec[n]['coverage'] = cover[n]; rec[n]['citizens held'] = cit

        # ---- storefronts: legal revenue and profit (clean), laundering capacity
        launder_cap = {n: 0.0 for n in FAM}
        food_use = 0.0
        for b in BOROUGHS:
            c = self.citizens(b, y); nw, g, reg = self.groups(b, y)
            for k, S in STOREFRONTS.items():
                pool = S['pool'] * reg / 70 * P * self.shop_era(k, y)
                tot_family = sum(self.f[n].shops[b][k] for n in FAM)
                inp, frac = S['input']
                for n, F in self.f.items():
                    x = F.shops[b][k]
                    if not x: continue
                    share = 1.0 / (1.0 + 0.8 * self.indep[b][k] + max(0.0, (tot_family - x) / 5))
                    rev = x * pool * share * self.eff(n, b)
                    cost_in = rev * frac * (self.buy_price(n, inp) / LOCAL[inp] if inp in RESOURCES else 1.0)
                    if inp == 'food': food_use += rev * frac / LOCAL['food']
                    if (inp in RESOURCES and self.importer.get(inp) != n) or inp in ('alcohol', 'jewelry', 'guns', 'cars'):
                        add(n, '_dock_trade', cost_in * 0.5)
                    staff = rev * S['wage']
                    add(n, 'shops: legal profit', rev - cost_in - staff)
                    add(n, 'shops: revenue', rev)
                    launder_cap[n] += rev * LAUNDER[S['launder']]

        # ---- rackets (dirty): numbers, books, card games, loansharking, fencing, nightwork, protection
        night_bought = {n: 0.0 for n in FAM}
        for n, F in self.f.items():
            for b in BOROUGHS:
                per = F.nbhd[b]
                if not per: continue
                nw, g, reg = self.groups(b, y)
                for r, R in RACKETS.items():
                    if R['pool'] <= 0: continue
                    outlets = sum(F.shops[b][k] * STOREFRONTS[k]['rackets'].get(r, 0) for k in STOREFRONTS) / per
                    if r == 'numbers': outlets += 1.0                    # the numbers bank
                    outlets += CLUB_OUTLET.get(r, 0) * min(1.0, F.clubs / 6)
                    if outlets <= 0: continue
                    share = outlets / (outlets + self.indep_operators(r, b, y))
                    if r == 'nightwork':
                        if 'no nightwork' in F.values: continue
                        fronts = F.shops[b]['nightlife'] / per
                        need = fronts * NIGHT_PER_FRONT
                        local = nw * share
                        bought = max(0.0, need - local) if n != 'Staten Island' else 0.0
                        staffed = min(need, local + bought) if n != 'Staten Island' else need
                        take = per * staffed * R['pool'] * (self.citizens(b, y) / 100) ** 0.5
                        night_bought[n] += per * bought
                        add(n, 'rackets: nightwork', take * cover[n] * self.eff(n, b) * P ** 0.5)
                        continue
                    who = {'gamblers': g, 'regular': reg}[R['who']]
                    take = per * R['pool'] * who * share * self.racket_era(r, y)
                    add(n, 'rackets: ' + r, take * cover[n] * self.eff(n, b) * P ** 0.5)
                payers = sum(self.indep[b][k] for k in STOREFRONTS) / 3
                add(n, 'rackets: protection', per * payers * 12.0 * (self.citizens(b, y) / 100) ** 0.5 * P * cover[n] * self.eff(n, b))
            if n == 'Manhattan' and y >= D['luciano_jailed']: F.values.add('no nightwork')
            if n == 'Manhattan' and y < D['slots_seized']:
                add(n, 'rackets: slot machines', 1200 * cover[n])
        # nightworkers bought from Staten Island (its cash cow, §7.2)
        for n in FAM:
            if night_bought[n]:
                add(n, 'rackets: nightwork', -night_bought[n] * NIGHT_SI_PRICE * P ** 0.5)
                add('Staten Island', 'rackets: nightworkers sold', night_bought[n] * (NIGHT_SI_PRICE - NIGHT_SI_COST) * P ** 0.5)
                add(n, '_dock_trade', 0)

        # ---- crews (dirty): orders and contracts, bounded by each neighborhood's opportunities
        car = interp(CAR_OWNERSHIP, y)
        evs = {}
        for n, F in self.f.items():
            total = 0.0
            for b in BOROUGHS:
                if not F.nbhd[b]: continue
                t = self.citizens(b, y) / 100
                opps = {'car_theft_family': 5 * car, 'collections': 5, 'big_collections': 2, 'racketeering': 1.5,
                        'truck_hijack': 1.0, 'truck_hijack_g': .6, 'truck_hijack_e': .15, 'jewelry_heist': .15,
                        'safecracking': .2, 'payroll_robbery': .1, 'card_game': 1.0, 'bookmaking': .5}
                if D['war'] <= y < D['war_end']:
                    opps['ration_stamps'] = 4; opps['forge_stamps'] = 1; opps['car_theft_family'] *= 1.6
                for j, o in opps.items():
                    if j not in evs:
                        J = BYID[j]; evs[j] = ev(J, crew='typical', scouted=J['target'])['net']
                    val = evs[j]
                    if j == 'car_theft_family' and not F.shops[b]['chop']: val *= 0.5
                    total += F.nbhd[b] * o * t * max(0.0, val) * self.eff(n, b)
            add(n, 'crews: jobs', total * cover[n] * P ** 0.6)
            add(n, '_dock_trade', 0.3 * total * cover[n] * P ** 0.6)       # hijacked goods sold on through the docks
        # Staten Island's route: the car chain over the Jersey bridges, and until Repeal the corridor from rum row
        add('Staten Island', 'crews: car chain', 9 * car * 45 * P ** 0.6 * cover['Staten Island'])

        # ---- liquor (to Repeal: dirty, the money engine of Act I; after it, licensed distributors: clean)
        city_cases = 0.0
        if y < D['repeal']:
            for n, F in self.f.items():
                for b in BOROUGHS:
                    if not F.nbhd[b]: continue
                    cases = 1.1 * self.citizens(b, y) * F.nbhd[b]
                    city_cases += cases
                    outlets = (F.shops[b]['bar'] + F.shops[b]['nightlife'] + F.shops[b]['restaurant']) / F.nbhd[b]
                    own = min(1.0, 0.35 * outlets)
                    margin = own * 26 + (1 - own) * 14
                    add(n, 'liquor', cases * 0.55 * margin * cover[n])
                    add(n, '_dock_trade', cases * 0.55 * 10.0 * 0.5)          # rum-row cases landed at the docks
            add('Staten Island', 'crews: Jersey corridor', 0.3 * city_cases * 4.0)
        else:
            for n, F in self.f.items():
                if F.prod['distributor']:
                    add(n, 'liquor', F.prod['distributor'] * (80 * 4.0 * P - PRODUCTION['distributor']['upkeep'] * P ** 0.6))

        # ---- drugs (dirty): weed, heroin, cocaine by era; the importer pays 60% of the others' price
        for drug in ('weed', 'heroin', 'cocaine'):
            dem = interp(DRUG_DEMAND[drug], y)
            street = {'weed': 700, 'heroin': 1300, 'cocaine': 1500}[drug]
            cost_full = {'weed': .45, 'heroin': .42, 'cocaine': .45}[drug]
            outlet = {'weed': 'flower', 'heroin': 'pizza', 'cocaine': 'nightlife'}[drug]
            indep_w = {'weed': 1.5, 'heroin': 1.0, 'cocaine': interp({1931: 1.0, 1974: 1.0, 1985: 3.0, 1999: 3.0}, y)}[drug]
            imp_f = CASH_COWS[drug]['imported_by']
            for b in BOROUGHS:
                pool = street * self.citizens(b, y) / 100 * 5 * dem * P ** 0.5
                weights = {}
                for n, F in self.f.items():
                    wgt = 0.0
                    if F.nbhd[b] and not ('no dealing at home' in F.values and b == n):
                        wgt = (F.nbhd[b] / 5) * (1 + F.shops[b][outlet] / 5) * cover[n] * self.eff(n, b)
                    if b == 'Brooklyn' and n != 'Brooklyn' and 'no dealing at home' in self.f['Brooklyn'].values:
                        wgt += 0.2 * cover[n]
                    if wgt > 0: weights[n] = wgt
                tot = sum(weights.values()) + indep_w
                for n, wgt in weights.items():
                    sales = pool * wgt / tot
                    cs = cost_full * (IMPORT_SHARE if n == imp_f else 1.0)
                    add(n, 'drugs: ' + drug, sales * (1 - cs) * 0.6)
                    add(n, '_narcotics', sales)
                    if n != imp_f:
                        add(n, '_dock_trade', sales * cs)
                        add(imp_f, 'drugs: ' + drug + ' wholesale', sales * cs * (1 - IMPORT_SHARE) * 0.8)

        # ---- garbage: carting, and dumping fees to Staten Island's landfill
        g_total, carted = 0.0, {}
        for n, F in self.f.items():
            loads = sum(self.citizens(b, y) * interp(GARBAGE_PER_TRADE, y) / 10 * F.nbhd[b] for b in BOROUGHS) * P ** 0.3
            g_total += loads
            capr = min(1.0, 0.55 + 0.08 * F.prod['carting'] + (0.25 if n == 'Staten Island' else 0))
            carted[n] = loads * capr
        free = (g_total if y < D['ocean_dumping_ends'] else 0.0) + incinerator_capacity(y) + other_dumps(y)
        need0 = max(0.0, g_total - free)
        tot_c = max(1.0, sum(carted.values()))
        burn = {n: min(carted[n] / tot_c * need0, WTE_BURN * self.f[n].prod['wte']) for n in FAM}
        own_need = {n: carted[n] / tot_c * need0 - burn[n] for n in FAM}
        need = sum(own_need.values())
        si_cap = si_landfill_capacity(y)
        dumped = min(need, si_cap)
        scarcity = need / max(1.0, si_cap)
        if y < D['fresh_kills']:
            target_fee = DUMP_FEE_BASE * (1 + 0.8 * min(3.0, scarcity))
        else:
            target_fee = FRESH_KILLS_FEE * (max(1.0, need) / 250.0) ** 0.3
        if y >= D['carting_reform']: target_fee *= 0.4
        self.dump_fee += PRICE_SPEED * (target_fee - self.dump_fee)
        for n in FAM:
            margin = CARTING_MARGIN * (0.3 if y >= D['carting_reform'] else 1.0) * P ** 0.5
            add(n, 'garbage: carting', carted[n] * margin)
            paid = own_need[n] / max(1.0, need) * dumped * self.dump_fee * (P ** 0.5 if y < D['fresh_kills'] else 1.0)
            if burn[n]:
                add(n, 'production: waste-to-energy', burn[n] * WTE_POWER * P ** 0.5 - self.f[n].prod['wte'] * PRODUCTION['wte']['upkeep'] * P ** 0.5)
            self.dump_paid[n] = paid
            if n != 'Staten Island':
                add(n, 'garbage: dumping fees', -paid)
                add('Staten Island', 'garbage: landfill', paid)
            else:
                add(n, 'garbage: landfill', 0.0)
        self.garbage = dict(total=g_total, need_landfill=need, dumped=dumped, fee=self.dump_fee, si_cap=si_cap,
                            uncollected=max(0.0, need - si_cap))

        # ---- resources: demand, imports, local production, prices; the importer's margin (clean)
        pop_tot = sum(self.citizens(b, y) * (5 if b != 'New Jersey' else 4) for b in BOROUGHS)
        cyc = interp(CONSTRUCTION_CYCLE, y)
        low, high, infra = class_mix(y)
        units = CITY_BUILD_PER_CITIZEN * pop_tot * cyc * P ** 0.5
        dem = {r: 0.0 for r in RESOURCES}
        for cls, sh in (('low', low), ('high', high), ('infra', infra)):
            for r, q in CLASS_LOADS[cls].items(): dem[r] += units * sh * q
        fam_build = {r: 0.0 for r in RESOURCES}
        for n, F in self.f.items():                     # a build draws its materials over its building time
            for r, q in F.build_mats.items(): self.pending[r] += q
            F.build_mats = {}
        for r in RESOURCES:
            fam_build[r] = self.pending[r] * BUILD_DRAW; self.pending[r] -= fam_build[r]
        for r in RESOURCES: dem[r] += fam_build[r]
        dem['food'] += FOOD_PER_CITIZEN * pop_tot * P ** 0.4
        if D['war'] <= y < D['war_end']: dem['steel'] += WAR_STEEL; dem['wood'] += WAR_WOOD
        if self.d0 is None: self.d0 = dict(dem)
        if self.trend is None: self.trend = dict(dem)
        for r in RESOURCES: self.trend[r] += (dem[r] - self.trend[r]) / 52
        share = self.import_shares(y)
        local_out = {r: 0.0 for r in RESOURCES}
        for n, F in self.f.items():
            for k, S in PRODUCTION.items():
                r = S['out'][0]
                if r in RESOURCES and not F.idle[k]: local_out[r] += F.prod[k] * S['out'][1]
        self.market = {}
        for r in RESOURCES:
            target = LOCAL[r] * (dem[r] / max(1.0, self.trend[r])) ** PRICE_ELASTICITY * self.scarcity(r, y)
            target *= max(0.7, 1 - 0.5 * local_out[r] / max(1.0, dem[r]))          # families' own output eases it
            target = LOCAL[r] * min(PRICE_BOUNDS[1], max(PRICE_BOUNDS[0], target / LOCAL[r]))
            self.prices[r] += PRICE_SPEED * (target - self.prices[r])
            p = self.prices[r]
            sold = share[r] * dem[r]
            imp_f = self.importer[r]
            prem = 1 + (WOOD_CASH_PREMIUM - 1) * 0.4 if r == 'wood' else 1.0      # 40% of wood is sold for cash
            if imp_f in self.f:
                add(imp_f, 'imports: ' + r, (p * prem - IMPORT_SHARE * LOCAL[r]) * sold)
            for n, F in self.f.items():
                for k, S in PRODUCTION.items():
                    if S['out'][0] == r and F.prod[k]:
                        if F.idle[k]: add(n, 'production: ' + r, -0.3 * F.prod[k] * S['upkeep'] * P ** 0.5)
                        else: add(n, 'production: ' + r, F.prod[k] * (S['out'][1] * p - S['upkeep'] * P ** 0.5))
            self.market[r] = dict(demand=dem[r], trend=self.trend[r], imports=sold, local=local_out[r], price=p,
                                  family_build=fam_build[r])

        # ---- city contracts (§10.1): public works and slum clearance, won on City Hall ties, the construction
        # company's size and, through the Commission, the chair's say in who bids (clean)
        mats = {'infra': sum(LOCAL[r] * q for r, q in CLASS_LOADS['infra'].items()),
                'low': sum(LOCAL[r] * q for r, q in CLASS_LOADS['low'].items())}
        public = units * (infra * mats['infra'] + (low * mats['low'] * 0.5 if y >= 1946 else 0.0))
        pool = CONTRACT_MARGIN * public * interp(CONTRACT_ERA, y)
        if y >= self.next_meeting:                      # the regular meeting elects the chair (§9.4)
            self.chair = max(FAM, key=lambda n: self.last_power.get(n, 0.2) + (0.02 if n == self.chair else 0))
            self.next_meeting += 5
        wts = {}
        for n, F in self.f.items():
            hall = 2.0 if (n == 'Manhattan' and y < 1961.0) else 1.5 if n == 'Manhattan' else 1.0
            wts[n] = hall * (0.5 + 0.1 * sum(F.nbhd.values())) + (0.5 if n == self.chair else 0.0)
        for n in FAM:
            add(n, 'contracts: city', pool * wts[n] / sum(wts.values()))
            rec[n]['chair'] = 1.0 if n == self.chair else 0.0

        # ---- the waterfront: Staten Island taxes every cargo through every dock (§7.2)
        for n, F in self.f.items():
            trade = rec[n].get('_dock_trade', 0.0)
            shift = interp({1931: 1.0, 1956: 1.0, 1975: 0.4, 1999: 0.35}, y)      # containers go to Port Newark
            tax = trade * self.dock_rate(n, y) * shift
            if n != 'Staten Island':
                add(n, 'docks: tax paid', -tax)
                add('Staten Island', 'docks: waterfront tax', tax)
            ownd = 700 * PIERS[n] * (self.citizens(n, y) / 100) ** 0.5 * P ** 0.5
            if y >= D['wfc']: ownd *= 0.6                 # the Waterfront Commission's licensing purge
            if y > 1956:
                if n in ('Manhattan', 'Brooklyn'): ownd *= interp({1956: 1.0, 1975: 0.4, 1999: 0.35}, y)
                if n == 'Staten Island': ownd *= interp({1956: 1.0, 1975: 1.8, 1999: 1.9}, y)
            add(n, 'docks: own dock', ownd)

        # ---- singletons and special interests (mostly clean)
        sv = special_values(y)
        for n, F in self.f.items():
            t = (self.citizens(n, y) / 100) ** 0.5 * P ** 0.6
            sing = sum(SINGLETONS[k]['net'] for k in ('union', 'trucking', 'hotel', 'wholesale')) * t
            if n == 'Manhattan': sing += (SINGLETONS['dealership']['net'] + SINGLETONS['taxi']['net']) * t
            if n == 'Brooklyn': sing += SINGLETONS['bank']['net'] * t
            if y >= D['haas']: sing += 200 * t * (1.5 if n == 'Manhattan' else 1.0)
            add(n, 'singletons', sing)
            launder_cap[n] += 1800 * t
            for name, val in sv[n].items():
                add(n, 'special: ' + name, val * P ** 0.5)
        pn = max(FAM, key=lambda n: (self.f[n].soldiers + self.f[n].hired) * (1.25 if n == 'Staten Island' else 1.0))
        add(pn, 'special: Port Newark contract', (700 if y < D['containers'] else 1400) * P ** 0.5)

        # ---- housing: rent net of upkeep (clean; also a laundering channel)
        for n, F in self.f.items():
            rent = sum(F.housing[k] * (HOUSING[k]['rent'] - HOUSING[k]['upkeep']) for k in HOUSING) * P ** 0.6
            if rent: add(n, 'housing: rent', rent)

        # ---- costs
        for n, F in self.f.items():
            held = sum(F.nbhd.values())
            add(n, 'costs: guards', -GUARDS * WAGE_GUARD * P ** 0.8)
            add(n, 'costs: hired soldiers', -F.hired * interp(HIRED_WAGE, y) * P ** 0.8)
            add(n, 'costs: precinct bribes', -held * 40 * (1 + F.heat_local / 100) * era_bribe_mult(y) * P ** 0.8)
            add(n, 'costs: City Hall and judges', -400 * era_bribe_mult(y) * P ** 0.8)
            if self.at_war(n, y):
                gross = sum(v for k, v in rec[n].items() if k.startswith(('rackets', 'crews', 'shops: legal', 'drugs', 'liquor')))
                add(n, 'costs: war', -0.2 * max(0.0, gross))

        # ---- money: clean and dirty, laundering, the men's take, heat
        for n, F in self.f.items():
            r = rec[n]
            clean_in = sum(v for k, v in r.items() if k.startswith(('shops: legal', 'singletons', 'special', 'production', 'imports', 'housing', 'contracts')))
            if y >= D['repeal']: clean_in += r.get('liquor', 0.0)
            dirty_in = sum(v for k, v in r.items() if k.startswith(('rackets', 'crews', 'drugs', 'garbage', 'docks: own', 'docks: waterfront')))
            if y < D['repeal']: dirty_in += r.get('liquor', 0.0)
            costs = sum(v for k, v in r.items() if k.startswith(('costs', 'docks: tax paid')))
            net = clean_in + dirty_in + costs
            want = max(0.0, 0.3 * dirty_in)
            fee, done = 0.0, 0.0
            for ch, capc, rate in self.launder_channels(n, F, y, launder_cap[n], r.get('housing: rent', 0.0)):
                amt = min(want - done, capc)
                if amt <= 0: continue
                done += amt; fee += amt * rate
                r['laundering: ' + ch] = amt; r['laundering rate: ' + ch] = rate
            via_front, mm = done, 0.0
            r['laundering: amount'] = done; r['laundering: fees'] = -fee
            net -= fee
            r['income: clean'] = clean_in; r['income: dirty'] = dirty_in; r['costs: total'] = costs; r['net'] = net
            keep = (1 - MEN_TAKE) * max(0.0, net) + min(0.0, net)
            F.clean += keep * 0.5 + via_front + mm - fee
            F.dirty += keep * 0.5 - via_front - mm
            if F.dirty < 0: F.clean += F.dirty; F.dirty = 0.0
            over = max(0.0, want - done)
            surplus = F.clean + F.dirty - 52 * max(1000.0, sum(F.inc13) / max(1, len(F.inc13)))
            if surplus > 0:                                   # estates, lifestyles, lawyers, payoffs
                F.clean -= 0.02 * surplus; r['spending: surplus'] = 0.02 * surplus
            F.heat_fed = F.heat_fed * 0.985 + 0.00005 * r.get('_narcotics', 0.0) / P + 0.0001 * over + self.federal_baseline(y) + \
                (0.25 if self.at_war(n, y) else 0.0)
            F.heat_local = max(5.0, min(100.0, F.heat_local * 0.97 + 0.8 + (3 if self.at_war(n, y) else 0)))
            r['heat: federal'] = F.heat_fed
            F.inc13 = (F.inc13 + [net])[-13:]

        # ---- power and the coalition (§11.3, §11.4)
        avg = {n: sum(self.f[n].inc13) / len(self.f[n].inc13) for n in FAM}
        tot = sum(max(1.0, v) for v in avg.values())
        men = {n: self.f[n].soldiers + self.f[n].hired + 0.4 * self.f[n].associates for n in FAM}
        mtot = sum(men.values())
        for n, F in self.f.items():
            share = 0.6 * max(1.0, avg[n]) / tot + 0.2 * men[n] / mtot + 0.2 * sum(F.nbhd.values()) / 25
            rec[n]['power share'] = share
            self.last_power[n] = share
            self.over_third[n] = self.over_third[n] + 1 if share > 1 / 3 else 0
            F.coalition = self.coalition_on and self.over_third[n] >= 13
            F.heat_fed += 0.05 * max(0.0, share - 0.2) * 10 * (1.5 if F.coalition else 1.0)
            rec[n]['coalition'] = 1.0 if F.coalition else 0.0

        # ---- federal cases
        for n, F in self.f.items():
            if self.rng.random() < max(0.0, (F.heat_fed - 40) / 4000):
                F.clean -= 15000 * P; F.soldiers = max(10.0, F.soldiers - 3); F.heat_fed *= 0.7
                rec[n]['federal case'] = 1.0
                self.log.append((round(y, 2), n, 'federal case'))

        self.recruit(y, rec)
        for n, F in self.f.items():
            self.invest(n, F, y, rec)
        if self.expansion_on and y >= 1946 and self.week % 13 == 0:
            self.expand(y, rec)
        for b in BOROUGHS:
            fam_here = sum(self.f[n].nbhd[b] for n in FAM)
            for k in STOREFRONTS:
                growth = 0.002 * max(0.0, 1.0 - sum(self.f[n].shops[b][k] for n in FAM) / 5)
                floor = self.staples[b][k] + STOREFRONTS[k]['indep'] / 3
                self.indep[b][k] = max(floor, self.indep[b][k] + growth - 0.0004 * fam_here)

        for n, F in self.f.items():
            r = rec[n]
            r.update(y=y, cash=F.clean + F.dirty, soldiers=F.soldiers + F.hired, associates=F.associates,
                     neighborhoods=sum(F.nbhd.values()), shops=sum(sum(F.shops[b].values()) for b in BOROUGHS),
                     production=sum(F.prod.values()) - sum(F.idle.values()), compound=F.compound,
                     housing=sum(F.housing.values()), hired=F.hired)
        self.week += 1
        return dict(y=y, fam=rec, prices=dict(self.prices), market=self.market, garbage=self.garbage,
                    specials={n: dict(v) for n, v in sv.items()})

    # ====================================================================== rules and helpers
    def shop_era(self, k, y):
        if k == 'bar': return 0.85 if y < D['repeal'] else 1.0
        if k in ('butcher', 'grocery') and D['war'] <= y < D['war_end'] + 1: return 1.08
        if k == 'chop': return interp(CAR_OWNERSHIP, y) ** 0.6
        if k == 'furniture': return 0.8 + 0.4 * interp(CONSTRUCTION_CYCLE, y)
        if k == 'gun': return 1.0 if y < D['ffa'] else 0.85
        return 1.0

    def racket_era(self, r, y):
        if r == 'numbers': return interp(GAMBLING_DEMAND, y)
        if r == 'bookmaking': return interp(BOOK_DEMAND, y)
        return 1.0

    def indep_operators(self, r, b, y):
        if r == 'numbers' and b == 'Manhattan' and y < D['schultz_dies']: return 2.0   # Schultz and St. Clair in Harlem
        if r == 'numbers' and b == 'Bronx' and 1934.0 <= y < D['schultz_dies']: return 1.8
        return INDEP_OPS.get(r, 1.0)

    def buy_price(self, n, r):
        if self.importer.get(r) == n: return IMPORT_SHARE * LOCAL[r]
        return self.prices[r] * (1 + 0.5 * self.dock_rate(n, 1950))

    def dock_rate(self, n, y):
        if n == 'Staten Island': return 0.0
        rate = 0.08 - 0.0008 * self.rel['Staten Island'][n]
        if self.f[n].coalition: rate += 0.06
        if y >= D['wfc']: rate = min(rate, 0.06)
        return max(0.03, min(0.18, rate))

    def import_shares(self, y):
        """The share of each week's demand the importing family supplies (§7.2): its route's capacity.
        New crossings widen a route; the war takes Manhattan's steel."""
        steps = lambda ts: sum(y >= t for t in ts)
        return {'wood': 0.40 * (1 + 0.05 * steps((1936.5, 1939.3))),
                'cement': 0.40 * (1 + 0.05 * steps((1936.5, 1939.3, 1940.9, 1961.9))),
                'steel': 0.40 * (0.4 if D['war'] <= y < D['war_end'] else 1.0),
                'food': 0.40 * (1 + 0.05 * steps((1950.0, 1964.9)))}

    def scarcity(self, r, y):
        """Standing pressure on each price: wood is dear while the city builds low (§7.13), steel spikes
        in the war, food under rationing; landfill is in the garbage model."""
        low, high, infra = class_mix(y)
        if r == 'wood': return max(0.9, 1 + 1.0 * (low - 0.3))     # compounds keep a floor under wood (§7.13)
        if r == 'steel': return 1.5 if D['war'] <= y < D['war_end'] else 1.0
        if r == 'food': return 1.3 if D['war'] <= y < D['war_end'] + 0.5 else 1.0
        if r == 'cement': return 1 + 0.4 * max(0.0, infra - 0.3)
        return 1.0

    def launder_channels(self, n, F, y, front_cap, rent):
        """(channel, weekly capacity, fee) in order of cost: the cheapest is used first (§7.8)."""
        t = (self.citizens(n, y) / 100) ** 0.5 * pros(y) ** 0.6
        bank_fee = 0.05 if y < D['bsa'] else (0.15 if y < D['mlca'] else 0.20)
        mlca = 0.05 if y >= D['mlca'] else 0.0
        ch = [('bank', (2500 if n == 'Brooklyn' else 600) * t, bank_fee),
              ('singletons', 1800 * t, 0.08 + mlca),
              ('fronts', front_cap, 0.10 + mlca)]
        if n == 'Bronx': ch.append(('casino', 1500 * pros(y) ** 0.5, 0.12 + mlca))
        if rent > 0: ch.append(('real estate', 1.5 * rent, 0.10 + mlca))
        if y >= D['lansky_swiss']: ch.append(('money man', 1e12, 0.20 + mlca))
        return sorted(ch, key=lambda c: c[2])

    def federal_baseline(self, y):
        b = 0.15
        if y >= D['apalachin']: b += 0.15
        if D['kefauver'] <= y < D['kefauver_end']: b += 0.4
        if D['valachi'] <= y < D['valachi'] + 1: b += 0.3
        if y >= D['rico']: b += 0.15
        if 1985 <= y < 1987: b += 0.5
        return b

    def at_war(self, n, y):
        wars = {'Brooklyn': [(D['gallo'], D['gallo_end']), (1971.5, 1972.5), (1991.8, 1993.0)],
                'Queens': [(D['banana'], D['banana_end'])],
                'Staten Island': [(1951.2, 1951.5), (1957.7, 1957.9)],
                'Manhattan': [(D['luciano_jailed'], 1937.9)]}
        return any(a <= y < b for a, b in wars.get(n, []))

    def recruit(self, y, rec):
        bus = interp(HUBS['Bus station (Jersey City)'], y)
        air = interp(HUBS['The airport (Queens)'], y)
        hired = interp(HUBS['Hired soldiers (New Jersey; the hit bureau to 1941)'], y)
        incs = {n: max(1.0, sum(self.f[n].inc13) / max(1, len(self.f[n].inc13))) for n in FAM}
        tot = sum(incs.values())
        war = D['war'] <= y < D['war_end']
        for n, F in self.f.items():
            sh = incs[n] / tot
            local = LOCAL_RECRUITS_PER_NBHD * sum(F.nbhd.values()) * (0.4 if war else 1.0)
            new = local + bus * sh + air * (0.4 if n == 'Queens' else 0.15)
            cap_assoc = 70 + 14 * sum(F.nbhd.values())
            if F.associates < cap_assoc: F.associates += new
            F.associates *= 1 - 0.12 / 52
            F.soldiers *= 1 - 0.05 / 52
            if F.soldiers < 72 and F.associates > 40:
                made = min(72 - F.soldiers, 0.4 * (F.associates - 40) / 52)
                F.soldiers += made; F.associates -= made
            if (self.at_war(n, y) or F.soldiers < 40) and F.hired < 12:
                F.hired += min(hired * sh * 2, 12 - F.hired)
            elif F.hired > 0 and not self.at_war(n, y):
                F.hired *= 0.98
            rec[n]['recruits'] = new

    def build(self, F, mats, price, rec, what):
        if F.clean < price: return False
        F.clean -= price
        for r, q in mats.items(): F.build_mats[r] = F.build_mats.get(r, 0) + q
        rec[F.name]['invest: ' + what] = rec[F.name].get('invest: ' + what, 0) + price
        return True

    def invest(self, n, F, y, rec):
        P = pros(y)
        act = act_of(y)
        budget = max(0.0, F.clean - 12 * max(500.0, -rec[n].get('costs: total', 0))) * 0.3
        # production runs while the price pays for it and stands idle (at 30% upkeep) while it doesn't
        for k, S in PRODUCTION.items():
            r = S['out'][0]
            if r not in RESOURCES or not F.prod[k]: continue
            unit = S['upkeep'] * P ** 0.5 / S['out'][1]
            if not F.idle[k] and self.prices[r] < 0.97 * unit: F.idle[k] = 1
            elif F.idle[k] and self.prices[r] > 1.05 * unit: F.idle[k] = 0
            elif F.idle[k]:
                F.idle[k] += 1
                if F.idle[k] > 52:
                    F.prod[k] -= 1; F.idle[k] = 1 if F.prod[k] else 0; F.clean += 0.25 * S['price']
                    rec[n]['sold: ' + k] = rec[n].get('sold: ' + k, 0) + 1
        if budget < 500: return
        # storefronts missing from held neighborhoods: buy a seller, or build (§7.4)
        best = None
        for b in BOROUGHS:
            if not F.nbhd[b]: continue
            for k, S in STOREFRONTS.items():
                if F.shops[b][k] >= F.nbhd[b]: continue
                if S.get('licensed') and sum(self.f[m].shops[b][k] for m in FAM) + self.indep[b][k] >= F.nbhd[b] + 1: continue
                nw, g, reg = self.groups(b, y)
                rev = S['pool'] * reg / 70 * P * self.shop_era(k, y) / (1 + 0.8 * self.indep[b][k])
                profit = rev * (1 - S['input'][1] - S['wage'])
                front = 0.0
                for r_, wgt in S['rackets'].items():
                    R = RACKETS[r_]
                    if R['pool'] > 0 and R['who']:
                        who = {'gamblers': g, 'regular': reg, 'nightworkers': nw}[R['who']]
                        front += R['pool'] * who * wgt * 0.25
                score = (profit + front) / S['price']
                if best is None or score > best[0]: best = (score, b, k)
        if best and best[0] > 0.012:
            _, b, k = best
            S = STOREFRONTS[k]
            seller = self.indep[b][k] > self.staples[b][k] + STOREFRONTS[k]['indep'] / 3 + 0.2
            price = S['price'] * (1.1 if seller else 1.0) * P ** 0.8
            if price <= budget and self.build(F, {} if seller else S['m'], price, rec, 'storefronts'):
                F.shops[b][k] += 1
                if seller: self.indep[b][k] -= 0.2
                budget -= price
        if F.clubs < 6 and budget > 2500 and self.build(F, dict(wood=8, cement=5), 2350, rec, 'social clubs'):
            F.clubs += 1; budget -= 2350
        # production when the market pays (payback under two years at 85% of today's price)
        for k, r in (('timber_yard', 'wood'), ('cement_plant', 'cement'), ('steel_mill', 'steel'), ('farm', 'food')):
            S = PRODUCTION[k]
            if self.importer.get(r) == n: continue
            if k == 'timber_yard' and n not in ('Bronx', 'Staten Island', 'Queens'): continue   # timber land
            unit = S['upkeep'] * P ** 0.5 / S['out'][1]
            self.premium_weeks[(n, k)] = self.premium_weeks.get((n, k), 0) + 1 if self.prices[r] > 1.15 * unit else 0
            weekly = S['out'][1] * (self.prices[r] - unit)
            if self.premium_weeks[(n, k)] >= 26 and weekly > 0 and S['price'] / weekly < 104 and S['price'] < budget \
                    and F.prod[k] < 4 and not F.idle[k]:
                if self.build(F, S['m'], S['price'], rec, 'production'):
                    F.prod[k] += 1; budget -= S['price']
        if F.prod['carting'] < (4 if n == 'Staten Island' else 2) and budget > PRODUCTION['carting']['price']:
            if self.build(F, PRODUCTION['carting']['m'], PRODUCTION['carting']['price'], rec, 'production'):
                F.prod['carting'] += 1; budget -= PRODUCTION['carting']['price']
        if y >= D['repeal'] and F.prod['distributor'] < 2 and budget > PRODUCTION['distributor']['price']:
            if self.build(F, PRODUCTION['distributor']['m'], PRODUCTION['distributor']['price'], rec, 'production'):
                F.prod['distributor'] += 1; budget -= PRODUCTION['distributor']['price']
        if y >= D['wte'] and n != 'Staten Island' and self.dump_paid[n] > 2500 and F.prod['wte'] < 2 \
                and F.clean > 1.3 * PRODUCTION['wte']['price']:
            if self.build(F, PRODUCTION['wte']['m'], PRODUCTION['wte']['price'], rec, 'production'):
                F.prod['wte'] += 1
        # the compound on the historical timeline (§10.3)
        want = {'I': 2, 'II': 2, 'III': 3, 'IV': 4, 'V': 4, 'VI': 5}[act]
        if F.compound < want:
            T = COMPOUND_TIERS[['I', 'II', 'III', 'IV', 'V'][F.compound]]
            cost = T['price'] * 2.5
            if cost < F.clean * 0.5 and self.build(F, {r: q * 2.5 for r, q in T['m'].items()}, cost, rec, 'compound'):
                F.compound += 1
        # housing in the boom: rent is clean income and a laundering channel (§10.1)
        hcap = (0 if y < 1946 else 2 if y < 1958 else 3 if y < 1971 else 4) * sum(F.nbhd.values())
        if y >= 1946 and sum(F.housing.values()) < hcap:
            k = 'tower' if y >= 1958 else 'walkup'
            H = HOUSING[k]
            if budget > H['price'] * P ** 0.5 and self.build(F, H['m'], H['price'] * P ** 0.5, rec, 'housing'):
                F.housing[k] += 1

    def expand(self, y, rec):
        """§10.4: a Don squeezes the rival neighborhood worth most to him. The odds rise with his power
        over the holder's and fall with the holder's defense: double at home, more on Staten Island's
        island; each neighborhood he holds away from home makes the next harder, and the coalition
        turns on a leader (§11.4)."""
        power = {n: max(0.01, self.last_power.get(n, 0.2)) for n in FAM}
        order = list(FAM); self.rng.shuffle(order)
        for a in order:
            A = self.f[a]
            if A.clean < 40000 * pros(y) or power[a] < 0.21 or self.rng.random() > 0.15: continue
            best = None
            for t in FAM:
                T = self.f[t]
                if t == a or sum(T.nbhd.values()) < 2 or power[a] < power[t]: continue
                for b in BOROUGHS:
                    if not T.nbhd[b]: continue
                    dfn = 3.0 if b == t else 1.0
                    if b == t == 'Staten Island': dfn *= 1.5
                    if b == a: dfn *= 0.6                        # winning back ground in your own borough
                    value = self.citizens(b, y) * (1.0 if b == a else AWAY_EFFICIENCY)
                    score = value * (power[a] / power[t]) / dfn
                    if best is None or score > best[0]: best = (score, t, b, dfn)
            if not best: continue
            score, t, b, dfn = best
            away = sum(v for bb, v in A.nbhd.items() if bb != a)
            T = self.f[t]
            dens = lambda F_: (F_.soldiers + F_.hired + 0.3 * F_.associates) / max(1, sum(F_.nbhd.values()))
            p = 0.06 * min(2.0, power[a] / power[t]) * min(2.0, dens(A) / dens(T)) / dfn * (0.6 ** away) \
                * (0.3 if A.coalition else 1.0) * (1.5 if T.coalition else 1.0)
            cost = 15000 * pros(y)
            A.clean -= cost
            rec[a]['invest: expansion'] = rec[a].get('invest: expansion', 0) + cost
            self.attempts = getattr(self, 'attempts', 0) + 1
            if self.rng.random() < p:
                T = self.f[t]
                T.nbhd[b] -= 1; A.nbhd[b] += 1
                for k in STOREFRONTS:
                    if T.shops[b][k] > T.nbhd[b]:
                        T.shops[b][k] -= 1
                        if self.rng.random() < 0.5 and A.shops[b][k] < A.nbhd[b]: A.shops[b][k] += 1
                        else: self.indep[b][k] += 0.2
                self.rel[a][t] -= 30; self.rel[t][a] -= 30
                self.log.append((round(y, 2), a, 'takes a neighborhood in %s from %s' % (b, t)))

    def run(self, end=1999.99):
        out = []
        while yfrac(self.week) < end:
            out.append(self.step())
        return out

if __name__ == '__main__':
    c = City(seed=1)
    out = c.run(1999.99)
    for row in out[::104]:
        print(f"{row['y']:7.1f} " + ' '.join(f"{SHORT[n]} {row['fam'][n]['net']:7.0f}" for n in FAM) +
              ' | ' + ' '.join(f"{r[:2]} {row['prices'][r]:4.0f}" for r in RESOURCES) +
              f" | nb " + ''.join(f"{row['fam'][n]['neighborhoods']}" for n in FAM))
    print(c.log[:30])
