"""Neighborhoods, their commercial pull and their staples, for the second economy simulation.

Citizens stay as in the first simulation (each borough's census, damped, the same in each of its five
neighborhoods). What differs between neighborhoods is commercial pull: how much legal trade a shop there
draws, from foot traffic, offices and transit (design values that average 1.0 in each borough), and the
staples, which are the draft's own table (§7.4) with the year each one can change hands.
"""

# (borough, neighborhood, commercial pull, land value relative to the borough)
NEIGHBORHOODS = [
    ('Manhattan', 'Lower East Side', 0.9, 0.8), ('Manhattan', 'Financial District', 1.3, 1.5),
    ('Manhattan', 'Midtown', 1.6, 1.6), ("Manhattan", "Hell's Kitchen", 0.7, 0.7), ('Manhattan', 'East Harlem', 0.5, 0.4),
    ('Bronx', 'Belmont', 1.1, 1.0), ('Bronx', 'Fordham', 1.4, 1.3), ('Bronx', 'Hunts Point', 0.8, 0.7),
    ('Bronx', 'Morrisania', 1.0, 0.8), ('Bronx', 'Riverdale', 0.7, 1.2),
    ('Queens', 'Ridgewood', 1.0, 0.9), ('Queens', 'Long Island City', 1.2, 1.1), ('Queens', 'Corona', 1.1, 0.9),
    ('Queens', 'North Beach', 0.8, 1.0), ('Queens', 'Ozone Park', 0.9, 1.1),
    ('Brooklyn', 'Bensonhurst', 1.0, 1.0), ('Brooklyn', 'Red Hook', 0.7, 0.7), ('Brooklyn', 'Downtown', 1.5, 1.4),
    ('Brooklyn', 'Williamsburg', 1.0, 1.0), ('Brooklyn', 'Brownsville', 0.8, 0.9),
    ('Staten Island', 'Todt Hill', 0.9, 1.4), ('Staten Island', 'St. George', 1.4, 1.1),
    ('Staten Island', 'Port Richmond', 1.1, 0.9), ('Staten Island', 'Tottenville', 0.8, 0.8),
    ('Staten Island', 'Fresh Kills', 0.8, 0.8),
]
BOROUGH_OF = {n: b for b, n, _, _ in NEIGHBORHOODS}
PULL = {n: c for _, n, c, _ in NEIGHBORHOODS}
LAND_REL = {n: l for _, n, _, l in NEIGHBORHOODS}
BY_BOROUGH = {}
for b, n, _, _ in NEIGHBORHOODS:
    BY_BOROUGH.setdefault(b, []).append(n)

# Staples (§7.4): (neighborhood, storefront type, from, sells) in fractional years. 'from' is when it opens
# (most before 1931); 'sells' is when a retirement, death, sale or closing lets a family buy it (None: never
# within the game). A staple won't sell or pay until then.
STAPLES = [
    ('Lower East Side', 'diner', 1888, 1988.0), ('Lower East Side', 'gun', 1911, None),
    ('Financial District', 'restaurant', 1926, None), ('Financial District', 'bar', 1904, None),
    ('Midtown', 'restaurant', 1921, 1957.0), ('Midtown', 'nightlife', 1929, 1965.0),
    ("Hell's Kitchen", 'grocery', 1893, 1953.0), ("Hell's Kitchen", 'bar', 1868, None),
    ('East Harlem', 'restaurant', 1896, None), ('East Harlem', 'pizza', 1933.0, 1991.0),
    ('Belmont', 'restaurant', 1919, None), ('Fordham', 'nightlife', 1929, 1994.0),
    ('Hunts Point', 'nightlife', 1919, 1989.0), ('Morrisania', 'furniture', 1928, None),
    ('Riverdale', 'restaurant', 1930, 1992.0),
    ('Ridgewood', 'bar', 1924, None), ('Long Island City', 'restaurant', 1910, 1975.0),
    ('Corona', 'candy', 1944.0, None), ('North Beach', 'flower', 1889, 1977.0), ('Ozone Park', 'bar', 1898, 1967.0),
    ('Bensonhurst', 'pizza', 1939.0, None), ('Red Hook', 'bar', 1890, None), ('Red Hook', 'diner', 1922, None),
    ('Downtown', 'restaurant', 1919, 1988.0), ('Downtown', 'diner', 1929, None),
    ('Williamsburg', 'restaurant', 1887, 1950.0), ('Brownsville', 'candy', 1930, None), ('Brownsville', 'jewelry', 1922, 1964.0),
    ('Todt Hill', 'restaurant', 1897, None), ('St. George', 'nightlife', 1929, 1975.0),
    ('Port Richmond', 'bar', 1937.0, None), ('Port Richmond', 'candy', 1949.0, 1966.0),
    ('Tottenville', 'bar', 1859, 1945.0), ('Fresh Kills', 'candy', 1900, 1986.0),
]

# Each family's shops on the first day (the first simulation's counts, §7.4), placed where the draft's
# table puts its rackets; all run as fronts in 1931.
START_PLACES = {
    'Manhattan': dict(bar=['Lower East Side', 'Financial District', 'Midtown', "Hell's Kitchen", 'East Harlem'],
                      nightlife=['Midtown', "Hell's Kitchen"], candy=['Lower East Side', 'East Harlem', "Hell's Kitchen"],
                      restaurant=['Midtown', 'Lower East Side'], chop=["Hell's Kitchen"]),
    'Bronx': dict(candy=['Morrisania', 'Belmont', 'Fordham', 'Hunts Point'], barber=['Morrisania', 'Belmont', 'Fordham', 'Hunts Point'],
                  bar=['Fordham', 'Hunts Point'], restaurant=['Belmont', 'Fordham'], furniture=['Morrisania']),
    'Queens': dict(bar=['Ridgewood', 'Long Island City', 'Ozone Park'], restaurant=['Long Island City'],
                   butcher=['Corona'], grocery=['Corona']),
    'Brooklyn': dict(grocery=['Bensonhurst', 'Red Hook', 'Williamsburg'], butcher=['Bensonhurst', 'Brownsville'],
                     barber=['Bensonhurst', 'Williamsburg'], nightlife=['Downtown'], restaurant=['Downtown'], pizza=['Bensonhurst']),
    'Staten Island': dict(bar=['St. George', 'Port Richmond'], nightlife=['St. George'], restaurant=['St. George'],
                          chop=['Port Richmond']),
}

# Land value, a design curve in 1931 dollars: the Depression's trough, the postwar boom, the fiscal crisis
# of the mid-1970s, the 1980s boom and the early-1990s dip. A plot's price and its housing rent follow it.
LAND = {1931: 1.0, 1933: 0.65, 1936: 0.7, 1940: 0.75, 1945: 0.85, 1950: 1.2, 1955: 1.5, 1960: 1.8, 1965: 2.1,
        1970: 2.3, 1975: 1.9, 1980: 2.2, 1985: 3.0, 1990: 3.3, 1993: 2.8, 1999: 3.6}
# Borough land level (design values): Manhattan dearest; Staten Island cheap until the Verrazzano Bridge.
BOROUGH_LAND = {'Manhattan': {1931: 1.6, 1999: 1.9}, 'Bronx': {1931: 0.9, 1960: 0.9, 1975: 0.7, 1999: 0.75},
                'Queens': {1931: 0.8, 1960: 0.95, 1999: 1.0}, 'Brooklyn': {1931: 1.0, 1999: 0.95},
                'Staten Island': {1931: 0.5, 1963: 0.55, 1966: 0.8, 1999: 0.9}}
# Housing plots a neighborhood offers the families, by the year each can be built on (§10.5 allows two
# blocks from 1946, three from 1958 and four from 1971; the proposal adds one low-density block from 1931).
PLOT_OPENS = [1931.5, 1946.0, 1958.0, 1971.0]
