# 7b2g4c (734), parts 1 and 2: share fair; the strays fitted on even game ids, read on odd.   python3 -I -B -W ignore part12.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib734 import *
from scipy.optimize import minimize; from scipy.stats import norm
f=fouls(); g=mlb().game.nunique(); print('fouls a game %.2f (MLB, label foul); with exit speed and launch %.3f, with bat tracking too %.3f'%(len(f)/g,f[['la','ev']].notna().all(axis=1).mean(),f[F].notna().all(axis=1).mean()))
print('of fouls with launch and speed, under 65 mph and under 10: with bat tracking %.3f'%f[(f.ev<65)&(f.la<10)][F].notna().all(axis=1).mean())
d=touched(); d=d[d.la<25].reset_index(drop=True); tr=places(d); bz=two(d,16); a=ourtouched(); print('ours: touched a game %.1f, fouls %.1f; MLB tracked touched, launch under 25: %d, fair %d'%(len(a)/a.groupby('y').game.nunique().sum(),(~a.fair).sum()/a.groupby('y').game.nunique().sum(),len(d),d.fair.sum()))
o=a[a.la<25].reset_index(drop=True); oz=two(o,4,True); y=d.y.values; lo,ev,la=(d.la<10).values,d.ev.values,d.la.values; now=mix(d,bz,TODAY); fair=d.fair.values; odd=(d.game%2==1).values
i=lo&fair; b=bench(d[i].reset_index(drop=True),[{}],8)[0][0]; print('proof 2: the mix less 731\'s redrawn bench on fair low balls (a fair draw weighs a ball by its chance of being fair, so like is set beside like by drawing both again):')
def redrawn(k): x=now[:,k].copy(); w=np.abs(x)<=45; return x[:, w.any(0)],w[:,w.any(0)]
for L,(p,q) in zip(('under 65','65 to 95','95 up'),((-99,65),(65,95),(95,199))):
    k=i&(ev>=p)&(ev<q); x,w=redrawn(k); wt=(w/w.sum(0)).ravel(); v=x.ravel(); s=np.argsort(v); c=np.cumsum(wt[s])/wt.sum(); m=[v[s][np.searchsorted(c,z/100)] for z in Q]; e=b[:,(ev[i]>=p)&(ev[i]<q)]; print('  %-9s %s'%(L,T(np.array(m)-np.percentile(e,Q),'%+.2f')))
# balls glanced back never reach the rule (found after the raw fit was seen: out/part12-raw.txt): their share of our touched balls, cell by cell, is taken out of MLB's fouls
bk=backs(); bk.loc[bk.ad.isna(),'ad']=0; print('ours, all touched a game %.1f: fair or foul by the rule %.1f, glanced back %.1f; MLB fouls + balls in play %.1f. Glanced back, of touched under 10: %.3f'%(len(bk)/1000,(bk.back==0).sum()/1000,bk.back.sum()/1000,len(f)/g+50.7,bk[bk.la<10].back.mean()))
# the fit
am=aimmid(d).values; cell=((d.R*1)*40+lo*20+np.digitize(ev,[55,65,75,95])*4+np.digitize(am,[10,30,51])).values.astype(int); lb=np.clip((d.lost.values/.02).astype(int),0,35); tb=np.clip((turn(d)/.2).astype(int),0,10); sub=lb*11+tb; ED=np.arange(-45,46,10)
def bins(x): return np.where(np.abs(x)>45,9,np.clip(((x+45)/10).astype(int),0,8))
ck=((bk.R*1)*40+(bk.la<10)*20+np.digitize(bk.ev,[55,65,75,95])*4+np.digitize(aimmid(bk),[10,30,51])).values.astype(int); use=(bk.la<25).values; BK=np.bincount(ck[use],bk.back.values[use],80)/np.maximum(np.bincount(ck[use],minlength=80),1); k_n=lambda k:np.bincount(cell[k],minlength=80)
def prep(k,clean=True):
    n=int(k.sum()); G=80*396; N=np.bincount(cell[k]*396+sub[k],minlength=G).reshape(80,396).astype(float); H1=np.zeros(G*10)
    for r in bz[0]: H1+=np.bincount((cell[k]*396+sub[k])*10+bins(r[k]),minlength=G*10)/len(bz[0])
    O=np.zeros(800); q=k&fair
    for r in tr: O+=np.bincount(cell[q]*10+bins(np.clip(r[q],-44.9,44.9)),minlength=800)/4
    O=O.reshape(80,10); O[:,9]=np.bincount(cell[k&~fair],minlength=80); 
    if clean: O[:,9]=np.maximum(O[:,9]-BK*k_n(k),0)
    return N,H1.reshape(80,396,10),O
LX=np.repeat(np.arange(36)*.02+.01,11); LX[-11:]=.7; TX=np.tile(np.arange(11)*.2+.1,36)
def exp_(c,P): p=c['top']/(1+np.exp(-(c['at']+c['turned']*TX+c['lost']*LX))); e=norm.cdf((ED-c['mid'])/c['sd']); s=np.append(np.diff(e),1-e[-1]+e[0]); return np.einsum('cgb,g->cb',P[1],1-p)+(P[0]@p)[:,None]*s
def nll(c,P,B): E=exp_(c,P)+1e-9; O=P[2]; E=E if B else E[:,:9]; O=O if B else O[:,:9]; return -(O*np.log(E/E.sum(1,keepdims=True))).sum()
KEY=['at','lost','turned','top','sd','mid']; RG=[(-14,-1),(2,30),(0,2),(.2,1),(25,90),(-15,15)]
def fit(P,B,free=('at','lost','turned','top','sd'),mid=0.):
    ix=[KEY.index(k) for k in free]; best=None
    for s in ([-6,10,.5,.8,45,0],[-4.4,5.4,.5,1,40,0],[-9,20,.2,.6,60,0]):
        mk=lambda v:dict(dict(TODAY,mid=mid),**dict(zip(free,v))); r=minimize(lambda v:nll(mk(v),P,B),[s[j] for j in ix],method='Nelder-Mead',bounds=[RG[j] for j in ix],options=dict(maxiter=3000,xatol=1e-3,fatol=1e-2,adaptive=True))
        if best is None or r.fun<best[1]: best=(mk(r.x),r.fun)
    return best
PE=prep(~odd); PO=prep(odd); sh_=lambda c:' '.join('%s %.3f'%(k,c[k]) for k in KEY); R={}
print('fit on even ids; deviance less today\'s, even | odd (B: shape and share fair; A: shape alone)')
for n,B,fr in (('B',1,KEY[:5]),('A',0,KEY[:5]),('B, lean free',1,KEY),('B, no ceiling',1,['at','lost','turned','sd'])):
    c,v=fit(PE,B,fr); R[n]=c; print('  %-13s %s | %+.0f %+.0f'%(n,sh_(c),2*(v-nll(TODAY,PE,B)),2*(nll(c,PO,B)-nll(TODAY,PO,B))))
for k in np.unique(y): print('  B on even ids of %d: %s'%(k,sh_(fit(prep(~odd&(y==k)),1)[0])))
json.dump(R,open(W+'/fit734.json','w')); new=mix(d,bz,R['B']); alt=mix(d,bz,R['A']); onow,onew=mix(o,oz,TODAY),mix(o,oz,R['B'])
print('1. share fair of 100, launch under 10 (all ids; error): MLB | bench today, B, A, each x the share not glanced back | ours recorded, ours B, the same | glanced back'); cut5=np.percentile(d.lost[lo],[20,40,60,80]); ol=(o.la<10).values
def row(n,k,q,z): h=1-bk.back.values[(bk.la<10).values&z].mean(); v=[100*fair[k&(y==t)].mean() for t in np.unique(y)]; print('  %-22s n %6d %5.1f (%.1f) | %5.1f %5.1f %5.1f | %5.1f %5.1f | %.0f'%(n,k.sum(),np.mean(v),max(np.std(v,ddof=1)/3**.5,100*(.25/k.sum())**.5),h*fs(now[:,k]),h*fs(new[:,k]),h*fs(alt[:,k]),h*100*o.fair[q].mean(),h*fs(onew[:,q]),100-100*h))
for j in range(5): row('lost fifth %d (to %.2f)'%(j+1,list(cut5)[j] if j<4 else .7),lo&(np.digitize(d.lost,cut5)==j),ol&(np.digitize(o.lost,cut5)==j),np.digitize(bk.lost,cut5)==j)
for p,q in ((-99,-10),(-10,0),(0,10),(10,99)): row('bat %d to %d'%(p,q),lo&((d.ad>=p)&(d.ad<q)).values,ol&((o.ad>=p)&(o.ad<q)).values,((bk.ad>=p)&(bk.ad<q)).values)
for p,q,n in B7: row(n,lo&(ev>=p)&(ev<q),ol&((o.ev>=p)&(o.ev<q)).values,((bk.ev>=p)&(bk.ev<q)).values)
print('2. ODD ids, launch under 10: MLB 10 25 50 75 90 (error) | less MLB: bench today | B | A || middle by year, B')
def line(n,k):
    f_=k&fair; x,e=marks(tr[:,f_],y[f_]); by=[np.median(new[:,k&(y==t)][np.abs(new[:,k&(y==t)])<=45])-np.median(tr[:,f_&(y==t)]) for t in np.unique(y)]; print('  %-15s n %6d %s (%s) | %s | %s | %s || %s'%(n,f_.sum(),T(x),T(e,'%.1f'),T(fm(now[:,k],y[k])-x,'%+5.1f'),T(fm(new[:,k],y[k])-x,'%+5.1f'),T(fm(alt[:,k],y[k])-x,'%+5.1f'),T(by,'%+.1f')))
for h,s in S2:
    for p,q,n in B7: line(s+' '+n,odd&lo&(ev>=p)&(ev<q)&(d.R==h).values)
for h,s in S2: line(s+' liners 10-25',odd&~lo&(d.R==h).values)
print('ball by bat, degrees a degree, odd ids: MLB | bench today | B')
for p,q,n in B7:
    k=odd&lo&(ev>=p)&(ev<q); X=np.column_stack([np.ones(k.sum()),d.ad[k],d.off[k],d.ins[k]])
    def sl(x,w): w=w[:4].ravel(); return np.linalg.lstsq(np.tile(X,(4,1))[w],x[:4].ravel()[w],rcond=None)[0][1]
    print('  %-9s'%n,' | '.join('%.2f'%v for v in (sl(tr[:,k],np.tile(fair[k],(4,1))),sl(now[:,k],np.abs(now[:,k])<=45),sl(new[:,k],np.abs(new[:,k])<=45))))
