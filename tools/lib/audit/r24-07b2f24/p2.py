# 7b2f24 (693), part 2: how late the relay is.   python3 -I -W ignore p2.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib24 import *; from scipy.optimize import minimize,brentq
m=mlb(); m=m[(m.bases==1)&(m.outs<2)&m.man.between(3,6)&~m.of]; m['turn']=m.e.isin(['grounded_into_double_play','double_play']); m=m[m.turn|(m.e=='force_out')].copy(); m=m[m.h2f.notna()]; m['t']=m.h2f
C='ev la L who code T0 up car ready td cov2 tball rel fly cov1 t1b tb late turnlen r0 xfer ran lost b'.split()
o=pd.concat([pd.DataFrame(np.fromfile(W+'s24/t5-%d.f32.dp'%s,'f4').reshape(-1,24).astype(float),columns=C).assign(y=s) for s in SE],ignore_index=True); o['man']=(o.who+1).astype(int); o=o[(o.code>0)&(o.tball>0)&(o.b==2)&o.man.between(3,6)].copy(); o['turn']=o.code==5; o['t']=o.tb-o.late
p_=lambda x:np.where(x>-.25,1/(1+np.exp(-np.clip(x,-9,9)/.07)),0); print('outs at second: MLB %d, ours %d; the replay of the chance: played %.1f, worked out %.1f of 100'%(len(m),len(o),100*o.turn.mean(),100*p_(o.tb-o.t1b).mean())); print('batter s, 10 50 90: MLB %s | ours own %s, on the play %s'%(pct(m.t),pct(o.t),pct(o.tb)))
def fit(d,w=None):
    x,y=d.t.values-4.45,d.turn.values*1.; w=np.ones(len(d)) if w is None else w; f=lambda b:(w*np.logaddexp(0,-(2*y-1)*(b[0]+b[1]*x))).sum(); b=minimize(f,[.3,2.],method='BFGS').x; return 4.45-b[0]/b[1],4.394/b[1],b
r=np.random.default_rng(5)
def shift(a,b):   # B: seconds off our own arrival to give MLB's turned on the same batters (ours weighted to MLB's bands of batter time)
    e=np.r_[0,np.arange(4.15,4.8,.1),99]; A=np.histogram(a.t,e)[0]/len(a); i=np.digitize(b.t,e)-1; B=np.bincount(i,minlength=len(A))/len(b); w=(A/np.maximum(B,1e-9))[i]; q=(b.tb-b.t1b).values; g=lambda d:np.average(p_(q+d),weights=w)-a.turn.mean(); return brentq(g,-1,2)
def bs(f,a,b,n=12): v=[f(a.sample(len(a),replace=True,random_state=r.integers(1e9)),b.sample(len(b),replace=True,random_state=r.integers(1e9))) for _ in range(n)]; return np.std(v,axis=0)
G=[('all four',lambda d:d.man>0)]+[(n,(lambda p:lambda d:d.man==p)(p)) for p,n in N4]; S=[('under 75',0,75),('75 to 90',75,90),('90 up',90,200)]
print('\nturned of 100 outs at second; the fit: batter s at which half are turned, width 10 to 90 | A ours less MLB (error) | B seconds (error)')
def row(n,a,b): x,y=fit(a),fit(b); s=shift(a,b); e=bs(lambda a,b:(fit(b)[0]-fit(a)[0],shift(a,b)),a,b); v=[100*a.turn[a.y==q].mean() for q in Y]; print('  %-16s n %5d %5d | %.1f (%s) %.1f | MLB %.2f w %.2f, ours %.2f w %.2f | A %+.2f (%.2f) | B %+.3f (%.3f); by year %s'%(n,len(a),len(b),np.mean(v),' '.join('%.0f'%z for z in v),100*b.turn.mean(),x[0],x[1],y[0],y[1],y[0]-x[0],e[0],s,e[1],' '.join('%.2f'%shift(a[a.y==q],b) for q in Y)))
for n,f in G: row(n,m[f(m)],o[f(o)])
for n,f in G[3:]+G[1:3]:
    for z,l,h in S: q=lambda d:d[f(d)&(d.ev>=l)&(d.ev<h)]; row(n+' '+z,q(m),q(o))
print('\nby batter s, turned of 100: MLB, ours'); ed=[0,4.15,4.25,4.35,4.45,4.55,4.65,4.75,9]
for n,f in G: a,b=m[f(m)],o[f(o)]; print('  %-9s'%n,' | '.join('%.0f %.0f'%(100*a.turn[(a.t>=l)&(a.t<h)].mean(),100*b.turn[(b.t>=l)&(b.t<h)].mean()) for l,h in zip(ed,ed[1:])))
print('\nour legs, s, 10 50 90')
for n,f in G:
    d=o[f(o)]; c=d[d.car==0]; l=d[d.lost==0]; print('  %-9s carried %.0f of 100, misplayed %.0f | stop %s | stop to feed %s | feed flight %s | waited for the man at second: %.0f of 100, %s | turn (catch to release) %s | throw %s | waited at first %.0f of 100 | arrives %s | batter %s | margin %s'%(n,100*d.car.mean(),100*(d.lost>0).mean(),pct(d.T0),pct((c.ready-c.T0)[c.lost==0]),pct(np.minimum(c.tball,c.tball)-c.ready),100*(c.cov2>=c.tball-1e-3).mean(),pct((c.tball-c.ready)[c.cov2>=c.tball-1e-3]),pct(d.rel-d.tball),pct(d.fly),100*(d.cov1>=d.t1b-1e-3).mean(),pct(d.t1b),pct(d.tb),pct(d.tb-d.t1b)))
c=o[(o.car==0)&(o.lost==0)]
for z,l,h in S: d=c[(c.ev>=l)&(c.ev<h)&(c.man.isin([5,6]))]; print('  third and short, %s: stop %s | to feed %s | feed %s | turn %s | arrives %s | lost the wait, mean s: %.3f'%(z,pct(d.T0),pct(d.ready-d.T0),pct(d.tball-d.ready),pct(d.rel-d.tball),pct(d.t1b),(d.tball-d.ready).mean()))
print('what each change alone gives, turned of 100 (third, short, second, first); MLB',[round(100*m.turn[m.man==p].mean(),1) for p in (5,6,4,3)])
R=o.tb-o.t1b; wt=np.where((o.car==0),np.maximum(0,o.cov2-1e-9-(o.ready+0)),0)
own=np.where(o.car==0,o.tball-o.ready,0); flyt=np.where(o.car==0,.05+o.td/np.maximum(1,o.td)*0,0)
for n,x in (('as played',0),('no misplay (lost off)',o.lost),('turn .1 quicker',.1),('turn never over its middle',np.maximum(0,(o.rel-o.tball)-np.median(o.rel-o.tball)))): print('  %-28s'%n,[round(100*p_((R+x)[o.man==p]).mean(),1) for p in (5,6,4,3)])
print('off the bag at second when the feed is there (ball waits), of the four, mean s by man:',{n:round(float((d.cov2-d.ready)[(d.car==0)].median()),2) for n,d in ((n,o[o.man==p]) for p,n in N4)})
wd=np.where(o.car==0,.0091*np.maximum(0,o.td-40),0); print('feed ft 10 50 90 and the turn\'s own extra for a long feed (two.wide), s:',{n:(pct(o.td[(o.man==p)&(o.car==0)],f='%.0f'),pct(wd[(o.man==p)&(o.car==0)])) for p,n in N4}); print('  with that extra out: turned (third, short, second, first)',[round(100*p_((R+wd)[o.man==p]).mean(),1) for p in (5,6,4,3)],'; the spread of the arrival for one batter, sd s, by man (5 6 4 3):',[round((o.t1b-o.tb)[o.man==p].std(),2) for p in (5,6,4,3)],'of it the turn\'s',[round((o.rel-o.tball)[o.man==p].std(),2) for p in (5,6,4,3)])
