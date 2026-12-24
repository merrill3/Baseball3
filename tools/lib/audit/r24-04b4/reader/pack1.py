# My table in the form the step's lib.py reads (same pitches, my own flags).   python3 -I pack1.py MLB.npz PACK.npz
import sys, numpy as np
z = np.load(sys.argv[1]); k = z['ok'] & (z['t'] < 9) & (z['b'] < 4) & (z['s'] < 3) & np.isfinite(z['px'] + z['pz'] + z['top'] + z['bot']); g = lambda n: z[n][k]; R = 1.45 / 12
np.savez(sys.argv[2], px=g('px'), z=g('pz'), bot=g('bot') - R, top=g('top') + R, t=g('t').astype('u1'), b=g('b').astype('u1'), s=g('s').astype('u1'), sl=g('L').astype('u1'), tl=g('TL').astype('u1'), sw=g('sw'), cs=g('cs'), hb=g('hb'), wh=g('wh'), ip=g('ip'), y=g('y'), bid=g('bid'), gm=g('gm')); print(int(k.sum()), 'pitches')
