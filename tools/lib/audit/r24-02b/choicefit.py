# How far a set of engine seasons is from MLB's side x count table: the share of the league's pitches that would have to move (gaps.py's measure).
# python3 -I choicefit.py name=PART4_OUT_DIR ...
import sys, os, json, numpy as np
here = os.path.dirname(os.path.abspath(__file__))
m = json.load(open(f'{here}/../r24-02/out/part4.json'))['ratio']
T = ['FF','SI','FC','SL','ST','CU','CH','FS']; L = []
for arg in sys.argv[1:]:
    name, d = arg.split('=')
    e = json.load(open(f'{d}/part4.json'))
    tot = sum(a['2021-26']['type_pitches'] / np.exp(a['2021-26']['logratio']['est']) for a in e['ratio'].values()) / 1
    N = sum(a['2021-26']['type_pitches'] for a in e['ratio'].values())
    rows = []
    for k, a in e['ratio'].items():
        a = a['2021-26']; Re = np.exp(a['logratio']['est']); Rm = np.exp(m[k]['2024-26']['logratio']['est'])
        rows.append((100 * abs(Re - Rm) * a['type_pitches'] / Re / N, abs(Re - Rm), k))
    rows.sort(reverse=True)
    w = np.array([e['ratio'][k]['2021-26']['type_pitches'] for _, _, k in rows])
    L.append(f'{name}: sum of pitches to move {sum(r[0] for r in rows):.1f} % (192 cells); mean |ratio miss| weighted {np.average([r[1] for r in rows], weights=w):.3f}; largest five: '
             + ', '.join(f'{r[2]} {r[0]:.2f}' for r in rows[:5]))
    c = e['conditions']
    L.append('   fastball contrasts, points: scoring position ' + f"{c['risp|fastballs (FF SI FC)']['2021-26']['est']:+.2f}, 2nd time {c['tto2|fastballs (FF SI FC)']['2021-26']['est']:+.2f}, 3rd {c['tto3|fastballs (FF SI FC)']['2021-26']['est']:+.2f}; same type again (FF SL CH) "
             + ', '.join(f"{c[f'again|{t}']['2021-26']['est']:+.2f}" for t in ('FF','SL','CH')))
open(f'{here}/out/choicefit.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
