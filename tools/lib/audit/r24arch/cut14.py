# Outside answer 14's MLB side, on MLB alone (Savant's pitch files with bat tracking; the architect's copies, outside the repository).
# 1 the plane plate_x is read on, by year; 2 the step in right-handed hitters' direction in 2026 (all; switch hitters; by park);
# 3 spray against the bat's direction on squared-up balls. Direction: plus is the pull side (minus Savant's attack_direction).
# python3 -I cut14.py DIR
import sys, glob
import numpy as np, pandas as pd
d = sys.argv[1]
use = ['game_date', 'batter', 'stand', 'p_throws', 'pitch_type', 'release_speed', 'release_extension', 'release_pos_x', 'plate_x', 'plate_z', 'vx0', 'vy0', 'ax', 'ay',
       'description', 'launch_speed', 'launch_angle', 'hc_x', 'hc_y', 'bat_speed', 'attack_direction', 'intercept_ball_minus_batter_pos_x_inches',
       'intercept_ball_minus_batter_pos_y_inches', 'home_team']
num = [c for c in use if c not in ('game_date', 'stand', 'p_throws', 'pitch_type', 'description', 'home_team')]
P = []; C = []
for y in ('2024', '2025', '2026'):
    for f in sorted(glob.glob('%s/pitches-%s-*.tsv.gz' % (d, y))):
        a = pd.read_csv(f, sep='\t', usecols=use, low_memory=False)
        for c in num: a[c] = pd.to_numeric(a[c], errors='coerce')
        a['yr'] = y
        # 1. the plane: x where the ball crosses y feet from the plate's back point, from the release and Savant's speeds at 50 ft
        s = a.dropna(subset=['release_extension', 'release_pos_x', 'plate_x', 'vx0', 'vy0', 'ax', 'ay']).sample(frac=.2, random_state=1)
        def tat(yy):  # seconds from y = 50 to y = yy
            return (-s.vy0 - np.sqrt(np.maximum(0, s.vy0 ** 2 - 2 * s.ay * (50 - yy)))) / s.ay
        tr = tat(60.5 - s.release_extension); x50 = s.release_pos_x - s.vx0 * tr - .5 * s.ax * tr ** 2
        row = {'yr': y, 'n': len(s)}
        for nm, yy in (('front', 17 / 12), ('middle', 8.5 / 12), ('back', 0.0)):
            t = tat(yy); row[nm] = float(np.nanmedian(np.abs((x50 + s.vx0 * t + .5 * s.ax * t ** 2 - s.plate_x).to_numpy(float))) * 12)
        P.append(row)
        t_ = a[a.description.isin(['foul', 'hit_into_play'])]; C.append(t_.assign(has=t_.attack_direction.notna()).groupby(['yr', 'stand', 'description']).has.agg(['sum', 'size']))
        a = a[a.description.isin(['foul', 'hit_into_play']) & a.attack_direction.notna() & a.intercept_ball_minus_batter_pos_y_inches.notna() & a.bat_speed.notna() & (a.bat_speed >= 50)]
        P.append(a)
pl = pd.DataFrame([p for p in P if isinstance(p, dict) and p['n'] > 0 and p['front'] == p['front']]); D = pd.concat([p for p in P if not isinstance(p, dict)])
print('1. THE PLANE: median inches between plate_x and the ball\'s x at the plate\'s front, middle and back (a fifth of pitches)')
print(pl.groupby('yr').apply(lambda g: pd.Series({'n': g.n.sum(), 'front': np.average(g.front, weights=g.n), 'middle': np.average(g.middle, weights=g.n), 'back': np.average(g.back, weights=g.n)})).round(3).to_string())
D = D.rename(columns={'intercept_ball_minus_batter_pos_y_inches': 'place', 'intercept_ball_minus_batter_pos_x_inches': 'ix'})
D['pull'] = -D.attack_direction; D['late'] = D.yr == '2026'
D['inside'] = np.where(D.stand == 'R', -D.plate_x, D.plate_x) * 12
kind = {'FF': 'four', 'SI': 'sinker', 'FC': 'cutter', 'SL': 'slider', 'ST': 'slider', 'SV': 'slider', 'CU': 'curve', 'KC': 'curve', 'CH': 'change', 'FS': 'change'}
D['kind'] = D.pitch_type.map(kind); D = D[D.kind.notna() & D.plate_z.notna() & D.inside.notna() & D.release_speed.notna()]
print('\n   touched, 50 mph up:', D.groupby('yr').size().to_dict(), '| the sign of pull against place, by hand:', {h: round(float(np.corrcoef(D[D.stand == h].place, D[D.stand == h].pull)[0, 1]), 2) for h in 'RL'})
# the line, fitted on 2024-25, both hands together: pull on place, inside, height, speed, by kind
def fit(Z, cols):
    X = np.column_stack([np.ones(len(Z))] + [Z[c] for c in cols]); return X
res = np.zeros(len(D)); res2 = np.zeros(len(D)); D = D.reset_index(drop=True)
for k, g in D.groupby('kind'):
    e = g[~g.late]
    for cols, out in ((['place', 'inside', 'plate_z', 'release_speed'], res), (['place', 'ix', 'plate_z', 'release_speed'], res2)):
        ok = e[cols].notna().all(axis=1); b = np.linalg.lstsq(fit(e[ok], cols), e[ok].pull, rcond=None)[0]
        gg = g[cols].fillna(e[cols].median()); out[g.index] = g.pull - fit(gg, cols) @ b
D['res'] = res; D['res2'] = res2
def gap(Z, col='res'):
    m = Z.groupby(['late', 'stand'])[col].mean(); n = Z.groupby(['late', 'stand']).size()
    try: return (m[(False, 'R')] - m[(False, 'L')], m[(True, 'R')] - m[(True, 'L')], int(n.min()))
    except KeyError: return (float('nan'), float('nan'), 0)
print('\n2. RIGHT-HANDED LESS LEFT-HANDED HITTERS, degrees to the pull side at the same place, side, height and speed (the line fitted on 2024-25, both hands):')
print('   kind      2024-25   2026    step | with the side at contact (Savant\'s intercept x) in place of plate_x: 2024-25, 2026, step | raw middles of pull, R and L: 2024-25; 2026 | place R, L: 2024-25; 2026')
for k in ('four', 'sinker', 'cutter', 'slider', 'curve', 'change', None):
    Z = D if k is None else D[D.kind == k]; a, b, n = gap(Z); a2, b2, _ = gap(Z, 'res2')
    md = lambda c: ' '.join('%+.1f' % Z[(Z.late == l) & (Z.stand == h)][c].median() for l in (False, True) for h in 'RL')
    print('   %-8s %+6.2f  %+6.2f  %+6.2f | %+6.2f  %+6.2f  %+6.2f | %s | %s' % (k or 'all', a, b, b - a, a2, b2, b2 - a2, md('pull'), md('place')))
print('   by the pitcher\'s hand, all kinds: ' + '; '.join('v%s %+.2f %+.2f step %+.2f' % ((h,) + gap(D[D.p_throws == h])[:2] + (gap(D[D.p_throws == h])[1] - gap(D[D.p_throws == h])[0],)) for h in 'RL'))
by = D.groupby(['batter', 'stand']).size().unstack(fill_value=0)
sw = by[(by.get('R', 0) >= 150) & (by.get('L', 0) >= 150)].index; S = D[D.batter.isin(sw)]
a, b, n = gap(S); print('   switch hitters only (%d of them, 150 touched from each side): %+.2f  %+.2f  step %+.2f' % (len(sw), a, b, b - a))
both = S.groupby(['batter', 'late', 'stand']).res.mean().unstack('stand').dropna(); dd = (both.R - both.L).unstack('late').dropna()
print('   ... the same hitter, his right side less his left, 2026 less 2024-25: %d hitters, mean %+.2f, sd %.2f, error %.2f' % (len(dd), (dd[True] - dd[False]).mean(), (dd[True] - dd[False]).std(), (dd[True] - dd[False]).std() / max(1, len(dd)) ** .5))
print('   by month of 2026 (R less L): ' + ' '.join('%s %+.2f' % (m, gap(pd.concat([D[~D.late], D[D.late & (D.game_date.astype(str).str[5:7] == m)]]))[1]) for m in sorted(D[D.late].game_date.astype(str).str[5:7].unique())))
print('   by year (R less L): ' + ' '.join('%s %+.2f' % (y, (lambda z: z[z.stand == 'R'].res.mean() - z[z.stand == 'L'].res.mean())(D[D.yr == y])) for y in ('2024', '2025', '2026')))
st = []
for t, g in D.groupby('home_team'):
    a, b, n = gap(g)
    if n >= 1500: st.append((t, a, b, b - a))
st = pd.DataFrame(st, columns=['park', 'early', 'late', 'step'])
print('   by park (%d parks): the step\'s 10 25 50 75 90: %s; sd %.2f; parks with a step under 0: %d' % (len(st), ' '.join('%+.2f' % np.percentile(st.step, p) for p in (10, 25, 50, 75, 90)), st.step.std(), int((st.step < 0).sum())))
print('   each hand\'s own level against 2024-25 (mean of the line\'s leftover in 2026): R %+.2f, L %+.2f' % (D[D.late & (D.stand == 'R')].res.mean(), D[D.late & (D.stand == 'L')].res.mean()))
ins = D.groupby(['yr', 'batter', 'stand']).res.agg(['std', 'size']); ins = ins[ins['size'] >= 150]
print('   spread inside a hitter (sd of the leftover, hitters with 150 touched), middle by year: ' + ' '.join('%s %.2f' % (y, ins.loc[y]['std'].median()) for y in ('2024', '2025', '2026')))
# 3. spray against the bat's direction on squared-up balls
F = D[(D.description == 'hit_into_play') & (D.launch_speed >= 95) & (D.launch_angle >= 0) & (D.launch_angle <= 25) & D.hc_x.notna() & D.hc_y.notna()].copy()
F['spray'] = np.degrees(np.arctan2(F.hc_x - 125.42, 198.27 - F.hc_y)); F['spull'] = np.where(F.stand == 'R', -F.spray, F.spray)
print('\n3. SQUARED-UP BALLS (95 mph up, 0 to 25 degrees): %s' % F.groupby('yr').size().to_dict())
print('   hand: spray to the pull side, middle, 2024-25 and 2026 | the bat\'s direction, middle | spray less what the 2024-25 line gives for that direction (mean, error)')
for h in 'RL':
    e = F[(F.stand == h) & ~F.late]; l = F[(F.stand == h) & F.late]; b = np.polyfit(e.pull, e.spull, 1); r = l.spull - np.polyval(b, l.pull)
    print('   %s: %+.2f %+.2f | %+.2f %+.2f | slope %.2f; 2026 leftover %+.2f (%.2f)' % (h, e.spull.median(), l.spull.median(), e.pull.median(), l.pull.median(), b[0], r.mean(), r.std() / len(r) ** .5))
e = F[~F.late]; l = F[F.late]
print('   R less L, spray\'s middle: %+.2f, %+.2f (step %+.2f) | the bat\'s direction: %+.2f, %+.2f (step %+.2f)' % (
    e[e.stand == 'R'].spull.median() - e[e.stand == 'L'].spull.median(), l[l.stand == 'R'].spull.median() - l[l.stand == 'L'].spull.median(),
    (l[l.stand == 'R'].spull.median() - l[l.stand == 'L'].spull.median()) - (e[e.stand == 'R'].spull.median() - e[e.stand == 'L'].spull.median()),
    e[e.stand == 'R'].pull.median() - e[e.stand == 'L'].pull.median(), l[l.stand == 'R'].pull.median() - l[l.stand == 'L'].pull.median(),
    (l[l.stand == 'R'].pull.median() - l[l.stand == 'L'].pull.median()) - (e[e.stand == 'R'].pull.median() - e[e.stand == 'L'].pull.median())))

# 4. who moved: the same hitters, and which balls
print('\n4. WHO MOVED')
h = D.groupby(['batter', 'stand', 'late']).res.agg(['mean', 'size']).unstack('late'); h = h[(h[('size', False)] >= 150) & (h[('size', True)] >= 150)]
ch = h[('mean', True)] - h[('mean', False)]
for s_ in 'RL':
    c = ch.xs(s_, level='stand'); print('   the same %s-handed hitters (150 touched in 2024-25 and in 2026): %d, their own change %+.2f (error %.2f), sd %.2f' % (s_, len(c), c.mean(), c.std() / len(c) ** .5, c.std()))
keep = set(h.index.get_level_values('batter')); N = D[~D.batter.isin(keep)]
print('   hitters not in both: the leftover\'s mean, R and L, 2024-25: %+.2f %+.2f; 2026: %+.2f %+.2f' % tuple(N[(N.late == l) & (N.stand == s_)].res.mean() for l in (False, True) for s_ in 'RL'))
print('   share of touched balls from left-handed hitters: ' + ' '.join('%s %.3f' % (y, (D[D.yr == y].stand == 'L').mean()) for y in ('2024', '2025', '2026')))
print('   the step (R less L, 2026 less 2024-25) by ball: ' + '; '.join('%s %+.2f' % (nm, gap(z)[1] - gap(z)[0]) for nm, z in (
    ('fair', D[D.description == 'hit_into_play']), ('foul', D[D.description == 'foul']), ('bat under 66', D[D.bat_speed < 66]), ('66 to 72', D[(D.bat_speed >= 66) & (D.bat_speed < 72)]),
    ('72 up', D[D.bat_speed >= 72]), ('met under 22 in', D[D.place < 22]), ('22 to 34', D[(D.place >= 22) & (D.place < 34)]), ('34 up', D[D.place >= 34]),
    ('inside third', D[D.inside > 3.3]), ('middle', D[D.inside.abs() <= 3.3]), ('outside', D[D.inside < -3.3]))))
print('   each hand\'s own level in 2026 by ball (R, L): ' + '; '.join('%s %+.2f %+.2f' % (nm, z[z.late & (z.stand == 'R')].res.mean(), z[z.late & (z.stand == 'L')].res.mean()) for nm, z in (
    ('fair', D[D.description == 'hit_into_play']), ('foul', D[D.description == 'foul']), ('2025 alone, all', D.assign(late=D.yr == '2025')))))
cv = pd.concat(C).groupby(level=[0, 1, 2]).sum(); cv['share'] = cv['sum'] / cv['size']
print('   share of touched balls that have a bat direction, by year, hand, kind of ball:'); print(cv.share.unstack([1, 2]).round(3).to_string())
for nm, c in (('the side at contact (intercept x), in', 'ix'), ('place, in', 'place'), ('bat speed', 'bat_speed')):
    print('   %s, middle, R and L by year: ' % nm + ' | '.join('%s %.2f %.2f' % (y, D[(D.yr == y) & (D.stand == 'R')][c].median(), D[(D.yr == y) & (D.stand == 'L')][c].median()) for y in ('2024', '2025', '2026')))
