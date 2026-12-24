# Questions 1 and 2: the step's MLB targets from the raw pitches in my own code, and 2026 put on 2025's terms (place at the plate's front, each batter's own 2025 zone).   python3 -I targets.py MLB.npz
import sys, numpy as np
z = np.load(sys.argv[1]); D = {k: z[k] for k in ('px','pz','top','bot','zf','xf','y','bid','gm','L','b','s','t','sw','cs','hb','ok')}; W, Rb = .83, 1.45 / 12
k = D['ok'] & (D['t'] < 9) & (D['b'] < 4) & (D['s'] < 3) & np.isfinite(D['px'] + D['pz'] + D['top'] + D['bot']); D = {q: v[k] for q, v in D.items()}; GR = np.array([0,0,0,1,1,1,2,2])
def view(m, x, h, bot, top):
    d = {q: D[q][m] for q in ('y','bid','gm','sw','cs','hb','s')}; a = abs(x) - W; b = np.maximum(bot - Rb - h, h - top - Rb); d['e'] = np.maximum(a, b); d['two'] = (a > 0) & (b > 0); d['cor'] = (a <= 0) & (b <= 0) & (a > -.3) & (b > -.3)
    f = lambda v: np.clip(np.floor(v / .1).astype(int), -4, 5) + 4; up = h > (top + bot) / 2; inn = np.where(D['L'][m], x, -x) > 0
    d['pl'] = ((f(a) * 10 + f(b)) * 2 + up) * 2 + inn; d['cl'] = (D['b'][m].astype(int) * 3 + D['s'][m]) * 3 + GR[D['t'][m]]; d['take'] = ~d['sw'] & ~d['hb']; return d
REG = {'off2': lambda d: d['two'] & (d['e'] <= .3), 'off1': lambda d: ~d['two'] & (d['e'] > 0) & (d['e'] <= .3), 'corner': lambda d: d['cor'], 'off': lambda d: d['e'] > 0, 'zone': lambda d: d['e'] <= 0}
WH = [('cs','off2'),('cs','off1'),('cs','corner'),('sw','off2'),('sw','off1'),('sw','corner'),('sw','off'),('sw','zone')]
def rates(d, ys, ref=None):
    out = {}
    for w, r in WH:
        f = REG[r](d) & (d['take'] if w == 'cs' else True); c = d['pl'] * (1 if w == 'cs' else 36) + (0 if w == 'cs' else d['cl']); N = 400 * 36; ref_ = np.bincount(c[f], minlength=N).astype(float)
        for y in ys:
            m = f & (d['y'] == y); v = d[w][m]; n = np.bincount(c[m], minlength=N); s = np.bincount(c[m], v, N); g = n > 0; like = (ref_[g] * s[g] / n[g]).sum() / ref_[g].sum(); cl = np.unique(d['gm' if w == 'cs' else 'bid'][m], return_inverse=True)[1]; se = np.sqrt((np.bincount(cl, v - v.mean()) ** 2).sum()) / m.sum()
            out[w, r, y] = (100 * v.mean(), 100 * like, 100 * se)
    return out
def show(t, o, ys):
    print(t); print(f"  {'':22s}" + ''.join(f'{y:>17d}' for y in ys)); 
    for w, r in WH: print(f"  {({'cs': 'called', 'sw': 'swings'}[w] + ' ' + r):22s}" + ''.join(f"  {o[w, r, y][0]:5.1f} {o[w, r, y][1]:5.1f} ±{o[w, r, y][2]:.1f}".rjust(17) for y in ys))
Y = list(range(2021, 2027)); a = np.ones(len(D['y']), bool); d = view(a, D['px'], D['pz'], D['bot'], D['top']); show('A. As recorded: plain rate, rate at like places (all six years\' pitches), standard error', rates(d, Y), Y)
o = rates(d, Y); print('   2024-25 mean, plain:', ' '.join(f'{(o[w, r, 2024][0] + o[w, r, 2025][0]) / 2:.1f}' for w, r in WH), '| like:', ' '.join(f'{(o[w, r, 2024][1] + o[w, r, 2025][1]) / 2:.1f}' for w, r in WH)); 
# B: every batter's own 2025 mean zone, the place at the plate's front from the pitch's path
u, i = np.unique(D['bid'], return_inverse=True); m5 = D['y'] == 2025; n = np.bincount(i[m5], minlength=len(u)); zt = {q: (np.bincount(i[m5], D[q][m5], len(u)) / np.maximum(n, 1))[i] for q in ('top', 'bot')}; g = (n > 300)[i] & np.isfinite(D['xf'] + D['zf']) & (D['y'] >= 2023)
d = view(g, D['xf'][g], D['zf'][g], zt['bot'][g], zt['top'][g]); Y2 = [2023, 2024, 2025, 2026]; show('B. Like for like: place at the plate\'s front, each batter\'s 2025 mean zone (batters with 300 pitches in 2025)', rates(d, Y2), Y2)
