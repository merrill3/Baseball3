# Question 1: the reader's own numbers, MLB beside our engine.   python3 truth.py MLB_DIR PIT_DIR ARM ...
import sys; from lib5 import *; from concurrent.futures import ProcessPoolExecutor
md, pd, arms = sys.argv[1], sys.argv[2], sys.argv[3:]
def fmt(v, n=7, d=1): return ''.join(f'{x:{n}.{d}f}' for x in v)
def bycount(c, v): return 100 * np.bincount(c, v, 12) / np.maximum(1, np.bincount(c, minlength=12))
def edge(d):                                                          # inches outside the side edge where half the takes are called strikes: straight line through log odds of 0.1 ft steps, at heights well inside
    o = []
    for i in range(12):
        m = d['tk'] & (d['c'] == i) & (d['v'] > .2) & (d['v'] < .8) & (abs(d['dx']) < .4); b = np.floor((d['dx'][m] + .4) / .05).astype(int); n = np.bincount(b, minlength=16); k = np.bincount(b, d['o'][m] == 1, 16); p = (k + .5) / (n + 1); x = -.375 + .05 * np.arange(16); w = n * p * (1 - p); A = np.polyfit(x, np.log(p / (1 - p)), 1, w=np.sqrt(w)); o.append(-12 * A[1] / A[0])
    return o
def main(arm):
    out = []; P = lambda *a: out.append(' '.join(str(x) for x in a)); M = mlb(md, (2024, 2025)); U = mlb(md, (2025,)); E = engine(pd, arm); T = totals(E); P(f'== {arm} == seasons 104 to 109: walks {T["bb"]:.2f} strikeouts {T["k"]:.2f} first-pitch strikes {T["fps"]:.2f} wOBA {T["woba"]:.1f}; {len(E["o"])} pitches')
    P(' ' * 46 + ''.join(f'{c:>7s}' for c in CNT) + '    all'); iz = E['e'] <= 0
    for nm, S, y, me, mm in [('called strikes on takes, MLB 2025', U, lambda d: d['o'] == 1, E['tk'], U['tk']), ('called strikes on takes, MLB 2024-25', M, lambda d: d['o'] == 1, E['tk'], M['tk']), ('swings in the zone, 2024-25', M, lambda d: d['sw'], iz, M['o'] < 9), ('swings off it, 2024-25', M, lambda d: d['sw'], ~iz, M['o'] < 9), ('swings in the zone, 2025', U, lambda d: d['sw'], iz, U['o'] < 9), ('swings off it, 2025', U, lambda d: d['sw'], ~iz, U['o'] < 9), ('whiffs a swing, 2024-25', M, lambda d: d['miss'], E['sw'], M['sw']), ('fouls a contact, 2024-25', M, lambda d: d['o'] == 4, np.isin(E['o'], (4, 5)), np.isin(M['o'], (4, 5)))]:
        q = like(S, E, y, mm, me); r = y(E)[me].astype(float); c = E['c'][me]; P(f'{nm:38s} ours   ' + fmt(bycount(c, r)) + f'{100 * r.mean():7.1f}'); P(f'{"":38s} less MLB' + fmt(bycount(c, r) - bycount(c, q))[1:] + f'{100 * (r - q).mean():7.2f}')
    P(f'{"umpire side edge, inches, MLB 2025":46s}' + fmt(edge(U), 7, 2)); P(f'{"  2024":46s}' + fmt(edge(mlb(md, (2024,))), 7, 2)); P(f'{"  ours":46s}' + fmt(edge(E), 7, 2))
    for nm, d in (('zone %, MLB 2024-25', M), ('zone %, MLB 2025', U), ('zone %, ours', E)): P(f'{nm:46s}' + fmt(bycount(d['c'], d['e'] <= 0)) + f'{100 * (d["e"] <= 0).mean():7.2f}')
    for nm, d in (('wOBA on balls in play x1000, MLB 2024-25', M), ('  MLB 2021-25', mlb(md, range(2021, 2026))), ('  ours', E)): m = d['o'] == 5; P(f'{nm:46s}' + fmt(10 * bycount(d['c'][m], d['w'][m]), 7, 0) + f'{1000 * d["w"][m].mean():7.0f}')
    P('\nwhiffs a swing % at the heights of the zone, by feet from the plate\'s middle toward the batter (the zone ends at 0.83; the plate at 0.71)'); B = np.array([-1.43, -1.13, -.83, -.53, -.28, 0, .28, .53, .83, 1.13, 1.43]); P(' ' * 30 + ''.join(f'{x:>7}' for x in ['<'] + [f'{b:.2f}' for b in B]))
    def row(nm, d, miss=None): m = d['sw'] & (d['dz'] <= 0); m = m if miss is None else m & miss; k = np.searchsorted(B, d['u'][m]); n = np.bincount(k, minlength=12); P(f'{nm:30s}' + fmt(100 * np.bincount(k, d['miss'][m], 12) / np.maximum(n, 1)))
    for nm, d in (('MLB 2024-25', M), ('MLB 2025', U), ('ours', E)):
        row(nm, d); row('   right-handed batters', d, ~d['L']); row('   left-handed batters', d, d['L']); row('   pitcher of the same side', d, d['L'] == d['TL']); row('   the other side', d, d['L'] != d['TL']); [row('   ' + n, d, d['t'] == t) for t, n in ((0, 'four-seamers'), (1, 'sinkers'), (3, 'sliders'), (6, 'changeups'))]; row('   two strikes', d, d['s'] == 2); row('   fewer', d, d['s'] < 2)
    P('\njust off the inside edge (0 to 0.3 ft) and the outside one: how the count could go wrong'); 
    def two(nm, d, y): f = lambda s: 100 * y[d['sw'] & (d['dz'] <= 0) & (d['dx'] > 0) & (d['dx'] <= .3) & (s * d['u'] > 0)].mean(); P(f'{nm:62s} inside {f(1):5.1f}  away {f(-1):5.1f}')
    Mw = mlb(md, (2024, 2025), whole=True); Mw['miss'] |= False
    two('MLB, as step 4b3 counts (a held foul tip is a whiff)', M, M['miss']); two('MLB, foul tips not a whiff', M, M['o'] == 2); two('MLB, the zone without a ball\'s radius top and bottom', (m0 := mlb(md, (2024, 2025), pad=0)), m0['miss']); two('MLB 2026', (m6 := mlb(md, (2026,))), m6['miss']); two('ours', E, E['miss'])
    f = lambda d, a, b, s: 100 * d['miss'][d['sw'] & (d['dz'] <= 0) & (s * d['u'] > a) & (s * d['u'] <= b)].mean(); P('plate edge instead of the zone\'s (0.71 to 1.01 ft): MLB inside %.1f away %.1f; ours %.1f, %.1f' % (f(M, .71, 1.01, 1), f(M, .71, 1.01, -1), f(E, .71, 1.01, 1), f(E, .71, 1.01, -1)))
    h = E['o'] == 6; hm = M['o'] == 6; P(f'is our "inside" really inside? hit batters: ours {100 * (E["u"][h] > .83).mean():.1f} % on that side past the edge, MLB {100 * (M["u"][hm] > .83).mean():.1f} %')
    a = M['sw'] & np.isfinite(M['bat']) & (M['dz'] <= 0) & (M['dx'] > 0) & (M['dx'] <= .3) & (M['u'] > 0); P(f'MLB just inside: whiffs with the bat tracked and 60 mph or more {100 * M["miss"][a & (M["bat"] >= 60)].mean():.1f} (so not half swings); slower {100 * M["miss"][a & (M["bat"] < 60)].mean():.1f}; share slower {100 * (M["bat"][a] < 60).mean():.1f} %')
    m = E['sw'] & (E['dz'] <= 0) & (E['dx'] > 0) & (E['dx'] <= .3) & (E['u'] > 0); q = like(M, E, lambda d: d['miss'], M['sw'], m); P(f'the same places, counts and type groups: ours {100 * E["miss"][m].mean():.1f}, MLB {100 * q.mean():.1f}'); lots = [f(1) for f in []]
    for d, nm in ((M, 'MLB'), (E, 'ours')): z = d['sw'] & (d['dz'] <= 0) & (d['dx'] > 0) & (d['dx'] <= .3) & (d['u'] > 0); ct = z & np.isin(d['o'], (4, 5)); P(f'  {nm}: of its swings there, whiff {100 * d["miss"][z].mean():.1f}, foul {100 * (d["o"][z] == 4).mean():.1f}, in play {100 * (d["o"][z] == 5).mean():.1f}; swings {100 * d["sw"][(d["dz"] <= 0) & (d["dx"] > 0) & (d["dx"] <= .3) & (d["u"] > 0)].mean():.1f} %; wOBA in play {1000 * d["w"][z & (d["o"] == 5)].mean():.0f}; n {z.sum()}')
    return '\n'.join(out)
if __name__ == '__main__':
    with ProcessPoolExecutor(2) as p: [print(x + '\n') for x in p.map(main, arms)]
