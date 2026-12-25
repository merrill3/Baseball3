# Recorded numbers of 4b21, not gates: changeups' softest tenth, soft grounders, 110+, fouls of contact by side of the plate and type.   PIT=.. python3 rec21.py ARM SEED,SEED ..  |  mlb
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); a = sys.argv[1:]; sys.argv = sys.argv[:1]; sys.path[:0] = [H + '/../r24-04b19']; from lib19 import *
T = 'FF SI FC SL ST CU CH FS'.split()
def show(n, b, f):
    print(n, 'balls %d; soft grounders (under 10, under 75) %.2f %%; 110+ %.2f %%' % (len(b), 100 * ((b.la < 10) & (b.ev < 75)).mean(), 100 * (b.ev >= 110).mean())); q = lambda t, p: np.nanpercentile(b.ev[b.t == t], p)
    print('  exit speed 10th in 100: ' + ' '.join('%s %.1f' % (t, q(t, 10)) for t in T)); print('  fouls of contact, inside half / outside half: ' + ' '.join('%s %.1f/%.1f' % (t, 100 * f.foul[(f.t == t) & f.ins].mean(), 100 * f.foul[(f.t == t) & ~f.ins].mean()) for t in T))
if a[0] == 'mlb':
    m = pd.read_pickle('/root/b3-audit/mlbsw.pkl'); m = m[(m.bunt != 1)] if 'bunt' in m else m; M = {'FF': 'FF', 'SI': 'SI', 'FC': 'FC', 'SL': 'SL', 'ST': 'ST', 'CU': 'CU', 'KC': 'CU', 'CH': 'CH', 'FS': 'FS'}
    m['t'] = m.pitch_type.map(M); m = m[m.t.notna()]; b = m[(m.inplay == 1) & m.launch_speed.notna() & m.launch_angle.notna()].rename(columns=dict(launch_speed='ev', launch_angle='la')); f = m[(m.foul == 1) | (m.inplay == 1)].copy(); f['ins'] = np.where(f.stand == 'R', -f.plate_x, f.plate_x) > 0; f['foul'] = f.foul == 1; show('MLB 2024-26', b, f)
else:
    for i in range(0, len(a), 2):
        d = ours(a[i], [int(s) for s in a[i + 1].split(',')]); 
        d['t'] = np.array(T)[d.t.values]
        b = d[d.inplay & d.la.notna()]; f = d[d.foul | d.inplay].copy(); f['ins'] = f.ins > 0; show(a[i], b, f)
