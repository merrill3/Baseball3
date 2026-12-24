# Question 2: how often hitters swing off the plate at like places, MLB and the engine; and what each set of hitters would do with each engine's pitches.   python3 -I swing.py PIT_DIR MLB.pkl
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from com import *
D, P = sys.argv[1:3]; SE = [s for s in range(104, 110) if os.path.exists(f"{D}/point-{s}.pit")]; E = {a: engine(D, a, SE) for a in ('today', 'point')}; M6 = mlb(P, range(2021, 2027)); sub = lambda d, m: {k: v[m] for k, v in d.items()}
pc = lambda d, m: 100 * d['sw'][m].mean()
print('MLB by year: swings off the plate and in the zone, %, as they were; then with every year\'s swing rates on the six years\' own pitches (place, type group, count, side)')
allc = cell(M6); S6 = surface(M6)
for y in range(2021, 2027): d = sub(M6, M6['y'] == y); s = surface(d)[allc]; o = ~M6['zone']; two = o & (M6['s'] == 2); print(f"  {y}: chase {pc(d, ~d['zone']):.2f}, zone swing {pc(d, d['zone']):.2f} | like for like: chase {100*s[o].mean():.2f}, zone swing {100*s[~o].mean():.2f}, chase with two strikes {100*s[two].mean():.2f}")
for nm, yrs in (('2024-25', (2024, 2025)), ('2021-25', range(2021, 2026)), ('2024-26', (2024, 2025, 2026))):
    M = sub(M6, np.isin(M6['y'], yrs)); sm = surface(M); st, sp = surface(E['today']), surface(E['point']); ct, cp = cell(E['today']), cell(E['point']); ot, op = ~E['today']['zone'], ~E['point']['zone']
    f = lambda s, c, o: 100 * s[c][o].mean()
    print(f"\nMLB {nm}. Chase %: today's pitches -> the point's pitches\n  our hitters, as played      {pc(E['today'], ot):.2f} -> {pc(E['point'], op):.2f}   ({pc(E['point'], op) - pc(E['today'], ot):+.2f})\n  our hitters (today's rates) {f(st, ct, ot):.2f} -> {f(st, cp, op):.2f}   ({f(st, cp, op) - f(st, ct, ot):+.2f})\n  MLB's hitters at the places {f(sm, ct, ot):.2f} -> {f(sm, cp, op):.2f}   ({f(sm, cp, op) - f(sm, ct, ot):+.2f});   on MLB's own pitches {pc(M, ~M['zone']):.2f}")
    print(f"  zone swing: ours as played {pc(E['today'], ~ot):.2f} -> {pc(E['point'], ~op):.2f}; MLB's hitters {f(sm, ct, ~ot):.2f} -> {f(sm, cp, ~op):.2f}; MLB's own {pc(M, M['zone']):.2f}")
    if nm != '2024-25': continue
    print('  by count: pitches off the plate per 100 pitches | our chase today, point | MLB\'s hitters at the point\'s places | ours less MLB\'s at today\'s, the point\'s | zone swings, ours less MLB\'s at the point')
    dp, dt = E['point'], E['today']
    for i in range(12): a, b = ot & (dt['c'] == i), op & (dp['c'] == i); z = ~op & (dp['c'] == i); print(f"    {CNT[i]}  {100*b.sum()/len(op):5.1f} | {pc(dt, a):.1f} {pc(dp, b):.1f} | {f(sm, cp, b):.1f} | {pc(dt, a) - f(sm, ct, a):+.1f} {pc(dp, b) - f(sm, cp, b):+.1f} | {pc(dp, z) - f(sm, cp, z):+.1f}")
    def side(d): lo, hi, x = -d['v'] - 1, d['v'] - 1, abs(d['u']) - W; k = np.argmax([lo, hi, np.where(d['u'] > 0, x, -9), np.where(d['u'] <= 0, x, -9)], 0); return k
    kt, kp, km = side(dt), side(dp), side(M); om = ~M['zone']
    print("  by where it misses (share of pitches off the plate: today, point, MLB) | our chase at the point, MLB's hitters there, ours less MLB's | by type group")
    for j, n in enumerate(('low', 'high', 'inside', 'away')):
        for lo, hi in ((0, .25), (.25, .5), (.5, 1), (1, 9)):
            q = lambda d, o, k: o & (k == j) & (d['edge'] > lo) & (d['edge'] <= hi); a, b, c = q(dt, ot, kt), q(dp, op, kp), q(M, om, km); g = [f"{pc(dp, b & (dp['g'] == i)) - f(sm, cp, b & (dp['g'] == i)):+.1f} (n {(b & (dp['g'] == i)).sum()//6000}k)" for i in range(3)]
            print(f"    {n:6s} {lo:.2f}-{hi:.2f} ft: {100*a.sum()/ot.sum():5.1f} {100*b.sum()/op.sum():5.1f} {100*c.sum()/om.sum():5.1f} | {pc(dp, b):.1f} {f(sm, cp, b):.1f} {pc(dp, b) - f(sm, cp, b):+.1f} | fast {g[0]}, breaking {g[1]}, off-speed {g[2]}")
