# Where MLB's fielders stand, read from which balls are caught (state.md 507): the direction where a ball of like depth and hang is an out most often. MLB 2024-26; no positions in the cache, so this is inferred.   SCR=.. python3 spots18.py [ARM FROM-TO]
import sys; sys.path.insert(0,__file__.rsplit('/',2)[0]+'/r24-04b15m'); from lib15 import *
m=mlb([2024,2025,2026]); m=m[m.dist.notna()]; out=~m.events.isin(['single','double','triple','home_run','field_error']); D=pd.DataFrame(dict(a=np.where(m.stand=='R',-m.pull,m.pull),L=(m.stand=='L').values,ev=m.ev,la=m.la,d=m.dist,o=out.values)); S_=[('MLB',D)]
if len(sys.argv)>1:
    A=sys.argv[1]; a,b=map(int,sys.argv[2].split('-')); q=np.concatenate([np.fromfile(f'{S}/pit/{A}-{s}.bip','<f4').reshape(-1,17) for s in range(a,b+1)]); S_.append((A,pd.DataFrame(dict(a=q[:,2],L=q[:,4]>0,ev=q[:,0],la=q[:,1],d=q[:,7],o=(q[:,5]<7)))))
def peak(x,o,lo,hi):   # the middle of the outs' hill: where an out is as likely this far to one side as to the other, from a smoothed curve's weight above its floor
    g=np.arange(lo,hi+.1,.5); w=np.exp(-.5*((g[:,None]-x[None])/2.)**2); p=(w*o).sum(1)/w.sum(1); k=p>p.min()+.6*(p.max()-p.min()); i=p.argmax(); a=i; b=i
    while a>0 and k[a-1]: a-=1
    while b<len(g)-1 and k[b+1]: b+=1
    return (g[a]+g[b])/2,p.max()
def boot(x,o,lo,hi): r=np.random.default_rng(1); c=peak(x,o,lo,hi); s=[peak(x[i],o[i],lo,hi)[0] for i in (r.integers(0,len(x),len(x)) for _ in range(12))]; return '%6.1f (%.1f) top %.2f'%(c[0],np.std(s),c[1])
for n,la0,la1,d0,d1,e0,P in (('outfield liners, 230-330 ft',10,25,230,330,0,[('LF',-42,-12),('CF',-13,13),('RF',12,42)]),('outfield, 25-35 degrees',25,35,230,350,0,[('LF',-42,-14),('CF',-13,13),('RF',14,42)]),('grounders 90+ mph',-20,5,-1,999,90,[('3B',-43,-22),('SS',-24,-3),('2B',3,24),('1B',22,43)])):
    print(n)
    for k,z in S_:
        z=z[(z.la>=la0)&(z.la<la1)&(z.d>=d0)&(z.d<d1)&(z.ev>=e0)]
        for L in (False,True): q=z[z.L==L]; q=q.iloc[:40000]; print('  %-4s %s bats  '%(k,'LR'[1-int(L)]),' | '.join(p+' '+boot(q.a.values.astype(float),q.o.values*1.,lo,hi) for p,lo,hi in P),' n',len(q))
