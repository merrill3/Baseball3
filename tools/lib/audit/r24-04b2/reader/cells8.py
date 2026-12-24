# Target 8 on the arithmetic point: which cells get worse, and the cells that stay far off.   python3 -I cells8.py ../out/point.json ../targets.json
import sys, json
P, J = (json.load(open(f)) for f in sys.argv[1:3]); A, B, C = P['cells'], P['today']['cells'], J['cells']
big = [k for k in C if C[k]['weight'] >= .1]; print(len(big), 'of 80 cells have 0.1 % or more:', round(sum(C[k]['weight'] for k in big), 2), '% of pitches')
def show(ks, t): print(t); [print(f"  {k:20s} weight {C[k]['weight']:5.2f} %   place {B[k][0]:+.1f} -> {A[k][0]:+.1f}   height {B[k][1]:+.1f} -> {A[k][1]:+.1f}   chase+waste {B[k][2]:+.1f} -> {A[k][2]:+.1f}   zone {B[k][3]:+.1f} -> {A[k][3]:+.1f}") for k in ks]
w = lambda k, i: abs(A[k][i]) - abs(B[k][i])
show([k for k in big if max(w(k, 0), w(k, 1)) > 1], 'CAUGHT by target 8 (over 1.0 in worse, place or height)')
show([k for k in big if .5 < max(w(k, 0), w(k, 1)) <= 1], 'near (0.5 to 1.0 in worse)')
show([k for k in C if C[k]['weight'] < .1 and max(w(k, 0), w(k, 1)) > 1], 'worse, but under 0.1 %')
show(sorted([k for k in big if max(abs(A[k][0]), abs(A[k][1])) > 2.5], key=lambda k: -C[k]['weight']), 'still over 2.5 in off')
show(sorted([k for k in big if abs(A[k][2]) > 5 and abs(A[k][2]) > abs(B[k][2]) + 2], key=lambda k: -C[k]['weight']), 'chase + waste over 5 points off and over 2 worse')
show(sorted([k for k in big if w(k, 3) > 3], key=lambda k: -C[k]['weight']), 'zone % over 3 points worse')
m = lambda D, i: sum(C[k]['weight'] * abs(D[k][i]) for k in C) / 100; print('means today', [round(m(B, i), 2) for i in range(4)], 'point', [round(m(A, i), 2) for i in range(4)])
