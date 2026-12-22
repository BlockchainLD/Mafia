"""Level-1 buildings for the economy simulation (1931 dollars, one game week per tick).

Every figure is a level-1 starting value. A building's price is its plot, its materials at the
base prices (data.RESOURCES) and the construction company's labor, so building demand drives the
resource markets. 'pool' is what an average neighborhood of 100 citizens (default mix, 70 regular)
spends a week on that storefront type; a shop's legal revenue is its share of the pool.
"""
import sys
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ')
from data import RESOURCES

MAT_PRICE = {k: v['local'] for k, v in RESOURCES.items()}

def mat_cost(m):
    return sum(MAT_PRICE[k] * q for k, q in m.items())

def price_of(m, plot, labor_share=0.5, extra=0):
    """Plot + materials + labor (half the materials' cost) + fittings."""
    return round((plot + mat_cost(m) * (1 + labor_share) + extra) / 50) * 50

# laundering capacity as a share of legal revenue, by the class the design gives each type (§7.4)
LAUNDER = {'low': 0.25, 'low-med': 0.4, 'med': 0.6, 'med-high': 0.8, 'high': 1.2}

# ---------------------------------------------------------------- storefronts (§7.4)
# pool: weekly spending per 100 citizens; indep: independents of the type in a 1931 neighborhood;
# input: (resource or good, share of revenue spent on it); staff: weekly wages and rent;
# rackets: what front mode runs here (racket weights for the share of each racket's take);
# heat: weekly heat in front mode.
STOREFRONTS = {
 'restaurant': dict(name='Restaurant', m=dict(wood=8, cement=6), plot=700, extra=600, weeks=6,
                    pool=1000, indep=3, input=('food', .30), staff=95, launder='med-high',
                    rackets={'card games': 1.0}, heat=1),
 'jewelry':    dict(name='Jewelry store', m=dict(wood=6, cement=4, steel=2), plot=800, extra=1800, weeks=6,
                    pool=320, indep=1, input=('jewelry', .45), staff=55, launder='high',
                    rackets={'fencing': 1.0}, heat=2),
 'butcher':    dict(name='Butcher shop', m=dict(wood=6, cement=4), plot=500, extra=300, weeks=4,
                    pool=650, indep=2, input=('food', .45), staff=70, launder='med',
                    rackets={'loansharking': 1.0}, heat=2),
 'grocery':    dict(name='Grocery', m=dict(wood=6, cement=4), plot=500, extra=200, weeks=4,
                    pool=760, indep=3, input=('food', .50), staff=60, launder='med',
                    rackets={'fencing': .5, 'numbers': .5}, heat=1),
 'flower':     dict(name='Flower shop', m=dict(wood=4, cement=3), plot=400, extra=150, weeks=3,
                    pool=170, indep=1, input=('food', .35), staff=30, launder='low-med',
                    rackets={'numbers': .5, 'weed': 1.0}, heat=1),
 'barber':     dict(name='Barbershop', m=dict(wood=4, cement=3), plot=400, extra=150, weeks=3,
                    pool=230, indep=2, input=(None, 0), staff=50, launder='low-med',
                    rackets={'numbers': .5, 'bookmaking': .5, 'card games': .5}, heat=1),
 'bar':        dict(name='Bar', m=dict(wood=6, cement=4), plot=500, extra=400, weeks=4,
                    pool=520, indep=2, input=('alcohol', .40), staff=60, launder='med',
                    rackets={'numbers': .5, 'bookmaking': 1.0}, heat=1),
 'nightlife':  dict(name='Nightlife', m=dict(wood=12, cement=8, steel=2), plot=1000, extra=1500, weeks=8,
                    pool=600, indep=1, input=('alcohol', .30), staff=150, launder='med-high',
                    rackets={'nightwork': 1.0, 'cocaine': 1.0}, heat=3, licensed=True),
 'gun':        dict(name='Gun shop', m=dict(wood=4, cement=4, steel=2), plot=500, extra=900, weeks=4,
                    pool=220, indep=1, input=('guns', .50), staff=35, launder='med',
                    rackets={'guns': 1.0}, heat=2, licensed=True),
 'chop':       dict(name='Chop shop', m=dict(wood=4, cement=6, steel=2), plot=500, extra=500, weeks=4,
                    pool=300, indep=1, input=('cars', .35), staff=55, launder='med',
                    rackets={'stolen cars': 1.0}, heat=2),
 'furniture':  dict(name='Furniture store', m=dict(wood=14, cement=8), plot=900, extra=800, weeks=6,
                    pool=500, indep=1, input=('wood', .35), staff=70, launder='med-high',
                    rackets={'fencing': 1.0}, heat=1),
 'laundromat': dict(name='Laundromat', m=dict(wood=3, cement=3), plot=350, extra=150, weeks=3,
                    pool=150, indep=1, input=(None, 0), staff=30, launder='low', rackets={}, heat=0),
 'pizza':      dict(name='Pizza shop', m=dict(wood=3, cement=3), plot=350, extra=150, weeks=3,
                    pool=200, indep=2, input=('food', .35), staff=35, launder='low',
                    rackets={'heroin': 1.0}, heat=1),
 'diner':      dict(name='Diner', m=dict(wood=3, cement=3), plot=350, extra=150, weeks=3,
                    pool=230, indep=2, input=('food', .35), staff=40, launder='low', rackets={}, heat=0),
 'candy':      dict(name='Candy store', m=dict(wood=3, cement=2), plot=300, extra=100, weeks=2,
                    pool=150, indep=2, input=('food', .30), staff=25, launder='low',
                    rackets={'numbers': 1.0}, heat=1),
 'bakery':     dict(name='Bakery', m=dict(wood=3, cement=3), plot=350, extra=150, weeks=3,
                    pool=180, indep=1, input=('food', .40), staff=35, launder='low', rackets={}, heat=0),
}
for k, s in STOREFRONTS.items():
    s['price'] = price_of(s['m'], s['plot'], extra=s['extra'])

# ---------------------------------------------------------------- rackets: weekly take per neighborhood
# per 100 citizens in 1931, before the outlets' share; 'who' is the citizen group that feeds it.
RACKETS = {
 'numbers':      dict(pool=14.0, who='gamblers', margin=.15, note='a handle of about $95 a gambler a week; the bank keeps 15% after payouts and runners'),
 'bookmaking':   dict(pool=10.0, who='gamblers', margin=.10, note='a handle of about $100 a gambler a week on horses and games; 10% kept'),
 'card games':   dict(pool=6.0, who='gamblers', margin=1.0, note="the house's cut of backroom games"),
 'loansharking': dict(pool=3.5, who='regular', margin=1.0, note='a book of about $70 a citizen at 5% a week'),
 'fencing':      dict(pool=2.5, who='regular', margin=1.0, note="the family fence's edge on hijacked and stolen goods over the Jersey City fence"),
 'nightwork':    dict(pool=20.0, who='nightworkers', margin=1.0, note='per nightworker staffed, up to 15 a nightlife front'),
 'weed':         dict(pool=0.0, who=None, margin=1.0, note='the drug model'),
 'cocaine':      dict(pool=0.0, who=None, margin=1.0, note='the drug model'),
 'heroin':       dict(pool=0.0, who=None, margin=1.0, note='the drug model'),
 'guns':         dict(pool=0.0, who=None, margin=1.0, note='saves the family the counter price'),
 'stolen cars':  dict(pool=0.0, who=None, margin=1.0, note='the car chain'),
}

# ---------------------------------------------------------------- borough singletons (§7.5)
# weekly net to the holder at a borough of average trade (500 citizens), level 1, and what it uses.
SINGLETONS = {
 'dock':          dict(name='Dock', price=None, net=900, uses='cash for shipments; longshoremen', launder=0,
                       note='trade margin; the waterfront tax is paid on everything through it'),
 'construction':  dict(name='Construction company', price=None, net=0, uses='steel, cement, wood; construction workers',
                       launder=0.10, note='builds at cost for its family; 15% margin on work for others'),
 'union':         dict(name='Union local', price=None, net=650, uses='members', launder=0,
                       note='dues skim and payoffs; strikes'),
 'trucking':      dict(name='Trucking company', price=None, net=400, uses='trucks (cars)', launder=300,
                       note='freight between neighborhoods; drivers as eyes'),
 'hotel':         dict(name='Hotel', price=None, net=500, uses='food', launder=600,
                       note='rooms and restaurant; the casino and brothel are upgrades'),
 'casino':        dict(name='Casino (hotel upgrade)', price=12000, net=1400, uses='gamblers; security', launder=1500,
                       note="the Bronx's opens with it"),
 'wholesale':     dict(name='Wholesale market', price=None, net=550, uses='food', launder=400,
                       note="a 10% margin on the borough's food, and sets its price"),
 'dealership':    dict(name='Car dealership', price=9000, net=450, uses='cars', launder=1200,
                       note='papered and new cars for clean revenue'),
 'taxi':          dict(name='Taxi service', price=6000, net=350, uses='cars', launder=500,
                       note='fares; drivers as eyes; medallions from 1937'),
 'hospital':      dict(name='Hospital', price=60000, net=600, uses='food; doctors and nurses', launder=900,
                       note='an infirmary for the owner; neutral until bought'),
 'bank':          dict(name='Bank', price=None, net=500, uses='steel', launder=2500,
                       note="Brooklyn's own; the others influenced through deposits and a stake"),
 'newspaper':     dict(name='Newspaper', price=25000, net=200, uses='wood (paper)', launder=300,
                       note='perception and heat; no family holds one at the start'),
 'university':    dict(name='University', price=None, net=0, uses='cement, steel', launder=0,
                       note='skilled recruits; the best place to recruit and sell'),
}

# ---------------------------------------------------------------- racket sites, family buildings
FAMILY_BUILDINGS = {
 'social_club':  dict(name='Social club', m=dict(wood=8, cement=5), plot=500, extra=400, weeks=5, upkeep=40,
                      output="The crew's headquarters; with a club for every capo, the family's men cover a third more citizens (§7.3)"),
 'safehouse':    dict(name='Safehouse', m=dict(wood=6, cement=4), plot=500, extra=200, weeks=4, upkeep=10,
                      output='Hides 4 units; half the normal rent (about $15 a week)'),
 'hideout':      dict(name='Hideout', m=dict(wood=6, cement=4), plot=600, extra=200, weeks=4, upkeep=15,
                      output='Quarters a small crew and stash outside your territory'),
 'numbers_bank': dict(name='Numbers bank', m=dict(wood=4, cement=3), plot=400, extra=600, weeks=3, upkeep=60,
                      output="Runs the numbers of its neighborhood and the next: the bank's 15%"),
 'grow_house':   dict(name='Grow house', m=dict(wood=4, cement=2), plot=300, extra=400, weeks=3, upkeep=30,
                      output='4 bales of weed a week at about $30 each to make'),
 'still':        dict(name='Still (to 1933)', m=dict(wood=3, cement=2, steel=1), plot=300, extra=300, weeks=2, upkeep=25,
                      output='30 cases a week at about $6 each to make'),
 'cutting_lab':  dict(name='Cutting lab', m=dict(wood=3, cement=3, steel=1), plot=400, extra=1200, weeks=4, upkeep=80,
                      output='Cuts 4 parcels of raw cocaine or heroin a week into street goods'),
 'central_station': dict(name='Central station (from 1937)', m=dict(cement=10, steel=4), plot=1500, extra=2000, weeks=8,
                      upkeep=150, output="Consolidates the borough's medallions into one taxi service: fares +50%"),
}
for k, s in FAMILY_BUILDINGS.items():
    s['price'] = price_of(s['m'], s['plot'], extra=s['extra'])

# ---------------------------------------------------------------- production (underboss, §10.1)
# out: loads (or units) a week at level 1; unit cost of what it makes = (upkeep + inputs) / out.
PRODUCTION = {
 'farm':        dict(name='Farm', m=dict(wood=20, cement=4), plot=1500, extra=500, weeks=8, upkeep=260,
                     inputs={}, out=('food', 5)),
 'fishery':     dict(name='Fishery', m=dict(wood=24, cement=4), plot=1200, extra=900, weeks=8, upkeep=230,
                     inputs={}, out=('food', 4.5)),
 'timber_yard': dict(name='Timber yard', m=dict(wood=6, cement=6), plot=2000, extra=600, weeks=6, upkeep=330,
                     inputs={}, out=('wood', 4)),
 'steel_mill':  dict(name='Steel factory', m=dict(cement=40, steel=30), plot=4000, extra=5000, weeks=26, upkeep=1050,
                     inputs={}, out=('steel', 7)),
 'cement_plant': dict(name='Cement factory', m=dict(cement=20, steel=20), plot=3000, extra=3000, weeks=20, upkeep=500,
                     inputs={}, out=('cement', 10)),
 'car_factory': dict(name='Car factory', m=dict(cement=40, steel=40), plot=4000, extra=8000, weeks=30, upkeep=900,
                     inputs={'steel': 4}, out=('cars', 4)),
 'arms_factory': dict(name='Licensed arms factory (Act IV)', m=dict(cement=20, steel=25), plot=3000, extra=6000, weeks=24,
                     upkeep=500, inputs={'steel': 2}, out=('guns', 40)),
 'carting':     dict(name='Carting company', m=dict(cement=6, steel=4), plot=800, extra=2500, weeks=6, upkeep=250,
                     inputs={}, out=('garbage hauled', 20)),
 'distributor': dict(name='Liquor distributor (from 1934)', m=dict(wood=8, cement=8, steel=2), plot=1500, extra=3000,
                     weeks=8, upkeep=300, inputs={}, out=('alcohol cases', 80)),
 'wte':         dict(name='Waste-to-energy plant (from 1971)', m=dict(cement=300, steel=250), plot=20000, extra=150000,
                     weeks=104, upkeep=4000, inputs={}, out=('garbage burned', 120)),
}
for k, s in PRODUCTION.items():
    s['price'] = price_of(s['m'], s['plot'], extra=s['extra'])

# ---------------------------------------------------------------- housing and infrastructure (§7.3, §10.1)
HOUSING = {
 'rowhouses': dict(name='Rowhouses (low density)', m=dict(wood=30, cement=15), plot=1500, extra=500, weeks=12,
                   upkeep=40, citizens=2, rent=110),
 'walkup':    dict(name='Walk-up apartments (medium)', m=dict(wood=40, cement=30, steel=10), plot=2500, extra=1500, weeks=20,
                   upkeep=90, citizens=4, rent=240),
 'tower':     dict(name='Apartment tower (high)', m=dict(cement=120, steel=90), plot=5000, extra=6000, weeks=52,
                   upkeep=300, citizens=10, rent=760),
 'slum':      dict(name='Slum (as found)', m={}, plot=300, extra=0, weeks=0, upkeep=10, citizens=2, rent=40,
                   note='demolition yields 12 loads of wood'),
}
for k, s in HOUSING.items():
    s['price'] = price_of(s['m'], s['plot'], extra=s['extra']) if s['m'] else s['plot']

INFRA = {
 'streets':    dict(name='Streets and lighting', m=dict(cement=40, steel=6), extra=1000, weeks=12, upkeep=60,
                    effect='Land value +15%; required for medium density'),
 'water':      dict(name='Water and sewer', m=dict(cement=60, steel=20), extra=2000, weeks=20, upkeep=80,
                    effect='Health up; required for high density'),
 'depot':      dict(name='Carting depot', m=dict(cement=12, steel=6), extra=1500, weeks=8, upkeep=120,
                    effect='+30 loads a week of your own garbage collection'),
}
for k, s in INFRA.items():
    s['price'] = price_of(s['m'], 0, extra=s['extra'])

# ---------------------------------------------------------------- the compound (§10.2): materials per tier
COMPOUND_TIERS = {
 'I':   dict(m=dict(wood=40, cement=30), extra=4000, weeks=12),
 'II':  dict(m=dict(wood=60, cement=45), extra=8000, weeks=16),
 'III': dict(m=dict(steel=40, cement=60), extra=15000, weeks=26),
 'IV':  dict(m=dict(steel=70, cement=90), extra=30000, weeks=39),
 'V':   dict(m=dict(steel=80, wood=120), extra=60000, weeks=52),
}
for k, s in COMPOUND_TIERS.items():
    s['price'] = price_of(s['m'], 0, extra=s['extra'])
COMPOUND_BUILDINGS = {   # level 1 of each building opened at that tier, as a share of the tier's mansion price
 'mansion (Don)': 1.0, 'HQ': .5, 'guest house': .6, 'guard house': .4, 'mansion (underboss)': .5,
 'barracks': .4, 'guard towers': .2, 'warehouse': .3, 'walls and gate': .3, 'library': .3, 'armory': .3,
 'workshop': .35, 'garage': .25, 'counting room': .3, 'kitchen and mess': .2, 'infirmary': .35,
 'chapel': .3, 'comms room': .25,
}

if __name__ == '__main__':
    for k, s in STOREFRONTS.items():
        print(f"{s['name']:18s} ${s['price']:6,d}  mats ${mat_cost(s['m']):5.0f}  {s['weeks']} wk")
    for grp in (FAMILY_BUILDINGS, PRODUCTION, HOUSING, INFRA, COMPOUND_TIERS):
        for k, s in grp.items():
            print(f"{s.get('name', k):34s} ${s['price']:8,d}")

# ---------------------------------------------------------------- storefront economics at level 1
# Typical competition: the starting independents. Outlet weights against independent operators for
# each racket (the city's model uses the same numbers).
INDEP_OPS = {'numbers': .8, 'bookmaking': 1.0, 'card games': .8, 'loansharking': .6, 'nightwork': .8, 'fencing': 1.0}
FULL_OUTLETS = {   # a family that holds every outlet type in a neighborhood, and a social club
    'numbers': 4.0, 'bookmaking': 1.5, 'card games': 2.5, 'loansharking': 2.0, 'nightwork': 1.0, 'fencing': 2.5}
CLUB_OUTLET = {'card games': 1.0, 'loansharking': 1.0}   # the crew's social club runs games and a loan book
TARGET_LEGAL_PAYBACK = {'restaurant': 55, 'jewelry': 60, 'butcher': 50, 'grocery': 50, 'flower': 50, 'barber': 45,
                        'bar': 45, 'nightlife': 55, 'gun': 60, 'chop': 50, 'furniture': 60, 'laundromat': 45,
                        'pizza': 45, 'diner': 45, 'candy': 45, 'bakery': 50}
MIX_DEFAULT = (10, 20, 70)    # nightworkers, gamblers, regular per 100 citizens

def legal_revenue(k, citizens=100, regular_share=.7, indep=None, P=1.0, era=1.0):
    S = STOREFRONTS[k]
    pool = S['pool'] * citizens * regular_share / 70 * P * era
    i = S['indep'] if indep is None else indep
    return pool / (1 + 0.8 * i)

def front_income(k, citizens=100, mix=MIX_DEFAULT, P=1.0, outlets=None):
    """The racket take that falls to this shop in front mode: its outlet weight's part of the
    family's share, when the family holds the usual outlets of each racket in the neighborhood."""
    S = STOREFRONTS[k]
    nw, g, reg = (citizens * m / 100 for m in mix)
    tot = 0.0
    for r, wgt in S['rackets'].items():
        R = RACKETS[r]
        if R['pool'] <= 0: continue
        who = {'gamblers': g, 'regular': reg, 'nightworkers': nw}[R['who']]
        full = (outlets or FULL_OUTLETS)[r]
        share = full / (full + INDEP_OPS[r])
        tot += R['pool'] * who * share * (wgt / full) * P ** 0.5
    return tot

def tune_staff():
    """Set each type's weekly staff and rent so that its legal payback hits the target."""
    for k, S in STOREFRONTS.items():
        rev = legal_revenue(k)
        inp = rev * S['input'][1]
        S['staff'] = round(max(10.0, rev - inp - S['price'] / TARGET_LEGAL_PAYBACK[k]))
        S['wage'] = S['staff'] / rev      # wages and rent move with the shop's trade
tune_staff()

def storefront_table(citizens=100):
    rows = []
    for k, S in STOREFRONTS.items():
        rev = legal_revenue(k, citizens)
        inp = rev * S['input'][1]
        legal = rev - inp - S['wage'] * rev
        front = front_income(k, citizens)
        rows.append(dict(k=k, name=S['name'], price=S['price'], weeks=S['weeks'], staff=S['staff'],
                         input=S['input'][0], input_cost=inp, revenue=rev, legal=legal, front=front,
                         launder=rev * LAUNDER[S['launder']], payback_legal=S['price'] / legal if legal > 0 else None,
                         payback_front=S['price'] / (legal + front) if legal + front > 0 else None, heat=S['heat']))
    return rows
