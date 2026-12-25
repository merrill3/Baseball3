# The brief's gates for one arm: from read2.py's lines (SUMS/ARM.val.json), the balls (.bip) and the verdict file.   SCR=.. python3 gates.py SUMS_DIR ARM FROM-TO [VERDICT.txt] [BASE_ARM: the change from it beside]
import sys, json, re, numpy as np, os; from pathlib import Path; H = Path(__file__).resolve().parent; D, A, S = sys.argv[1:4]; S = range(int(S.split('-')[0]), int(S.split('-')[1]) + 1); T = 'FF SI FC SL ST CU CH FS'.split(); R = {l['id']: l for l in json.load(open(H / '../r24-rule2/rule2-1.json'))['lines']}
def val(a): V = json.load(open(f'{D}/{a}.val.json')); return {k: np.array([np.nan if x is None else x for x in v], float) for k, v in V.items()}
def balls(a):
    P = os.environ['SCR'] + '/pit'; o = []
    for s in S: q = np.fromfile(f'{P}/{a}-{s}.bip', '<f4').reshape(-1, 17); la, c = q[:, 1], q[:, 5].astype(int); h = c >= 8; g = np.digitize(la, [10, 25, 50.0001]); o.append([h[g == i].mean() for i in range(4)] + [h[la < -20].mean(), 100 * (q[:, 0] >= 95).mean(), 100 * (q[:, 0] >= 110).mean(), q[:, 0].mean()])
    return np.array(o)
V, B = val(A), balls(A); base = sys.argv[5] if len(sys.argv) > 5 else None; V0, B0 = (val(base), balls(base)) if base else (None, None)
out = []
def line(n, x, lo, hi, mlb, x0=None, w=3):
    m, e = x.mean(), x.std(ddof=1) / len(x) ** .5; ok = (lo is None or m >= lo) and (hi is None or m <= hi); out.append(ok) if (lo, hi) != (None, None) else 0
    print('  %-34s MLB %7s  ours %7.*f (%.*f)  %-18s %s%s' % (n, mlb, w, m, w, e, '[%s, %s]' % ('' if lo is None else round(lo, 4), '' if hi is None else round(hi, 4)) if (lo, hi) != (None, None) else 'recorded', 'holds' if ok else 'OUT', '   change %+.*f' % (w, m - x0.mean()) if x0 is not None else ''))
z = lambda k: V0[k] if base else None
print(A, sys.argv[3], '\nEXIT SPEED BY TYPE (rule 2.1\'s bands; 1 out at most)'); n = 0
for t in T: r = R['j exit ' + t]; line(t, V['j exit ' + t], r['number'] - r['allowed'], r['number'] + r['allowed'], round(r['number'], 2), z('j exit ' + t), 2); n += not out.pop()
out.append(n <= 1); print('  -> %d out: %s' % (n, 'holds' if n <= 1 else 'OUT')); print('THE STEP\'S GATES')
line('misses by height and type', V['j misses'], None, 1.3, 0, z('j misses'), 2); line('four-seamers at the bottom', V['j FF bottom in'], None, 12, 9.76, z('j FF bottom in'), 2)
for t in ('CH', 'FS', 'CU', 'SI', 'FF', 'FC', 'SL', 'ST'): r = R['j homers ' + t]; g = t in ('CH', 'FS', 'CU', 'SI'); line('homers ' + t, V['j homers ' + t], r['number'] - r['allowed'] if g else None, r['number'] + r['allowed'] if g else None, round(r['number'], 2), z('j homers ' + t), 2)
v = np.array([V['j value ' + t].mean() for t in T]); out.append(abs(v).max() <= .25); print('  run value by type: %s; worst %.2f (.25) %s' % (' '.join('%s %+.2f' % q for q in zip(T, v)), abs(v).max(), 'holds' if out[-1] else 'OUT')); print('THE LEAGUE')
for n, k, lo, hi, m in (('homers', 'g HR', 1.10, 1.18, 1.14), ('runs', 'n runs', 4.35, 4.55, 4.45), ('BABIP (stop)', 'n babip', .287, .300, .2907), ('doubles (stop)', 'n doubles', 1.538, 1.65, 1.578), ('triples', 'n triples', .117, .157, .137), ('strikeouts %', 'g K%', 22.0, 22.8, 22.36), ('walks %', 'g BB%', None, None, 8.11)): line(n, V[k], lo, hi, m, z(k), 4 if 'BABIP' in n else 3)
for i, (n, lo, hi, m) in enumerate((('grounders\' hits', None, .285, .269), ('liners\'', .633, .653, .643), ('flies\'', .239, None, .254), ('pop-ups\'', .004, None, .015), ('choppers\'', None, .170, .136), ('95+ mph %', None, None, 39.6), ('110+ mph %', None, None, 1.55), ('mean exit speed', None, None, 88.38))): line(n, B[:, i], lo, hi, m, B0[:, i] if base else None, 4 if i < 5 else 2)
if len(sys.argv) > 4: m = [re.match(r'(.+?) \|', l)[1] for l in open(sys.argv[4]) if l.rstrip().endswith('| MISS')]; out.append(len(m) <= 8); print('PITCH LINES OUT: %d (8) %s: %s' % (len(m), 'holds' if len(m) <= 8 else 'OUT', '; '.join(m)))
print('gates read here: %d, out %d' % (len(out), out.count(False)))
