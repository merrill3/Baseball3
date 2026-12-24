# Two strikes: why fewer strikeouts looking? Each two-strike pitch, by where it is.   python3 -I look2k.py LIBDIR MLB.npz SEASONS_DIR SEEDS
import sys; sys.path.insert(0, sys.argv[1]); from lib import *
seeds = [int(x) for x in sys.argv[4].split(',')]; S = {a: eng(sys.argv[3], a, seeds) for a in ('today', 'point')}; S['MLB24-25'] = mlb(sys.argv[2], [2024, 2025]); S['MLB25'] = mlb(sys.argv[2], [2025]); S['MLB26'] = mlb(sys.argv[2], [2026])
B = [('deep in, 0.3+ ft', lambda e: e <= -.3), ('in, 0.1-0.3', lambda e: (e > -.3) & (e <= -.1)), ('in, 0-0.1', lambda e: (e > -.1) & (e <= 0)), ('off, 0-0.1', lambda e: (e > 0) & (e <= .1)), ('off, 0.1-0.3', lambda e: (e > .1) & (e <= .3)), ('off, 0.3-0.6', lambda e: (e > .3) & (e <= .6)), ('off, 0.6-1', lambda e: (e > .6) & (e <= 1)), ('off, 1+', lambda e: e > 1)]
print('two-strike pitches: share %, swings %, called strikes on takes %, strikeouts looking a 1,000 two-strike pitches, whiffs a swing %')
for n, f in B + [('all', lambda e: e > -9)]:
    for a, d in S.items(): t = d['s'] == 2; m = t & f(d['e']); print(f'{n if a == "today" else "":18s}{a:9s}' + '%7.1f %7.1f %7.1f %7.1f %7.1f' % (100 * m.sum() / t.sum(), 100 * d['sw'][m].mean(), 100 * d['cs'][m & d['tk']].mean(), 1000 * (d['cs'] & m).sum() / t.sum(), 100 * d['wh'][m & d['sw']].mean()))
print('\nstrikeouts looking, %, by the count it ended on (0-2, 1-2, 2-2, 3-2), and swinging and looking strikeouts a 1,000 two-strike pitches')
for a, d in S.items(): k = d['pa'] & (d['evt'] == 3); print(f'  {a:9s}', ' '.join('%.1f' % (100 * d['cs'][k & (d['c'] == c)].mean()) for c in (2, 5, 8, 11)), '  swinging %.1f, looking %.1f' % (1000 * (k & ~d['cs']).sum() / (d['s'] == 2).sum(), 1000 * (k & d['cs']).sum() / (d['s'] == 2).sum()))
print('\nput-aways: share of 0-2, 1-2, 2-2, 3-2 pitches this far off the plate or more: of all pitches / of those off the plate, %')
for w in (.6, 1, 1.3):
    for a, d in S.items(): print(f'  {w} ft  {a:9s}', '   '.join('%.1f / %.1f' % (100 * (d['e'][m] >= w).mean(), 100 * (d['e'][m] >= w).sum() / (d['e'][m] > 0).sum()) for m in ((d['c'] == c) for c in (2, 5, 8, 11))), '  before two strikes %.1f' % (100 * (d['e'][d['s'] < 2] >= w).mean()))
print('\n0-2, a foot or more off, % of all pitches of the type, and in the dirt (under 0.5 ft)')
for t in range(8): print('  ', T[t], '   '.join('%s %.1f, %.1f' % (a, 100 * (d['e'][m] >= 1).mean(), 100 * (d['z'][m] < .5).mean()) for a, d in S.items() for m in [(d['c'] == 2) & (d['t'] == t)]))
