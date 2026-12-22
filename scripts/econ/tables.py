"""Markdown tables for the design document, generated from the simulation's own data (no hand-copied numbers)."""
import sys
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ')
from jobs import JOBS, typical_odds, respect, BYID
from buildings import (STOREFRONTS, FAMILY_BUILDINGS, PRODUCTION, HOUSING, INFRA, COMPOUND_TIERS, SINGLETONS,
                       RACKETS, LAUNDER, storefront_table, mat_cost)
from data import RESOURCES, CASH_COWS, GOODS, HUBS, interp, trade_index, price_index, CPI, FAMILIES, BOROUGHS, IMPORT_SHARE

OUT = _ROOT + '/econ_out/'

def money(v):
    return f'${v:,.0f}'

def mats(m):
    return ', '.join(f'{q} {r}' for r, q in m.items()) if m else '—'

def job_table():
    rows = ['| Job | Tier | Slots | Base | Hours | Heat | Takes | Gives | Value and pay | Respect | Odds |',
            '|---|---|---|---|---|---|---|---|---|---|---|']
    tiers = {0: '0 hustle', 1: '1 order', 2: '2 contract', 3: '3 operation', 4: '4 project', 5: '5 strategy'}
    for j in JOBS:
        if j['id'] == 'toll_collector': tier = '1 hustle'
        else: tier = tiers[j['tier']]
        heat = str(j['heat']).replace('-', '−')
        if j['city']: heat += f", city {j['city']}"
        if j['fed']: heat += f", federal {j['fed']}"
        gives = j['outputs']
        if j['era']:
            a, b = j['era']
            gives += f" ({int(a)} to {int(b)})" if b < 1999 else f" (from {int(a)})"
        p = typical_odds(j)[0]
        val = '; '.join(([money(j['value'])] if j['value'] else []) + ([f"{money(j['pay'])} a man"] if j['pay'] else [])) or '—'
        rs = respect(j) or '—'
        h = j['hours']
        hrs = f'{h // 24} days' if h >= 48 else str(h)
        rows.append(f"| {j['name']} | {tier} | {', '.join(j['slots'])} | {j['base']} | {hrs} | {heat} | {j['inputs'] or '—'} | {gives} | {val} | {rs} | {p:.0%} |")
    return '\n'.join(rows)

def storefront_rows():
    rows = ['| Storefront | Price | Weeks | Trade a week | Input | Wages and rent | Legal profit | Front take | Launders | Pays back |',
            '|---|---|---|---|---|---|---|---|---|---|']
    for r in storefront_table(100):
        S = STOREFRONTS[r['k']]
        inp = f"{S['input'][0]} {S['input'][1]:.0%}" if S['input'][0] else '—'
        front = money(r['front']) if r['front'] >= 1 else '—'
        pb = f"{r['payback_legal']:.0f} weeks" + (f" ({r['payback_front']:.0f} in front mode)" if r['front'] >= 1 else '')
        rows.append(f"| {r['name']} | {money(r['price'])} | {r['weeks']} | {money(r['revenue'])} | {inp} | {S['wage']:.0%} | "
                    f"{money(r['legal'])} | {front} | {money(r['launder'])} | {pb} |")
    return '\n'.join(rows)

def family_rows():
    rows = ['| Building | Price | Weeks | Upkeep a week | What it does |', '|---|---|---|---|---|']
    for k, s in FAMILY_BUILDINGS.items():
        rows.append(f"| {s['name']} | {money(s['price'])} | {s['weeks']} | {money(s['upkeep'])} | {s['output']} |")
    return '\n'.join(rows)

def production_rows():
    rows = ['| Building | Price | Weeks | Upkeep a week | Makes a week | Cost of a load or unit |', '|---|---|---|---|---|---|']
    for k, s in PRODUCTION.items():
        out, q = s['out']
        unit = (s['upkeep'] + sum(RESOURCES[r]['local'] * n for r, n in s['inputs'].items())) / q
        label = {'garbage hauled': 'loads of garbage hauled', 'garbage burned': 'loads of garbage burned',
                 'alcohol cases': 'cases of liquor'}.get(out, out if out in ('cars', 'guns') else 'loads of ' + out)
        rows.append(f"| {s['name']} | {money(s['price'])} | {s['weeks']} | {money(s['upkeep'])} | {q:g} {label} | {money(unit)} |")
    return '\n'.join(rows)

def housing_rows():
    rows = ['| Building | Price | Weeks | Upkeep a week | Rent or effect |', '|---|---|---|---|---|']
    for k, s in HOUSING.items():
        rows.append(f"| {s['name']} | {money(s['price'])} | {s['weeks']} | {money(s['upkeep'])} | {money(s['rent'])} a week from {s['citizens']} households |")
    for k, s in INFRA.items():
        rows.append(f"| {s['name']} | {money(s['price'])} | {s['weeks']} | {money(s['upkeep'])} | {s['effect']} |")
    return '\n'.join(rows)

def singleton_rows():
    rows = ['| Singleton | Price where bought | Net a week | Launders a week | Uses |', '|---|---|---|---|---|']
    for k, s in SINGLETONS.items():
        rows.append(f"| {s['name']} | {money(s['price']) if s['price'] else 'Held at the start, or taken'} | "
                    f"{money(s['net']) if s['net'] else '—'} | {money(s['launder']) if s['launder'] >= 1 else '—'} | {s['uses']} |")
    return '\n'.join(rows)

def compound_rows():
    rows = ['| Tier | Materials | Price | Weeks |', '|---|---|---|---|']
    for k, s in COMPOUND_TIERS.items():
        rows.append(f"| {k} | {mats(s['m'])} | {money(s['price'])} | {s['weeks']} |")
    return '\n'.join(rows)

def hub_rows():
    yrs = [1931, 1943, 1950, 1955, 1960, 1970, 1980]
    rows = ['| Hub | ' + ' | '.join(str(y) for y in yrs) + ' |', '|---|' + '---|' * len(yrs)]
    for h, t in HUBS.items():
        rows.append(f'| {h} | ' + ' | '.join(f'{interp(t, y + 0.5):g}' for y in yrs) + ' |')
    return '\n'.join(rows)

def trade_rows():
    yrs = [1931, 1940, 1950, 1960, 1970, 1980, 1990, 1999]
    rows = ['| Borough | ' + ' | '.join(str(y) for y in yrs) + ' |', '|---|' + '---|' * len(yrs)]
    for b in BOROUGHS:
        rows.append(f'| {b} | ' + ' | '.join(f'{trade_index(b, y):.0f}' for y in yrs) + ' |')
    return '\n'.join(rows)

def cpi_row():
    yrs = [1931, 1933, 1940, 1945, 1950, 1960, 1970, 1980, 1990, 1999]
    return ('| Year | ' + ' | '.join(str(y) for y in yrs) + ' |\n|---|' + '---|' * len(yrs) + '\n| $1 of 1931 | ' +
            ' | '.join(f'${CPI[y] / CPI[1931]:.2f}' for y in yrs) + ' |')

def special_rows():
    from city import special_values
    yrs = [1932, 1937, 1943, 1952, 1966, 1985, 1998]
    names = {}
    for y in yrs:
        for n, d in special_values(y + 0.5).items():
            for k in d: names.setdefault((n, k), None)
    rows = ['| Family | Special interest | ' + ' | '.join(str(y) for y in yrs) + ' |', '|---|---|' + '---|' * len(yrs)]
    for (n, k) in names:
        vals = [special_values(y + 0.5)[n].get(k) for y in yrs]
        label = {'The casino': "The Bronx hotel's casino (§7.12)", 'Fresh Kills (capacity)': 'Fresh Kills landfill, beyond its fees',
                 'The Verrazzano link': "The Verrazzano Bridge's land boom (§3.5)"}.get(k, k)
        rows.append(f'| {n} | {label} | ' + ' | '.join(money(v) if v else '—' for v in vals) + ' |')
    return '\n'.join(rows)

def racket_rows():
    rows = ['| Racket | Fed by | A week, 100 citizens of the usual mix | In the Bronx (4 gamblers in 10) | On Staten Island (3 nightworkers in 10) |',
            '|---|---|---|---|---|']
    mix = {'usual': (1, 2, 7), 'Bronx': (1, 4, 5), 'SI': (3, 2, 5)}
    for k, R in RACKETS.items():
        if R['pool'] <= 0: continue
        if R['who'] == 'nightworkers':
            rows.append(f"| Nightwork | Nightworkers, up to 15 staffing each nightlife front | {money(R['pool'])} a nightworker staffed | — | Staffs its fronts from home |")
            continue
        i = {'gamblers': 1, 'regular': 2}[R['who']]
        v = [money(R['pool'] * 10 * mix[m][i]) for m in ('usual', 'Bronx', 'SI')]
        who = {'gamblers': 'Gamblers', 'regular': 'Regular citizens'}[R['who']]
        rows.append(f"| {k.capitalize()} | {who} | {v[0]} | {v[1]} | {v[2]} |")
    return '\n'.join(rows)

if __name__ == '__main__':
    parts = dict(specials=special_rows(), rackets=racket_rows(), jobs=job_table(), storefronts=storefront_rows(), family=family_rows(), production=production_rows(),
                 housing=housing_rows(), singletons=singleton_rows(), compound=compound_rows(), hubs=hub_rows(),
                 trade=trade_rows(), cpi=cpi_row())
    with open(OUT + 'tables.md', 'w') as f:
        for k, v in parts.items():
            f.write(f'<!-- {k} -->\n{v}\n\n')
    print(open(OUT + 'tables.md').read())
