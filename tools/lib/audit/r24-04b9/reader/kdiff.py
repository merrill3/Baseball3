# Strikeouts, % of batters, arm against arm on the same seeds, from the stored seasons (.s8 'k': batters, looking, swinging).   python3 kdiff.py DIR A B SEEDS [A B SEEDS ...]   (DIR,DIR2 tried in turn)
import json, sys, os, statistics as st
def k(a, s):
    for d in sys.argv[1].split(','):
        if os.path.exists(f'{d}/{a}-{s}.s8.json'): n, l, w = json.load(open(f'{d}/{a}-{s}.s8.json'))['k']; return 100 * (l + w) / n
    raise SystemExit(f'no {a}-{s}')
q = sys.argv[2:]
for a, b, r in zip(q[::3], q[1::3], q[2::3]): lo, hi = map(int, r.split('-')); x = [k(a, s) for s in range(lo, hi + 1)]; y = [k(b, s) for s in range(lo, hi + 1)]; e = [u - v for u, v in zip(x, y)]; print('%-7s %-7s %s  %.2f and %.2f  difference %+.3f (se %.3f)  one season sd %.2f' % (a, b, r, st.mean(x), st.mean(y), st.mean(e), st.stdev(e) / len(e) ** .5, st.stdev(x)))
