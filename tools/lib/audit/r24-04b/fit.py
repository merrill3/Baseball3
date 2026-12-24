# The fit (fork.md 3).   python3 fit.py DIR SEEDS(104-109) ROUND:TABLE.json ...   ROUND: an arm's name in DIR; TABLE: its CPU.pitch.zone (4 x 3)
# Prints each round's miss by count and the next table: each cell moved by its miss over the gain (0.57, or measured from the rounds once there are two).
import sys, json, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0]); from target import *
d, sd, *arms = sys.argv[1:]; a, b = map(int, sd.split('-')); S = range(a, b + 1); X, Y = [], []
for x in arms:
    arm, f = x.split(':'); t = json.load(open(f)); t = np.array(t['CPU.pitch.zone'] if isinstance(t, dict) else t).ravel(); n, z = load(d, arm, S); v = pooled(n.sum(0), z.sum(0)); X.append(t); Y.append(v)
    print(f'{arm:7s} mean miss {miss(v):.3f}, signed {(WEIGHT * (v - MLB)).sum():+.2f} |', ' '.join(f'{c} {e:+.2f}' for c, e in zip(COUNTS, v - MLB)), '| shares of pitches', ' '.join(f'{p:.2f}' for p in 100 * n.sum(0) / n.sum()))
gain = 57.0
if len(X) > 1: dx, dy = X[-1] - X[0], Y[-1] - Y[0]; gain = float((dx * dy).sum() / (dx * dx).sum()); print(f'gain, all cells {gain:.1f} points for 1.00 of aim; by cell', np.round(dy / np.where(abs(dx) < .004, np.nan, dx), 0))
print(json.dumps({'CPU.pitch.zone': np.round(X[-1] - (Y[-1] - MLB) / gain, 4).reshape(4, 3).tolist()}))
