# Question 6: does the umpire's edge lean by the batter's side, up or down? Called strikes on takes just off each edge, %.   python3 sides.py MLB_DIR PIT_DIR ARM
import sys; from lib5 import *
for n, d in (('MLB 2025', mlb(sys.argv[1], (2025,))), ('MLB 2024', mlb(sys.argv[1], (2024,))), ('ours', engine(sys.argv[2], sys.argv[3]))):
    t = d['tk']; cs = d['o'] == 1; sd = t & (d['dx'] > 0) & (d['dx'] <= .2) & (d['v'] > .15) & (d['v'] < .85); ht = t & (d['dz'] > 0) & (d['dz'] <= .2) & (abs(d['x']) < .55)
    print(f'{n:9s} right-handed batters: away {rate(cs, sd & ~d["L"] & (d["u"] < 0)):5.1f} inside {rate(cs, sd & ~d["L"] & (d["u"] > 0)):5.1f} | left-handed: away {rate(cs, sd & d["L"] & (d["u"] < 0)):5.1f} inside {rate(cs, sd & d["L"] & (d["u"] > 0)):5.1f} | over the top {rate(cs, ht & (d["v"] > 1)):5.1f} under {rate(cs, ht & (d["v"] < 0)):5.1f}')
