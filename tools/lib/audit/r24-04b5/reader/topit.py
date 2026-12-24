# My .rec files as the trial's .pit files, so its own judge (rule.js, reader.py) can read my seasons.   python3 topit.py SEASONS_DIR OUT_DIR ARM ...
import sys, os, glob, json, shutil, subprocess, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); 
NP = lambda q: np.dtype([(a, t) for a, t in q]); BASE = [('px','<f4'),('z','<f4'),('pid','<u4'),('bid','<u4'),('t','u1'),('b','u1'),('s','u1'),('sl','u1'),('tl','u1')]
DT = NP(BASE + [('f','u1'),('cs','u1'),('o','u1')]); RT = NP([('px','<f4'),('z','<f4'),('ev','<f4'),('la','<f4'),('sd','<f4'),('jl','<f4'),('pid','<u4'),('bid','<u4'),('gm','<u2'),('t','u1'),('b','u1'),('s','u1'),('sl','u1'),('tl','u1'),('sp','u1'),('f','u1'),('cs','u1'),('evt','u1'),('inn','u1')])
s, o = sys.argv[1:3]; os.makedirs(o, exist_ok=True)
for a in sys.argv[3:]:
    for f in sorted(glob.glob(f'{s}/{a}-*.rec')):
        n = os.path.basename(f)[:-4]
        if os.path.exists(f'{o}/{n}.sum.json') or not os.path.exists(f'{s}/{n}.cells.json'): continue
        x = np.fromfile(f, RT); y = np.zeros(len(x), DT)
        for k in ('px', 'z', 'pid', 'bid', 't', 'b', 's', 'sl', 'tl', 'cs'): y[k] = x[k]
        e = np.maximum(abs(x['px']) - .83, np.maximum(1.6 - x['z'], x['z'] - 3.5)); y['f'] = x['f'] | (128 * (e <= 0)).astype('u1'); y.tofile(f'{o}/{n}.pit'); subprocess.run([sys.executable, H + '/../sum.py', f'{o}/{n}.pit', o], check=True); os.remove(f'{o}/{n}.pit'); [shutil.copy(f'{s}/{n}.{e}', o) for e in ('json', 'cells.json')]
print(len(glob.glob(o + '/*.sum.json')), 'seasons ready')
