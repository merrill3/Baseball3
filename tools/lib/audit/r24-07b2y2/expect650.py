# 7b2y2: what the arm's own chances were worth on the plays played (luck taken out): each gate's expected value, ours, and the chance it passes by it.   python3 -W ignore expect650.py DIR SEED .. >> out/X.txt     (after a season's read; the arm's numbers from arms/err.json)
import sys,os,json; sys.argv=sys.argv; H=os.path.dirname(os.path.abspath(__file__)); D=sys.argv[1]; S=[int(x) for x in sys.argv[2:]]; sys.path.insert(0,H)
from read650 import *
from scipy.stats import norm
G=json.load(open(H+'/arms/err.json'))['ERR.grounder']; lg=lambda x:1/(1+np.exp(-x))
with Pool(4) as p: x=pd.concat([w[0] for w in p.map(one,[('err',s) for s in S],1)],ignore_index=True)
x=x[x.la<10]; x=x[x.k0.isin(['g','k'])].copy(); nm=x.pos.map(PN); F=G['fumble']; W=G['wild']
x['pf']=np.where(x.k0=='g',x.hands*lg(nm.map(F['at']).astype(float)+(F['speed']+nm.map(F['own']).fillna(0))*(x.ev0.clip(60,95)/10-9)+(x.occ&1)*F['on1']),0)
inf=np.hypot(x.sx,x.sy)-np.hypot(x.ix,x.iy); side=np.sqrt((np.hypot(x.sx-x.ix,x.sy-x.iy)**2-inf**2).clip(lower=0))
x['pt']=x.hands*np.where(x.b==1,np.where(x.pos>=4,lg(nm.map(W['long']).astype(float)+W['pow']*np.log(x.d.astype(float)/115)+W['side']*side/10+W['hurry']*(W['mid']-x.tb.astype(float))*10),nm.map(W['first'])),nm.map(W['second']))
x['fum']=x.code.eq('E')&x.b.isna(); won=(x.code.eq('E')&x.b.notna())|((x.b==1)&x.bt.eq(0))|((x.b==2)&x.r1.eq(0)); t=x[(x.car==0)&won].copy(); t['T']=t.code.eq('E')&(t.fl==t.pos)
print('\nWHAT THE CHANCES WERE WORTH, of 1,000 (luck out): MLB | within | worth | got | the chance that four seasons land inside, by it')
def row(l,m,w,q,p,k): e=1000*q[p].mean(); s=1000*np.sqrt((q[p]*(1-q[p])).sum())/len(q); print('  %-20s %5.1f | %4.1f | %5.1f | %5.1f (%.1f off by luck) | %.2f'%(l,m,w,e,1000*q[k].mean(),(1000*q[k].mean()-e)/s,norm.cdf((m+w-e)/s)-norm.cdf((m-w-e)/s))); return norm.cdf((m+w-e)/s)-norm.cdf((m-w-e)/s)
A=[]
for p,m,w in zip(P5,(9.5,13.3,12.4,20.7,17.7),(2.5,2.5,2.5,2.5,4.4)): A.append(row('G1 '+PN[p],m,w,x[x.pos==p],'pf','fum'))
for a,b,m in zip([0,70,80,90,95,100,105],[70,80,90,95,100,105,130],(11.8,13.5,16.4,17.2,19.8,18.1,18.7)): A.append(row('G2 %d-%d'%(a,b),m,3,x[(x.pos>=3)&(x.ev0>=a)&(x.ev0<b)],'pf','fum'))
for p,m,w in zip(P5,(13.1,9.3,3.3,21.1,14.9),(3.4,3,3,3,3)): A.append(row('G4 '+PN[p],m,w,t[(t.pos==p)&(t.b==1)],'pt','T'))
L=[60,90,105,120,135,175]
for a,b,m,w in zip(L,L[1:],(2.0,8.2,12.3,16.6,26.7),(3,3,3,3,4)): A.append(row('G5 %d-%d'%(a,b),m,w,t[(t.pos>=4)&(t.b==1)&(t.d>=a)&(t.d<b)],'pt','T'))
for p,m,w in zip(P5,(66.6,43.3,9.9,8.7,8.6),(32,13.5,4.3,3.6,3.8)): A.append(row('G6 '+PN[p],m,w,t[(t.pos==p)&(t.b==2)],'pt','T'))
print('  all of these inside at once, were they apart: %.2f'%np.prod(A)); print('  fumbles a season worth %.0f, wild throws to first and second %.0f'%(x.pf.sum()/len(S),t.pt[t.b<=2].sum()/len(S)))
