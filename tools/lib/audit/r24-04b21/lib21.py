# Shared by 4b21: MLB's swings (read12.py on the older ruler) and our loose games (loose21.js) as the same columns.   SCR=SCRATCH holds s12.npz, g/TAG-LEAGUE.f32
import os, sys, json, glob, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path.append(H + '/../r24-04b12'); from lib12 import finish, sub, slope, P12
S = os.environ['SCR']; T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS']; NAME = ['four-seamers', 'sinkers', 'cutters', 'sliders', 'sweepers', 'curves', 'changeups', 'splitters']
B21 = 'ty b s px z L tl spd ivb vaa dvaa bi pi gm move read bspd sq0 spath code'.split(); C9 = 'q_ty q_st mean kk csd mm bb ch eff short tv r0 core9 spd9 off9 res9 in9 z9'.split(); HIT = {8: .88, 9: 1.25, 10: 1.58, 11: 2.03}
def mlb(years=(2024, 2025, 2026)):
    z = np.load(S + '/s12.npz'); m = np.isin(z['y'], years); d = {k: z[k][m] for k in z.files}; d['hs'] = d['bid'].astype(np.int64) * 10 + d['y'] - 2020; d['ps'] = d['pid'].astype(np.int64) * 10 + d['y'] - 2020; d['half'] = (d['top'] - d['bot']) / 2 + .12; d['t'] = d['t'].astype(int); d['grp'] = d['gm']; return finish(d)
def ours(tag, sets=()):                                                # the base's swings; sets: also each setting's own result, as d['SET'] = dict(res, ev, la, sp, tm)
    D = []
    for li, f in enumerate(sorted(glob.glob(f'{S}/g/{tag}-*.f32'))):
        J = json.load(open(f[:-4] + '.json')); a = np.fromfile(f, '<f4').reshape(-1, J['width']).astype(float); nb = J['base']; d = {k: a[:, i] for i, k in enumerate(B21)}; d.update({k: a[:, nb + i] for i, k in enumerate(P12)}); d.update({k: a[:, nb + 24 + i] for i, k in enumerate(C9)}); c = nb + 42; g = lambda k: dict(res=a[:, c + 5 * k].astype(int), ev=a[:, c + 5 * k + 1], la=a[:, c + 5 * k + 2], sp=a[:, c + 5 * k + 3], off5=a[:, c + 5 * k + 4])
        d.update(g(0)); d['sets'] = {n: g(1 + J['names'].index(n)) for n in (sets or J['names'])}; n = len(a); d.update(t=d['ty'].astype(int), L=d['L'] == 1, tl=d['tl'] == 1, hs=d['bi'].astype(np.int64) + 10000 * li, ps=d['pi'].astype(np.int64) + 10000 * li, gm=d['gm'].astype(np.int64) + 10000 * li, h=d['z'] - 2.55, half=np.full(n, .95), y=np.full(n, li)); d['grp'] = d['gm']; D.append(d)
    o = {k: np.concatenate([d[k] for d in D]) for k in D[0] if k != 'sets'}; o['sets'] = {n: {k: np.concatenate([d['sets'][n][k] for d in D]) for k in ('res', 'ev', 'la', 'sp', 'off5')} for n in D[0]['sets']}; o['bs'] = o['bat']; S0 = o.pop('sets')
    # the bat's speed of a miss isn't kept in s12: only met balls have it, so "comp" is read among those
    ce = lambda q: np.clip(np.nan_to_num(q['la']) // 8, 0, 10).astype(int) * 4 + np.digitize(abs(np.nan_to_num(q['sp'])), [50, 60, 80]); out = lambda q: (q['res'] == 2) & (abs(q['sp']) > 45); z = out(o); caught = z & np.isin(o['code'], (2, 3, 4, 5, 7)); pc = np.bincount(ce(o)[z], caught[z], minlength=44) / np.maximum(1, np.bincount(ce(o)[z], minlength=44)); u = np.random.default_rng(21).random(len(z))
    for q in [o] + list(S0.values()): q['res'] = np.where(out(q) & (u >= pc[ce(q)]), 1, q['res'])   # a ball in the air past the lines is a foul, but for the share our fielders catch there (by launch and direction; the same draw for the base and every setting)
    o['wh'], o['foul'], o['ip'] = o['res'] == 0, o['res'] == 1, o['res'] == 2; o['hr'] = o['code'] == 11; o['hit'] = o['code'] >= 8; o['hit'] &= o['code'] < 12; o = finish(o); o['sets'] = S0; return o
def pick(d, m): return {k: (v[m] if isinstance(v, np.ndarray) else {n: {q: w[m] for q, w in s.items()} for n, s in v.items()}) for k, v in d.items()}
def row(n, v, w='%7.1f'): print('%-46s' % n + ' '.join(w % x for x in v), flush=True)
def head(t): print('\n' + t); print('%-46s' % '' + ' '.join('%7s' % x for x in T))
def bt(d, m, f): return [f(d, m & (d['t'] == t)) for t in range(8)]
