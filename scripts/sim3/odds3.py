"""The odds harness for draft 1.2 (§6.3, §5.5, §7.10): the formula, command by tier, weapon niches, the age curve
and the capo specialties' sizes. Prints markdown tables; writes econ_out/v3/odds3.md.

Weapon stats, play-style job mixes and the age-curve job rate are proposals (marked so); the rest is the draft's.
"""
import sys, math, itertools
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ')
import jobs as J

def odds(margin, scale=15.0):
    return min(0.95, max(0.05, 1 / (1 + math.exp(-margin / scale))))

FIGHT = {'Wheelman', 'Muscle', 'Shooter'}
def fit(role, slot):
    if role == slot: return 1.0
    return 0.7 if ((role in FIGHT) == (slot in FIGHT)) else 0.4

def age_mult(age):                     # fighting slots only: 1.0 under 30, a tenth less each decade after
    return 1.0 if age < 30 else max(0.4, 1.0 - 0.1 * (age - 30) / 10)

def power(men, leader_exp=0, tiers_up=0, intel=0, plan=0, heat_pen=0):
    """men: (role, slot, skill, exp, health, age, gear, trait_step)."""
    p = 0.0
    for role, slot, skill, exp, health, age, gear, trait in men:
        a = age_mult(age) if slot in FIGHT else 1.0
        p += skill * fit(role, slot) * health * a * gear * (1 + trait) + exp
    return p + leader_exp * tiers_up + intel + plan - heat_pen

out = []
def table(head, rows):
    out.append('| ' + ' | '.join(head) + ' |'); out.append('|' + '---|' * len(head))
    for r in rows: out.append('| ' + ' | '.join(str(x) for x in r) + ' |')
    out.append('')

# ---------------------------------------------------------------- A. the §6.3 example
crew = [('Wheelman', 'Wheelman', 62, 6, 1, 28, 1, 0), ('Muscle', 'Shooter', 50, 4, 1, 28, 1, 0), ('Earner', 'Muscle', 30, 1, 1, 28, 1, 0)]
diff = 90 * 1.2
p1 = power(crew, 8, 1, intel=8, heat_pen=9)
better = crew[:2] + [('Muscle', 'Muscle', 50, 4, 1, 28, 1, 0)]
p2 = power(better, 8, 1, intel=8, heat_pen=9)
p3 = power(crew, 8, 0, intel=0, heat_pen=9)
out.append('## A. The worked example of §6.3\n')
table(['Case', 'Power', 'Difficulty', 'Odds', 'Draft says'],
      [['As written', round(p1), round(diff), '%.0f%%' % (100 * odds(p1 - diff)), '78%'],
       ['A Muscle (50, experience 4) in the Muscle slot', round(p2), round(diff), '%.0f%%' % (100 * odds(p2 - diff)), '95% cap'],
       ['Unscouted, under a soldier', round(p3), round(diff), '%.0f%%' % (100 * odds(p3 - diff)), '55%']])

# ---------------------------------------------------------------- B. command by tier over the catalog
def cat_odds(job, leader_exp, k, scouted):
    skill, exp = J.TYPICAL[min(job['tier'], 5)]
    men = [(r, r, skill, exp, 1, 28, 1, 0) for r in job['slots']]
    pw = power(men, leader_exp, k, intel=8 if scouted else 0, plan=5 if scouted else 0)
    return odds(pw - job['base'])

jobs = [j for j in J.JOBS if j['kind'] in ('order', 'contract', 'operation') and 1 <= j['tier'] <= 4]
rows = []
for k in range(0, 5):
    for e in (5, 8, 10):
        if k == 0 and e != 5: continue
        ok = [j for j in jobs if j['tier'] + k <= 5]
        if not ok: continue
        o = [cat_odds(j, e, k, False) for j in ok]; s = [cat_odds(j, e, k, True) for j in ok]
        cap = sum(1 for x in s if x >= 0.95) / len(s)
        rows.append([k, e if k else '—', len(ok), '%.0f%%' % (100 * sum(o) / len(o)), '%.0f%%' % (100 * sum(s) / len(s)), '%.0f%%' % (100 * cap)])
old = [J.typical_odds(j, led_up=True, heat=30)[0] for j in jobs]
out.append('## B. Command: the leader\'s experience once per tier above the job\n')
out.append('Typical crews of each job\'s tier (the catalog\'s orders, contracts and operations, tiers 1 to 4), heat at par.\n')
table(['Tiers above', 'Leader\'s experience', 'Jobs', 'Mean odds, unscouted', 'Mean odds, scouted', 'Scouted jobs at the 95% cap'], rows)
out.append('For comparison, the old flat +10 for a leader one rank up gave %.0f%% unscouted.\n' % (100 * sum(old) / len(old)))

# ---------------------------------------------------------------- C. weapon niches (proposed stats)
W = {  # attack, fit to (close, medium, long), men hit a round, concealment (1 = a pocket), noise (0 silent .. 1 loudest)
    'Melee':       dict(atk=0.70, rng=(1.0, 0.0, 0.0), hits=1.0, conceal=1.0, noise=0.0),
    'Pistol':      dict(atk=0.75, rng=(0.9, 0.7, 0.2), hits=1.0, conceal=0.8, noise=0.6),
    'Shotgun':     dict(atk=1.35, rng=(1.0, 0.45, 0.1), hits=1.8, conceal=0.4, noise=0.7),
    'Machine gun': dict(atk=1.35, rng=(0.8, 1.0, 0.45), hits=2.2, conceal=0.1, noise=1.0),
    'Rifle':       dict(atk=1.20, rng=(0.45, 0.85, 1.0), hits=1.0, conceal=0.1, noise=0.7),
    'Explosive':   dict(atk=1.15, rng=(0.6, 1.0, 0.0), hits=2.5, conceal=0.6, noise=1.0),
}
QUIET, BLAST_COST, BLAST_COVER, COVER = 0.6, 0.6, 1.5, 0.7   # noise's cost; explosives' city heat and bystanders; cover
RANGES = ('close', 'medium', 'long')
def wscore(w, rng, foes, quiet, stop, cover, charges_left=True):
    s = W[w]; r = RANGES.index(rng)
    v = s['atk'] * s['rng'][r] * min(foes, s['hits'])
    if w == 'Explosive':
        if not charges_left: return 0.0
        v *= BLAST_COST * (BLAST_COVER if cover else 1.0)   # city heat and bystanders; it cancels cover
    elif cover: v *= COVER
    if quiet: v *= 1 - QUIET * s['noise']       # the police come sooner
    if stop: v *= s['conceal']                  # what a stop finds is taken
    return v
grid = list(itertools.product(RANGES, (1, 3), (False, True), (False, True), (False, True)))
wins = {w: 0 for w in W}; where = {w: [] for w in W}
for rng, foes, quiet, stop, cover in grid:
    best = max(W, key=lambda w: wscore(w, rng, foes, quiet, stop, cover))
    wins[best] += 1
    where[best].append('%s, %d %s%s%s%s' % (rng, foes, 'man' if foes == 1 else 'men', ', quiet' if quiet else '', ', past a stop' if stop else '', ', behind cover' if cover else ''))
out.append('## C. Weapon niches (proposed stats)\n')
table(['Type', 'Attack', 'Close / medium / long', 'Men hit a round', 'Concealment', 'Noise', 'Best in', 'Example'],
      [[w, s['atk'], ' / '.join(str(x) for x in s['rng']), s['hits'], s['conceal'], s['noise'],
        '%d of %d' % (wins[w], len(grid)), where[w][0] if where[w] else '—'] for w, s in W.items()])
# by role: weapon fit 1.0 preferred, 0.75 other, Shooters 0.9 other
PREF = {'Muscle': {'Melee', 'Shotgun'}, 'Shooter': {'Rifle', 'Pistol'}, 'Wheelman': {'Machine gun', 'Explosive'},
        'Earner': {'Pistol', 'Melee'}, 'Fixer': {'Shotgun', 'Machine gun'}, 'Specialist': {'Explosive', 'Rifle'}}
def wfit(role, w): return 1.0 if w in PREF[role] else (0.9 if role == 'Shooter' else 0.75)
rr = []
for role in PREF:
    c = {w: 0 for w in W}
    for g in grid:
        c[max(W, key=lambda w: wscore(w, *g) * wfit(role, w))] += 1
    rr.append([role] + ['%d' % c[w] for w in W])
out.append('Each role\'s best weapon across the same %d situations, with weapon fit:\n' % len(grid))
table(['Role'] + list(W), rr)

# ---------------------------------------------------------------- D. age, experience and health
def exp_rate(age):                     # experience gained, by age (draft: x0.75 under 25 to x1.5 from 45)
    return 0.75 if age < 25 else (1.0 if age < 35 else 1.25 if age < 45 else 1.5)
rows = []
for jobs_yr in (12, 25):
    lvl, succ = 0.0, 0.0
    curve = {}
    for age10 in range(200, 651):
        age = age10 / 10
        succ += jobs_yr / 10 * 0.75 * exp_rate(age) * 1.0
        lvl = min(10.0, succ / 10)
        curve[age10] = lvl
    for age in (20, 25, 30, 35, 40, 50, 60):
        L = curve[age * 10]
        rows.append([jobs_yr, age, round(L, 1), round(52 * age_mult(age) + L, 1), round(52 + L, 1)])
out.append('## D. Age and experience (a soldier of skill 52 who starts at 20; 75% success)\n')
out.append('Proposal used: a level per ten successes, at the draft\'s age rates (x0.75 under 25, x1.0 to 35, x1.25 to 45, x1.5 after).\n')
table(['Jobs a year', 'Age', 'Experience level', 'Power in a fighting slot', 'Power in an earning slot'], rows)

# ---------------------------------------------------------------- E. capo specialties: bonus sizes that keep them sideways
MIX = {  # share of a crew's work by job family in each style of play (proposal)
    'earning':  dict(Enforcer=0.20, Earner=0.30, Smuggler=0.15, Fixer=0.15, Specialist=0.15, **{'War captain': 0.05}),
    'balanced': dict(Enforcer=0.20, Earner=0.20, Smuggler=0.15, Fixer=0.15, Specialist=0.15, **{'War captain': 0.15}),
    'war':      dict(Enforcer=0.20, Earner=0.10, Smuggler=0.10, Fixer=0.10, Specialist=0.10, **{'War captain': 0.40}),
}
avg = {s: sum(MIX[p][s] for p in MIX) / 3 for s in MIX['earning']}
base = 0.10
size = {s: round(base * max(avg.values()) / avg[s], 3) for s in avg}
rows = []
for s in avg:
    vals = {p: MIX[p][s] * size[s] for p in MIX}
    rows.append([s, '+%.0f%%' % (100 * size[s]), *['%.1f%%' % (100 * vals[p]) for p in MIX], '%.2f%%' % (100 * sum(vals.values()) / 3)])
flat = {s: sum(MIX[p][s] * base for p in MIX) / 3 for s in avg}
spread_flat = (max(flat.values()) - min(flat.values())) / max(flat.values())
out.append('## E. Capo specialties: crew bonuses sized to their share of the work (proposal)\n')
out.append('A flat +10%% for every specialty leaves them %.0f%% apart in average value; sizing each bonus to its job family\'s share evens them:\n' % (100 * spread_flat))
table(['Specialty', 'Crew bonus', 'Value, earning play', 'Balanced', 'War', 'Average'], rows)

text = '\n'.join(out)
open(_ROOT + '/econ_out/v3/odds3.md', 'w').write(text)
print(text)
