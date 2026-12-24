# Swing levers with some types' lean moved off the fitted one (feet), the line by count taking the mean back; prints swings by type less MLB's.   python3 swingadj.py PIT_DIR ARM ARM_LEVERS SEEDS SWING_IN.json OUT.json FF=.035 FC=.02 ...
import sys, os, io, json, runpy, contextlib, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); PD, ARM, LV, SD, IN, OUT, *D = sys.argv[1:]; sys.argv = ['fit8.py', PD, ARM, LV, SD]
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path(H + '/../fit8.py')
B = json.load(open(IN)); T, t = g['T'], g['t']; W = B['CPU.swing.type']; sh = 0
for x in D: k, v = x.split('='); W[k]['lean'] = round(W[k]['lean'] + float(v), 4); sh += float(v) * (t == T.index(k)).mean()
B['CPU.swing.line'] = np.round(np.array(B['CPU.swing.line']) - sh, 4).tolist(); p = g['P'](np.ravel(B['CPU.swing.line']), np.ravel(B['CPU.swing.take']), np.array([W[k]['lean'] for k in T]), np.log([W[k]['take'] for k in T]), np.array([W[k]['two'] for k in T])); g['show']('swings', p); json.dump(B, open(OUT, 'w'))
