# Barrel with the offset lever: what 10 % of bat.square pays with it on, against the same lever at the hitter's own number; and what the lever does to the league and between hitters.   SCR=.. python3 barrel21c.py
from barrel21b import *
O, price, W = load('sr'); S1 = O['sets']; v = {n: R(S1[n]) for n in S1}; v['base'] = R(O); P = [('k 0', 'sq.9', 'base'), ('k 1', 'off1 sq.9', 'off1'), ('k 2', 'off2 sq.9', 'off2'), ('k 2.5', 'o2.5 .9', 'only.9')]
print('\nper point of squared-up balls, by the lever\'s size (MLB from barrel.txt)'); print('%-32s' % '' + ' '.join('%8s' % p[0] for p in P)); print('%-32s' % 'points for 10 % of bat.square' + ' '.join('%+8.2f' % (v[a] - v[b])[0] for _, a, b in P))
for i in range(1, len(N)): print('%-32s' % N[i] + ' '.join('%+8.3f' % ((v[a] - v[b])[i] / (v[a] - v[b])[0]) for _, a, b in P))
print('runs a 100 balls for 10 %'.ljust(32) + ' '.join('%+8.3f' % (v[a] - v[b])[9] for _, a, b in P)); print('\nthe league, the lever on, less off'); [print('%-32s' % N[i] + ' '.join('%+8.3f' % (v[b] - v['base'])[i] for _, a, b in P)) for i in range(len(N))]
