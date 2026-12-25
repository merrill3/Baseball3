# What each setting does to every line this packet owns, and to what it could push out; paired with the base's own swings.   SCR=.. python3 score21.py TAG [SET ..]
#   Hits and homers are priced from the base's own balls by exit speed, launch and direction (arithmetic). MLB beside it, read by the same code.
from places21 import *; from numpy import bincount as BC; np.seterr(all='ignore')
RV = json.load(open(H + '/../r21f-targets.json'))['rv']['2025']; CN = [f'{b}-{s}' for b in range(4) for s in range(3)]; rv = {k: np.array([RV[c].get(k, 1.05) for c in CN]) for k in ('S', 'F', '1B', '2B', '3B', 'HR', 'O')}
def comp(d, ev): k = np.where(np.isfinite(d['bs']), d['hs'], -1); o = np.lexsort((np.nan_to_num(d['bs'], nan=-1), k)); _, s, n = np.unique(k[o], return_index=True, return_counts=True); r = np.empty(len(o)); r[o] = (np.arange(len(o)) - np.repeat(s, n)) / np.repeat(n, n); return r
def cell(ev, la, sp): return (np.clip((ev - 30) // 3, 0, 29) * 34 + np.clip((la + 60) // 4, 0, 33)).astype(int) * 3 + np.digitize(abs(sp), [15, 32])
def lines(d, res, ev, la, sp, price, W, MB, raw=None):
    t = d['t']; ip = res == 2; ev = np.nan_to_num(ev); wh, fo = res == 0, res == 1; b = ip & np.isfinite(la); tb = t[b]; R = {}; n = BC(tb, minlength=8); by = lambda v: BC(tb, v, minlength=8) / n
    c = b & ((d['rank'] >= .1) | ((d['bs'] >= 60) & (ev >= 90))) & np.isfinite(d['bs']); m = BC(t[c], ev[c], minlength=8) / BC(t[c], minlength=8); R['exit speed, mph'] = ev[c].mean(); R['exit by type'] = m - ev[c].mean(); R['launch by type'] = by(la[b]); R['launch spread by type'] = np.sqrt(by(la[b] ** 2) - by(la[b]) ** 2)
    o = np.lexsort((ev[b], d['hs'][b])); h = d['hs'][b][o]; _, st, k = np.unique(h, return_index=True, return_counts=True); r = np.empty(len(o)); r[o] = (np.arange(len(o)) - np.repeat(st, k) + .5) / np.repeat(k, k); q = r > .9; R['best tenth\'s launch by type'] = BC(tb[q], la[b][q], minlength=8) / BC(tb[q], minlength=8)
    R['ground balls %'] = 100 * (la[b] < 10).mean(); R['pop-ups %'] = 100 * (la[b] > 50).mean(); R['pop-ups by type %'] = 100 * by((la[b] > 50) * 1.); R['95+ %'] = 100 * (ev[b] >= 95).mean(); R['110+ %'] = 100 * (ev[b] >= 110).mean()
    if price is not None: P = price[cell(ev[b], la[b], sp[b])]; R['homers a 100 balls'] = 100 * P[:, 3].mean(); R['homers by type'] = 100 * by(P[:, 3]); R['hits a ball in play'] = (P[:, :3].sum(1).sum()) / (1 - P[:, 3]).sum(); R['value a ball, runs x100'] = 100 * (P @ np.array([.45, .76, 1.03, 1.56]) - (1 - P.sum(1)) * .24).mean()
    R['misses %'] = 100 * wh.mean(); R['fouls of contact %'] = 100 * fo.sum() / (~wh).sum()
    if price is not None:
        v = np.zeros(len(t)); cc = d['c']; v[wh] = rv['S'][cc[wh]]; v[fo] = rv['F'][cc[fo]]; x = cc[b]; v[b] = P[:, 0] * rv['1B'][x] + P[:, 1] * rv['2B'][x] + P[:, 2] * rv['3B'][x] + P[:, 3] * rv['HR'][x] + (1 - P.sum(1)) * rv['O'][x]; R['_v'] = 100 * BC(t, v, minlength=8) / BC(t, minlength=8)
    if W is not None:
        B = band(d, wh, fo, (raw < 0, raw != 0)); q = lambda i: B[i] - MB[i]; ok = np.isfinite(q(1)) & (B[0] >= 300); w = np.where(ok, B[0], 0); R['misses by height and type, gap'] = np.average(np.nan_to_num(abs(q(1))), weights=w); R['side fouled, gap'] = np.average(np.nan_to_num(abs(q(3))), weights=np.where(np.isfinite(q(3)), w, 0)); R['four-seamers at the bottom, missed %'] = B[1][0, 5]; sl = (t > 2) & d['plate'] & (d['k'] == 2); R['slow, just inside the top, less MLB'] = 100 * (wh[sl] - W[0][sl]).mean(); sl = (t > 2) & d['plate'] & (d['k'] == 1); R['slow, just over the top, less MLB'] = 100 * (wh[sl] - W[0][sl]).mean()
        for p in ('inside, just in', 'inside, just off', 'outside, just off', 'outside, just in', 'far low'): R['missed ' + p] = 100 * (wh[d['P'][p]] - W[0][d['P'][p]]).mean()
        for p in ('inside, just off', 'far inside', 'outside, just off'): k = d['P'][p] & ~wh; R['fouled ' + p] = 100 * (fo[k] - W[1][k]).mean()
        z = d['e'] <= 0; g = lambda y, w, m: BC(t[m], y[m] * 1. - w[m], minlength=8) / BC(t[m], minlength=8) * 100; R['misses by type, gap (gate)'] = (abs(g(wh, W[0], z)).mean() + abs(g(wh, W[0], ~z)).mean()) / 2; R['fouls by type, gap (gate)'] = (abs(g(fo, W[1], z & ~wh)).mean() + abs(g(fo, W[1], ~z & ~wh)).mean()) / 2; R['misses in the zone by type'] = g(wh, W[0], z); R['misses off it by type'] = g(wh, W[0], ~z)
    return R
def load(tag, sets=()):
    O = gO(ours(tag, sets or ())); O['rank'] = comp(O, 0); O['P'] = lib9.places(O); b = O['ip'] & np.isfinite(O['la']) & (O['code'] < 12); c = cell(O['ev'][b], O['la'][b], O['sp'][b]); n = BC(c, minlength=3060); pr = np.column_stack([BC(c, O['code'][b] == 8 + i, minlength=3060) for i in range(4)]).astype(float)
    big = pr.reshape(30, 34, 3, 4); bn = n.reshape(30, 34, 3); s = np.zeros_like(big); sn = np.zeros(bn.shape); 
    for i in (-1, 0, 1):
        for j in (-1, 0, 1): w = .25 ** (abs(i) + abs(j)); s += w * np.roll(big, (i, j), (0, 1)); sn += w * np.roll(bn, (i, j), (0, 1))
    return O, (s / np.maximum(1e-9, sn)[..., None]).reshape(-1, 4), lib9.want9(O)
def mlbands(): M = gM(mlb()); M['rank'] = comp(M, 0); la = np.nan_to_num(M['la']); f = M['foul'] & np.isfinite(M['la']); return M, band(M, M['wh'], M['foul'], (f & (la > 30), f & ((la > 30) | (la < 0))))
if __name__ == '__main__':
    M, MB = mlbands(); rm = lines(M, np.where(M['wh'], 0, np.where(M['ip'], 2, 1)), M['ev'], M['la'], M.get('sp', M['la'] * 0), None, None, None); hb = M['ip']; rm['homers a 100 balls'] = 100 * M['hr'][hb].mean(); rm['homers by type'] = [100 * M['hr'][hb & (M['t'] == i)].mean() for i in range(8)]
    O, price, W = load(sys.argv[1]); names = sys.argv[2:] or list(O['sets']); RR = {'base': lines(O, O['res'], O['ev'], O['la'], O['sp'], price, W, MB, O['raw'])}
    for n in names: q = O['sets'][n]; RR[n] = lines(O, q['res'], q['ev'], q['la'], q['sp'], price, W, MB, q['off5'])
    json.dump({k: {a: (b.tolist() if hasattr(b, 'tolist') else b) for a, b in v.items()} for k, v in RR.items()}, open(f'{S}/{sys.argv[1]}.score.json', 'w')); one = [k for k, v in RR['base'].items() if np.ndim(v) == 0]; vec = [k for k, v in RR['base'].items() if np.ndim(v) and k != '_v']
    col = ['MLB'] + list(RR); print('%-38s' % '' + ' '.join('%8s' % c[:8] for c in col))
    for k in one: print('%-38s' % k + ' ' + ('%8.2f' % rm[k] if k in rm else '%8s' % ('0' if 'less' in k or 'gap' in k or 'missed ' in k[:7] or 'fouled ' in k[:7] else '-')) + ' ' + ' '.join('%8.3f' % v[k] if abs(v[k]) < 1 else '%8.2f' % v[k] for v in RR.values()))
    for k in vec:
        print('\n%-28s' % k + ' '.join('%6s' % x for x in T) + '   gap')
        if k in rm: print('%-28s' % '  MLB' + ' '.join('%6.2f' % x for x in rm[k]))
        for n, v in RR.items(): print('%-28s' % ('  ' + n) + ' '.join('%6.2f' % x for x in v[k]) + ('  %5.2f' % np.mean(abs(v[k] - np.array(rm[k]))) if k in rm else '  %5.2f' % np.mean(abs(v[k]))))
    print('\nrun value a 100 swings, change from the base (arithmetic)'); [print('%-28s' % ('  ' + n) + ' '.join('%+6.2f' % x for x in RR[n]['_v'] - RR['base']['_v'])) for n in names]
