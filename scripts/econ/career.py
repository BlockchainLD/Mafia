"""The player's career on the Staten Island route (§3.3, §3.5): the prologue, associate, soldier and capo,
played job by job on the clock of §4.1, with the odds of §6.3, the kick-ups of §7.9 and the promotion
tests of §5.3. Money in 1931 dollars.

In-person play takes real minutes while the game clock runs at the rank's speed, so a job's real
minutes, not its game hours, set how many jobs fit in a span (§4.1, §6.1).
"""
import sys, random, statistics as st
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ')
from jobs import BYID, power_of, success, split_failure, arrest_cost, TYPICAL, COST
from buildings import STOREFRONTS, RACKETS, legal_revenue, front_income, INDEP_OPS, CLUB_OUTLET, LAUNDER
from data import yfrac, D, trade_index, interp

SECONDS_PER_DAY = {'citizen': 100, 'associate': 30, 'soldier': 20, 'capo': 10, 'underboss': 5, 'don': 3}
REAL_MIN = {'hustle': 4.0, 'order': 4.5, 'contract': 5.5}   # real minutes of play per job done in person
ON_JOBS = 0.70        # share of play time spent on jobs (the rest: driving about, story, managing, menus)
from jobs import RESPECT_DIV
CLOCK_PAY = {'citizen': 1.0, 'associate': 100 / 30, 'soldier': 100 / 20}   # your own work keeps pace with the calendar
TEST = dict(soldier_respect=100, soldier_orders=25, soldier_weeks=26, capo_respect=400, capo_contracts=60, capo_weeks=104)
KICK = {'associate': 0.40, 'soldier': 0.30}
GARAGE_WAGE = 15.0    # clean wages a week at the friend's garage in the prologue (design value)
DEALER_FEE = 0.20     # the dealership's fee for running cash through its books
RENT_ROOM = 5.0
USED_CAR = 250.0
OPENING_WAIT = 8      # mean weeks from passing a test to the opening (a sponsor's word, a free crew)
START = 1931 + (186 - 1) / 365.25        # 6 July 1931
JOB_DAY = 1931 + (253 - 1) / 365.25      # 10 September 1931

def day_of(y): return (y - START) * 365.25

class Player:
    def __init__(self, rng):
        self.rng = rng
        self.skill, self.exp = 35.0, 0.0
        self.respect, self.orders, self.contracts = 0.0, 0, 0
        self.clean, self.dirty = 20.0, 10.0
        self.rank = 'citizen'
        self.y = START
        self.real_s = 0.0
        self.log = []
        self.arrests = self.injuries = 0
        self.since_rank = START

    def tick(self, real_minutes):
        """Real minutes of play pass; the game clock moves at the rank's speed."""
        self.real_s += real_minutes * 60
        self.y += real_minutes * 60 / SECONDS_PER_DAY[self.rank] / 365.25

    def do(self, job, crew=None, scouted=False):
        """One job in person. crew: the other men's (role, skill, exp); the player fills the first slot."""
        J = BYID[job]
        slots = J['slots']
        men = [(slots[0], self.skill, 1.0, 1.0, 0.0)]
        exps = [self.exp]
        for r in slots[1:]:
            sk, ex = crew or TYPICAL[2]
            men.append((r, sk, 1.0, 1.0, 0.0)); exps.append(ex)
        pw = power_of(men, slots, exps, intel=8 if scouted else 0, plan=5 if scouted else 0)
        ps = success(pw, J['base'])
        self.tick(REAL_MIN[J['kind']] / ON_JOBS)
        ok = self.rng.random() < ps
        if ok:
            self.skill = min(70.0, self.skill + 0.25); self.exp = min(10.0, self.exp + 0.12)
            if J['kind'] == 'hustle':
                take = J['value'] * (1 - KICK.get(self.rank, 0.0)) * CLOCK_PAY[self.rank]
                self.dirty += take
            else:
                self.dirty += J['pay'] * CLOCK_PAY[self.rank]
                self.respect += max(1.0, J['base'] / RESPECT_DIV[J['kind']])
            if J['kind'] == 'order': self.orders += 1
            if J['kind'] == 'contract': self.contracts += 1
        else:
            fl = split_failure(1 - ps, J['violence'])
            u = self.rng.random() * (1 - ps)
            if u < fl['arrest']:
                self.arrests += 1; self.dirty -= arrest_cost(J); self.tick(2.0)
            elif u < fl['arrest'] + fl['injury']:
                self.injuries += 1; self.dirty -= COST['injury']; self.tick(3.0)
        return ok

def era_ok(J, y):
    return J['era'] is None or J['era'][0] <= y < J['era'][1]

def prologue(rng):
    """6 July to 10 September 1931: steal cars, drive liquor, then run a little racket with two friends;
    pay the Newark squeeze; buy a clean car by late August."""
    p = Player(rng)
    week = lambda: day_of(p.y) / 7
    rent_paid = 0
    racket = 0.0
    while p.y < JOB_DAY:
        w = week()
        while rent_paid < int(w) + 1:             # rent and wages each week
            p.clean += GARAGE_WAGE - RENT_ROOM; rent_paid += 1
            if 4 <= rent_paid <= 8:               # the friends' parallel runs (weeks 5-8): the racket's take
                run = 0.0
                for _ in range(2):                # two friends, two runs a week each, cars and liquor
                    for _ in range(2):
                        J = BYID[rng.choice(['steal_car', 'liquor_driver'])]
                        pw = power_of([(J['slots'][0], 38, 1, 1, 0)], J['slots'], [1])
                        if rng.random() < success(pw, J['base']): run += J['value'] / 2   # they keep half
                if rent_paid >= 7: run *= 0.7     # Newark's cut, from mid-August (paid)
                racket += run; p.dirty += run
        if w < 1: job = 'steal_car'
        elif w < 4: job = rng.choice(['liquor_driver', 'liquor_driver', 'steal_car'])
        elif w < 8: job = rng.choice(['liquor_own', 'liquor_driver', 'steal_car'])
        else: job = 'liquor_driver'
        if job == 'liquor_own':
            if p.dirty < 200: job = 'liquor_driver'
            else: p.dirty -= 200                  # 20 cases at $10 on rum row
        ok = p.do(job)
        if job == 'liquor_own' and not ok: pass   # the cases are lost
        if 3 <= w < 3.2 and not getattr(p, 'gun', False):
            p.dirty -= 20; p.gun = True           # a pistol, bought with a permit through the friend
        if 7.5 <= w and not getattr(p, 'car', False) and (getattr(p, 'car', None) is not None or w < 8.8):
            need = USED_CAR - p.clean
            launder = max(0.0, need) / (1 - DEALER_FEE)
            p.affordable = p.clean + p.dirty * (1 - DEALER_FEE) >= USED_CAR
            if not hasattr(p, 'cash_aug'): p.cash_aug = p.clean + p.dirty
            if p.affordable:
                p.dirty -= launder; p.clean += launder * (1 - DEALER_FEE) - USED_CAR; p.car = True
                p.car_day = day_of(p.y)
            elif w >= 8.5:                        # short at the last moment: the friend lends the rest at 20%
                short = USED_CAR - p.clean - p.dirty * (1 - DEALER_FEE)
                p.loan = short * 1.2; p.clean, p.dirty = 0.0, 0.0; p.car = True; p.car_day = day_of(p.y)
    p.racket = racket
    if not hasattr(p, 'affordable'): p.affordable = False; p.cash_aug = p.clean + p.dirty
    return p

def climb(rng, p=None, route_end=1940.0):
    """From associate to capo: orders, then contracts, with hustles on the side."""
    p = p or prologue(rng)
    p.rank, p.since_rank = 'associate', p.y
    res = dict(prologue_real_h=p.real_s / 3600, car=p.affordable, cash_aug=p.cash_aug, arrests_prologue=p.arrests)
    wait_until = None
    order_mix = ['car_theft_family', 'collections', 'deliveries', 'numbers_running', 'street_dealing', 'recruiting',
                 'lookout', 'scouting', 'buy_guns', 'collections', 'car_theft_family']
    contract_mix = ['big_collections', 'racketeering', 'card_game', 'bookmaking', 'escort', 'truck_hijack',
                    'truck_hijack_g', 'safecracking', 'rob_game', 'intimidation', 'big_collections', 'racketeering']
    weekly_cost_last = p.y
    income = {'associate': [], 'soldier': []}
    while p.y < route_end:
        # weekly upkeep: rent, and lifestyle bought to the rank's ceiling
        while weekly_cost_last + 7 / 365.25 <= p.y:
            weekly_cost_last += 7 / 365.25
            p.clean -= RENT_ROOM * (1 if p.rank == 'associate' else 2)
        dirty0 = p.dirty
        if p.rank == 'associate':
            if p.rng.random() < 0.20:
                h = p.rng.choice(['liquor_own' if era_ok(BYID['liquor_own'], p.y) and p.dirty > 300 else 'steal_car',
                                  'burglary', 'collect_debt'])
                if h == 'liquor_own': p.dirty -= 200
                p.do(h)
            else:
                p.do(p.rng.choice(order_mix))
            passed = p.respect >= TEST['soldier_respect'] and (p.orders >= TEST['soldier_orders'] or
                                                                (p.y - p.since_rank) * 52 >= TEST['soldier_weeks'])
            if passed and wait_until is None:
                res['soldier_eligible'] = p.y
                wait_until = p.y + p.rng.expovariate(1 / OPENING_WAIT) / 52
            if wait_until is not None and p.y >= wait_until:
                res['soldier'] = p.y; res['soldier_real_h'] = p.real_s / 3600
                res['orders'] = p.orders
                p.rank, p.since_rank, wait_until = 'soldier', p.y, None
        elif p.rank == 'soldier':
            if p.rng.random() < 0.15:
                h = p.rng.choice(['burglary', 'collect_debt', 'sell_weed'])
                if h == 'sell_weed': p.dirty -= 50
                p.do(h)
            else:
                j = p.rng.choice(contract_mix)
                p.do(j, scouted=BYID[j]['target'] and p.rng.random() < 0.5)
            passed = p.respect >= TEST['capo_respect'] and (p.contracts >= TEST['capo_contracts'] or
                                                             (p.y - p.since_rank) * 52 >= TEST['capo_weeks'])
            if passed and wait_until is None:
                res['capo_eligible'] = p.y
                wait_until = p.y + p.rng.expovariate(1 / OPENING_WAIT) / 52
            if wait_until is not None and p.y >= wait_until:
                res['capo'] = p.y; res['capo_real_h'] = p.real_s / 3600
                res['contracts'] = p.contracts; res['respect_at_capo'] = p.respect
                break
        income[p.rank].append((p.dirty - dirty0, p.y))
    res['arrests'] = p.arrests; res['injuries'] = p.injuries
    for rk, xs in income.items():
        if len(xs) > 2:
            span = xs[-1][1] - xs[0][1]
            res[rk + '_weekly'] = sum(v for v, _ in xs) / max(1e-6, span * 52)
    res['cash_at_end'] = p.clean + p.dirty
    return res

# ---------------------------------------------------------------- the capo's crew in a Staten Island neighborhood
def capo_strategies(y=1936.0):
    """What each of three builds adds to a Staten Island capo's weekly crew and front earnings, with the city's
    own formulas (city.py): the car chain (a chop shop), nightlife (a nightlife front and a bar), and gambling
    (a barber shop, a candy store and a social club). The capo keeps 80% after his 20% kick-up (§7.9)."""
    from city import MIX, NIGHT_PER_FRONT, pros
    from jobs import ev
    from data import CAR_OWNERSHIP
    c = trade_index('Staten Island', y); P = pros(y); t = c / 100
    nw, g, reg = (c * m / 10 for m in MIX['Staten Island'])
    def legal(k):
        S = STOREFRONTS[k]
        rev = S['pool'] * reg / 70 * P / (1 + 0.8 * S['indep'])
        return rev * (1 - S['input'][1] - S['wage'])
    def racket(r, before, after):
        R = RACKETS[r]; who = {'gamblers': g, 'regular': reg}[R['who']]
        sh = lambda o: o / (o + INDEP_OPS[r]) if o else 0.0
        return R['pool'] * who * (sh(after) - sh(before)) * P ** 0.5
    car = interp(CAR_OWNERSHIP, y)
    theft = ev(BYID['car_theft_family'])['net']
    out = {}
    # the chop shop doubles what the crew's car thefts fetch, and runs fencing
    out['cars (a chop shop)'] = dict(build=STOREFRONTS['chop']['price'],
        weekly=legal('chop') + 5 * car * t * theft * 0.5 * P ** 0.6 + racket('fencing', 0.0, 0.5))
    # a nightlife front staffed from the island's own nightworkers, and a bar for numbers and books
    staffed = min(NIGHT_PER_FRONT, nw)
    out['nightlife (a nightlife front and a bar)'] = dict(build=STOREFRONTS['nightlife']['price'] + STOREFRONTS['bar']['price'],
        weekly=legal('nightlife') + legal('bar') + staffed * RACKETS['nightwork']['pool'] * t ** 0.5 * P ** 0.5
               + racket('numbers', 1.0, 1.5) + racket('bookmaking', 0.0, 1.0))
    # a barber shop, a candy store and a social club: numbers, books, card games and a loan book
    out['gambling (a barber, a candy store, a social club)'] = dict(
        build=STOREFRONTS['barber']['price'] + STOREFRONTS['candy']['price'] + 2350,
        weekly=legal('barber') + legal('candy') + racket('numbers', 1.0, 2.0) + racket('bookmaking', 0.0, 0.5)
               + racket('card games', 0.0, 1.5) + racket('loansharking', 0.0, 1.0))
    for k, v in out.items():
        v['kept'] = v['weekly'] * 0.8
        v['payback_weeks'] = v['build'] / max(1.0, v['kept'])
    return out

LIFESTYLE = {   # tier: (home, car, clothes) in 1931 dollars; tiers 1-2 homes are rented a week
    1: ('a room, $5 a week', 250, 15), 2: ('a better apartment, $10 a week', 650, 30),
    3: ('a house of your own, $4,000', 1200, 75), 4: ('a bigger house, $10,000', 3000, 150),
    5: ('a mansion, $40,000', 8000, 400)}
LIFESTYLE_ONE_OFF = {1: 265, 2: 680, 3: 5275, 4: 13150, 5: 48400}

def report(n=400):
    rs = [climb(random.Random(s)) for s in range(n)]
    def q(key, f=lambda v: v):
        xs = sorted(f(r[key]) for r in rs if key in r)
        return xs[len(xs) // 10], st.median(xs), xs[9 * len(xs) // 10]
    def date(y):
        m = int((y % 1) * 12)
        return ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October',
                'November', 'December'][m] + f' {int(y)}'
    md = ['# Career simulation report (the Staten Island route)', '', f'{n} players. Ranges are the 10th to 90th percentile.', '']
    rows = []
    a = q('prologue_real_h'); rows.append(['Prologue, July to 10 September 1931', f'{a[1]:.1f} h', '—'])
    a = q('soldier'); b = q('soldier_real_h'); rows.append(['Made (soldier)', f'{b[1]:.1f} h ({b[0]:.1f} to {b[2]:.1f})', f'{date(a[1])} ({date(a[0])} to {date(a[2])})'])
    a = q('capo'); b = q('capo_real_h'); rows.append(['Capo', f'{b[1]:.1f} h ({b[0]:.1f} to {b[2]:.1f})', f'{date(a[1])} ({date(a[0])} to {date(a[2])})'])
    md.append('| Step | Real time at x1 | Game date |\n|---|---|---|')
    for r in rows: md.append('| ' + ' | '.join(r) + ' |')
    md.append('')
    car = sum(1 for r in rs if r['car']) / n
    md.append(f"- The clean car by the test drive: {car:.0%} pay for it themselves; the rest borrow the difference from the friend. "
              f"Cash in late August: ${q('cash_aug')[1]:,.0f} (median; ${q('cash_aug')[0]:,.0f} to ${q('cash_aug')[2]:,.0f}).")
    md.append(f"- Orders before being made: {q('orders')[1]:.0f}; contracts before capo: {q('contracts')[1]:.0f}; respect at capo: {q('respect_at_capo')[1]:.0f}.")
    md.append(f"- Own income a game week: associate ${q('associate_weekly')[1]:.0f} (${q('associate_weekly')[0]:.0f} to ${q('associate_weekly')[2]:.0f}), "
              f"soldier ${q('soldier_weekly')[1]:.0f} (${q('soldier_weekly')[0]:.0f} to ${q('soldier_weekly')[2]:.0f}).")
    md.append(f"- Arrests from the prologue to capo: {q('arrests')[1]:.0f} (median).")
    md.append('')
    md.append('## Lifestyle tiers against income'); md.append('')
    md.append('| Tier | Home | Car | Clothes | One-off cost | Weeks of an associate\'s income | Weeks of a soldier\'s |\n|---|---|---|---|---|---|---|')
    ai, si = q('associate_weekly')[1], q('soldier_weekly')[1]
    for t, (h, c, cl) in LIFESTYLE.items():
        one = LIFESTYLE_ONE_OFF[t]
        md.append(f'| {t} | {h} | ${c:,} | ${cl} | ${one:,} | {one / ai:.0f} | {one / si:.0f} |')
    md.append('')
    md.append("## A Staten Island capo's first build (1936)"); md.append('')
    md.append('| Build | Cost | Adds a week | Kept after the kick-up | Pays back |\n|---|---|---|---|---|')
    for k, v in capo_strategies().items():
        md.append(f"| {k} | ${v['build']:,} | ${v['weekly']:,.0f} | ${v['kept']:,.0f} | {v['payback_weeks']:.0f} weeks |")
    open(_ROOT + '/econ_out/career_report.md', 'w').write('\n'.join(md) + '\n')
    return rs

if __name__ == '__main__':
    report()
    print(open(_ROOT + '/econ_out/career_report.md').read())
