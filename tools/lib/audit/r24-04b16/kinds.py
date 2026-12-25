# Step 4b16: the fewest kinds in plain words (height, type, side), year by year, on the logit scale too, by hand; and whether a miss hole goes with a chase
# hole, a damage hole, launch, or the bat's direction read on middle pitches only. SKL=.. python3 -I kinds.py mlb|our batter|pitcher
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib16 import *
src, who = sys.argv[1:3]; pp = who == 'pitcher'
d = load(src, [who, 'A', 'C', 'whiff', 'pm', 'pc', 'inplay', 'launch_speed', 'launch_angle', 'attack_direction', 'same'])
if pp: d['pm'] = np.concatenate([pd.read_parquet(f'{T}/pp-{"mlb" if src == "mlb" else "our"}{y}.parquet').pp.values for y in (MLB if src == 'mlb' else OURS)])
sw = d[d.swing == 1]; n = sw.groupby([who, 'y']).size(); k = 60; hh = np.tile(np.repeat([1., 0, -1], 2), 2); ty = np.repeat([1., -1], 6); sd = np.tile([1., -1], 6)
def fit(z, r): ids, ys, S, N = sums(z, who, 'A', r, n); q = N.sum((0, 1)); q = q / q.sum(); num, den = within(S, N, k); C = sym(num.sum(0) / den.sum(0)); v, b, P = split(C, q); return ids, ys, S, N, q, num, den, C, v, b, P, sym(P @ C @ P.T)
r = 100. * (sw.whiff == 1) - 100 * sw.pm; ids, ys, S, N, q, num, den, C, v, b, P, H = fit(sw, r); D = np.sqrt(q); M = H * np.outer(D, D); tot = np.trace(M)
print(f'== {src} {who}: skill {np.sqrt(v):.2f}, holes {size(H,q):.2f} points of misses, {len(ids)} seasons')
if src == 'mlb':
    i, j, (n2, d2) = apart(ids, ys, S, N, k); both = sorted(set(i) | set(j)); nw, dw = within(S[both], N[both], k); Cw = sym(nw.sum(0) / dw.sum(0)); Pw = split(Cw, q)[2]; Y = sym(n2.sum(0) / d2.sum(0)); print(f'   steady a year apart {(q*np.diag(Pw@Y@Pw.T)).sum()/(q*np.diag(Pw@Cw@Pw.T)).sum():.2f}')
def dirs(L):
    B = [D / np.linalg.norm(D)]; o = []
    for l, x in L:
        x = x * D
        for z in B: x = x - (x @ z) * z
        x = x / np.linalg.norm(x); B.append(x); o.append((l, 100 * x @ M @ x / tot))
    return o
for L in ([('height', hh), ('type', ty), ('height differs by type', hh * ty), ('side', sd), ('side differs by type', sd * ty), ('side differs by height', sd * hh), ('middle', 1. * (hh == 0))], [('type', ty), ('height', hh)]): print('   share of the holes, one after the other: ' + ', '.join(f'{l} {x:.0f} %' for l, x in dirs(L)))
if src == 'mlb': print('   by season: ' + ', '.join(f'{y} {size(sym(split(c_,q)[2]@c_@split(c_,q)[2].T),q):.2f}' for y in MLB for c_ in [sym(num[ys == y].sum(0) / den[ys == y].sum(0))]))
p = sw.pm.clip(.002, .998); t = p * (1 - p); lam = t.groupby(sw.A).transform('mean'); rl = (1. * (sw.whiff == 1) - p) / lam; x = fit(sw, rl); print(f'   on the logit scale: skill {np.sqrt(x[8]):.3f}, holes {size(x[11],x[4]):.3f}, ratio {size(x[11],x[4])/np.sqrt(x[8]):.2f}; leans {x[9].round(2)}')
for a in (0, 1): z = sw[sw.same == a]; n = z.groupby([who, 'y']).size(); x = fit(z, r[z.index]); print(f'   {"same" if a else "opposite"} hand only: holes {size(x[11],x[4]):.2f}, height {100*(lambda e: e@(x[11]*np.outer(np.sqrt(x[4]),np.sqrt(x[4])))@e/(x[4]*np.diag(x[11])).sum())((lambda e: e/np.linalg.norm(e))(hh*np.sqrt(x[4])-(hh*x[4]).sum()*np.sqrt(x[4]))):.0f} %')
if pp: sys.exit()
# each hitter's high-low number (misses up less misses down, skill out) in each half of the games, beside other things from the other half
n = sw.groupby([who, 'y']).size(); e = hh * D - (hh * q).sum() * D; e = e / np.linalg.norm(e); ix = pd.MultiIndex.from_arrays([ids, ys]); m = S / np.maximum(N, 1); g = N / (N + k); m = m - (g * m).sum(0) / g.sum(0); hl = pd.DataFrame({h: (m[:, h] @ P.T) @ (D * e) for h in (0, 1)}, index=ix); V = {}
def half(z, val, f=None): z = z.assign(v=val); z = z.assign(v=z.v - z.groupby('y').v.transform('mean')); return z.groupby([who, 'y', 'half']).v.mean().unstack().reindex(ix)
o = d[d.C >= 0]; ro = 100. * (o.swing == 1) - 100 * o.pc; ro = ro - ro.groupby([o.y, o.C]).transform('mean'); up, dn, inn, out = [o.C % 4 == a for a in range(4)]
V['chases over less chases under'] = half(o[up], ro[up]) - half(o[dn], ro[dn]); V['chases inside less outside'] = half(o[inn], ro[inn]) - half(o[out], ro[out]); V['chases'] = half(o, ro)
W = np.load(T + '/worth.npy'); ip = d[(d.inplay == 1) & d.launch_speed.notna() & d.launch_angle.notna()]; w = pd.Series(1000. * W[np.clip(((ip.launch_speed - 30) / 3).astype(int), 0, 29), np.clip(((ip.launch_angle + 90) / 5).astype(int), 0, 35)], index=ip.index); w = w - w.groupby([ip.y, ip.A]).transform('mean'); ph = ip.A.map(lambda a: hh[a]); V['damage up less damage down'] = half(ip[ph > 0], w[ph > 0]) - half(ip[ph < 0], w[ph < 0]); V['mean launch'] = half(ip, ip.launch_angle)
if src == 'mlb': zm = sw[(sw.A.map(lambda a: hh[a]) == 0) & (sw.y >= 2024) & sw.attack_direction.notna()]; V["bat's direction, middle pitches"] = half(zm, zm.attack_direction - zm.groupby([zm.A, zm.y]).attack_direction.transform('mean'))
sk = pd.DataFrame({h: m[:, h] @ q for h in (0, 1)}, index=ix); V['misses (skill)'] = sk; c = lambda a, b: ((a[0] * b[1]).mean() + (a[1] * b[0]).mean()) / 2; print('   the high-low number (above 0: misses more up, less down), noise out, r with:')
for l, z in V.items(): z = z - z.groupby(level=1).transform('mean'); print(f'      {l}: {c(hl, z)/np.sqrt(c(hl.loc[z.dropna().index], z.loc[z.dropna().index] * 0 + hl.loc[z.dropna().index]) * c(z, z)):+.2f}')
print(f'   true spread of the high-low number: misses on high pitches less low ones {np.sqrt(c(hl,hl))*(hh[0]*e[0]/D[0]-hh[4]*-e[4]/D[4]) if 0 else np.sqrt(c(hl,hl))*(e[0]/D[0]-e[4]/D[4]):.1f} points a SD')
np.save(f'{T}/hl-{src}.npy', np.sqrt(c(hl, hl)))
