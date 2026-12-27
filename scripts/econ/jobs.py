"""The job catalog and the odds formula (design §6.3), in 1931 dollars.

Each rolled job: tier, kind, slots (role, skill), base difficulty, game hours, heat, violence,
inputs, outputs, the family's value on success (or the doer's take, for a hustle) and the pay per
man for an order or contract. Respect per order or contract = base difficulty / RESPECT_DIV.
"""
import math, random

ROLE_SKILL = {'Muscle': 'muscle', 'Shooter': 'shooting', 'Wheelman': 'driving',
              'Earner': 'earning', 'Fixer': 'fixing', 'Specialist': 'specialist'}
FIGHT = {'Muscle', 'Shooter', 'Wheelman'}
RESPECT_DIV = {'order': 9.0, 'contract': 8.0, 'operation': 8.0}   # set by the career run (career.py)

def fit(role, slot_role):
    if role == slot_role: return 1.0
    if (role in FIGHT) == (slot_role in FIGHT): return 0.7
    return 0.4

def J(id, name, tier, kind, slots, base, hours, heat, value, pay=0, violence=0, city=0, fed=0,
      era=None, target=False, inputs='', outputs='', opp=None, note=''):
    return dict(id=id, name=name, tier=tier, kind=kind, slots=slots, base=base, hours=hours,
                heat=heat, value=value, pay=pay, violence=violence, city=city, fed=fed, era=era,
                target=target, inputs=inputs, outputs=outputs, opp=opp, note=note)

W, M, Sh, E, F, Sp = 'Wheelman', 'Muscle', 'Shooter', 'Earner', 'Fixer', 'Specialist'
# Difficulty is set so that a typical crew of the job's tier, in the right roles, unscouted and led
# at its own tier, succeeds about 85% of the time on routine work, 72% on standard work and 55-65%
# on hard work; targets that differ in guard get their own difficulty (§6.5: the risk sets the haul).
JOBS = [
 # ---- tier 0: citizen hustles (you keep the take; inside a family a hustle kicks up)
 J('steal_car', 'Steal a car', 0, 'hustle', [W], 26, 2, 2, 20, outputs='A car: the chop shop pays $20', opp=8),
 J('liquor_driver', 'Liquor run, as a driver', 0, 'hustle', [W], 28, 6, 2, 30, fed=1, era=(1931.5, 1933.93),
   outputs='$30 from the contact'),
 J('liquor_own', 'Liquor run with your own cases', 0, 'hustle', [W], 34, 8, 3, 300, violence=1, fed=1,
   era=(1931.5, 1933.93), inputs='Up to 20 cases at $10 on rum row', outputs='$25 a case from a speakeasy: up to $300 a run'),
 J('numbers_slips', 'Run numbers slips', 0, 'hustle', [E], 20, 4, 1, 6, outputs="$6, the runner's cut"),
 J('burglary', 'Burglary', 0, 'hustle', [Sp], 34, 3, 3, 35, violence=1, outputs='About $35 in cash and goods, fenced', opp=3),
 J('recruit_contact', 'Recruit a citizen for a contact', 0, 'hustle', [F], 24, 4, 0, 10, outputs="$10 and a contact"),
 J('sell_weed', 'Sell weed', 0, 'hustle', [E], 30, 3, 2, 60, inputs='A bale at $50', outputs='$110 on the street'),
 J('recruit_nightworkers', 'Recruit nightworkers for a cabaret', 0, 'hustle', [F], 24, 4, 1, 15, outputs='$15 a recruit'),
 J('collect_debt', 'Collect a debt for a friend', 0, 'hustle', [M], 26, 2, 2, 15, violence=1, outputs='$15, a fifth of a $75 debt'),
 # ---- tier 1: associate orders (paid upfront, the goods go to the family)
 J('car_theft_family', 'Car theft for the family', 1, 'order', [W], 30, 2, 2, 60, pay=10,
   outputs='A car for the chop shop: $60 to the family once papered and sold', opp=8),
 J('collections', 'Collections', 1, 'order', [M], 30, 3, 1, 60, pay=10, violence=1, outputs='$60 collected'),
 J('deliveries', 'Deliveries', 1, 'order', [W], 18, 3, 1, 25, pay=6, outputs="A load moved: $25 of trucking saved"),
 J('numbers_running', 'Numbers running', 1, 'order', [E], 18, 4, 1, 25, pay=8, outputs="$90 of slips to the bank: $25 of profit"),
 J('street_dealing', 'Street dealing', 1, 'order', [E], 37, 3, 3, 70, pay=10, fed=1, inputs='Two units of product',
   outputs='About $70 of margin'),
 J('recruiting', 'Recruiting', 1, 'order', [F], 30, 4, 0, 40, pay=8,
   outputs='An associate, nightworker, gambler or construction worker'),
 J('lookout', 'Lookout', 1, 'order', [M], 18, 4, 0, 15, pay=5, outputs='+5 to the power of the job it covers'),
 J('scouting', 'Scouting a tip', 1, 'order', [F], 30, 6, 1, 60, pay=10, outputs='A tip: +8 intelligence and +5 planning, and the load named'),
 J('buy_guns', 'Buying guns for the family at a gun shop', 1, 'order', [F], 18, 2, 1, 15, pay=5,
   outputs='Guns at the counter price; from 1938 a record that can be traced'),
 J('ration_stamps', 'Selling ration stamps', 1, 'order', [E], 37, 3, 2, 60, pay=10, fed=1, era=(1942.0, 1945.67), outputs='$60'),
 J('coin_route', 'Service a coin-machine route', 1, 'order', [W], 18, 3, 1, 40, pay=8,
   outputs="A route's vending machines, jukeboxes and pinball machines stocked and emptied: $40 to the family"),
 J('pass_bills', 'Pass counterfeit bills', 1, 'order', [E], 37, 3, 2, 70, pay=10, fed=1, inputs='$100 in bills from a batch',
   outputs="$100 in goods and change at the shops: $70 after the batch's price"),
 J('toll_collector', 'Impersonating a toll collector', 1, 'hustle', [E], 37, 4, 0, 30, city=3, era=(1931.82, 2000),
   outputs="60 cars' tolls at 50 cents: $30"),
 # ---- tier 2: soldier contracts
 J('big_collections', 'Big collections', 2, 'contract', [M, M], 84, 4, 3, 200, pay=25, violence=1, outputs='$200 collected'),
 J('racketeering', 'Racketeering: protection or a union local', 2, 'contract', [M, F], 96, 6, 4, 250, pay=30, violence=1,
   outputs='A big payer on protection, or $250 from a local'),
 J('card_game', 'Run a backroom game for a night', 2, 'contract', [E, E, M], 139, 6, 2, 220, pay=20, outputs="The house's $220"),
 J('bookmaking', 'Take the bets on a big fight or race day', 2, 'contract', [E, E], 84, 8, 2, 180, pay=20,
   outputs="The book's day: about $180 kept"),
 J('cut_parcel', 'Cut a parcel at a cutting lab', 2, 'contract', [Sp, Sp], 84, 8, 3, 300, pay=30, fed=1,
   inputs='A parcel of raw cocaine or heroin', outputs='Street goods: the cut stretches a parcel 1.6 times (cocaine) or 2 times (heroin)'),
 J('escort', 'Escort a shipment', 2, 'contract', [Sh, W], 84, 8, 1, 0, pay=40, violence=1,
   outputs='The load arrives; the odds of hijacking it fall by half'),
 J('forge_papers', 'Forge papers for a stolen car', 2, 'contract', [Sp], 41, 3, 1, 60, pay=15,
   outputs='A stolen car papered: $60 more at the dealership'),
 J('forge_stamps', 'Forge ration stamps', 2, 'contract', [Sp], 45, 6, 2, 120, pay=25, fed=1, era=(1942.0, 1945.67),
   outputs='A batch of books: $120'),
 J('print_bills', 'Print counterfeit bills', 2, 'contract', [Sp, Sp], 96, 8, 2, 330, pay=40, fed=2,
   inputs='Paper, ink and plates, $40', outputs='A batch of $1,000 in bills, sold to passers at a third'),
 J('truck_hijack', 'Cargo hijack: an unguarded truck', 2, 'contract', [W, Sh, M], 90, 8, 6, 300, pay=25, violence=2,
   target=True, outputs='A load: $1,000 at retail, $300 fenced', opp=1.0),
 J('truck_hijack_g', 'Cargo hijack: a guarded truck', 2, 'contract', [W, Sh, M], 150, 8, 8, 750, pay=60, violence=2,
   target=True, outputs='A load: $2,500 at retail, $750 fenced', opp=0.6),
 J('truck_hijack_e', 'Cargo hijack: an escorted truck', 2, 'contract', [W, Sh, M], 190, 8, 10, 1500, pay=120, violence=3,
   target=True, outputs='A load: $5,000 at retail, $1,500 fenced', opp=0.2),
 J('dock_hijack', 'Cargo hijack: at a dock', 2, 'contract', [W, Sh, Sh, M], 210, 10, 10, 900, pay=60, violence=2,
   target=True, outputs='A dock load: $3,000 at retail, $900 fenced; a grievance with the waterfront', opp=0.3),
 J('air_hijack', 'Cargo hijack: air cargo', 2, 'contract', [W, Sh, F, Sp], 230, 12, 10, 1500, pay=90, violence=2, fed=2,
   target=True, era=(1939.92, 2000), outputs='$5,000 at retail, $1,500 fenced', opp=0.2),
 J('jewelry_heist', 'Jewelry heist', 2, 'contract', [Sp, Sh, W], 160, 10, 8, 540, pay=45, violence=2, target=True,
   outputs='Three lots of jewelry: $1,800 at retail, $540 fenced', opp=0.15),
 J('safecracking', 'Crack a safe', 2, 'contract', [Sp, M], 104, 4, 5, 350, pay=45, violence=1, target=True,
   outputs='About $350', opp=0.2),
 J('payroll_robbery', 'Armed robbery of a payroll', 2, 'contract', [Sh, Sh, W], 160, 6, 12, 800, pay=70, violence=3,
   target=True, outputs='About $800', opp=0.1),
 J('rob_game', "Rob a rival's card game or numbers bank", 2, 'contract', [Sh, Sh], 104, 4, 8, 400, pay=50, violence=2,
   outputs='About $400; a grievance'),
 J('bribe_delivery', 'Bribe delivery', 2, 'contract', [F], 30, 3, -2, 0, pay=25, inputs='The bribe',
   outputs='The bribe lands: the relationship rises'),
 J('intimidation', 'Intimidating witnesses or jurors', 2, 'contract', [M, F], 96, 6, 6, 0, pay=50, violence=1, fed=1,
   outputs='+15 to the trial odds; jurors draw 3 federal heat'),
 J('arson', 'Arson and bombing', 2, 'contract', [Sp, W], 104, 8, 0, 400, pay=60, violence=1, city=8,
   outputs='A rival front wrecked, or $400 of insurance'),
 J('hit', 'Sanctioned hit', 2, 'contract', [Sh, Sh, W], 160, 12, 15, 0, pay=250, violence=3, fed=2,
   outputs="The target removed; his guard's power adds to the difficulty"),
 J('hit_associate', 'Hit on an associate or an independent', 2, 'contract', [Sh, Sh], 120, 8, 10, 0, pay=100, violence=3,
   outputs='The target removed; no sanction is needed, but his friends remember'),
 J('blockade', 'Blockade of a bridge or tunnel', 2, 'contract', [M, M, Sh, Sh], 206, 24, 0, 0, pay=40, violence=1, city=12,
   outputs="A rival's route cut for a day"),
 # ---- tier 3: capo operations that are rolled (a capo's crew: skill 55, experience 4)
 J('raid', 'Raid a rival front in your territory', 3, 'operation', [Sh, Sh, M, M], 230, 6, 12, 500, violence=2,
   outputs="Damage, robbery (a week's take and its goods, about $500) or the manager seized; defenders add to the difficulty"),
 J('shakedown', 'Racketeer an independent shop', 3, 'operation', [M, M], 104, 4, 3, 200, violence=1,
   outputs='A payer: 10% of its earnings, about $8 a week; a seller is difficulty 118'),
 J('place_machines', 'Place coin machines in a shop', 3, 'operation', [M, E], 104, 4, 2, 150, violence=1,
   outputs="The shop takes the family's machines: about $6 a week"),
 J('bust_out', "Bust out a debtor's business", 3, 'operation', [E, F], 112, 672, 3, 1200, fed=1,
   inputs="A business whose owner owes the family's book", outputs='Its credit run up and its goods sold off: about $1,200, and then it fails'),
 J('bug_sweep', 'Sweep a front, club or home for bugs', 3, 'operation', [Sp], 58, 6, 0, 0, era=(1968.5, 2000),
   outputs='Finds a planted bug or wire'),
 J('recruiting_drive', 'A recruiting drive at a hub', 3, 'operation', [F, F], 104, 72, 0, 160, inputs='$50',
   outputs="Two to six recruits from the hub's weekly supply; rivals at the hub add to the difficulty"),
 # ---- tiers 4 and 5: rolled projects and strategies (skill 58-60, experience 5-6)
 J('strike', 'Call a strike at a union local', 4, 'project', [F, M], 112, 168, 0, 0, city=6,
   outputs='The trade, dock or route shut until settled'),
 J('gas_tax', 'Run a gasoline-tax scheme', 4, 'project', [F, E], 120, 2160, 0, 0, fed=3, era=(1983.17, 2000),
   outputs="A wholesaler's gasoline sold without the taxes owed on it: about $400 a week kept, while it lasts"),
 J('sabotage', 'Sabotage a rival front, truck or boat', 5, 'strategy', [Sp, W], 126, 8, 6, 0, violence=1,
   outputs='Its output stopped for 2 to 4 weeks'),
 J('plant_informant', 'Plant an informant in a rival family', 5, 'strategy', [F, F], 126, 672, 0, 0, inputs='$300',
   outputs="A level of intelligence on that family each season until exposed; its counter-intelligence adds to the difficulty"),
]
BYID = {j['id']: j for j in JOBS}

# typical men by tier: (skill in the slot's own skill, experience level)
TYPICAL = {0: (35, 0), 1: (42, 2), 2: (52, 3), 3: (55, 4), 4: (58, 5), 5: (60, 6)}

# Played time (§6.7, design values, 27 December 2026): each job's real minutes at x1 when you play it in person, at
# most 5 for a hustle or an order and 10 for a contract or a raid. A job's own length is its played minutes on the
# citizen's clock (§4.1), five minutes to three game days; run automated, it takes 2 + 2 x (its chance of failing)
# times as long (§6.1). Jobs that run on the calendar alone (a drive, a strike, an informant) are not listed.
PLAY_MIN = dict(
    steal_car=4, liquor_driver=5, liquor_own=5, numbers_slips=2, burglary=4, recruit_contact=3, sell_weed=3,
    recruit_nightworkers=3, collect_debt=3,
    car_theft_family=5, collections=4, deliveries=3, numbers_running=4, street_dealing=4, recruiting=4, lookout=3,
    scouting=5, buy_guns=2, ration_stamps=4, toll_collector=4,
    big_collections=4, racketeering=5, card_game=6, bookmaking=5, cut_parcel=5, escort=6, forge_papers=4,
    forge_stamps=5, truck_hijack=5, truck_hijack_g=8, truck_hijack_e=10, dock_hijack=10, air_hijack=10,
    jewelry_heist=8, safecracking=6, payroll_robbery=9, rob_game=6, bribe_delivery=3, intimidation=5, arson=6,
    hit=10, hit_associate=8, raid=10, shakedown=5, bug_sweep=4,
    coin_route=4, pass_bills=3, print_bills=6, place_machines=5)
PACE_DAYS = 0.6                      # game days a minute of play covers on the citizen's clock (100 s a day)
def auto_factor(p):
    """How many times its played time a job takes automated, by its chance of success p."""
    return 2.0 + 2.0 * (1.0 - p)

def logistic(x):
    return 1 / (1 + math.exp(-x))

def success(power, difficulty):
    return min(.95, max(.05, logistic((power - difficulty) / 15)))

def split_failure(p_fail, violence, heat=30, precinct=0.3, armor=0.0, hospital=0.0):
    """Failure split into clean failure, arrest, injury and death (shares of p_fail)."""
    a = min(.6, max(.03, .10 + .0035 * heat - .10 * precinct))
    i = .05 * violence
    d = .02 * violence ** 1.5 * (1 - armor) * (1 - .5 * hospital)
    i += .02 * violence ** 1.5 * (1 - armor) * .5 * hospital
    c = max(.3, 1 - a - i - d)
    tot = a + i + d + c
    return dict(clean=p_fail * c / tot, arrest=p_fail * a / tot, injury=p_fail * i / tot, death=p_fail * d / tot)

def power_of(men, slot_roles, exps, rank_bonus=0, intel=0, plan=0, heat_pen=0):
    """men: list of (role, skill_in_slot_skill, health, gear, trait_step)."""
    p = 0
    for (role, skill, health, gear, trait), sr in zip(men, slot_roles):
        p += skill * fit(role, sr) * health * gear * (1 + trait)
    return p + sum(exps) + rank_bonus + intel + plan - heat_pen

def typical_odds(job, crew='typical', scouted=False, led_up=False, heat=30, opposition=0.0, target_heat=0.0):
    tier = job['tier']
    skill, exp = TYPICAL[min(tier, 5)]
    if crew == 'green': skill, exp = skill - 8, 0
    if crew == 'veteran': skill, exp = skill + 12, min(10, exp + 4)
    n = len(job['slots'])
    men = [(r, skill, 1.0, 1.0, 0.0) for r in job['slots']]
    pw = power_of(men, job['slots'], [exp] * n, rank_bonus=10 if led_up else 0,
                  intel=8 if scouted else 0, plan=5 if scouted else 0, heat_pen=max(0, (heat - 30) / 4))
    diff = job['base'] * (1 + opposition + target_heat)
    ps = success(pw, diff)
    return ps, split_failure(1 - ps, job['violence'], heat), pw, diff

def respect(job):
    if job['kind'] in ('order', 'contract', 'operation'):
        return max(1, round(job['base'] / RESPECT_DIV[job['kind']]))
    return 0

def arrest_cost(job):
    """Bail and a lawyer, by the charge: petty, felony or violent."""
    scale = {0: .5, 1: .75}.get(job['tier'], 1.0)
    if job['violence'] >= 2: return 300 * scale
    if job['violence'] == 1 or job['value'] >= 100 or job['fed']: return 120 * scale
    return 25
COST = dict(injury=40, death=250)    # a doctor and a week out; replacing the man

def ev(job, crew='typical', scouted=False, led_up=False):
    ps, fl, pw, diff = typical_odds(job, crew, scouted, led_up)
    n = len(job['slots'])
    loss = n * (fl['arrest'] * arrest_cost(job) + fl['injury'] * COST['injury'] + fl['death'] * COST['death'])
    heat_cost = (1.5 if job['kind'] == 'hustle' else 3.0) * max(0, job['heat'] + job['city'] + 3 * job['fed'])
    gross = ps * job['value']
    pay = n * job['pay']
    net = gross - pay - loss - heat_cost
    return dict(p=ps, gross=gross, pay=pay, loss=loss, heat_cost=heat_cost, net=net,
                per_hour=net / (job['hours'] * 1.5), fail=fl)

def selftest():
    """The worked example in §6.3."""
    slots = [W, Sh, M]
    men = [(W, 62, 1, 1, 0), (M, 50, 1, 1, 0), (E, 30, 1, 1, 0)]
    pw = power_of(men, slots, [6, 4, 1], rank_bonus=10, intel=8, heat_pen=9)
    diff = 90 * 1.2
    ex = dict(power=round(pw), diff=diff, p=round(success(pw, diff) * 100))
    men2 = [(W, 62, 1, 1, 0), (M, 50, 1, 1, 0), (M, 50, 1, 1, 0)]
    pw2 = power_of(men2, slots, [6, 4, 4], rank_bonus=10, intel=8, heat_pen=9)
    pw3 = power_of(men, slots, [6, 4, 1], rank_bonus=0, intel=0, heat_pen=9)
    ex['p_right_muscle'] = round(success(pw2, diff) * 100)
    ex['p_unscouted_under_soldier'] = round(success(pw3, diff) * 100)
    fl = split_failure(1 - success(pw, diff), 2, heat=42, precinct=0.0)
    ex['split'] = {k: round(v * 100, 1) for k, v in fl.items()}
    return ex

def role_balance():
    """§5.4: each role should be the best choice for about one job in six. A job's best role is the
    one that fills most of its slots (ties share the job)."""
    count = {r: 0.0 for r in ROLE_SKILL}
    rolled = [j for j in JOBS if j['slots']]
    for j in rolled:
        tally = {}
        for r in j['slots']: tally[r] = tally.get(r, 0) + 1
        top = max(tally.values())
        best = [r for r, c in tally.items() if c == top]
        for r in best: count[r] += 1 / len(best)
    return {r: round(c / len(rolled), 3) for r, c in count.items()}, len(rolled)

def calibration(n=10000, seed=7):
    """§14: over 10,000 simulated jobs the odds shown match the outcomes."""
    rng = random.Random(seed)
    rolled = [j for j in JOBS if j['slots']]
    bins = {}
    for _ in range(n):
        j = rng.choice(rolled)
        men = []
        for r in j['slots']:
            role = rng.choice(list(ROLE_SKILL))
            men.append((role, rng.uniform(20, 85), rng.choice([1, 1, 1, .8]), rng.choice([1, 1.1, 1.2]),
                        rng.choice([-.1, -.05, 0, .05, .1, .15])))
        pw = power_of(men, j['slots'], [rng.randint(0, 10) for _ in men], rank_bonus=rng.choice([0, 0, 10, 20]),
                      intel=rng.choice([0, 0, 8]), plan=rng.choice([0, 5]), heat_pen=rng.uniform(0, 15))
        ps = success(pw, j['base'] * (1 + rng.uniform(0, .5)))
        b = min(9, int(ps * 10))
        hit = rng.random() < ps
        s = bins.setdefault(b, [0, 0, 0.0]); s[0] += 1; s[1] += hit; s[2] += ps
    return {b: dict(n=s[0], shown=round(s[2] / s[0] * 100, 1), seen=round(s[1] / s[0] * 100, 1)) for b, s in sorted(bins.items())}

if __name__ == '__main__':
    print(selftest())
    for j in JOBS:
        if not j['slots']: continue
        e = ev(j); g = typical_odds(j, 'green')[0]; v = typical_odds(j, 'veteran', True, True)[0]
        print(f"{j['tier']} {j['id']:22s} base {j['base']:4d} green {g*100:3.0f}% typ {e['p']*100:3.0f}% best {v*100:3.0f}% "
              f"net {e['net']:7.1f} /h {e['per_hour']:6.1f} resp {respect(j)}")
    print(calibration())
    print(role_balance())
