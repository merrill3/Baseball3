# my own re-run of fit20.py's score on the old (mark) and new (tracked) targets. Reads only my replay rows and my chops table.
import json,sys,numpy as np,pandas as pd
S='/tmp/claude-0/s/436410762147/scratchpad/v34/sweep745/'; SETS=json.load(open(S+'sets.json')); n=4+5*len(SETS); SEEDS=(631,632,633,634); YRS=(2024,2025,2026)
R=[np.fromfile(S+'s20/t3e-%d.f32.s'%s,'f4').reshape(-1,n).astype(float) for s in SEEDS]; SY=np.repeat(range(4),[len(r) for r in R]); R=np.concatenate(R)
q=pd.read_pickle(S+'chops.pkl'); ok=q.ok.values; g=q.gap[q.ok].groupby(q.man[q.ok]).mean()
band=lambda la:np.digitize(-la,[50.5,65.5]); sp=lambda ev:np.digitize(ev,[40,50,60]); Q=[10,50,90]
qb,qs=band(q.la.values),sp(q.ev.values); rb,rs=band(R[:,1]),sp(R[:,0])
def newfeet(seed,pc_shift=0.,jit=True):
    r=np.random.default_rng(seed); N=len(q); J=lambda:r.uniform(-7.5,7.5,N) if jit else 0
    t=np.hypot(q.tx+J(),q.ty+J()).values; add=q.man.map(g).fillna(0).values+np.where(q.man.isin([1,2]),pc_shift,0); return np.where(ok,t,q.r.values+add)
def boot(v,rng,k=60): v=np.asarray(v); return np.std([np.percentile(rng.choice(v,len(v)),Q) for _ in range(k)],axis=0)
def blur(col,who,seed,k):   # ours on the squares too: the four's balls get the same blur (k uniforms a side)
    if not k: return col
    r=np.random.default_rng(seed); four=(who>=2)&(who<=5); u=lambda:sum(r.uniform(-7.5,7.5,len(col)) for _ in range(k)); return np.where(four,np.hypot(col+u(),u()),col)
def scores(mfeet,msel=None,rsel=None,blurk=0,seed=1):
    rng=np.random.default_rng(1); msel=np.ones(len(q),bool) if msel is None else msel; rsel=np.ones(len(R),bool) if rsel is None else rsel; C={}
    for b in range(3):
        for s in range(4):
            m=mfeet[msel&(qb==b)&(qs==s)]; k=rsel&(rb==b)&(rs==s)
            if len(m)>=30 and k.sum()>=30: C[b,s]=(np.percentile(m,Q),boot(m,rng),k,boot(R[k,5],rng))
    out=[]
    for i in range(len(SETS)):
        o=0
        for (b,s),(p,e,k,f) in C.items(): o+=(((np.percentile(blur(R[k,4+5*i+1],R[k,4+5*i],seed+i,blurk),Q)-p)**2)/(e**2+f**2+9)).sum()
        out.append(o)
    return np.array(out),len(C)
GI=[i for i,s in enumerate(SETS) if s and list(s)==['grip']]; GV=np.array([SETS[i]['grip'] for i in GI]); G0=[1]+GI; GV0=np.r_[0,GV]   # share 0 is grip 0
def best(sc):
    y=sc[G0]; j=int(np.argmin(y)); j=min(max(j,1),len(y)-2); a=np.polyfit(GV0[j-1:j+2],y[j-1:j+2],2); xb=-a[1]/(2*a[0]) if a[0]>0 else GV0[j]; return float(np.clip(xb,GV0[j-1],GV0[j+1])),float(np.polyval(a,np.clip(xb,GV0[j-1],GV0[j+1])))
def band1(sc,ncell):   # the range of grip whose score is within min/(N-1) of the least (errors scaled so the best fit has chi2 = N-1)
    y=sc[G0]; xb,yb=best(sc); lim=yb*(1+1/(3*ncell-1)); xs=np.linspace(0,GV0.max(),3001); ys=np.interp(xs,GV0,y); inn=xs[ys<=lim]; return (inn.min(),inn.max()) if len(inn) else (xb,xb)
def show(name,sc,nc):
    xb,yb=best(sc); lo,hi=band1(sc,nc); print('%s: cells %d | as it is %.0f, no push %.0f | grip: %s | best grip %.3f (score %.0f; one-error band %.3f to %.3f) | share: %s | rim 50 fwd .3: %.0f'%(name,nc,sc[0],sc[1],' '.join('%g %.0f'%(v,sc[i]) for v,i in zip(GV,GI)),xb,yb,lo,hi,' '.join('%g %.0f'%(SETS[i]['share'],sc[i]) for i in range(len(SETS)) if SETS[i] and list(SETS[i])==['share'] and SETS[i]['share']>0),sc[-1])); return xb
print('our balls',len(R),'by season',np.bincount(SY).tolist(),'| MLB chops',len(q))
old=q.r.values; sc,nc=scores(old); show('OLD targets (the mark), as fit20.py',sc,nc)
B=[]; 
for sd in range(8):
    nf=newfeet(sd); sc,nc=scores(nf); B.append(best(sc)[0])
    if sd==0: show('NEW targets (tracked, spread), ours unblurred',sc,nc); sc2,_=scores(nf,blurk=2); show('NEW targets, ours blurred like MLB (two uniforms a side)',sc2,nc); b2=best(sc2)[0]; sc3,_=scores(nf,blurk=1); b1=best(sc3)[0]
print('best grip over 8 spreads of the squares: mean %.3f, sd %.3f (min %.3f max %.3f) | ours blurred once %.3f, twice %.3f'%(np.mean(B),np.std(B,ddof=1),min(B),max(B),b1,b2))
sc,nc=scores(newfeet(0,jit=False)); show('NEW, squares not spread',sc,nc)
print('\nby MLB year (targets of one year), old and new best grip:')
O=[];Nw=[]
for y in YRS:
    k=(q.y==y).values; a=best(scores(old,msel=k)[0])[0]; b=np.mean([best(scores(newfeet(sd),msel=k)[0])[0] for sd in range(4)]); O.append(a); Nw.append(b); print('  %d: old %.3f new %.3f'%(y,a,b))
print('  years: old mean %.3f (se %.3f), new mean %.3f (se %.3f), new less old %.3f (se %.3f)'%(np.mean(O),np.std(O,ddof=1)/3**.5,np.mean(Nw),np.std(Nw,ddof=1)/3**.5,np.mean(np.array(Nw)-O),np.std(np.array(Nw)-O,ddof=1)/3**.5))
print('by our season (one season of ours), old and new best grip:')
O=[];Nw=[]
for s in range(4):
    k=SY==s; a=best(scores(old,rsel=k)[0])[0]; b=np.mean([best(scores(newfeet(sd),rsel=k)[0])[0] for sd in range(4)]); O.append(a); Nw.append(b)
print('  old %s mean %.3f (se %.3f) | new %s mean %.3f (se %.3f)'%(' '.join('%.3f'%v for v in O),np.mean(O),np.std(O,ddof=1)/2,' '.join('%.3f'%v for v in Nw),np.mean(Nw),np.std(Nw,ddof=1)/2))
print('\nif the pitcher\'s and catcher\'s marks are shallow too (not checkable): their feet moved by')
for ps in (0,2.5,5,7.5):
    b=[best(scores(newfeet(sd,pc_shift=ps))[0])[0] for sd in range(4)]; sc,nc=scores(newfeet(0,pc_shift=ps)); print('  %+.1f ft: best grip %.3f; scores as it is %.0f no push %.0f best %.0f'%(ps,np.mean(b),sc[0],sc[1],best(sc)[1]))
# where the new targets pull: by band, score of grip .05 against best, old and new
nf=newfeet(0)
for nm,mf in (('old',old),('new',nf)):
    for b in range(3):
        k=(qb==b); rk=(rb==b); sc,nc=scores(mf,msel=k,rsel=rk); print('  %s targets, band %d only: best grip %.3f; scores %s'%(nm,b,best(sc)[0],' '.join('%g %.0f'%(v,sc[i]) for v,i in zip(GV0,G0))))
# who has it under each grip (under 50 / under 60 mph), for the record
for i in [0,1]+GI[:8]: print(' who, under 60 mph, set %s: '%json.dumps(SETS[i])+' '.join('%s %.0f'%(n0,100*(R[R[:,0]<60,4+5*i]==j).mean()) for j,n0 in ((0,'P'),(1,'C'),(2,'1B'),(3,'2B'),(4,'3B'),(5,'SS'),(-1,'-'))))
