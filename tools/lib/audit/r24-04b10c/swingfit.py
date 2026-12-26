# 4b10c part 1: fits our hitters' choice to MLB's swings and writes the lever file.   python3 swingfit.py CACHE BATS.json OUT.json
from fit import *; import sys
d=load(sys.argv[1]); s=Fit(d,J=sys.argv[2],n=int(os.environ.get('N',450000))); z,Fm,k,t=s.z,s.Fm,s.k,s.t; ch=G[t]==2
p=s.e.p(); a,b,c=table(t,k,s.e.x,z,s.y,p); print(len(d),'pitches; today: gap %.2f worst %.1f'%(np.average(abs(a-b),weights=s.on),abs(a-b)[s.on>1000].max()))
U=float(os.environ.get('U',.23))    # more for a pitch he didn't pick up: better.py
def one(q,u): h=z+(q[:3][k]+u)*(Fm-q[3]); return np.where(h<1.6,1.6-(1.6-h)*q[4:7][k],np.where(h>2.55,h+q[7]*ch+q[8:11][k],h))
def mk(q): return one(q,0),one(q,U)
s.run('share by strikes, at, low by strikes, changeups top, high by strikes',[.32,.29,.26,2.1,.57,.78,.86,.26,0,0,0],mk,True); q=np.round(s.q[:11],3).tolist(); arm(s,{'share':q[:3],'unread':U,'at':q[3],'low':q[4:7],'high':q[8:11],'top':{'CH':q[7],'FS':q[7]}},sys.argv[3])
y=s.y; e=s.e; x=np.abs(e.x); B=[.6,.83,1.0,1.2,1.4,1.7,2.2]; m=(z>1.6)&(z<3.5); print('swing % beside the plate by side distance, ft, at the zone\'s heights, MLB/today/fitted:'); f=s.P(s.q); e.seen=Eyes.seen.__get__(e); p0=e.p()
for g in range(3):
    for w in range(3): print('  ',GN[g],w,' '.join('%.1f:%.0f/%.0f/%.0f'%(l,100*y[i].mean(),100*p0[i].mean(),100*f[i].mean()) for l,h in zip(B,B[1:]) for i in [m&(G[t]==g)&(k==w)&(x>=l)&(x<h)]))
