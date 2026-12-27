"""Simulation v3: draft 1.2's rules on v2's city, shaped toward the intended implementation (design §13.1).

Where v3 stands against §13.1:
- Deterministic. Every draw v3 adds comes from its own named, seeded stream, so a rule switched on or off
  doesn't shift the others' draws. The neighborhoods' hideout sets are insertion-ordered: v2 iterates them,
  and a plain set's order follows Python's string hashing, which changes from process to process.
  A state hash is taken every year (self.trace).
- Command-driven. v3's own decisions (kit, cars, hired men, Lansky's stakes, sabotage) are Cmd records,
  issued by the AI and carried out by apply(). With the AI off and the log fed back, a run must reproduce
  every hash (harness.py checks it). v2's decisions (building, expansion, recruiting, shop modes) are still
  made inside its step: they are the next to become commands.
- Data-driven. The 1.2 rules and v3's assumptions live in data/rules_v12.json.
Money in 1931 dollars, as in v2.
"""
import os, sys, json, math, random, hashlib
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
from collections import namedtuple
sys.path.insert(0, _ROOT + '/scripts/econ')
sys.path.insert(0, _ROOT + '/scripts/econ2')
from city2 import (City2, NB, FAM, D, interp, pros, yfrac, MEN_TAKE, STAPLES, CONSTRUCTION_CYCLE, class_mix,
                   CITY_BUILD_PER_CITIZEN, CLASS_LOADS, LOCAL, BOROUGHS, PRODUCTION)

HERE = os.path.dirname(os.path.abspath(__file__))
RULES = json.load(open(os.path.join(HERE, 'data', 'rules_v12.json')))
Cmd = namedtuple('Cmd', 'week fam kind args')

V3 = dict(
    hoard_era=True,          # the hoard line tightens in 1970 and 1986
    early_staples=True,      # 1% a year for staples under invented names
    ellis_all=False,         # every staple (the Ellis Island setting)
    protection='tenth',      # none | tenth | plus3 | crews (rules: protection.variants)
    union_follows=True,      # the union local's take follows construction
    club=True,               # the concrete club, 1977 to April 1985
    fed_union=True,          # union take draws federal heat from 1970
    prod_staff=True,         # production's men and guards as a weekly cost
    gear=True,               # kit, vests, ammunition and cars bought and replaced
    stakes=None,             # Lansky's stakes: None, or the yearly return paid on a stake (e.g. 0.05)
    stakes_force=False,      # buy stakes even when the return is below the hurdle
    overthrow='shops',       # shops (v2) | earnings | sabotage
    runaway=None,            # a family that tries to run away (rules: runaway)
    sab_all=True,            # with overthrow 'sabotage': every family sabotages (False: only the runaway)
    respect=True,            # track family respect as the sum of made men's respect
    respect_recruit=False,   # the bus recruits split by income and respect, half each
    chair_by='power',        # power (v2) | respect
    ai=True,                 # False: v3's AI is off and `replay` supplies its commands
)

class OSet(dict):
    """A set that iterates in insertion order, whatever the string hashing."""
    def __init__(self, it=()): super().__init__((k, None) for k in it)
    def add(self, k): self[k] = None
    def discard(self, k): self.pop(k, None)
    def remove(self, k): del self[k]

def at(table, y):
    """A step table [[from, value], ...]: the last value whose start is not after y."""
    v = table[0][1]
    for a, b in table:
        if y >= a: v = b
    return v

def odds(margin, scale=15.0):
    return min(0.95, max(0.05, 1.0 / (1.0 + math.exp(-margin / scale))))

ACT_START = sorted(RULES['acts'].values())
def act_index(y):
    return sum(1 for a in ACT_START if y >= a) - 1          # 0 for Act I ... 5 for Act VI

class City3(City2):
    def __init__(self, seed=1, pv=None, v3=None, replay=None, **kw):
        super().__init__(seed=seed, pv=pv, **kw)
        self.v3 = dict(V3); self.v3.update(v3 or {})
        self.R = RULES
        self.seed = seed
        self.rs = {s: random.Random('%s:%s' % (seed, s)) for s in ('staples', 'sabotage', 'stakes')}
        self.hideout = {n: OSet() for n in NB}
        self.hoard_heat0 = self.pv['hoard_heat']
        self.real_names = {tuple(x) for x in RULES['staples']['real_names']}
        self.cmds, self.trace = [], []
        self.replay = {}
        for c in (replay or []): self.replay.setdefault(c.week, []).append(c)
        if self.v3['overthrow'] in ('earnings', 'sabotage'): self.pv['squeeze_weeks'] = 10 ** 9
        self.sq3 = {n: {} for n in NB}
        self.sab_next = {}
        self.APPETITE = dict(self.APPETITE)
        if self.v3['runaway']: self.APPETITE[self.v3['runaway']] = RULES['runaway']['appetite']
        self.kit = {f: {k: float(q) for k, q in self.kit_need(f).items()} for f in FAM}   # the families start armed
        self.chairs = [(1931.5, self.chair)]
        self.stake = {f: [] for f in FAM}
        self.resp = {f: dict(n=self.f[f].soldiers, R=self.f[f].soldiers * RULES['respect']['start'] * 2) for f in FAM}
        self.m3 = {f: {} for f in FAM}
        self.w3 = dict(early_staples=0, sabotage=0, exposed=0, takeovers3=0, havana_lost=0.0)
        self.peak = {f: 0.0 for f in FAM}; self.over3 = {f: 0 for f in FAM}; self.coal = {f: 0 for f in FAM}

    # ------------------------------------------------------------------ the week
    def step(self):
        wk = self.week; y = yfrac(wk); P = pros(y); v = self.v3
        if v['hoard_era']:
            self.pv['hoard_weeks'] = at(RULES['hoard']['weeks'], y)
            self.pv['hoard_heat'] = self.hoard_heat0 * at(RULES['hoard']['heat_mult'], y)
        if v['early_staples']: self._early_staples(y)
        meeting = self.next_meeting
        row = super().step()
        rec = row['fam']
        if self.next_meeting != meeting:
            if v['chair_by'] == 'respect':
                self.chair = max(FAM, key=lambda f: self.fam_respect(f) * (1.02 if f == self.chair else 1.0))
            self.chairs.append((round(y, 2), self.chair))
        self._rules_12(y, P, rec)
        self._world(y, P, rec)
        if v['ai']:
            for f in FAM: self._ai(wk, f, y, P, rec)
        for c in self.replay.get(wk, []): self.apply(c, y, P, rec)
        if v['overthrow'] in ('earnings', 'sabotage'): self._squeeze3(y)
        self._watch(rec)
        if wk % 52 == 0: self.trace.append((wk, self.state_hash()))
        return row

    def run(self, end=1999.99):
        out = super().run(end)
        self.trace.append((self.week, self.state_hash()))
        return out

    # ------------------------------------------------------------------ money moves after v2's week
    def _adj(self, f, rec, key, d, kind):
        """Change one income or cost line after v2 has closed the week, with the treasury's share."""
        if not d: return
        F = self.f[f]; r = rec[f]; keep = 1.0 if self._treasury_pays(key) else 1 - self._mt(f)
        r[key] = r.get(key, 0.0) + d; r['net'] += d; F.inc13[-1] += d
        if kind == 'dirty':
            r['income: dirty'] += d; F.dirty += keep * d; F.dirty_in13[-1] += keep * d
        elif kind == 'clean':
            r['income: clean'] += d; F.clean += keep * d
        else:                                            # a cost, paid in dirty cash first
            r['costs: total'] += d; F.dirty += keep * d
        if F.dirty < 0: F.clean += F.dirty; F.dirty = 0.0
        self._men_adj(f, key, (1 - keep) * d, kind)
        self.m3[f][key] = self.m3[f].get(key, 0.0) + d

    def _men_adj(self, f, key, d, kind):
        """The men's share of a line changed after v2's week, for a layer that keeps it (none in v3)."""
        return None

    def _treasury_pays(self, key):
        """A cost line the treasury pays alone rather than with the men (a hook for later layers; none in v3)."""
        return False

    def _spend(self, f, rec, key, amount, clean_first):
        """A purchase the treasury pays in full (not shared with the men)."""
        F = self.f[f]
        a, b = ('clean', 'dirty') if clean_first else ('dirty', 'clean')
        take = min(amount, getattr(F, a)); setattr(F, a, getattr(F, a) - take)
        setattr(F, b, getattr(F, b) - (amount - take))
        rec[f][key] = rec[f].get(key, 0.0) + amount
        self.m3[f][key] = self.m3[f].get(key, 0.0) + amount

    # ------------------------------------------------------------------ 1.2's rules
    def _early_staples(self, y):
        p = 1 - (1 - RULES['staples']['early_sale_per_year']) ** (1 / 52)
        for n, k, frm, sells in STAPLES:
            if not self.v3['ellis_all'] and (n, k) in self.real_names: continue
            if self.staple[(n, k)] != 'indep' or (sells is not None and y >= sells): continue
            if self.rs['staples'].random() < p:
                self.staple[(n, k)] = 'seller'; self.w3['early_staples'] += 1

    def racket_factor(self, y):
        """Protection's and the union's odds against v2's, by act (§6.3's logistic on the 15-point scale)."""
        pr = RULES['protection']; k = max(0, act_index(y) - 2)
        var = pr['variants'][self.v3['protection']]
        m0 = pr['scale'] * math.log(pr['base_odds'] / (1 - pr['base_odds']))
        power = (pr['base_difficulty'] + m0) * (1 + var['power_step'] * k)
        diff = pr['base_difficulty'] * (1 + var['diff_step'] * k)
        return odds(power - diff, pr['scale']) / odds(m0, pr['scale']), k

    def _rules_12(self, y, P, rec):
        v = self.v3; pr = RULES['protection']
        fac, k = self.racket_factor(y)
        for f, F in self.f.items():
            r = rec[f]
            prot = r.get('rackets: protection', 0.0)
            self._adj(f, rec, 'rackets: protection', prot * (fac - 1), 'dirty')
            if k and prot > 0:
                rk = sum(val for key, val in r.items() if key.startswith('rackets') and val > 0)
                for n in NB:
                    if self.holder[n] == f:
                        self.H[n] = min(100.0, self.H[n] + pr['heat_step'] * k * self._heat_parts[n]['rackets'] * prot / max(1.0, rk))
            if v['union_follows'] or fac != 1.0:
                t = (self.citizens(f, y) / 100) ** 0.5 * P ** 0.6
                base = RULES['union']['net'] * t
                new = base * (interp(CONSTRUCTION_CYCLE, y) / RULES['union']['cycle_mean'] if v['union_follows'] else 1.0) * fac
                self._adj(f, rec, 'singletons', new - base, 'clean')
                self.m3[f]['union'] = self.m3[f].get('union', 0.0) + new; rec[f]['_union'] = new
                if v['fed_union'] and y >= pr['fed_from']: F.heat_fed += pr['fed_coef'] * new / P
            if v['prod_staff']:
                S = RULES['production_staff']; nb = sum(F.prod.values())
                cost = nb * (S['associates'] * S['associate_wage'] + S['guards'] * S['guard_wage']) * P ** 0.8
                self._adj(f, rec, 'costs: production staff', -cost, 'cost')
        cc = RULES['concrete_club']
        if v['club'] and cc['from'] <= y < cc['to'] and not self.pv['late_rackets']:
            pop_tot = sum(self.citizens(b, y) * (5 if b != 'New Jersey' else 4) for b in BOROUGHS)
            units = CITY_BUILD_PER_CITIZEN * pop_tot * interp(CONSTRUCTION_CYCLE, y) * P ** 0.5
            low, high, infra = class_mix(y)
            mats = sum(LOCAL[q] * x for q, x in CLASS_LOADS['high'].items())
            club = cc['rate'] * cc['contract_per_material'] * units * high * mats
            wts = {}
            for f, F in self.f.items():
                hall = 2.0 if (f == 'Manhattan' and y < 1961.0) else 1.5 if f == 'Manhattan' else 1.0
                wts[f] = hall * (0.5 + 0.1 * sum(F.nbhd.values())) + (0.5 if f == self.chair else 0.0)
            tw = sum(wts.values())
            for f in FAM: self._adj(f, rec, 'rackets: concrete club', club * wts[f] / tw, 'dirty')
        if v['respect']:
            Rr = RULES['respect']
            for f, F in self.f.items():
                s = self.resp[f]; S_ = F.soldiers
                if S_ > s['n']: s['R'] += (S_ - s['n']) * Rr['start']
                elif S_ < s['n'] and s['n'] > 0: s['R'] *= S_ / s['n']
                s['n'] = S_
                if S_ > 0: s['R'] = S_ * min(Rr['cap'], s['R'] / S_ + Rr['per_year'] / 52)
                rec[f]['respect'] = self.fam_respect(f)

    def fam_respect(self, f):
        L = RULES['respect']['leaders']
        return self.resp[f]['R'] + L['don'] + L['underboss'] + L['consigliere'] + L['capo'] * L['capos']

    # ------------------------------------------------------------------ the world's side of kit and stakes
    def kit_price(self, f, y):
        A = RULES['arsenal']; p = A['price']; prem = 1 + A['act_premium'] * act_index(y)
        auto = A['black_market_mult'] if y >= A['automatic_black_market_from'] else 1.0
        prim = sum(sh * p[w] * (auto if w == 'thompson' else 1.0) for w, sh in A['soldier_primary'].items())
        sec = sum(sh * p[w] for w, sh in A['secondary'].items())
        war = A['war_mult'] if self.at_war(f, y) else 1.0
        return dict(arms=(prim + sec + A['charges'] * p['dynamite']) * prem * war,
                    vest=p['vest_steel'] * prem * war, side=sec * prem * war)

    def car_price(self, y):
        C = RULES['cars']; prem = 1 + C['act_premium'] * act_index(y)
        ration = 1.5 if 1942.0 <= y < 1946.0 else 1.0
        return (C['new_share'] * C['new'] + (1 - C['new_share']) * C['used']) * prem * ration

    def kit_need(self, f):
        F = self.f[f]; C = RULES['cars']; men = F.soldiers + F.hired
        return dict(arms=men, vests=men * RULES['arsenal']['vest_share'], side=F.associates * RULES['arsenal']['associate_secondary'],
                    cars=math.ceil(men / C['men_per_car']) + C['leaders'], armored=C['don_armored'])

    def _world(self, y, P, rec):
        v = self.v3; A = RULES['arsenal']; C = RULES['cars']
        for f, F in self.f.items():
            if v['gear']:
                K = self.kit[f]; need = self.kit_need(f)
                g, vs, c = 1 / (A['life_years']['gun'] * 52), 1 / (A['life_years']['vest'] * 52), 1 / (C['life_years'] * 52)
                K['arms'] *= 1 - g; K['side'] *= 1 - g; K['vests'] *= 1 - vs; K['cars'] *= 1 - c; K['armored'] *= 1 - c
                for key in ('arms', 'vests', 'side'): K[key] = min(K[key], need[key])     # lost men take their kit with them
                if rec[f].get('federal case'):
                    for key in ('arms', 'side'): K[key] *= 1 - A['seized_per_federal_case']
                men = F.soldiers + F.hired + F.associates * A['associate_secondary']
                boxes = men * A['ammo_boxes_per_man_month']['war' if self.at_war(f, y) else 'peace'] / 4.33
                self._spend(f, rec, 'spend: ammunition', boxes * A['price']['ammo_box'], clean_first=False)
            if v['stakes'] is not None:
                ret = sum(s['price'] for s in self.stake[f] if s['venue'] != 'Havana' or y < RULES['stakes']['venues']['Havana'][1]) * v['stakes'] / 52
                if ret:
                    F.clean += ret; rec[f]['stakes: returns'] = ret
                    self.m3[f]['stakes: returns'] = self.m3[f].get('stakes: returns', 0.0) + ret
                lost = [s for s in self.stake[f] if s['venue'] == 'Havana' and not s.get('lost') and y >= RULES['stakes']['venues']['Havana'][1]]
                for s in lost:
                    s['lost'] = True; self.w3['havana_lost'] += s['price']
                    self.m3[f]['stakes: lost'] = self.m3[f].get('stakes: lost', 0.0) + s['price']

    # ------------------------------------------------------------------ v3's AI: it only issues commands
    def issue(self, c, y, P, rec):
        self.cmds.append(c); self.apply(c, y, P, rec)

    def _ai(self, wk, f, y, P, rec):
        v = self.v3; F = self.f[f]; i = FAM.index(f)
        if v['gear'] and (wk + self.SPH) % 13 == (3 + i) % 13:
            K = self.kit[f]; need = self.kit_need(f)
            buy = {key: max(0.0, need[key] - K[key]) for key in need}
            buy = {key: round(q, 6) for key, q in buy.items() if q >= 0.5}
            if buy: self.issue(Cmd(wk, f, 'KIT', tuple(sorted(buy.items()))), y, P, rec)
        if v['runaway'] == f and F.hired < RULES['runaway']['hired']:
            self.issue(Cmd(wk, f, 'HIRE', (RULES['runaway']['hired'],)), y, P, rec)
        if v['stakes'] is not None and (wk + self.SPH) % 13 == (5 + i) % 13:
            S = RULES['stakes']
            if v['stakes'] >= S['hurdle'] or v['stakes_force']:
                avg = sum(F.inc13) / len(F.inc13)
                price = S['seasons'] * S['weeks_per_season'] * max(0.0, avg)
                reserve = S['reserve_weeks'] * max(500.0, -rec[f].get('costs: total', 0.0))
                for venue, (a, b) in S['venues'].items():
                    held = sum(1 for s in self.stake[f] if s['venue'] == venue)
                    if a <= y < b and held < S['max_per_venue'] and price > 0 and F.clean - reserve >= price:
                        self.issue(Cmd(wk, f, 'STAKE', (venue, round(price, 2))), y, P, rec)
                        break
        sab = (v['overthrow'] == 'sabotage' and v['sab_all']) or (v['runaway'] == f and RULES['runaway']['sabotage'])
        if sab:
            O = RULES['overthrow']
            for n in NB:
                h = self.holder[n]
                if h == f or f not in self.hideout[n] or self.sab_next.get((f, n), 0) > wk: continue
                inc = self.inc_n[n]
                if inc.get(f, 0.0) >= O['sabotage_reach'] * inc.get(h, 0.0) and F.dirty + F.clean >= O['sabotage_cost'] * P ** 0.5:
                    self.issue(Cmd(wk, f, 'SABOTAGE', (n,)), y, P, rec)

    def apply(self, c, y, P, rec):
        f = c.fam; F = self.f[f]
        if c.kind == 'KIT':
            pr = self.kit_price(f, y); cp = self.car_price(y); K = self.kit[f]
            for key, q in c.args:
                if key in ('cars', 'armored'):
                    cost = q * cp * (RULES['cars']['armored_mult'] if key == 'armored' else 1.0)
                    self._spend(f, rec, 'spend: cars', cost, clean_first=True)
                else:
                    unit = pr['arms'] if key == 'arms' else pr['vest'] if key == 'vests' else pr['side']
                    self._spend(f, rec, 'spend: gear', q * unit, clean_first=False)
                K[key] += q
        elif c.kind == 'HIRE':
            F.hired = float(c.args[0])
        elif c.kind == 'STAKE':
            venue, price = c.args
            self._spend(f, rec, 'spend: stakes', price, clean_first=True)
            self.stake[f].append(dict(venue=venue, price=price, y=y))
        elif c.kind == 'SABOTAGE':
            n = c.args[0]; h = self.holder[n]; O = RULES['overthrow']
            self._spend(f, rec, 'spend: sabotage', O['sabotage_cost'] * P ** 0.5, clean_first=False)
            self.sab_next[(f, n)] = c.week + O['sabotage_every']
            self.w3['sabotage'] += 1
            if self.rs['sabotage'].random() < O['exposure']:
                self.w3['exposed'] += 1
                self.hideout[n].discard(f); self.cooldown[(f, n)] = self.week + self.pv['hideout_cooldown']
                self.rel[f][h] = self.rel[h][f] = min(self.rel[f][h], self.rel[f][h] - 20)
                self.log.append((round(y, 2), f, 'sabotage in %s exposed; hideout lost' % n))
            else:
                for (g, k), s in self.shops[n].items():
                    if g == h: s.closed = max(s.closed, O['sabotage_weeks'])
        else:
            raise ValueError(c.kind)

    # ------------------------------------------------------------------ the overthrow, other readings
    def _squeeze3(self, y):
        O = RULES['overthrow']; mode = self.v3['overthrow']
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
                self.sq3[n][g] = self.sq3[n].get(g, 0) + 1 if ok else 0
                if self.sq3[n][g] >= O['weeks']:
                    self._takeover(n, g, h, y); self.sq3[n] = {}; self.w3['takeovers3'] += 1
                    break

    def _expand(self, f, y, P, rec):
        super()._expand(f, y, P, rec)
        if self.v3['runaway'] == f:
            for _ in range(RULES['runaway']['expand_passes'] - 1): super()._expand(f, y, P, rec)

    def recruit(self, y, rec):
        if not self.v3['respect_recruit']: return super().recruit(y, rec)
        w = RULES['respect']['recruit_weight']
        saved = {f: self.f[f].inc13 for f in FAM}
        incs = {f: max(1.0, sum(F.inc13) / max(1, len(F.inc13))) for f, F in self.f.items()}
        ti = sum(incs.values()); fr = {f: self.fam_respect(f) for f in FAM}; tr = sum(fr.values())
        try:
            for f, F in self.f.items(): F.inc13 = [((1 - w) * incs[f] / ti + w * fr[f] / tr) * ti]
            return super().recruit(y, rec)
        finally:
            for f in FAM: self.f[f].inc13 = saved[f]

    def _watch(self, rec):
        for f in FAM:
            s = rec[f].get('power share', 0.0)
            self.peak[f] = max(self.peak[f], s)
            self.over3[f] += s > 1 / 3
            self.coal[f] += bool(rec[f].get('coalition'))

    # ------------------------------------------------------------------ the state hash
    def state_hash(self):
        h = hashlib.sha256()
        for f in FAM:
            F = self.f[f]
            h.update(repr((f, F.clean, F.dirty, F.soldiers, F.hired, F.associates, F.heat_fed, F.heat_city,
                           sorted(self.kit[f].items()), [(s['venue'], s['price']) for s in self.stake[f]])).encode())
        h.update(repr([(n, self.holder[n], list(self.hideout[n]), self.H[n]) for n in NB]).encode())
        h.update(repr(sorted((n + '|' + k, str(v)) for (n, k), v in self.staple.items())).encode())
        h.update(repr([(n, sorted((f + '|' + k, s.mode, s.closed) for (f, k), s in self.shops[n].items())) for n in NB]).encode())
        return h.hexdigest()[:16]
