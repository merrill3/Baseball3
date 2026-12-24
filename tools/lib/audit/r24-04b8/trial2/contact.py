# Balls in play by strikes, ours beside MLB 2024-25: hits outside home runs (BABIP), exit speed, grounders, liners, flies, popups, homers, and the share of contact put in play.   python3 contact.py MLB.npz PIT_DIR ARM ...
import sys, os, importlib.util, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); from lib8 import rec
s_ = importlib.util.spec_from_file_location('L5', H + '/../../r24-04b5/reader/lib.py'); L5 = importlib.util.module_from_spec(s_); s_.loader.exec_module(L5)
def show(n, d):
    for s in range(3):
        p = d['ip'] & (d['s'] == s) & np.isfinite(d['ev'] + d['la']); c = (d['sw'] & ~d['wh'] & (d['s'] == s)).sum(); e, l = d['evt'][p], d['la'][p]; hit = np.isin(e, (4, 5, 6)); hr = e == 7
        print(f"{n:8s} {s} strikes  BABIP {hit.sum() / (~hr).sum():.4f}  exit speed {d['ev'][p].mean():.1f}  ground {100 * (l < 10).mean():.1f} liner {100 * ((l >= 10) & (l <= 25)).mean():.1f} fly {100 * ((l > 25) & (l <= 50)).mean():.1f} popup {100 * (l > 50).mean():.1f}  homers {100 * hr.mean():.2f}  in play a contact {100 * p.sum() / c:.1f}")
M = L5.mlb(sys.argv[1], [2024, 2025]); show('MLB', M)
for a in sys.argv[3:]: show(a, rec(sys.argv[2], a, range(104, 116)))
