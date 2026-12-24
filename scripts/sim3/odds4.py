"""The odds of draft 1.3 (§6.3, §5.1, §6.7): skill by role fit, rank points times the act's weight, command a tier
above, intelligence and heat.

    python3 -I odds4.py check     the worked example of §6.3, number by number (a build check)
    python3 -I odds4.py tables    command by tier and the drift by act (econ_out/v4/odds4_tables.json)
"""
import sys, math, json, os
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file

ACT_WEIGHT = [1.0, 1.1, 1.2, 1.3, 1.4, 1.5]          # Act I to VI (§6.3)
DIFFICULTY_STEP = 0.05                                # each act from Act IV, for jobs (§6.7)
FIGHT = {'Wheelman', 'Muscle', 'Shooter'}
ROLES = FIGHT | {'Earner', 'Fixer', 'Specialist'}

def odds(margin, scale=15.0):
    return min(0.95, max(0.05, 1.0 / (1.0 + math.exp(-margin / scale))))

def fit(role, slot):
    """1.0 for the slot's own role, 0.7 for an adjacent one (fighting with fighting, the rest with the rest), else 0.4."""
    assert role in ROLES and slot in ROLES
    if role == slot: return 1.0
    return 0.7 if (role in FIGHT) == (slot in FIGHT) else 0.4

def rank_points(rank):
    """('soldier', 1..10), ('capo', 1..5), ('underboss', 1..2) or ('don', 1); associates and citizens add none."""
    kind, grade = rank
    base, top = {'soldier': (0, 10), 'capo': (10, 5), 'underboss': (15, 2), 'don': (17, 1), 'associate': (0, 0),
                 'citizen': (0, 0)}[kind]
    if top == 0: return 0
    assert 1 <= grade <= top
    return base + grade

def act_difficulty(base, act):
    return base * (1 + DIFFICULTY_STEP * max(0, act - 3))

def command(leader, tiers_above, act):
    """The leader's rank points times the act's weight a tier above the job, and half as much again a tier beyond."""
    if tiers_above < 1: return 0.0
    return rank_points(leader) * ACT_WEIGHT[act - 1] * (1 + 0.5 * (tiers_above - 1))

def power(men, act=1, leader=None, tiers_above=0, intel=0.0, plan=0.0, heat=0.0):
    """men: (role, slot, skill, rank, health, age, gear, trait_step)."""
    p = 0.0
    for role, slot, skill, rank, health, age, gear, trait in men:
        a = 1.0 if slot not in FIGHT or age < 30 else max(0.4, 1.0 - 0.1 * (age - 30) / 10)
        p += skill * fit(role, slot) * health * a * gear * (1 + trait)
        p += rank_points(rank) * ACT_WEIGHT[act - 1]
    if leader is not None: p += command(leader, tiers_above, act)
    return p + intel + plan - heat

# ---------------------------------------------------------------- §6.3's example
SAL = ('Wheelman', 'Wheelman', 62, ('soldier', 6), 1, 28, 1, 0)
TONY = ('Muscle', 'Shooter', 50, ('soldier', 4), 1, 28, 1, 0)
JOEY = ('Earner', 'Muscle', 30, ('soldier', 1), 1, 28, 1, 0)

def check():
    rows = []
    def row(name, p, d, want_p, want_odds):
        o = odds(p - d)
        ok = abs(p - want_p) < 0.051 and round(100 * o) == want_odds
        rows.append(dict(case=name, power=round(p, 1), difficulty=round(d, 1), odds=round(100 * o, 1),
                         draft=dict(power=want_p, odds=want_odds), ok=ok))
    d1 = 90 * 1.2
    row('As written (Act I)', power([SAL, TONY, JOEY], 1, ('capo', 3), 1, intel=8, heat=9), d1, 132, 83)
    muscle = ('Muscle', 'Muscle', 50, ('soldier', 4), 1, 28, 1, 0)
    row("A Muscle (muscle 50, Tony's grade) in Joey's slot", power([SAL, TONY, muscle], 1, ('capo', 3), 1, intel=8, heat=9),
        d1, 173, 95)
    row('Unscouted, under a soldier', power([SAL, TONY, JOEY], 1, ('soldier', 6), 0, intel=0, heat=9), d1, 111, 55)
    row('The same job in Act VI', power([SAL, TONY, JOEY], 6, ('capo', 3), 1, intel=8, heat=9), act_difficulty(d1, 6),
        144, 79)
    raised = [SAL[:3] + (('soldier', 9),) + SAL[4:], TONY[:3] + (('soldier', 7),) + TONY[4:], JOEY[:3] + (('soldier', 4),) + JOEY[4:]]
    row('Act VI, Sal IX, Tony VII, Joey IV under a capo V', power(raised, 6, ('capo', 5), 1, intel=8, heat=9),
        act_difficulty(d1, 6), 160.5, 92)
    return rows

def tables():
    """The odds of §6.3's example job (difficulty 90 x 1.2, scouted: intel 8, heat 9) by act and leader, for its crew as
    in Act I (Sal VI, Tony IV, Joey I) and raised (Sal IX, Tony VII, Joey IV). A typical three-man job of soldiers III
    in their own roles clears the 95% cap in every act, so the example's mixed crew is the one that shows the spread."""
    out = []
    raised = [SAL[:3] + (('soldier', 9),) + SAL[4:], TONY[:3] + (('soldier', 7),) + TONY[4:], JOEY[:3] + (('soldier', 4),) + JOEY[4:]]
    leaders = ((('soldier', 6), 0), (('capo', 1), 1), (('capo', 3), 1), (('capo', 5), 1), (('underboss', 2), 2), (('don', 1), 3))
    for act in range(1, 7):
        d = act_difficulty(90 * 1.2, act)
        for crew_name, crew in (('as in Act I', [SAL, TONY, JOEY]), ('raised', raised)):
            for leader, k in leaders:
                p = power(crew, act, leader, k, intel=8, heat=9)
                out.append(dict(act=act, crew=crew_name, leader=leader, tiers_above=k, power=round(p, 1),
                                difficulty=round(d, 1), odds=round(100 * odds(p - d), 1)))
    return out

if __name__ == '__main__':
    if sys.argv[1:] == ['check']:
        rows = check()
        for r in rows: print('%-50s power %6.1f vs %6.1f  odds %5.1f%%  (draft %s, %s%%)  %s' % (
            r['case'], r['power'], r['difficulty'], r['odds'], r['draft']['power'], r['draft']['odds'], 'ok' if r['ok'] else 'MISMATCH'))
        os.makedirs(_ROOT + '/econ_out/v4', exist_ok=True)
        json.dump(rows, open(_ROOT + '/econ_out/v4/odds4_check.json', 'w'), indent=1)
        sys.exit(0 if all(r['ok'] for r in rows) else 1)
    elif sys.argv[1:] == ['tables']:
        rows = tables()
        for r in rows: print('Act %d  %-11s %-12s %d above  power %6.1f vs %6.1f  odds %5.1f%%' % (
            r['act'], r['crew'], '%s %d' % r['leader'], r['tiers_above'], r['power'], r['difficulty'], r['odds']))
        os.makedirs(_ROOT + '/econ_out/v4', exist_ok=True)
        json.dump(rows, open(_ROOT + '/econ_out/v4/odds4_tables.json', 'w'), indent=1)
