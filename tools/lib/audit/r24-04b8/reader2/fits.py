# The MLB models the other scripts read, fitted once and kept (scratch only).   SCR=SCRATCH python3 fits.py NAME...
from com import *; import joblib
B = mlb([2024, 2025])
for n in sys.argv[1:]:                                                      # e.g. wh-0-0-all, sw-1-0-half: what, hands, scaled height, all games or the even ones
    y, h, s, k = n.split('-'); q = B['sw'] if y == 'wh' else np.ones(len(B['t']), bool); q = q & ((B['gm'] % 2 == 0) if k == 'half' else True); d = sub(B, q); joblib.dump(trees(d, d[y], int(h), int(s)), f'{S}/m-{n}.joblib'); print(n, len(d['t']))
