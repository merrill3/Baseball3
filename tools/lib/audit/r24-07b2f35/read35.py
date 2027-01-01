# 7b2f35 (704): part 1, the batter.   python3 -I -W ignore read35.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib35 import *
M,O=load(); f4=lambda d:d[four(d)]; M=f4(M); O={a:f4(o) for a,o in O.items()}; LO,HI_=np.nanpercentile(M.rs,[25,75]); P=O['pooled']
def grp(d,c,mid=True):   # 0 slow, 1 middle, 2 fast batter; -1 out. c: bt, bt0 (seconds: fewer is faster), bspd
    k=(d.rs.between(LO,HI_) if mid else d.rs.notna())&d[c].notna(); s=d[c] if c=='bspd' else -d[c]; return np.where(k,np.digitize(s,np.nanpercentile(s[k],[33.3,66.7])),-1)
def vw(d,q,w=None):
    x=d.went.values[q]*1.; y=d.y.values[q]; w=np.ones(len(x)) if w is None else w; p=(x*w).sum()/w.sum(); return 100*p,100*se(p,w.sum()**2/(w*w).sum(),[(x*w)[y==s].sum()/w[y==s].sum() for s in np.unique(y)])
def slope(d,g,l,h,ys=None,W_=None):
    b=((d.ev>=l)&(d.ev<h)).values&(np.ones(len(d),bool) if ys is None else d.y.isin(ys).values); r=[vw(d,b&(g==j),None if W_ is None else W_[j]) for j in (0,2)]; return r[1][0]-r[0][0],np.hypot(r[0][1],r[1][1])
L=lambda d,g,l,h:' '.join('%.1f'%vw(d,((d.ev>=l)&(d.ev<h)).values&(g==j))[0] for j in (0,1,2))+' (n %s)'%' '.join('%d'%((d.ev>=l)&(d.ev<h)&(g==j)).sum() for j in (0,1,2))
sh=lambda t:'%+.1f (%.1f)'%t
print('1. WENT BY THE BATTER (slow middle fast; fast less slow), runner in the middle half')
for (l,h),e in zip(EV,en):
    print(e)
    for c,n in (('bt','clock'),('bspd','sprint')): g=grp(M,c); print('  MLB %-22s'%n,L(M,g,l,h),sh(slope(M,g,l,h)),'| years',' '.join(sh(slope(M,g,l,h,[y])) for y in Y))
    for c,n in (('bt','(a) as 702'),('bt0','(b) without the mishit'),('bspd','(c) sprint')):
        gs={a:grp(o,c) for a,o in O.items()}; print('  ours %-22s'%n,L(P,gs['pooled'],l,h),sh(slope(P,gs['pooled'],l,h)),'| arms',' '.join(sh(slope(O[a],gs[a],l,h)) for a in AR))
def wide(d,c,l,h,ys=None):   # every runner, each runner third counting the same
    g=grp(d,c,False); t=np.digitize(d.rs,np.nanpercentile(M.rs,[33.3,66.7])); r=[slope(d,np.where(t==j,g,-1),l,h,ys) for j in range(3)]; return np.mean([x[0] for x in r]),np.sqrt(sum(x[1]**2 for x in r))/3
print('wide cut (every runner), under 75: MLB clock',sh(wide(M,'bt',0,75)),'sprint',sh(wide(M,'bspd',0,75)),'| ours (a)',sh(wide(P,'bt',0,75)),'(b)',sh(wide(P,'bt0',0,75)),'(c)',sh(wide(P,'bspd',0,75)))
q=(P.ev<75)&P.bt.notna(); print('ours under 75: sd of seconds to first %.3f, of them the mishit %.3f, legs and side %.3f; correlation of the mishit with exit speed %.2f'%(P.bt[q].std(),P.mlate[q].std(),P.bt0[q].std(),P.mlate[q].corr(P.ev[q])))
print('2. WHICH BALLS, under 75: of 100, slow | fast batter')
rt=np.nanpercentile(M.rs[M.rs.between(LO,HI_)],[33.3,66.7])
V=dict(side=(lambda d:d.L.values,'R L'),man=(lambda d:d.end.values-3,'1B 2B 3B SS'),feet=(lambda d:np.digitize(d.d2,[30,50,70,90]),'<30 30 50 70 90+'),direction=(lambda d:np.digitize(d.g,[-27,-9,9,27]),'3B-side .. 1B-side'),exit=(lambda d:np.digitize(d.ev,[50,60,65,70]),'<50 50 60 65 70+'),runner=(lambda d:np.digitize(d.rs,rt),'slow mid fast'))
def dist_(d,q,f): v=f(d)[q]; return np.bincount(v,minlength=f(d).max()+1)/q.sum()
gm={'bt':grp(M,'bt')}; gm['bt0']=gm['bt']; G={c:grp(P,c) for c in ('bt','bt0')}; U=lambda d,g,j:(d.ev<75).values&(g==j)
for n,(f,lab) in V.items():
    s=lambda d,g:' | '.join(' '.join('%.0f'%(100*z) for z in dist_(d,U(d,g,j),f)) for j in (0,2)); print('  %-9s (%s) MLB %s ; (a) %s ; (b) %s'%(n,lab,s(M,gm['bt']),s(P,G['bt']),s(P,G['bt0'])))
def rake(d,q,tg,names):
    w=np.ones(q.sum()); c={n:V[n][0](d)[q] for n in names}
    for _ in range(40):
        for n in names: b=np.bincount(c[n],w,minlength=len(tg[n])); w*=np.where(b>0,tg[n]*w.sum()/np.maximum(b,1e-9),1)[c[n]]
    return w
ALL=list(V)
for c,t in (('bt','(a)'),('bt0','(b)')):
    g=G[c]; print('3. SLOPE under 75, cut',t,'ours',sh(slope(P,g,0,75)),'MLB',sh(slope(M,gm[c],0,75)))
    for ns in [[n] for n in ALL]+[['man','direction'],ALL]:
        W1_={j:rake(P,U(P,g,j),{n:dist_(M,U(M,gm[c],j),V[n][0]) for n in ns},ns) for j in (0,2)}; W2_={0:np.ones(U(P,g,0).sum()),2:rake(P,U(P,g,2),{n:dist_(P,U(P,g,0),V[n][0]) for n in ns},ns)}
        print("  %-15s to MLB's mix %s | fast to our slow's mix %s"%('+'.join(ns) if len(ns)<6 else 'all six',sh(slope(P,g,0,75,None,W1_)),sh(slope(P,g,0,75,None,W2_))))
