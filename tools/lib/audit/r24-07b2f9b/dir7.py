# 7b2f9 (651), part 7, the charge-free ruler done whole: every low ball of the pitch file (no bunts, Denver out), by tracked direction; what no list holds by its written direction less the like's mean shift; the pitcher's and catcher's balls in or out.   python3 -I -W ignore dir7.py ARM ..
import sys; sys.path.insert(0,'.'); DEFL='DEFL=1' in sys.argv; TOUCH='TOUCH=1' in sys.argv; V=[a for a in sys.argv[1:] if '=' not in a]; sys.argv=['x','BYDIR','LA=10']; import seas7; from seas7 import *
b=pd.read_pickle('/root/w/bb.pkl'); b['j']=b.index; b=b[(b.launch_angle<10)&b.launch_angle.notna()&b.mph.notna()&~b.bunt&(b.home_team!='COL')&(b.pos_>=1)&b.wp.notna()].copy(); b['thru']=(b.pos_>=7)|(pd.read_pickle('/root/w/defl.pkl').of.reindex(b.index).values if DEFL else False); b=b[~(b.thru&(b.hit==0)&(b.err==0))]
J=pd.read_pickle('/root/w/jb.pkl'); J=J[(J.pos<7)].set_index('j')[['tx','ty','tp']]; b.index.name=None; b=b.join(J); b.loc[(b.wp-b.tp).abs()>25,['tx','ty','tp']]=np.nan
s=pd.cut(b.wp,np.arange(-90,91,15),labels=False).fillna(0); k=[b.stand,b.thru,s]; m=(b.wp-b.tp).groupby(k).transform('mean').fillna((b.wp-b.tp).mean()); pc=b.pos_<3; b['g0']=np.where(pc,b.wp,b.wp-m); b['ev'],b['la']=b.mph,b.launch_angle; b['L']=(b.stand=='L')*1; b['pos']=b.pos_.clip(3,6)
print('low balls %d: tracked %.1f of 100, by the written place %.1f, pitcher and catcher %.1f'%(len(b),100*(b.tp.notna()&~pc).mean(),100*(b.tp.isna()&~pc).mean(),100*pc.mean()))
def mine(seed):   # MLB's
    r=np.random.default_rng(seed); u=lambda:r.uniform(-7.5,7.5,len(b)); return b.assign(g=np.where(b.tp.notna()&~pc,dg(b.tx+u(),b.ty+u()),b.g0))
def past(arm):   # ours past a glove (past7.py's seasons), rows as ours() keeps them
    L=[]
    for q in (631,632,633,634): a=np.fromfile('/root/w/s651p/%s-%d.f32'%(arm,q),'f4').reshape(-1,102); k=(a[:,1].astype(float)<9.5)&(a[:,5]!=-1)&(a[:,5]!=-3)&(a[:,23]==0); L.append(np.fromfile('/root/w/s651p/%s-%d.f32.past'%(arm,q),'u1')[k]>0)
    return np.concatenate(L)
def us(arm,seed,exact=False):
    o,t,d=ours(arm,(607,608,609,610,631,632,633,634) if arm=='hbfw' and not TOUCH else (631,632,633,634));
    if TOUCH: T=past(arm); assert len(T)==len(o); o['thru']=o.thru&~T
    r=np.random.default_rng(seed); S=np.stack([np.c_[o['x%d'%p],o['y%d'%p]] for p in (3,4,5,6)],1); n=np.arange(len(o)); at=d[:,17]; at=np.where(at<-90,dg(o.x,o.y),at); c=abs(aside(S,at)).argmin(1); R=np.hypot(S[n,c,0],S[n,c,1]); i=np.clip(np.round((R-40)/5),0,38).astype(int); th=np.where(o.thru,d[n,i],dg(o.x,o.y)); th=np.where(th<-90,at,th); q=np.where(o.thru,R*np.cos(np.radians(th-dg(S[n,c,0],S[n,c,1]))),np.hypot(o.x,o.y)); x,y=q*np.sin(np.radians(th)),q*np.cos(np.radians(th)); u=lambda:r.uniform(-7.5,7.5,len(o)); p=(o.who<2).values; o['g']=th if exact else np.where(p,th,dg(GX(x)+u(),GY(y)+u())); o['pos']=o.pos.clip(3,6); return o
MS=[mine(s) for s in (1,2,3)]
def out(n,OS,f=lambda z:z,la=10):
    c=lambda z:f(z)[f(z).la<la-.5]; r=level(c(MS[0]),c(OS[0]),B=30); A=lambda y:np.mean([level(c(a) if y is None else c(a)[c(a).y==y],c(o))[0] for a,o in zip(MS,OS)]); v=[A(y) for y in (2024,2025,2026)]; print('  %-46s MLB %.1f, less MLB\'s %+.1f (over balls %.1f; over seasons %.1f) | %s'%(n,1000*c(MS[0]).thru.mean(),A(None),r[1],np.std(v,ddof=1)/3**.5,' '.join('%+.1f'%x for x in v))); return r
inf=lambda z:z[(z.pos_>=3) if 'pos_' in z else (z.who>=2)]
for a in V:
    OS=[us(a,s+9) for s in (1,2,3)]; print(a)
    for la in (10,7): out('every low ball, launch under %d'%la,OS,la=la); out('... without the pitcher\'s and catcher\'s',OS,inf,la)
    for t,n in ((0,'first not held'),(1,'first held')): out('every low ball, %s'%n,OS,lambda z,t=t:z[state(z.bases)==t])
    for s,n in ((0,'right-handers'),(1,'left-handers')): out(n,OS,lambda z,s=s:z[z.L==s])
    for lo,hi in ((0,80),(80,90),(90,98),(98,140)): out('%d to %d mph'%(lo,hi),OS,lambda z:z[(z.ev>=lo)&(z.ev<hi)])
    tot,K,w,d=level(MS[0],OS[0]); g=(K%1000)*3-49.5; L=(K//100000)//2; print('  where it lies, of 1,000 low balls, by direction (tens of degrees from -45; + right): R',' '.join('%+.1f'%(1000*(w*d)[(L==0)&(g>=x)&(g<x+10)].sum()) for x in range(-45,45,10)),'| L',' '.join('%+.1f'%(1000*(w*d)[(L==1)&(g>=x)&(g<x+10)].sum()) for x in range(-45,45,10)))
