# 7b2r5n: why do our own plays in the air read +.24? The reader's seconds and start beside the game's own (recorded).   python3 -W ignore zero.py > out/zero.txt
import sys; sys.argv=['x']
from first import *
O=pd.read_pickle('/root/w9/own-hb10.pkl'); O=O[(O.kind=='s13')]; N=played('hb10','/root/w/r88'); t,s,v,c=start(N,PS); N['rt'],N['rs'],N['rv'],N['rc']=t,s,v,c
g=N.groupby('id'); W=lambda k:(N[k]*N.w).groupby(N.id).sum(); Z=pd.DataFrame(dict(m=W('m'),rt=W('rt'),rs=W('rs'),ph=g.ph.first(),tp=W('t'),am=W('airm'),lt=W('landt'))).join(O.set_index('id')[['true','est','t0','s0','v0','outs','la','sk','airm','tp','atnb','ball','tried','far','pos','dist','v','ready']],rsuffix='_g')
Z['dm']=Z.m-Z.true; Z['cl']=np.where(Z.outs==2,'two out',np.where(Z.la>=10,'air u2','ground u2'))
print(Z.sk.value_counts().to_dict())
f=lambda x:'%+.2f (sd %.2f)'%(x.mean(),x.std())
for k,z in Z.groupby('cl'):
    print(k,len(z),'| reader less game: seconds to spare',f(z.dm),'| start',f(z.rt-z.t0),'feet',f(z.rs-z.s0),'| pick-up',f(z.tp-z.tp_g),'| tries %.1f'%(100*z.tried.mean()))
    for q,y in z.groupby('sk'): print('     start kind %d: %5d, reader says may-be-caught %.0f%%; seconds %s start %s feet %s pick-up %s; tries %.1f'%(q,len(y),100*y.ph.mean(),f(y.dm),f(y.rt-y.t0),f(y.rs-y.s0),f(y.tp-y.tp_g),100*y.tried.mean()))
