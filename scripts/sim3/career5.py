"""Career simulation 5 (27 December 2026): the player's months on the clock, with each job's played and
automated time (§4.1, §6.1, §6.7), the repeat rule for scores (§8.1), associates' market pay (§5.6) and the
soldier's pay by the job (§7.9; runs before 28 December 2026 also paid a weekly stipend). Money in 1931 dollars.

Six ways of playing, each run 400 times on the Staten Island route, from the prologue to capo or 1940:
  typical    v1's habits: takes orders as they come, plays 70% and automates the rest, a fifth hustles;
  best       the best case: plans the month, plays everything, picks the most money and respect a minute (a point
             of respect valued at what it brings forward of the next rank's pay) and never repeats a
             score in the same neighborhood in a month while another job is near as good;
  climber    the same, picking the most respect a minute;
  earner     the same, picking the most money a minute;
  automated  takes orders as they come and automates every one;
  best_rep   the best case, with the full head start of street rep (§5.3).

Time. A job's played time is its real minutes at x1 (PLAY_MIN). Automated it takes 2 + 2 x (the chance it
fails) times as long. Up to soldier the clock runs at your rank's speed whether you play or automate, so a job
covers that stretch of the calendar and pays the clock's step (§6.1). Pay is upfront, as in the family
simulation's catalog values (§6.7); respect and loyalty count successes.
"""
import sys, os, random, math, json, statistics as st
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root
sys.path.insert(0, _ROOT + '/scripts/econ')
import career as C1
from jobs import BYID, power_of, success, split_failure, arrest_cost, COST, RESPECT_DIV

SPD = C1.SECONDS_PER_DAY
STEP = {'citizen': 1.0, 'associate': 100 / 30, 'soldier': 100 / 20}
from jobs import PLAY_MIN, PACE_DAYS, auto_factor       # played time (§6.7)
# the repeat rule (§8.1, design values): scores only, per doer, kind and neighborhood, each calendar month
SCORES = {'steal_car', 'car_theft_family', 'burglary', 'truck_hijack', 'truck_hijack_g', 'truck_hijack_e',
          'dock_hijack', 'air_hijack', 'jewelry_heist', 'safecracking', 'payroll_robbery', 'rob_game', 'arson', 'raid'}
REPEAT_HEAT, REPEAT_CAP, ATTENTION_AT, ATTENTION_HEAT = 5.0, 5, (4, 5), 5.0
LAYER = dict(payroll_robbery='city', arson='city', raid='city', dock_hijack='city', air_hijack='federal')
STIPEND = 0.0            # none: a made soldier is paid by the job (§7.9). Runs before 28 December 2026 paid
                         # 5.0 a week, a twentieth more a grade
GRADE_RESPECT = 125.0    # respect for each grade held to the next (§5.1)
def market(skill):       # an associate's asking price on the market, x0.75 green to x1.5 the best (§5.6)
    return 0.75 + 0.75 * min(1.0, max(0.0, (skill - 35.0) / 30.0))
NBHDS = 5                # an associate works family-wide; a soldier his capo's neighborhood
# what a point of respect is worth to the best case: the next rank's extra pay a week times the weeks a point
# brings it forward (a made man earns about $35 a week more than an associate, a capo some $400 more than a soldier)
RESPECT_VALUE = {'associate': 14.0, 'soldier': 100.0}
OFFERS = {'associate': 8, 'soldier': 4}          # orders on offer a month; contracts your capo offers a month
ORDER_MIX = ['car_theft_family', 'collections', 'deliveries', 'numbers_running', 'street_dealing', 'recruiting',
             'lookout', 'scouting', 'buy_guns', 'collections', 'car_theft_family']
CONTRACT_MIX = ['big_collections', 'racketeering', 'card_game', 'bookmaking', 'escort', 'truck_hijack',
                'truck_hijack_g', 'safecracking', 'rob_game', 'intimidation', 'big_collections', 'racketeering']
HUSTLES = {'associate': ['steal_car', 'burglary', 'collect_debt'],     # inside a family liquor is its trade (§6.2)
           'soldier': ['burglary', 'collect_debt', 'sell_weed']}
KICK = C1.KICK
STRATS = {  # on_jobs: share of play on jobs; play: share played; hustle: v1's share of picks
    'typical': dict(on_jobs=0.70, play=0.70, hustle={'associate': 0.20, 'soldier': 0.15}, plan=None),
    'climber': dict(on_jobs=0.85, play=1.00, hustle=None, plan='respect'),
    'best': dict(on_jobs=0.85, play=1.00, hustle=None, plan='both'),
    'earner': dict(on_jobs=0.85, play=1.00, hustle=None, plan='money'),
    'automated': dict(on_jobs=1.00, play=0.00, hustle={'associate': 0.20, 'soldier': 0.15}, plan=None),
    'best_rep': dict(on_jobs=0.85, play=1.00, hustle=None, plan='both', rep=True),   # with the most street rep
}

def month_of(y): return int((y - 1931.0) * 12 + 1e-9)

class P5:
    def __init__(self, p1, rng, strat):
        self.rng, self.S, self.name = rng, STRATS[strat], strat
        self.skill, self.exp = p1.skill, p1.exp
        self.y, self.real_s = p1.y, p1.real_s
        self.dirty, self.clean = p1.dirty, p1.clean
        self.respect, self.orders, self.contracts = 0.0, 0, 0
        if self.S.get('rep'): self.respect, self.orders = 50.0, 10     # the street rep head start's cap (§5.3)
        self.rank, self.grade, self.grade_resp = 'associate', 0, 0.0
        self.H = [30.0 + rng.uniform(-5, 5) for _ in range(NBHDS)]
        self.count, self.month = {}, None
        self.offers = []
        self.st = dict(jobs={'associate': 0, 'soldier': 0}, played={'associate': 0, 'soldier': 0},
                       months={'associate': set(), 'soldier': set()}, repeats=0, attention={'local': 0, 'city': 0, 'federal': 0},
                       arrests=0, injuries=0, earned={'associate': 0.0, 'soldier': 0.0}, days={'associate': 0.0, 'soldier': 0.0},
                       auto_min=0.0, play_min=0.0)
        self.week_mark = self.y

    def tick(self, minutes):
        d = minutes * 60 / SPD[self.rank]
        self.real_s += minutes * 60; self.y += d / 365.25; self.st['days'][self.rank] += d
        while self.week_mark + 7 / 365.25 <= self.y:          # weekly: rent, the stipend, the heat fades
            self.week_mark += 7 / 365.25
            self.clean -= C1.RENT_ROOM * (1 if self.rank == 'associate' else 2)
            if self.rank == 'soldier':
                s = STIPEND * (1 + 0.05 * self.grade); self.dirty += s; self.st['earned']['soldier'] += s
            self.H = [30.0 + (h - 30.0) * 0.96 for h in self.H]

    def new_month(self):
        m = month_of(self.y)
        if m == self.month: return
        self.month, self.count = m, {}
        mix = ORDER_MIX if self.rank == 'associate' else CONTRACT_MIX
        self.offers = [(self.rng.choice(mix), self.rng.randrange(NBHDS) if self.rank == 'associate' else 0)
                       for _ in range(OFFERS[self.rank])]

    def odds(self, job, n):
        J = BYID[job]
        heat = self.H[n] + (REPEAT_HEAT * self.count.get((job, n), 0) if job in SCORES else 0.0)
        men = [(J['slots'][0], self.skill, 1.0, 1.0, 0.0)] + [(r, 52, 1.0, 1.0, 0.0) for r in J['slots'][1:]]
        exps = [self.exp] + [3] * (len(J['slots']) - 1)
        scouted = J['target']                                  # a target is scouted first, as in the catalog
        pw = power_of(men, J['slots'], exps, intel=8 if scouted else 0, plan=5 if scouted else 0,
                      heat_pen=max(0, (heat - 30) / 4))
        ps = success(pw, J['base'])
        return ps, split_failure(1 - ps, J['violence'], heat), heat

    def value(self, job, n, ps, fl, mode):
        """What the planner weighs: money or respect, a real minute, at this job's odds."""
        J = BYID[job]
        mins = PLAY_MIN[job] / self.S['on_jobs'] if mode == 'play' else PLAY_MIN[job] * auto_factor(ps)
        loss = fl['arrest'] * arrest_cost(J) + fl['injury'] * COST['injury']
        r = ps * (J['base'] / RESPECT_DIV[J['kind']] if J['kind'] != 'hustle' else 0.0)
        if self.S['plan'] == 'respect':
            v = r + 0.001 * self.money(job, ps)                 # money breaks ties
        elif self.S['plan'] == 'both':
            v = self.money(job, ps) - loss + RESPECT_VALUE[self.rank] * r
        else:
            v = self.money(job, ps) - loss
        return v / mins

    def money(self, job, ps):
        J = BYID[job]
        if J['kind'] == 'hustle': return ps * J['value'] * (1 - KICK[self.rank]) * STEP[self.rank]
        m = market(self.skill) if self.rank == 'associate' else (1 + 0.05 * self.grade)
        return J['pay'] * STEP[self.rank] * m

    def era_ok(self, job):
        return C1.era_ok(BYID[job], self.y)

    def pick(self):
        """The next job: (job, neighborhood, offer index or None, mode)."""
        S = self.S
        hustles = [h for h in HUSTLES[self.rank] if self.era_ok(h) and
                   not (h == 'liquor_own' and self.dirty < 200 * STEP[self.rank])]   # the cases, for the run's stretch
        if S['plan'] is None:
            if self.rng.random() < S['hustle'][self.rank] or not self.offers:
                return self.rng.choice(hustles), self.rng.randrange(NBHDS) if self.rank == 'associate' else 0, None, self.mode()
            i = self.rng.randrange(len(self.offers)); j, n = self.offers[i]
            return j, n, i, self.mode()
        best = None
        nb = range(NBHDS) if self.rank == 'associate' else (0,)
        cands = [(j, n, i) for i, (j, n) in enumerate(self.offers)] + [(h, n, None) for h in hustles for n in nb]
        for j, n, i in cands:
            if j in SCORES and self.count.get((j, n), 0) >= REPEAT_CAP: continue
            ps, fl, _ = self.odds(j, n)
            v = self.value(j, n, ps, fl, 'play')
            if j in SCORES and self.count.get((j, n), 0) >= 1: v *= 0.9   # a repeat only when nothing else is near
            if best is None or v > best[0]: best = (v, j, n, i)
        return best[1], best[2], best[3], 'play'

    def mode(self):
        return 'play' if self.rng.random() < self.S['play'] else 'auto'

    def do(self, job, n, mode):
        J = BYID[job]; rk = self.rank
        ps, fl, heat = self.odds(job, n)
        mins = PLAY_MIN[job] / self.S['on_jobs'] if mode == 'play' else PLAY_MIN[job] * auto_factor(ps)
        self.st['play_min' if mode == 'play' else 'auto_min'] += mins
        self.tick(mins)
        if J['kind'] != 'hustle':                                 # orders and contracts pay upfront
            pay = self.money(job, ps); self.dirty += pay; self.st['earned'][rk] += pay
        if job in SCORES:
            c = self.count.get((job, n), 0) + 1; self.count[(job, n)] = c
            if c >= 2: self.st['repeats'] += 1
            if c in ATTENTION_AT:
                layer = LAYER.get(job, 'local')
                if layer == 'local' and self.H[n] >= 50: layer = 'city'
                self.st['attention'][layer] += 1
                if layer == 'local': self.H[n] += ATTENTION_HEAT
        self.st['jobs'][rk] += 1; self.st['played'][rk] += mode == 'play'; self.st['months'][rk].add(month_of(self.y))
        ok = self.rng.random() < ps
        if ok:
            self.skill = min(70.0, self.skill + 0.25); self.exp = min(10.0, self.exp + 0.12)
            if J['kind'] == 'hustle':
                take = J['value'] * (1 - KICK[rk]) * STEP[rk]; self.dirty += take; self.st['earned'][rk] += take
            else:
                r = max(1.0, J['base'] / RESPECT_DIV[J['kind']]); self.respect += r
                if rk == 'soldier':
                    self.grade_resp += r
                    if self.grade_resp >= GRADE_RESPECT * (self.grade + 1):
                        self.grade_resp = 0.0; self.grade += 1
            if J['kind'] == 'order': self.orders += 1
            if J['kind'] == 'contract': self.contracts += 1
        else:
            u = self.rng.random() * (1 - ps)
            if u < fl['arrest']:
                self.st['arrests'] += 1; c = arrest_cost(J); self.dirty -= c; self.st['earned'][rk] -= c; self.tick(2.0)
            elif u < fl['arrest'] + fl['injury']:
                self.st['injuries'] += 1; self.dirty -= COST['injury']; self.st['earned'][rk] -= COST['injury']; self.tick(3.0)
        return ok

def climb(seed, strat, end=1940.0):
    rng = random.Random(seed)
    p1 = C1.prologue(rng)
    p = P5(p1, rng, strat)
    res = dict(prologue_h=p1.real_s / 3600)
    since, wait = p.y, None
    while p.y < end:
        p.new_month()
        job, n, i, mode = p.pick()
        p.do(job, n, mode)
        if i is not None and i < len(p.offers): p.offers.pop(i)
        if p.rank == 'associate':
            ok = p.respect >= C1.TEST['soldier_respect'] and (p.orders >= C1.TEST['soldier_orders'] or
                                                             (p.y - since) * 52 >= C1.TEST['soldier_weeks'])
            if ok and wait is None: wait = p.y + rng.expovariate(1 / C1.OPENING_WAIT) / 52
            if wait is not None and p.y >= wait:
                res.update(soldier=p.y, soldier_h=p.real_s / 3600, orders=p.orders)
                p.rank, since, wait, p.month = 'soldier', p.y, None, None; p.respect_at_made = p.respect
        else:
            ok = p.respect >= C1.TEST['capo_respect'] and (p.contracts >= C1.TEST['capo_contracts'] or
                                                          (p.y - since) * 52 >= C1.TEST['capo_weeks'])
            if ok and wait is None: wait = p.y + rng.expovariate(1 / C1.OPENING_WAIT) / 52
            if wait is not None and p.y >= wait:
                res.update(capo=p.y, capo_h=p.real_s / 3600, contracts=p.contracts, grade=p.grade + 1)
                break
    s = p.st
    for rk in ('associate', 'soldier'):
        wk = s['days'][rk] / 7
        res[rk + '_weekly'] = s['earned'][rk] / wk if wk > 0 else None
        mo = max(1, len(s['months'][rk]))
        res[rk + '_jobs_month'] = s['jobs'][rk] / mo
        res[rk + '_played'] = s['played'][rk] / max(1, s['jobs'][rk])
    res.update(repeats=s['repeats'], attention=sum(s['attention'].values()), arrests=s['arrests'],
               auto_share_time=s['auto_min'] / max(1e-9, s['auto_min'] + s['play_min']))
    return res

def date(y):
    if y is None: return 'never'
    m = int((y - int(y)) * 12)
    return ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October',
            'November', 'December'][m] + ' ' + str(int(y))

def summarize(rows):
    def med(k):
        xs = [r[k] for r in rows if r.get(k) is not None]
        return st.median(xs) if xs else None
    def q(k, a):
        xs = sorted(r[k] for r in rows if r.get(k) is not None)
        return xs[int(a * (len(xs) - 1))] if xs else None
    out = {k: med(k) for k in ('prologue_h', 'soldier', 'soldier_h', 'capo', 'capo_h', 'orders', 'contracts', 'grade',
                               'associate_weekly', 'soldier_weekly', 'associate_jobs_month', 'soldier_jobs_month',
                               'associate_played', 'soldier_played', 'repeats', 'attention', 'arrests', 'auto_share_time')}
    out['made_share'] = sum(1 for r in rows if 'soldier' in r) / len(rows)
    out['capo_share'] = sum(1 for r in rows if 'capo' in r) / len(rows)
    for k in ('soldier', 'capo', 'associate_weekly', 'soldier_weekly'):
        out[k + '_q'] = (q(k, 0.1), q(k, 0.9))
    return out

def main(n=400, out_dir=None):
    out_dir = out_dir or os.path.join(_ROOT, 'econ_out', 'v4')
    R = {}
    for strat in STRATS:
        rows = [climb(5000 + s, strat) for s in range(n)]
        R[strat] = summarize(rows)
    json.dump(R, open(os.path.join(out_dir, 'career5_summary.json'), 'w'), indent=1, sort_keys=True)
    L = ['# Career simulation 5: the player\'s months on the clock', '',
         '%d players a strategy on the Staten Island route, to capo or 1940. Money in 1931 dollars a game week; '
         'hours are real time at x1 from the start of the prologue.' % n, '',
         '| Player | Made | Hours | Capo | Hours | Orders / contracts a month | Played | Associate $/wk | Soldier $/wk | Repeats | Attention | Arrests |',
         '|---|---|---|---|---|---|---|---|---|---|---|---|']
    def f(x, fmt):
        return 'none' if x is None else fmt % x
    for strat, s in R.items():
        L.append('| %s | %s | %s | %s | %s | %s / %s | %s / %s | %s | %s | %s | %s | %s |' % (
            strat, date(s['soldier']), f(s['soldier_h'], '%.1f'), date(s['capo']), f(s['capo_h'], '%.1f'),
            f(s['associate_jobs_month'], '%.1f'), f(s['soldier_jobs_month'], '%.1f'),
            f(100 * s['associate_played'], '%d%%'), f(100 * s['soldier_played'], '%d%%'),
            f(s['associate_weekly'], '%.0f'), f(s['soldier_weekly'], '%.0f'), f(s['repeats'], '%.1f'),
            f(s['attention'], '%.1f'), f(s['arrests'], '%.0f')))
    L += ['', 'Made and capo are medians (10th to 90th percentile: ' + '; '.join(
        '%s %s to %s, capo %s to %s' % (k, date(v['soldier_q'][0]), date(v['soldier_q'][1]), date(v['capo_q'][0]),
                                         date(v['capo_q'][1])) for k, v in R.items()) + ').']
    open(os.path.join(out_dir, 'career5.md'), 'w').write('\n'.join(L) + '\n')
    return R

if __name__ == '__main__':
    R = main(int(sys.argv[1]) if len(sys.argv) > 1 else 400)
    print(open(os.path.join(_ROOT, 'econ_out', 'v4', 'career5.md')).read())
