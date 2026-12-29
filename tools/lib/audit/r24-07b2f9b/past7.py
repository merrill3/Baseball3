# 7b2f9 (651a): ours, balls past a glove (a scratch copy counts BALL.quick's "gets by" on B3.PAST, written beside each season as .past; the seasons come out byte for byte the same).   python3 past7.py ARM ..
import numpy as np,sys
for a in sys.argv[1:]:
    V=[]
    for s in (631,632,633,634):
        x=np.fromfile('/root/w/s651p/%s-%d.f32'%(a,s),'f4').reshape(-1,102); q=np.fromfile('/root/w/s651p/%s-%d.f32.past'%(a,s),'u1'); assert len(x)==len(q)
        k=(x[:,1]<9.5)&(x[:,5]!=-1)&(x[:,5]!=-3)&(x[:,23]==0); t=x[:,4]>=6; f=lambda m,d=k:1000*(k&m).sum()/d.sum()
        V.append([f(t),f(t&(q>0)),f(~t&(q>0))]+[f(t&(q>0)&(x[:,0]>=l)&(x[:,0]<h),k&(x[:,0]>=l)&(x[:,0]<h)) for l,h in ((0,80),(80,90),(90,98),(98,140))])
    V=np.array(V); print(a,'of 1,000 low balls: through %.1f; past a glove and through %.1f (%s); past a glove, then an infielder had it %.1f | past and through by speed 0 80 90 98: %s'%(V[:,0].mean(),V[:,1].mean(),' '.join('%.1f'%v for v in V[:,1]),V[:,2].mean(),' '.join('%.1f'%v for v in V[:,3:].mean(0))))
