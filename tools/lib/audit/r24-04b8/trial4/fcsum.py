# One season's cutters by count, from its .rec: pitches, in the zone, hit batters, swings, whiffs.   python3 fcsum.py DIR/NAME.rec OUT_DIR
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/..'); from lib8 import *
f, out = sys.argv[1:3]; n = os.path.basename(f)[:-4]; arm, seed = n.rsplit('-', 1); d = rec(os.path.dirname(f), arm, [int(seed)]); m = d['t'] == 2; json.dump([np.bincount(d['c'][m], v[m] * 1., 12).tolist() for v in (np.ones(len(m)), d['zone'], d['hb'], d['sw'], d['wh'])], open(f'{out}/{n}.fc.json', 'w'))
