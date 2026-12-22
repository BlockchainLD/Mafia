"""Data for the economy simulation of Five Families of New York.

Money is in 1931 dollars unless a field says otherwise; the game shows dollars of the day by
scaling with the consumer price index (CPI(year) / CPI(1931)). Laws that fixed a nominal sum
(the $10 medallion, the $200 NFA tax, the $10,000 Bank Secrecy Act line) stay nominal.
Time: one tick is one game week, from Monday 6 July 1931.
"""
import os, re, json, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__))
# The price index and the census populations, with the pages they come from (history_data.json)
HISTORY = json.load(open(os.path.join(HERE, 'history_data.json'), encoding='utf-8'))

def load_cpi():
    return {int(y): float(v) for y, v in HISTORY['cpi']['values'].items()}

def load_census():
    out = {k: {int(y): int(v) for y, v in t.items()} for k, t in HISTORY['census']['values'].items()}
    nj = {}
    for k in [k for k in out if k.startswith('NJ:')]:
        for y, v in out[k].items():
            nj[y] = nj.get(y, 0) + v
    out['New Jersey'] = nj
    return out

CPI = load_cpi()
CENSUS = load_census()
START = dt.date(1931, 7, 6)
END_YEAR = 1999

def week_date(w):
    return START + dt.timedelta(weeks=w)

def yfrac(w):
    d = week_date(w)
    return d.year + (d.timetuple().tm_yday - 1) / 365.25

def interp(table, y):
    ks = sorted(table)
    if y <= ks[0]: return table[ks[0]]
    if y >= ks[-1]: return table[ks[-1]]
    for a, b in zip(ks, ks[1:]):
        if a <= y <= b:
            return table[a] + (table[b] - table[a]) * (y - a) / (b - a)

def price_index(y):
    """Dollars of the day per 1931 dollar (annual CPI, interpolated mid-year)."""
    return interp({k + 0.5: v for k, v in CPI.items()}, y) / CPI[1931]

def pop(borough, y):
    return interp(CENSUS[borough], y)

BOROUGHS = ['Manhattan', 'Bronx', 'Queens', 'Brooklyn', 'Staten Island', 'New Jersey']
FAMILIES = ['Manhattan', 'Bronx', 'Queens', 'Brooklyn', 'Staten Island']
AVG_BOROUGH_1930 = sum(CENSUS[b][1930] for b in FAMILIES) / 5

def trade_index(borough, y):
    """A neighborhood's trade (customers), 100 for an average borough in 1930: it follows the
    borough's census population, damped by a square root, because the map shows the families'
    turf, not every street."""
    return 100 * (pop(borough, y) / AVG_BOROUGH_1930) ** 0.5

ACTS = [('I', 1931.5, 1934.0), ('II', 1934.0, 1939.0), ('III', 1939.0, 1946.0),
        ('IV', 1946.0, 1958.0), ('V', 1958.0, 1971.0), ('VI', 1971.0, 2000.0)]

def act_of(y):
    for name, a, b in ACTS:
        if a <= y < b: return name
    return 'VI'

# ---------------------------------------------------------------- dated rules (fractional years)
D = dict(
    capone=1931.79, gwb=1931.82, lansky_swiss=1932.0, beer=1933.27, repeal=1933.93,
    laguardia=1934.0, slots_seized=1934.3, ocean_dumping_ends=1934.5, nfa=1934.48,
    schultz_dies=1935.81, luciano_jailed=1936.45, haas=1937.25, newark_partition=1937.0,
    queens_college=1937.75, lga_works=1937.75, ffa=1938.5, fair1=1939.33, fair1_end=1940.8,
    lga_opens=1939.92, murder_inc=1940.2, war=1942.0, war_end=1945.67, odwyer=1946.0,
    odwyer_end=1950.67, idlewild=1948.5, fresh_kills=1948.3, kefauver=1950.4, kefauver_end=1951.4,
    mangano=1951.3, wfc=1953.6, ellis_closes=1954.87, airport_recruit=1954.0, containers=1956.3,
    anastasia_dies=1957.82, apalachin=1957.87, gallo=1961.15, gallo_end=1963.5, valachi=1963.75,
    verrazzano=1964.89, fair2=1964.3, fair2_end=1965.8, banana=1964.0, banana_end=1968.5,
    lottery=1967.0, wiretaps=1968.5, gca=1968.8, rico=1970.79, bsa=1970.8, knapp=1970.3,
    knapp_end=1972.9, otb=1971.27, wte=1971.0, new_wave=1965.75, ac_casino=1978.4,
    lufthansa=1978.95, commission_trial=1985.15, mlca=1986.8, broadway=1993.0,
    carting_reform=1996.0, books_closed=1957.87, books_open=1976.0,
)

def era_bribe_mult(y):
    """§8.2: the city's price for bribes, by mayor and era."""
    if y < D['laguardia']: return 0.7          # Tammany
    if y < D['odwyer']: return 1.5             # La Guardia's reform
    if y < D['odwyer_end']: return 0.9         # O'Dwyer
    if D['knapp'] <= y < D['knapp_end'] + 1: return 1.6   # Knapp Commission
    if y >= D['knapp_end'] + 1: return 1.3
    return 1.0

# ---------------------------------------------------------------- items: base prices (1931 dollars)
# Resources come in loads. 'local' is the cost of making a load yourself (farm, timber yard,
# factory); the importing family lands it for IMPORT_SHARE of that.
IMPORT_SHARE = 0.60
RESOURCES = {
    'food':   dict(unit='load', local=60.0, imported_by='Brooklyn'),
    'wood':   dict(unit='load', local=90.0, imported_by='Bronx'),
    'steel':  dict(unit='load', local=150.0, imported_by='Manhattan'),
    'cement': dict(unit='load', local=50.0, imported_by='Queens'),
}
WOOD_CASH_PREMIUM = 1.5      # §7.13: cash price as a multiple of the barter value
CASH_COWS = {
    # raw price at a dock for a family that doesn't import it; the importer pays IMPORT_SHARE of it
    'weed':    dict(unit='bale', full=50.0, cut=1.0, street=110.0, imported_by='Brooklyn'),
    'heroin':  dict(unit='parcel', full=400.0, cut=2.0, street=480.0, imported_by='Queens'),
    'cocaine': dict(unit='parcel', full=300.0, cut=1.6, street=420.0, imported_by='Manhattan'),
}
GOODS = {
    'stolen car (to the chop shop)': 20, 'papered car (chop shop to dealer)': 120,
    'used car (dealership)': 250, 'new car (factory)': 500,
    'liquor case, rum row (to 1933)': 10, 'liquor case, speakeasy (to 1933)': 38,
    'liquor case, licensed wholesale (from 1934)': 12, 'liquor case, bar (from 1934)': 24,
    'jewelry lot, retail': 600, 'jewelry lot, fenced': 180,
    'truckload, retail': 2000, 'truckload, fenced': 600,
    'pistol': 20, 'shotgun': 15, 'rifle': 25, 'Thompson (counter, to June 1934)': 200,
    'ammunition (box)': 1, 'vest, stolen (fence)': 50, 'steel vest (workshop)': 40,
    'ration book (1942-45)': 5, 'taxi medallion (1937, nominal)': 10,
}
FENCE_SHARE = 0.30           # what stolen goods fetch, as a share of retail
FENCE_MARKUP = 0.40          # the Jersey City fence sells at 40% over the going price

# ---------------------------------------------------------------- demand by era (index, 1.0 = design peak)
def era_curve(points, y):
    return interp(points, y)

DRUG_DEMAND = {
    'weed':    {1931: .20, 1945: .15, 1955: .25, 1962: .45, 1968: .85, 1972: 1.0, 1990: 1.0, 1999: .9},
    'heroin':  {1931: .25, 1941: .30, 1942: .10, 1945: .12, 1950: .45, 1960: .90, 1965: 1.0, 1970: .85, 1980: .55, 1990: .45},
    'cocaine': {1931: .15, 1940: .08, 1960: .10, 1970: .35, 1975: .70, 1980: .95, 1985: 1.0, 1990: .85, 1999: .6},
}
GAMBLING_DEMAND = {   # numbers handle index
    1931: 1.0, 1966.99: 1.0, 1967: .80, 1971.2: .80, 1971.3: .65, 1999: .55}
BOOK_DEMAND = {1931: 1.0, 1971.2: 1.0, 1971.3: .55, 1999: .5}
GARBAGE_PER_TRADE = {1931: 1.0, 1945: 1.05, 1960: 1.5, 1980: 2.0, 1999: 2.2}   # loads/week per trade point / 10
CAR_OWNERSHIP = {1931: 1.0, 1941: 1.3, 1942: .9, 1945: .9, 1946: 1.4, 1955: 2.1, 1970: 3.0, 1999: 3.4}
CONSTRUCTION_CYCLE = {   # family and city building activity, 1.0 = postwar boom
    1931: .55, 1933: .45, 1936: .60, 1939: .75, 1941: .60, 1942: .30, 1945: .35, 1946: .80,
    1950: 1.0, 1957: 1.0, 1962: .90, 1970: .80, 1975: .55, 1980: .60, 1985: .75, 1990: .60, 1999: .65}

# ---------------------------------------------------------------- recruits per week by hub and era
HUBS = {
    'Bus station (Jersey City)': {1931: 4.0, 1939.9: 4.0, 1941.9: 1.5, 1945.6: 1.5, 1946: 2.5, 1965.7: 2.5, 1966: 3.0, 1999: 3.0},
    'Ellis Island (its start only)': {1931: 3.0, 1941.9: 3.0, 1942: 1.0, 1945.6: 1.0, 1946: 2.0, 1954.8: 2.0, 1954.9: 0.0, 1999: 0.0},
    'The airport (Queens)': {1931: 0.0, 1953.99: 0.0, 1954: 2.0, 1965.7: 2.0, 1966: 4.0, 1999: 4.0},
    'Hired soldiers (New Jersey; the hit bureau to 1941)': {1931: 1.5, 1936.99: 1.5, 1937: 3.5, 1938: 2.0, 1940.1: 2.0, 1941: 0.5, 1945.6: 0.5, 1946: 1.5, 1999: 1.5},
}
LOCAL_RECRUITS_PER_NBHD = 0.25    # associates recruited locally, per week per neighborhood worked
RECRUIT_SKILL = {'Bus station (Jersey City)': 35, 'Ellis Island (its start only)': 42,
                 'The airport (Queens)': 40, 'Hired soldiers (New Jersey; the hit bureau to 1941)': 50,
                 'local': 33}
