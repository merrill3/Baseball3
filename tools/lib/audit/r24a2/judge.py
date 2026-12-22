# R2.4a, try 2's judge (fork4.md): every season-read line, pooled over the seasons given, against the fixed numbers of bands.json.
# No band, standard error or scaling by the number of seasons is worked out here. The reads are chance.py's (the same as gates.py's).
# python3 judge.py bands.json MLB.json DIR HEAD BUILD HEADZ BUILDZ FORMULA.json SEED,SEED,... [OUT.json]
import collections, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chance as C
G, R = C.G, C.R
if __name__ == '__main__':
    K, M, d, names, fj, seeds = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), sys.argv[3], sys.argv[4:8], sys.argv[8], sys.argv[9].split(',')
    HJ, BJ, HZ, BZ = [[json.load(open(f'{d}/{n}-{s}.json')) for s in seeds] for n in names]
    for js in (HJ, BJ, HZ, BZ):
        assert [str(j['seed']) for j in js] == seeds and all(j['align'] == 0 for j in js), 'a season is missing or misaligned'
    H, B, one = C.sums(HJ), C.sums(BJ), np.ones((1, len(seeds)))
    zero = collections.defaultdict(float)  # chance.judge wants standard errors for its own bands; only its values are used
    Q = C.judge(H, B, C.moves(HJ, BJ, HZ, BZ, json.load(open(fj))), {'H': zero, 'B': zero, '3c': collections.defaultdict(lambda: (0, 0))}, M, one, one)
    Q['6 hanger CH'] = Q.pop('6 hanger CH, twelve')
    o, miss, hm = {}, [], []
    for k, (lo, hi) in K['lines'].items():
        v, h = float(Q[k][0][0]), float(Q[k][3][0]); ins = lambda x: (lo is None or x >= lo) and x <= hi
        ok, note = ins(v), ''
        if k.startswith('2 '):
            x = K['gate2_head'][k[-2:]]; dh = abs(h - x['mlb'])
            if not ok and dh > x['head_half'] and abs(v - x['mlb']) <= dh: ok, note = True, ' [no farther than the head]'
        o[k] = dict(value=v, head=h, band=[lo, hi], ok=bool(ok))
        if not ok: miss.append(k)
        if k[0] in '124689' and k not in ('6 league.bb_pct', '6 whiff', '6 babip') and not ins(h): hm.append(k)
        n = 4 if 'babip' in k else 3
        print(f"{k} | {v:+.{n}f} | head {h:+.{n}f} | [{'' if lo is None else format(lo, '+.' + str(n) + 'f')}, {hi:+.{n}f}]{note} | {'pass' if ok else 'MISS'}")
    assert set(K['lines']) == {k for k in Q if 'printed' not in k}, 'a line without a band, or a band without a line'
    print(f"\n{len(seeds)} seasons, {len(o)} lines. MISSED: " + ('; '.join(miss) or 'none'))
    print('the head outside the same band: ' + ('; '.join(hm) or 'none'))
    s = lambda js, k: float(np.mean([j['line'][k] for j in js])); st = [C.stats(z, one) for z in (H, B)]
    print('read: gate 10 with the other SD ' + ' (head '.join(f"{Q['10 (the other SD, printed)'][i][0]:.3f}" for i in (0, 3)) + ')')
    print('whiff % by type, build less head: ' + ', '.join(f"{t} {st[1]['lg ' + t][0] - st[0]['lg ' + t][0]:+.2f}" for t in R.TYPES))
    U = [[u for j in js for u in j['units']] for js in (HJ, BJ)]
    la = lambda u, t: sum(x['la'] * x['bip'] for x in u if x['t'] == t and x['bip']) / sum(x['bip'] for x in u if x['t'] == t)
    print('launch angle, build less head: ' + ', '.join(f'{t} {la(U[1], t) - la(U[0], t):+.2f}' for t in R.TYPES))
    sl = lambda u, *a: R.slope(u, *a, draws=2)['b']
    print(f"VAA slope {sl(U[1], 'FF', 'vaa', ('v',)):.2f} (head {sl(U[0], 'FF', 'vaa', ('v',)):.2f}), SI ride slope {sl(U[1], 'SI', *R.RIDE):.2f} (head {sl(U[0], 'SI', *R.RIDE):.2f}), K % SD {s(BJ, 'k_sd'):.2f} (head {s(HJ, 'k_sd'):.2f}), SP pitches {s(BJ, 'sp_pitches'):.1f} (head {s(HJ, 'sp_pitches'):.1f}), hanger FC {np.mean([j['hanger']['FC'] for j in BJ]):.3f} (head {np.mean([j['hanger']['FC'] for j in HJ]):.3f})")
    print('CH hanger by season, build / head: ' + ' '.join(f"{b['hanger']['CH']:.2f}/{h['hanger']['CH']:.2f}" for h, b in zip(HJ, BJ)))
    if len(sys.argv) > 10: json.dump(o, open(sys.argv[10], 'w'), indent=1)
