# Why gate 1 can't reach 0: the same fit with the league's shares of side changed to MLB's.  python3 floor.py DUMP ARM SEEDS START.json OPP_SHARE(0 = as played)
import sys, io, contextlib, runpy, os, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); src = open(f'{here}/fit.py').read(); opp = float(sys.argv[5])
sys.argv = ['fit.py', *sys.argv[1:4], os.devnull, sys.argv[4]]
if opp: src = src.replace("n = N.sum((1, 2, 3));", f"_o = N[:, 12:].sum() / N.sum(); N[:, 12:] *= {opp} / _o; N[:, :12] *= (1 - {opp}) / (1 - _o)\nn = N.sum((1, 2, 3));")
src = src.replace('AIM[', 'AIM[').replace("if len(sys.argv) > 5", "if len(sys.argv) > 5")
buf = io.StringIO(); g = {'__file__': f'{here}/fit.py', '__name__': 'x'}
with contextlib.redirect_stdout(buf): exec(compile(src, 'fit', 'exec'), g)
print(buf.getvalue().split('\n')[1]); r, N, M = g['r'], g['N'], g['MLB']; own = r['own']; ok = (own >= .03) & g['Q'][:, None]; E = np.einsum('uc,ut->tc', N.sum((2, 3)), own * ok); O = r['R'] * E
print('gap by cell, % of pitches (MLB ratios x our own use, less what is thrown):', np.round(100 * (M * E - O).sum(0) / O.sum(), 2).tolist())
print('gap by type:', dict(zip(g['T'], np.round(100 * (M * E - O).sum(1) / O.sum(), 2).tolist())), 'sum of MLB ratios weighted by our cells, by type:', np.round((M * E).sum(1) / E.sum(1), 3).tolist())
