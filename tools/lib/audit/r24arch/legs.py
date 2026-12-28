# What a ft/s of sprint speed is worth over 90 ft in MLB's own running splits (Savant's home-to-first splits by 5 ft, and its sprint
# speeds; the architect's copies, outside the repository), against what a clock with one `tau` gives.
# python3 -I legs.py SPLITS.csv SPRINT.csv [more pairs]
import csv, sys, math
def fit(x, y):
    n = len(x); mx = sum(x) / n; my = sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x); sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    b = sxy / sxx; res = [yy - my - b * (xx - mx) for xx, yy in zip(x, y)]
    se = math.sqrt(sum(r * r for r in res) / (n - 2) / sxx)
    return b, se, my, mx
def clock_run(d, v, tau):
    t = d / v + tau * .8
    for _ in range(30): t -= (v * t - tau * v * (1 - math.exp(-t / tau)) - d) / max(1e-6, v - v * math.exp(-t / tau))
    return t
for i in range(1, len(sys.argv), 2):
    sp = {r['player_id']: float(r['sprint_speed']) for r in csv.DictReader(open(sys.argv[i + 1], encoding='utf-8-sig')) if r.get('sprint_speed')}
    P = []
    for r in csv.DictReader(open(sys.argv[i], encoding='utf-8-sig')):
        try: t = [float(r['seconds_since_hit_%03d' % d]) for d in range(0, 95, 5)]
        except (ValueError, KeyError): continue
        if r['player_id'] in sp: P.append((sp[r['player_id']], t))
    v = [p[0] for p in P]
    print('\n%s: %d runners; sprint speed 10 50 90: %.1f %.1f %.1f ft/s' % (sys.argv[i].split('/')[-1], len(P), *[sorted(v)[int(q * len(v))] for q in (.1, .5, .9)]))
    print('  seconds less for a ft/s more of sprint speed (error), and the middle seconds:')
    for a, b in ((0, 90), (5, 90), (0, 30), (30, 60), (60, 90), (15, 90)):
        y = [p[1][b // 5] - p[1][a // 5] for p in P]; s, se, my, mx = fit(v, y)
        print('    %2d to %2d ft: %+.3f (%.3f)   middle %.2f s   at top speed alone it would be %+.3f' % (a, b, s, se, my, -(b - a) / mx ** 2))
    # each runner's own curve: the speed he is heading for and his tau, from his splits past 10 ft (least squares on a grid)
    res = []
    for vs, t in P:
        best = None
        for vt10 in range(240, 340, 2):
            vt = vt10 / 10
            for tau100 in range(30, 160, 4):
                tau = tau100 / 100
                # a free start time soaks up the swing and the first steps
                pr = [clock_run(d, vt, tau) for d in range(10, 95, 5)]; ob = t[2:]
                off = sum(o - p for o, p in zip(ob, pr)) / len(ob); e = sum((o - p - off) ** 2 for o, p in zip(ob, pr))
                if best is None or e < best[0]: best = (e, vt, tau, off)
        res.append((vs, best[1], best[2], best[3], math.sqrt(best[0] / 17)))
    tb, tse, tm, _ = fit([r[0] for r in res], [r[2] for r in res]); vb, vse, vm, _ = fit([r[0] for r in res], [r[1] for r in res])
    print('  each runner\'s own curve from his splits past 10 ft: tau middle %.2f; a ft/s of sprint speed adds %+.3f (%.3f) to his tau and %+.2f (%.2f) to the speed he heads for; misfit %.3f s'
          % (sorted(r[2] for r in res)[len(res) // 2], tb, tse, vb, vse, sorted(r[4] for r in res)[len(res) // 2]))
    for lo, hi in ((0, 26), (26, 27), (27, 28), (28, 29), (29, 40)):
        s = [r for r in res if lo <= r[0] < hi]
        if s: print('    sprint %2d to %2d: %3d runners, tau %.2f, heads for %.1f, 90 ft from a stand on his own curve %.2f s' % (lo, hi, len(s), sum(r[2] for r in s) / len(s), sum(r[1] for r in s) / len(s), sum(clock_run(90, r[1], r[2]) for r in s) / len(s)))
    y = [clock_run(90, r[1], r[2]) for r in res]; s, se, my, mx = fit([r[0] for r in res], y)
    print('  90 ft from a stand on each runner\'s own curve: %+.3f s a ft/s (%.3f); the game\'s clock, one tau .74 and his sprint speed as the top: %+.3f' % (s, se, fit(v, [clock_run(90, a, .74) for a in v])[0]))
