# MLB's price of a mph: a pitcher's own fastball, a hitter's bat speed; between players (held: see each list) and the same player a year apart. Runs a team-game for a whole staff or lineup, + is more runs scored.   SCR=.. python3 price.py   (tab.py first)
#   Two yardsticks: rv, what the pitches really were worth (delta_run_exp); x, the same with balls in play at the worth of their speed and angle (xwOBA), so luck and fielders are out.
import os, numpy as np, pandas as pd; d = pd.read_pickle(os.environ['SCR'] + '/tab.pkl'); PIT, PA, SC = 146.9, 37.6, 1.24
n0 = lambda k: pd.to_numeric(d[k], errors='coerce'); ev = d.events.fillna('').astype(str); d['w1'] = n0('woba_denom').eq(1) & ev.ne(''); x = n0('estimated_woba_using_speedangle'); w = n0('woba_value'); ip = d.description.eq('hit_into_play'); d['xw'] = np.where(d.w1, np.where(ip & x.notna(), x, w), 0.); d['ww'] = np.where(d.w1, w, 0.)
d['K'] = ev.str.startswith('strikeout'); d['BB'] = ev.eq('walk') | ev.eq('hit_by_pitch'); d['HR'] = ev.eq('home_run'); d['ip'] = ip; d['sw'] = d.description.isin(['swinging_strike', 'swinging_strike_blocked', 'foul_tip', 'foul', 'hit_into_play']); d['ms'] = d.description.isin(['swinging_strike', 'swinging_strike_blocked', 'foul_tip']); d['ls'] = n0('launch_speed'); d['bs'] = n0('bat_speed')
def wls(y, X, w, g):
    X = np.column_stack([np.ones(len(y)), X]).astype(float); y, w = np.asarray(y, float), np.asarray(w, float); V = np.linalg.pinv((X.T * w) @ X); b = V @ (X.T @ (w * y)); e = (y - X @ b) * w; _, i = np.unique(g, return_inverse=True); C = np.zeros((i.max() + 1, X.shape[1])); np.add.at(C, i, X * e[:, None]); return b[1], (V @ (C.T @ C) @ V)[1, 1] ** .5
OUT = {'rv, runs': ('rv', PIT), 'x, runs': ('xr', PA / SC), 'strikeouts, points': ('Kr', 100), 'walks and hit batters': ('Br', 100), 'homers a game': ('Hr', PA), 'exit speed': ('evm', 1), 'x on balls in play': ('xip', 1000)}
def say(t, T, key, hold, minn, wt):
    Y = pd.get_dummies(T.y, drop_first=True).astype(float); Z = lambda q, h: np.column_stack([q[key]] + [q[k] for k in h])
    prev = T.set_index(['id', 'y']); a = T.copy(); a['y'] += 1; b = T.merge(a, on=['id', 'y'], suffixes=('', '_0')); ww = 2 / (1 / b[wt] + 1 / b[wt + '_0'])
    print(f'\n{t}: {len(T)} player-seasons, {len(b)} pairs a year apart; {key} spreads {T[key].std():.2f}, its change {(b[key] - b[key + "_0"]).std():.2f}'); R = {}
    for nm, (k, f) in OUT.items():
        o = []
        for lab, h in hold.items():
            r = wls(T[k] * f, np.column_stack([Z(T, h), Y]), T[wt], T.id); o.append('%s %+.3f (%.3f)' % (lab, *r)); R[nm, lab] = r
            for lab2, z in (('24-25', T.y < 2026), ('26', T.y == 2026)):
                if nm in ('rv, runs', 'x, runs') and lab == list(hold)[-1]: q = T[z]; r = wls(q[k] * f, np.column_stack([Z(q, h), (q.y == 2025).astype(float)]), q[wt], q.id); o.append('[%s %+.3f (%.3f)]' % (lab2, *r))
        for lab, h in {'a year apart': list(hold.values())[0], 'and the rest held': list(hold.values())[-1]}.items():
            D = np.column_stack([b[c] - b[c + '_0'] for c in [key] + h] + [b.y == 2026]); r = wls((b[k] - b[k + '_0']) * f, D, ww, b.id); o.append('%s %+.3f (%.3f)' % (lab, *r))
        print('  %-22s' % nm + '; '.join(o))
def agg(g):
    a = g.agg(n=('rv', 'size'), rv=('rv', 'mean'), pa=('w1', 'sum'), xws=('xw', 'sum'), K=('K', 'sum'), BB=('BB', 'sum'), HR=('HR', 'sum'), nip=('ip', 'sum'), sw=('sw', 'sum'), ms=('ms', 'sum')); a['xr'] = a.xws / a.pa; a['Kr'], a['Br'], a['Hr'] = a.K / a.pa, a.BB / a.pa, a.HR / a.pa; a['whiff'] = 100 * a.ms / a.sw; return a
B = d[d.ip]; bip = lambda q, g: q.groupby(g).agg(evm=('ls', 'mean'), xip=('xw', 'mean'))
if __name__ == '__main__':
    G = ['pitcher', 'y']; P = agg(d.groupby(G)).join(bip(B, G)); f = d[d.hv].copy(); L = f.p_throws.eq('L'); f['hb'] = np.where(L, -n0('hb')[f.index], n0('hb')[f.index]); c = f.groupby(G + ['pitch_type']).agg(m=('rv', 'size'), v=('release_speed', 'mean'), ivb=('ivb', 'mean'), hb=('hb', 'mean')).reset_index().sort_values('m').groupby(G).tail(1).set_index(G)
    d['zn'] = n0('zone').between(1, 9); d['far'] = (n0('plate_x').abs() > 1.4) | (n0('plate_z') > 4.1) | (n0('plate_z') < .9); d['fastball'] = d.hv; d['tto'] = n0('n_thruorder_pitcher'); d['late'] = n0('inning') >= 7
    o = d.groupby(G).agg(ext=('release_extension', 'mean'), arm=('arm_angle', 'mean'), zn=('zn', 'mean'), far=('far', 'mean'), fb=('fastball', 'mean'), tto=('tto', 'mean'), late=('late', 'mean')); P = P.join(c[['m', 'v', 'ivb', 'hb', 'pitch_type']]).join(o); P['si'] = (P.pitch_type == 'SI') * 1.; P = P[(P.n >= 500) & (P.m >= 100)].dropna().reset_index(); P['id'] = P.pitcher; P['arm2'] = P.arm ** 2
    say("a mph of a pitcher's own fastball (his most thrown)", P, 'v', {'role held': ['tto', 'late'], 'role, shape': ['tto', 'late', 'ivb', 'hb', 'si', 'ext', 'arm', 'arm2'], 'role, shape, place': ['tto', 'late', 'ivb', 'hb', 'si', 'ext', 'arm', 'arm2', 'zn', 'far']}, 500, 'n')
    G = ['batter', 'y']; H = agg(d.groupby(G)).join(bip(B, G)); s = d[d.bs.notna() & d.sw]; q = s.groupby(G).bs.quantile(.1).rename('q'); s = s.join(q, on=G); s = s[(s.bs >= s.q) | ((s.bs >= 60) & (s.ls >= 90))]; H = H.join(s.groupby(G).agg(bat=('bs', 'mean'), ns=('bs', 'size'))).join(B.groupby(G).ls.quantile(.9).rename('ev90')); d['ch'] = d.sw & ~d.zn; d['out'] = ~d.zn; k = d.groupby(G)[['ch', 'out']].sum(); H['chase'] = k.ch / k.out; H = H[(H.n >= 800) & (H.ns >= 200)].dropna().reset_index(); H['id'] = H.batter
    say("a mph of a hitter's bat speed", H, 'bat', {'nothing held': [], 'misses held': ['whiff'], 'misses and chases held': ['whiff', 'chase']}, 800, 'pa'); say("a mph of a hitter's 90th percentile exit speed", H, 'ev90', {'nothing held': [], 'misses held': ['whiff']}, 800, 'pa'); P.to_pickle(os.environ['SCR'] + '/P.pkl'); H.to_pickle(os.environ['SCR'] + '/H.pkl')
