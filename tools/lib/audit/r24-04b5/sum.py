# One season's pitches (.pit) to the sums the reader needs.   python3 sum.py FILE.pit OUT_DIR     -> OUT_DIR/NAME.sum.json
from join import *
if __name__ == '__main__':
    X = surfaces(); p, out = sys.argv[1:3]; d = b4.pit([p]); d['e'] = np.maximum(d['a'], d['bb_']); d['g'] = lib3.TG[d['t']]; o = sums(d, want(d, X)); f = np.fromfile(p, DT)['f']; k = (f & 32) > 0; two = (d['a'] > 0) & (d['bb_'] > 0)
    o['looking'] = [int(k.sum()), int((k & d['cs']).sum())]; o['off two edges'] = [int((d['e'] > 0).sum()), int(two.sum())]; o['zone'] = [np.bincount(d['c'], minlength=12).tolist(), np.bincount(d['c'], d['e'] <= 0, 12).astype(int).tolist()]; o['pitches'] = len(f)
    json.dump(o, open(f'{out}/{os.path.basename(p)[:-4]}.sum.json', 'w'))
