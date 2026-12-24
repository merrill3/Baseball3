# Which cells can't be reached for our scatter alone (fork.md 4).   python3 -I reach.py OUT/mlb.json WORK/land.npz SCATTER.json OUT_DIR
# Any spread of aims is allowed, blurred by the engine's scatter. (1) A linear program: the least miss of place, height, zone % and chase + waste at once,
# and the highest and lowest zone % with MLB's mean place and height held. (2) The whole map of MLB's landings, by Richardson-Lucy.
import sys, json, math, numpy as np
from scipy.optimize import linprog
M, land, sc, out = json.load(open(sys.argv[1])), np.load(sys.argv[2]), json.load(open(sys.argv[3])), sys.argv[4]
HW, HALF, RULE = .83, .95, 1.9 - 2 * 1.45 / 12; HE = 12 * RULE; U = M['height unit, in']; names = list(M['cells']); w = np.array(M['weight']['2024-26'], float); w /= w.sum()
s = np.array(sc['scatter']); q = np.cumsum(s[:, 1]) / s[:, 1].sum(); S = [(float(s[m, 1].sum() / s[:, 1].sum()), float(np.sqrt((s[m, 1] * s[m, 2] ** 2).sum() / s[m, 1].sum()))) for i in range(6) for m in [np.minimum((q - 1e-9) * 6 // 1, 5) == i] if m.any()]
Phi = np.vectorize(lambda v: .5 * (1 + math.erf(v / math.sqrt(2)))); g = np.round(np.arange(-3, 3.001, .1), 3)     # aims: in half widths (x) and half heights (z)
def inside(u, half, sd): return Phi((u - g) * half / sd) - Phi((-u - g) * half / sd)
P = {u: sum(a * np.outer(inside(u, HW, sd), inside(u, HALF, sd)) for a, sd in S).ravel() for u in (.67, 1, 1.33, 2)}
X = np.repeat(g * HW * 12, len(g)); H = np.tile(U * (g * HALF + RULE / 2) / RULE, len(g)); n = len(X)       # both in inches (height: MLB's zone)
if __name__ == '__main__': print('scatter, ft:', [(round(a, 2), round(b, 3)) for a, b in S], ' mean of squares', round(math.sqrt(sum(a * b * b for a, b in S)), 3))
res, E = {}, land['E']; mid = (E[1:] + E[:-1]) / 2; st = E[1] - E[0]
KX = [np.array([(Phi((E[1:] - a) * HW / sd) - Phi((E[:-1] - a) * HW / sd)) for a in mid]) for _, sd in S]; KZ = [np.array([(Phi((E[1:] - a) * HALF / sd) - Phi((E[:-1] - a) * HALF / sd)) for a in mid]) for _, sd in S]
def blur(A): return sum(p * kx.T @ A @ kz for (p, _), kx, kz in zip(S, KX, KZ))
def back(D): return sum(p * kx @ D @ kz.T for (p, _), kx, kz in zip(S, KX, KZ))
uu = np.maximum(abs(mid)[:, None], abs(mid)[None]); ZI, CW = uu <= 1, uu > 1.33
def one(c):
    k = names[c]
    v = M['cells'][k]; t = [v['x']['value'], v['h']['value'], v['zone']['value'], v['cw']['value']]
    A = np.vstack([X, H, 100 * P[1], 100 * (1 - P[1.33])]); eq = np.hstack([np.vstack([A, np.ones(n)]), np.vstack([np.hstack([np.eye(4), -np.eye(4)]), np.zeros(8)])]); r = linprog(np.r_[np.zeros(n), np.ones(8)], A_eq=eq, b_eq=t + [1], method='highs')
    e2 = np.vstack([X, H, np.ones(n)]); hi, lo = (linprog(sg * 100 * P[1], A_eq=e2, b_eq=[t[0], t[1], 1], method='highs') for sg in (-1, 1))
    L = land['H'][c] / max(land['H'][c].sum(), 1); a = np.full(L.shape, 1 / L.size)
    for _ in range(400): a = a * back(L / np.maximum(blur(a), 1e-12))
    F = blur(a); mis = [0, 0, 0, 0]
    o = abs(mid)[:, None] >= abs(mid)[None]; out_ = a * ~ZI; far = np.maximum((abs(mid)[:, None] - 1) * HW, (abs(mid)[None] - 1) * HALF)
    return k, dict(across=100 * float((out_ * o).sum() / out_.sum()), far=float((out_ * far).sum() / out_.sum()), least=float(r.fun), zone=t[2], zone_max=float(-hi.fun), zone_min=float(lo.fun), map_off=50 * float(abs(F - L).sum()), map_zone=100 * float((F - L)[ZI].sum()), map_cw=100 * float((F - L)[CW].sum()), aim_in=100 * float(a[ZI].sum()), aim_mid=100 * float(a[uu <= .5].sum()), keep=100 * float(sum(p * (kx.T @ (a * ZI) @ kz)[ZI].sum() for (p, _), kx, kz in zip(S, KX, KZ)) / a[ZI].sum()), sd_x=v['sd_x'], sd_z_engine=v['sd_h'] * HE / U, n=int(land['H'][c].sum()))
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as p: res = dict(p.map(one, range(80)))
    json.dump(res, open(out + '/reach.json', 'w'), indent=1); f = lambda m: np.array([res[k][m] for k in names])
    print('least miss of the four together (in + in + points + points): largest', round(f('least').max(), 3)); print('room above MLB zone %, points: least', round((f('zone_max') - f('zone')).min(), 1), names[int((f('zone_max') - f('zone')).argmin())], '; weighted mean', round(float((w * (f('zone_max') - f('zone'))).sum()), 1)); print('narrowest landing spread against scatter of 5.8 in: x', round(f('sd_x').min(), 2), 'height', round(f('sd_z_engine').min(), 2))
    print('whole map: share of pitches in the wrong place, weighted', round(float((w * f('map_off')).sum()), 2), '%; zone % off', round(float((w * abs(f('map_zone'))).sum()), 2), '; chase + waste off', round(float((w * abs(f('map_cw'))).sum()), 2))
    for t in names[::1]:
        if '|behind' in t: print(f"  {t:16s} zone {res[t]['zone']:.1f} (can be {res[t]['zone_min']:.0f} to {res[t]['zone_max']:.0f}); MLB's map needs {res[t]['aim_in']:.0f} % aimed in the zone, {res[t]['aim_mid']:.0f} % in its middle; {res[t]['keep']:.0f} % of those land in it")
