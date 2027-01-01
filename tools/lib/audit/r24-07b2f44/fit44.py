# 7b2f44 (713): part 2, on paper. The replay's check; the forms of the start back; the look.  Writes /root/w/arms/t15.json.   python3 -I -W ignore fit44.py
import sys; sys.argv=['x']+sys.argv[1:]; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib44 import *; from scipy.optimize import minimize_scalar
proof(['t14']); m=mlb44(); o=ours44('t14'); X=json.load(open(W+'split44.json')); f0=lambda v:' '.join('%.0f'%x for x in v); I=lambda d:d.who.isin(INF)
L=lambda d:d[I(d)&(d.la<25)]; A=lambda d:d[(I(d)&(d.la>=25))|d.who.isin((7,8,9))]
print('MLB caught under 25 with no time worked out: %d of %d'%(L(m).tc.isna().sum(),len(L(m))))
p=some(chances(o,{})); print("CHECK, t14's own rule replayed, doubled off: "+'; '.join('%s %.0f for %d'%(n,p[(I(o)&(o.la>=a)&(o.la<b)).values].sum(),o.db[I(o)&(o.la>=a)&(o.la<b)].sum()) for n,a,b in LA)+'; outfielders %.0f for %d'%(p[o.who.isin((7,8,9)).values].sum(),o.db[o.who.isin((7,8,9))].sum()))
ml,ol,ma,oa=L(m),L(o),A(m),A(o); T=[]
for n,a,b in BANDS:
    x=ml[(ml.tc>=a)&(ml.tc<b)]; y=ol[(ol.tc>=a)&(ol.tc<b)]; s,t=sh(x),sh(y); T.append((s[0],s[1],len(y))); print('PIN %-9s MLB %.1f (%s) %.1f, %d, %.0f of 100 catches | t14 %.1f (%s), %d, %.0f'%(n,s[0],f0(s[2]),s[1],len(x),100*len(x)/len(ml),t[0],f0(t[2]),len(y),100*len(y)/len(ol)))
print('middle seconds by man, MLB/ours: '+', '.join('%s %.2f/%.2f'%(nm[w],ml.tc[ml.who==w].median(),ol.tc[ol.who==w].median()) for w in INF))
base=dict(split=X,race=True,brake=20); bi=[((ol.tc>=a)&(ol.tc<b)).values for _,a,b in BANDS]
def rate(F,sub=0):
    q=some(chances(ol,dict(base,look=.6,**F))); return [100*q[k].mean() for k in bi]
def mis(r,T): return sum((x-t[0])**2/(t[1]**2+x*(100-x)/t[2]) for x,t in zip(r,T))
def best(T,say=True):
    R=[]; G=np.round(np.arange(-.4,1.01,.02),2); ra=[rate(dict(after=g)) for g in G]
    i=int(np.argmin([mis(r,T) for r in ra])); R.append(('A',dict(after=float(G[i])),ra[i],2))
    b=min(((mis(r,T),g,u,r) for g in G[::2] for u in np.arange(.5,2.01,.1) for r in [rate(dict(after=g,sure=u))]),key=lambda z:z[0]); R.append(('B',dict(after=float(b[1]),sure=round(float(b[2]),2)),b[3],4))
    b=min(((mis(r,T),g,u,r) for g in G[::2] for u in np.arange(.1,1.01,.1) for r in [rate(dict(after=g,sd=u))]),key=lambda z:z[0]); R.append(('C',dict(after=float(b[1]),sd=round(float(b[2]),2)),b[3],4))
    for n,F,r,k in R: print('FORM %s %s: %s, misfit %.1f, with 2 a number %.1f'%(n,F,' '.join('%.1f'%x for x in r),mis(r,T),mis(r,T)+k))
    return min(R,key=lambda z:mis(z[2],T)+z[3])
w=best(T); print('CHOSEN',w[0],w[1])
go=(ol.g1.eq(1)|ol.g2.eq(1)|ol.g3.eq(1)).values; q=some(chances(ol,dict(base,look=.6,**w[1]))); add=[100*(q[k]*go[k]).sum()/k.sum() for k in bi]; print('of each band, plays with a going runner add',' '.join('%.1f'%x for x in add),'; the pins less that again:'); best([(t[0]-x,t[1],t[2]) for t,x in zip(T,add)])
M=sh(ma); print('LOOK pin: MLB %.2f (%s) %.2f of %d | t14 %.2f'%(M[0],' '.join('%.1f'%x for x in M[2]),M[1],len(ma),sh(oa)[0])); G=np.round(np.arange(0,2.51,.1),2); r=[100*some(chances(oa,dict(base,look=g,**w[1]))).mean() for g in G]; print(' '.join('%.1f:%.2f'%z for z in zip(G,r)))
lk=float(np.round(np.interp(M[0],r,G),2)) if r[0]<M[0]<max(r) else float(G[int(np.argmin(np.abs(np.array(r)-M[0])))]); F=dict(base,look=lk,**w[1]); print('look',lk)
P=chances(o,F); q=some(P); print('PAPER, unfitted: '+'; '.join('%s %.1f'%(n,100*q[(I(o)&(o.la>=a)&(o.la<b)).values].mean()) for n,a,b in LA)+'; outfielders %.2f for MLB %.2f'%(100*q[o.who.isin((7,8,9)).values].mean(),sh(m[m.who.isin((7,8,9))])[0]))
json.dump(dict(json.load(open(W+'arms/t14.json')),**{'BALL.off':F}),open(W+'arms/t15.json','w'))
