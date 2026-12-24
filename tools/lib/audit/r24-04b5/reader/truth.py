# The MLB numbers this rule uses that no reader has checked, from the raw pitches and Baseball-Reference's saved pages.   python3 -I truth.py LIBDIR MLB.npz BREF_FIELD.html SEASONS_DIR SEED,SEED
import sys, re; sys.path.insert(0, sys.argv[1]); from lib import *
s = open(sys.argv[3], encoding='utf8').read(); print('wild pitches and passed balls a team-game (Baseball-Reference, league rows)')
for r in re.findall(r'<tr[^>]*>(.*?)</tr>', s, re.S):
    c = dict(re.findall(r'data-stat="([^"]+)"[^>]*>(?:<a[^>]*>)?([^<]*)', r)); y = c.get('year_ID', '')
    if ',' not in c.get('G', ',') and c.get('WP', '').isdigit() and y in ('2019','2021','2022','2023','2024','2025','2026'): print('  ', y, 'WP', c['WP'], 'PB', c['PB'], 'G', c['G'], end=''); f = lambda x: float(x.replace(',', '')); print('   -> %.3f + %.3f (as printed over G)' % (f(c['WP']) / f(c['G']), f(c['PB']) / f(c['G'])))
z = np.load(sys.argv[2]); real = z['o'] < 9; ok = real & ~z['bunt']; first = (z['b'] == 0) & (z['s'] == 0); sw = np.isin(z['o'], (3, 4, 5)); K = z['evt'] == 3
print('\nyear   first-pitch swings %, all / without bunts   strikeouts looking %, all / without automatic   K %, BB % (no intentional), HBP %')
for y in list(range(2021, 2027)):
    m = z['y'] == y; e = m & (z['evt'] > 0) & ~z['trunc']; n = e.sum(); nb = n - (e & z['ibb']).sum(); k = m & K
    print(y, '  %.2f / %.2f    %.2f / %.2f    %.2f %.2f %.2f' % (100 * sw[m & first & real].mean(), 100 * sw[m & first & ok].mean(), 100 * (z['o'][k] == 2).mean(), 100 * (z['o'][k & real] == 2).mean(), 100 * k.sum() / nb, 100 * (e & (z['evt'] == 1)).sum() / nb, 100 * (e & (z['evt'] == 2)).sum() / nb))
seeds = [int(x) for x in sys.argv[5].split(',')]; E = {a: eng(sys.argv[4], a, seeds) for a in ('today', 'point')}; M5, M45 = mlb(sys.argv[2], [2025]), mlb(sys.argv[2], [2024, 2025]); M56 = mlb(sys.argv[2], [2025, 2026])
kc = lambda d: d['c'] * 3 + d['g']; tk = lambda d: sub(d, d['tk']); one = lambda d: np.zeros(len(d['c']), int)
print('\nthe six places: ours less MLB at like places, points (my grid)'); 
for nm, r, M, what in (('calls off two', 'off2', M56, 'cs'), ('calls off one', 'off1', M56, 'cs'), ('calls in corner', 'inc', M5, 'cs'), ('swings off two', 'off2', M45, 'sw'), ('swings off one', 'off1', M45, 'sw'), ('swings in corner', 'inc', M45, 'sw')):
    o = []
    for a in ('today', 'point'):
        for st in (.05, .1): mm, ee = (tk(M), tk(E[a])) if what == 'cs' else (M, E[a]); w = like(mm, mm[what] * 1., ee, st, one if what == 'cs' else kc); q = ee[r]; o.append(100 * (ee[what][q].mean() - w[q].mean()))
    print(f'  {nm:17s} today %6.2f (0.05 ft) %6.2f (0.1)   point %6.2f %6.2f' % tuple(o))
A = {}
for a in ('today', 'point'):
    ee = tk(E[a]); mm = tk(M5); w = like(mm, mm['cs'] * 1., ee, .05, kc); A['calls', a] = [100 * (ee['cs'][ee['c'] == i].mean() - w[ee['c'] == i].mean()) for i in range(12)]
    ee = E[a]; w = like(M45, M45['sw'] * 1., ee, .1, kc)
    for r in ('zone', 'off'): A[r, a] = [100 * (ee['sw'][q].mean() - w[q].mean()) for q in (ee[r] & (ee['c'] == i) for i in range(12))]
wt = {'calls': np.bincount(tk(M5)['c'], minlength=12), 'zone': np.bincount(M45['c'][M45['zone']], minlength=12), 'off': np.bincount(M45['c'][M45['off']], minlength=12)}
print('\nby count at like places, ours less MLB, points\ncount   calls today, point   in the zone today, point   off it today, point')
for i, c in enumerate(CNT): print(f'{c}   ' + '    '.join('%6.2f %6.2f' % (A[k, 'today'][i], A[k, 'point'][i]) for k in ('calls', 'zone', 'off')))
f = lambda a, ks: sum((abs(np.array(A[k, a])) * wt[k]).sum() for k in ks) / sum(wt[k].sum() for k in ks); print('average miss: calls %.2f -> %.2f (%.0f %% of today); swings %.2f -> %.2f (%.0f %%)' % (f('today', ['calls']), f('point', ['calls']), 100 * f('point', ['calls']) / f('today', ['calls']), f('today', ['zone', 'off']), f('point', ['zone', 'off']), 100 * f('point', ['zone', 'off']) / f('today', ['zone', 'off'])))
print('ours: first-pitch swings', {a: round(100 * E[a]['sw'][E[a]['c'] == 0].mean(), 2) for a in E}, 'strikeouts looking', {a: round(100 * E[a]['cs'][(E[a]['f'] & 32) > 0].mean(), 2) for a in E})
