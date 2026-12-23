# R2.4bm questions 3 and 4: who throws a sweeper, and where the slurve belongs. See fork.md. python3 -I who.py CACHE > who.txt
import sys, glob, numpy as np, pandas as pd
C = sys.argv[1]; REPS = 1000; rng = np.random.default_rng(20261223)
cols = ['game_pk', 'game_date', 'inning', 'pitcher', 'p_throws', 'pitch_type', 'release_speed', 'arm_angle', 'ivb', 'hb']
d = pd.concat([pd.read_csv(f, sep='\t', usecols=cols, low_memory=False) for f in sorted(glob.glob(C + '/pitches-20*.tsv.gz'))])
for c in ['inning', 'release_speed', 'arm_angle', 'ivb', 'hb']: d[c] = pd.to_numeric(d[c], errors='coerce').astype(float)
d['y'] = d.game_date.str[:4]
d.loc[d.pitch_type == 'KC', 'pitch_type'] = 'CU'
T = ['FF', 'SI', 'FC', 'SL', 'ST', 'SV', 'CU', 'CH', 'FS']
g = d.groupby(['y', 'pitcher'])
first = d.groupby(['y', 'pitcher', 'game_pk']).inning.min().eq(1).groupby(['y', 'pitcher']).mean()
u = pd.DataFrame({'n': g.size(), 'hand': g.p_throws.first(), 'arm': g.arm_angle.mean(), 'start': first})
cnt = d[d.pitch_type.isin(T)].groupby(['y', 'pitcher', 'pitch_type']).size().unstack(fill_value=0).reindex(columns=T, fill_value=0)
u = u.join(cnt).fillna({t: 0 for t in T})
u = u[u.n >= 300].reset_index()
sh = u[T].div(u.n, axis=0)
has = sh >= 0.03
u['role'] = np.where(u.start >= 0.5, 'SP', 'RP')
u['slot'] = pd.cut(u.arm, [-90, 25, 35, 45, 200], labels=['under 25', '25-35', '35-45', '45+'])

def rate(mask, pop):
    """share of the population with mask, % [95 % over pitchers]"""
    s = pd.DataFrame({'p': u.pitcher[pop], 'a': mask[pop].astype(float), 'b': 1.0}).groupby('p')[['a', 'b']].sum()
    if len(s) == 0: return '-'
    a, b = s.a.to_numpy(), s.b.to_numpy(); W = rng.multinomial(len(a), np.full(len(a), 1 / len(a)), size=REPS)
    bs = (W @ a) / np.maximum(W @ b, 1e-9)
    return '%5.1f [%5.1f, %5.1f] n %d' % (100 * a.sum() / b.sum(), 100 * np.quantile(bs, .025), 100 * np.quantile(bs, .975), int(b.sum()))

print('# Pitcher-seasons with 300+ pitches, 2024-26 by season; "has" = 3 % or more of the pitches. KC in CU.')
for y in ('2024', '2025', '2026'):
    yy = u.y == y
    print('\n## %s: share with each type, starters | relievers' % y)
    for t in T: print(' %-3s SP %s | RP %s' % (t, rate(has[t], yy & (u.role == 'SP')), rate(has[t], yy & (u.role == 'RP'))))
    print(' arsenal size (types at 3 %%+): SP %.2f, RP %.2f' % (has[yy & (u.role == 'SP')].sum(axis=1).mean(), has[yy & (u.role == 'RP')].sum(axis=1).mean()))
yy = u.y == '2025'
allp = yy | (u.y == '2024') | (u.y == '2026')
for name, pop in (('2025', yy), ('2024-26', allp)):
    print('\n## %s: has ST, by role x throwing hand' % name)
    for role in ('SP', 'RP'):
        for h in 'RL': print(' %s %s  %s' % (role, h, rate(has.ST, pop & (u.role == role) & (u.hand == h))))
    print('## %s: has ST / SL, by arm slot (degrees), and hand' % name)
    for s in ('under 25', '25-35', '35-45', '45+'):
        m = pop & (u.slot == s)
        print(' %-9s ST %s   SL %s   RHP ST %s   LHP ST %s' % (s, rate(has.ST, m), rate(has.SL, m), rate(has.ST, m & (u.hand == 'R')), rate(has.ST, m & (u.hand == 'L'))))
    print('## %s: what a pitcher with / without a sweeper also has (share of pitcher-seasons)' % name)
    for label, m in (('with ST', pop & has.ST), ('without ST', pop & ~has.ST)):
        print(' %-11s SL %s   CU %s   SL and CU %s   neither SL nor CU %s' % (label, rate(has.SL, m), rate(has.CU, m), rate(has.SL & has.CU, m), rate(~has.SL & ~has.CU, m)))
    print(' among ST throwers: SL %s ; among SL throwers: ST %s ; both as share of all %s' % (rate(has.SL, pop & has.ST), rate(has.ST, pop & has.SL), rate(has.SL & has.ST, pop)))
    for t in ('SL', 'ST'):
        for role in ('SP', 'RP'):
            m = pop & has[t] & (u.role == role); v = 100 * sh[t][m]
            both = pop & has.SL & has.ST & (u.role == role)
            print(' usage of %s when thrown, %s: mean %.1f %% (p25 %.1f p75 %.1f, n %d); when both thrown: SL %.1f %%, ST %.1f %% (n %d)' % (t, role, v.mean(), v.quantile(.25), v.quantile(.75), m.sum(), 100 * sh.SL[both].mean(), 100 * sh.ST[both].mean(), both.sum()))

print('\n## Do pitchers with both separate them? pitcher-seasons with 50+ of each: SL less ST (mph, ride in, arm-side break in); 2024-26')
x = d[d.pitch_type.isin(['SL', 'ST'])].groupby(['y', 'pitcher', 'pitch_type']).agg(n=('ivb', 'size'), v=('release_speed', 'mean'), ivb=('ivb', 'mean'), hb=('hb', 'mean'))
x = x[x.n >= 50].unstack().dropna()
for f in ('v', 'ivb', 'hb'):
    df = x[f]['SL'] - x[f]['ST']
    bs = [df.sample(len(df), replace=True, random_state=int(i)).mean() for i in range(REPS)]
    print(' %-3s mean %.2f [%.2f, %.2f]  p10 %.2f p50 %.2f p90 %.2f  n %d' % (f, df.mean(), np.quantile(bs, .025), np.quantile(bs, .975), df.quantile(.1), df.median(), df.quantile(.9), len(df)))
# against the league's own gap (all SL less all ST units)
a = d[d.pitch_type.isin(['SL', 'ST'])].groupby(['y', 'pitcher', 'pitch_type']).agg(n=('ivb', 'size'), v=('release_speed', 'mean'), ivb=('ivb', 'mean'), hb=('hb', 'mean'))
a = a[a.n >= 50].groupby('pitch_type')[['v', 'ivb', 'hb']].mean()
print(' league-wide (every unit): SL - ST v %.2f ivb %.2f hb %.2f' % tuple(a.loc['SL'] - a.loc['ST']))

print('\n## Question 4: the slurve (SV) against ST and CU (KC in CU), pitcher-seasons with 30+ pitches of the type, 2024-26')
x = d[d.pitch_type.isin(['SV', 'ST', 'CU', 'SL'])].groupby(['pitch_type', 'y', 'pitcher']).agg(n=('ivb', 'size'), v=('release_speed', 'mean'), ivb=('ivb', 'mean'), hb=('hb', 'mean')).reset_index()
x = x[x.n >= 30]
for t in ('SV', 'ST', 'CU', 'SL'):
    s = x[x.pitch_type == t]
    print(' %-3s n %4d  speed %.2f (SD %.2f)  ride %.2f (SD %.2f)  arm-side break %.2f (SD %.2f)' % (t, len(s), s.v.mean(), s.v.std(), s.ivb.mean(), s.ivb.std(), s.hb.mean(), s.hb.std()))
sv = x[x.pitch_type == 'SV']; m = sv[['v', 'ivb', 'hb']].mean()
for t in ('ST', 'CU', 'SL'):
    s = x[x.pitch_type == t]; z = (m - s[['v', 'ivb', 'hb']].mean()) / s[['v', 'ivb', 'hb']].std()
    bs = []
    for _ in range(REPS):
        a1 = sv.sample(len(sv), replace=True, random_state=rng.integers(1 << 30))[['v', 'ivb', 'hb']].mean(); b = s.sample(len(s), replace=True, random_state=rng.integers(1 << 30))[['v', 'ivb', 'hb']]
        bs.append(np.sqrt((((a1 - b.mean()) / b.std()) ** 2).sum()))
    print(' SV to %s: gap over that type\'s SD: speed %.2f, ride %.2f, break %.2f ; distance %.2f [%.2f, %.2f]' % (t, z.v, z.ivb, z.hb, np.sqrt((z ** 2).sum()), np.quantile(bs, .025), np.quantile(bs, .975)))
for y in ('2024', '2025', '2026'): print(' SV share of pitches %s: %.2f %%' % (y, 100 * (d.pitch_type[d.y == y] == 'SV').mean()))
