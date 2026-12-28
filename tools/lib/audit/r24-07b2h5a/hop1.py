# 7b2h5a (584): what the two spins do to one chop on our ground: seconds to 40, 60, 90 and 120 ft on each arm's clock.   python3 -I hop1.py
import pandas as pd,numpy as np
from scipy.interpolate import RegularGridInterpolator as I
print('exit launch | seconds to 40 60 90 120 ft: '+' | '.join(('today','stop at -30','the bat\'s','the bat\'s, no push forward')))
T=[pd.read_pickle('/root/w/time-%s.pkl'%a) for a in ('d0','d30','dB','dBn')]
for e in (50,60,70,80,90):
    for l in (-20,-35,-45,-60): print('%4d %5d | '%(e,l)+' | '.join(' '.join('%4.2f'%I((t['ev'],t['la'],t['r']),t['t'])((e,l,r)) for r in (40,60,90,120)) for t in T))
