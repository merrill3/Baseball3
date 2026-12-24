# The two-strike table by my own code: whole plate appearances rebuilt pitch by pitch, MLB by year and population beside the replayed seasons.   SCR=.. python3 twostrike.py PIT_DIR SEEDS
import sys, os, numpy as np
S = os.environ['SCR']; z = np.load(S + '/raw.npz'); R = {k: z[k] for k in z.files}
RT = np.dtype([('px','<f4'),('z','<f4'),('ev','<f4'),('la','<f4'),('sd','<f4'),('jl','<f4'),('pid','<u4'),('bid','<u4'),('gm','<u2'),('t','u1'),('b','u1'),('s','u1'),('sl','u1'),('tl','u1'),('sp','u1'),('f','u1'),('cs','u1'),('evt','u1'),('inn','u1')])
isd = lambda *n: np.isin(R['d'], [i for i, x in enumerate(R['dn']) if x in n]); ise = lambda *n: np.isin(R['e'], [i for i, x in enumerate(R['en']) if x in n])
M = dict(s=R['s'], miss=isd('swinging_strike', 'swinging_strike_blocked', 'foul_tip'), foul=isd('foul'), ip=isd('hit_into_play') & ~R['bunt'], cs=isd('called_strike'), ball=isd('ball', 'blocked_ball'), K=ise('strikeout', 'strikeout_double_play'), W=ise('walk'), I=ise('intent_walk'), H=ise('hit_by_pitch'), last=~ise('', 'truncated_pa'), auto=isd('automatic_strike'))
anyb = R['bunt'] | isd('foul_bunt', 'missed_bunt', 'bunt_foul_tip')
new = np.r_[True, (R['gm'][1:] != R['gm'][:-1]) | (R['ab'][1:] != R['ab'][:-1])]; pa = np.cumsum(new) - 1; n = pa[-1] + 1
_, gp = np.unique(R['gm'].astype('i8') * 10**7 + R['pid'], return_inverse=True); top = np.zeros(gp.max() + 1); np.maximum.at(top, gp, np.nan_to_num(R['v'])); pp = top[gp] < 82   # a pitcher-game whose hardest pitch is under 82 mph: a position player
def table(d, pa, n, keep=None):
    b = lambda m: np.bincount(pa[m], minlength=n) > 0; two = d['s'] == 2; end = b(d['last']); q = end if keep is None else end & keep; N = q.sum(); r2 = b(two) & q; K, W, I = b(d['K']) & q, b(d['W']) & q, b(d['I']) & q
    # a strikeout looking ends on a called strike (or the clock's)
    look = b(d['K'] & (d['cs'] | d['auto'])) & q; sw = d['miss'] | d['foul'] | d['ip']; m = two & q[pa]; g = lambda a, c: 100 * (a & c & m).sum() / (c & m).sum(); ip = b(d['ip']) & q; tk = d['cs'] | d['ball']
    return [N, 100 * K.sum() / N, 100 * (K & ~look).sum() / N, 100 * look.sum() / N, 100 * r2.sum() / N, 100 * K.sum() / r2.sum(), 100 * (q & ~r2 & ip).sum() / N, 100 * (q & ~r2 & ~ip).sum() / N, m.sum() / r2.sum(), g(sw, sw | tk), g(d['miss'], sw), g(d['foul'], sw), g(d['ip'], sw), g(d['cs'], tk)]
rows = 'batters|strikeouts %|swinging|looking|reach two strikes %|strike out from there %|in play before two strikes %|walk, hit batter or other before two|2-strike pitches a batter there|2-strike: swing %|miss a swing %|foul a swing %|in play a swing %|looking a take %'.split('|')
if __name__ == '__main__':
    cols, C = [], {}; P = np.zeros(n, bool); P[pa[pp]] = 1; B = np.zeros(n, bool); B[pa[anyb]] = 1; I = np.zeros(n, bool); I[pa[M['I']]] = 1; yr = np.zeros(n, int); yr[pa] = R['y']; Y = np.isin(yr, [2024, 2025])
    for nm, k in [('24-25 all', Y), ('no intent.', Y & ~I), ('no bunts', Y & ~I & ~B), ('nor pos.pl.', Y & ~I & ~B & ~P)] + [(str(y), (yr == y) & ~I & ~B & ~P) for y in range(2021, 2027)]: C[nm] = table(M, pa, n, k)
    lo, hi = map(int, sys.argv[2].split('-'))
    for a in sys.argv[3:]:
        X = []
        for s in range(lo, hi + 1):
            x = np.fromfile(f'{sys.argv[1]}/{a}-{s}.rec', RT); f = x['f']; e = (f & 8) > 0   # pa flag on the last pitch
            # pitches come in game order by half-inning or not: check, a batter's pitches follow one another
            nw = np.r_[True, e[:-1]]; p = np.cumsum(nw) - 1; same = (x['bid'][1:] == x['bid'][:-1]) | nw[1:]; assert same.mean() > .999, same.mean()
            sw, wh, ip = (f & 1) > 0, (f & 2) > 0, (f & 4) > 0; hb = (f & 64) > 0; cs = x['cs'] == 1
            X.append(table(dict(s=x['s'], miss=wh, foul=sw & ~wh & ~ip, ip=ip, cs=cs, ball=~sw & ~cs & ~hb, K=(f & 32) > 0, W=(f & 16) > 0, I=np.zeros(len(x), bool), H=hb, last=e, auto=np.zeros(len(x), bool)), p, p[-1] + 1))
        X = np.array(X); C[a] = X.mean(0); C['(se)'] = X.std(0, ddof=1) / len(X) ** .5
    print(' ' * 38 + ' '.join('%11s' % c for c in C)); [print('%-38s' % r + ' '.join('%11.2f' % C[c][i] for c in C)) for i, r in enumerate(rows)]
