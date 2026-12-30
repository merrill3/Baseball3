# 7b2f25 (694), part 3: the legs in the late cells, MLB's side where a list gives it, and whether the surplus grows with each leg's own driver.   python3 -I -W ignore part3.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib25 import *
m,n=men(); o=legs(); a4=o[o.man.between(3,6)&(o.t>0)].reset_index(drop=True); q=blur(a4); nm=dict(N4)
late=(lambda g:set(g.index[g['median']>=2.09]))(q.groupby(cell(q)).t.agg(['median','size'])); B1=np.array([63.64,63.64])
i=q.man.values; q['sx'],q['sy']=[np.choose(i-3,[q['%s%d'%(c,p)].values for p in (3,4,5,6)]) for c in 'xy']
def geo(d,x,y): sr=np.hypot(d.sx,d.sy); d['in']=sr-(d[x]*d.sx+d[y]*d.sy)/sr; d['side']=np.abs(d[x]*d.sy-d[y]*d.sx)/sr; d['run']=np.hypot(d[x]-d.sx,d[y]-d.sy); d['thr']=np.hypot(d[x]-B1[0],d[y]-B1[1]); return d
tr=m.trk&m.sx.notna(); m['sx']+=7; m['sy']-=6.5; m=geo(m,'px','pz'); q=geo(q,'px','pz'); m.loc[~tr,['in','side','run']]=np.nan
m['c'],q['c']=cell(m),cell(q); allm,allq=m,q; m=m[m.c.isin(late)].reset_index(drop=True); q=q[q.c.isin(late)].reset_index(drop=True); R=q[q.race==1]
print('OURS, late cells, 10 50 90 by man'); r2=lambda v:pct(v)
for p in nm:
    d=R[R.man==p]; print('  %-7shad %s s | true feet from home %s | ran %s ft | lost to the run %s s | hands %s | misplay on %.1f of 100 | throw %s ft, %s s | arm %s | batter %s s | margin at first %s (over 0: out)'%(nm[p],r2(d.had),pct(np.hypot(d.x,d.z),f='%.0f'),pct(d.feet,f='%.0f'),r2(d.ran),r2(d.xfer),100*(d.lost>0).mean(),pct(d.tft,f='%.0f'),r2(d.tsec),pct(d.arm,f='%.0f'),r2(d.tb),r2(d.tb-d.t1)))
print('\nWHERE, both sides on the squares, late cells, MLB\'s mix of cells | MLB 10 50 90 (middle by year) | ours')
def wq(d,c,w,qs): v=d[c].values; k=np.isfinite(v)&(w>0); s=np.argsort(v[k]); u=np.cumsum(w[k][s]); return [v[k][s][np.searchsorted(u,x/100*u[-1])] for x in qs]
A=m.groupby('c').size(); S=q.groupby('c').size(); wo=(A.reindex(q.c).fillna(0).values/S.reindex(q.c).values); one=np.ones(len(m)); F=lambda v:' '.join('%.0f'%x for x in v)
for c,t in (('r','feet from home'),('in','feet in from his spot'),('side','feet to the side'),('run','feet he ran'),('thr','feet of the throw')):
    for p in nm: a=m[m.man==p]; g=(q.man==p).values; print('  %-22s%-7s%s (%s) | ours on the cells %s, on its own balls %s'%(t,nm[p],F(wq(a,c,one[:len(a)],(10,50,90))),' '.join('%.0f'%np.nanmedian(a[c][a.y==y]) for y in Y),F(wq(q[g],c,wo[g],(10,50,90))),F(np.nanpercentile(q[g][c],(10,50,90)))))
print('  not matched by feet: slow balls under 70 mph, launch under -10, middle feet in, MLB ours:',{nm[p]:'%.0f %.0f'%tuple(np.nanmedian(d[(d.man==p)&(d.ev<70)&(d.la<-10)]['in']) for d in (allm,allq)) for p in nm})
print('\nDRIVERS: hits of 100 in thirds (MLB\'s cuts) inside the late cells: MLB | ours, both on MLB\'s cells; the surplus top third less bottom (error)')
def rate(d,k,ref):   # ours on MLB's cell mix inside a third
    g=d[k]; w=ref/g.groupby('c').size(); v=g.groupby('c').hit.mean(); z=(ref*v).dropna(); T=ref[z.index].sum(); N=g.groupby('c').size()[z.index]; return z.sum()/T,(ref[z.index]**2*v[z.index]*(1-v[z.index])/N).sum()/T**2
for c,t in (('run','feet he ran (stop, release)'),('thr','feet of the throw'),('in','feet in from his spot'),('side','feet to the side'),('h2f','batter\'s seconds')):
    for p in (4,5,6):
        a=m[(m.man==p)&m[c].notna()]; b=q[(q.man==p)&q[c].notna()]; C=np.percentile(a[c],[33.3,66.7]); E=[-1e9,*C,1e9]; s=[];M_=[];O_=[]
        for l,h in zip(E,E[1:]):
            ka=(a[c]>=l)&(a[c]<h); ref=a[ka].groupby('c').size(); o_,vo=rate(b,(b[c]>=l)&(b[c]<h),ref); z=a[ka].hit; ye=np.std([z[a[ka].y==y].mean() for y in Y],ddof=1)/np.sqrt(3); s.append((o_-z.mean(),vo+max(z.var()/len(z),ye**2))); M_.append(z.mean()); O_.append(o_)
        e=np.sqrt(s[0][1]+s[2][1]); g=s[2][0]-s[0][0]; print('  %-28s%-7s%s | %s | surplus %s | %+.1f (%.1f)%s'%(t,nm[p],' '.join('%.1f'%(100*x) for x in M_),' '.join('%.1f'%(100*x) for x in O_),' '.join('%+.1f'%(100*x[0]) for x in s),100*g,100*e,' grows' if g>2*e else ' falls' if g<-2*e else ''))
print('\nWHAT EACH LEG CAN GIVE, seconds, mean on MLB\'s cells, plays with a race: his feet past 8 at .0165; hands; the throw at MLB\'s arm')
arm={3:76.1,4:77.6,5:83.1,6:84.5}
for p in nm:
    g=((q.man==p)&(q.race==1)).values; d=q[g]; w=wo[g]; av=lambda v:np.average(v,weights=w); u=(d.tsec-.05); print('  %-7srun cost %.2f, hands %.2f, misplay %.2f, dive %.2f, throw %.2f: at MLB\'s mean arm %+.2f, 5 mph more %+.2f'%(nm[p],av(d.ran),av(d.xfer),av(d.lost),av(d.up-d.had-d.lost),av(d.tsec),av(u*(1-d.arm/arm[p])),av(u*(1-d.arm/(d.arm+5)))))
