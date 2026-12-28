# 7b2g1f: does a pitcher have a place of their own? Place left over (hitter, side, height, mph under his fastball, his fastball against his hand's usual, own hand, kind held): the true spread between pitchers by kind (halves of games), the same pitcher's sinker beside the four-seamer and slider, from 2024-25 to 2026; and the luck of a cell when PITCHERS are redrawn, for the 21 gated cells of the direction gates.   python3 -W ignore own.py
import sys; sys.argv=['x']; from holds import *
D=pd.read_pickle('/root/w/lead.pkl'); D=D[(D.bat_speed>=60)&(D.c>0)].copy(); D['same']=D.same.astype(bool); D['lhp']=(D.R!=D.same); D['per']=np.where(D.yr==2026,1,0); D['hu']=D.groupby(['per','lhp']).fb.transform('mean'); D['fbrel']=D.fb-D.hu; O=[]
for k in range(6):
    for per in (0,1):
        q=D[(D.k==k)&(D.per==per)].copy(); V=lambda c:q[c].values.astype(float); X=np.column_stack([S(V('ins'),8),S(V('z'),8),S(V('gap'),6),V('fbrel'),V('rise'),V('same'),V('same')*V('tow'),V('tow'),V('front')]); f=pd.factorize(q.id)[0]; n=np.bincount(f); A=X-np.column_stack([np.bincount(f,X[:,j])/n for j in range(X.shape[1])])[f]; b=np.linalg.lstsq(A[:,:-1],A[:,-1],rcond=None)[0]; q['e']=A[:,-1]-A[:,:-1]@b; O.append(q[['k','per','pitcher','game_pk','lhp','e']])
E=pd.concat(O); E['h']=E.game_pk%2
def pairs(a,b,m=40): j=a.join(b,lsuffix='a',rsuffix='b',how='inner'); j=j[(j['sizea']>=m)&(j['sizeb']>=m)]; w=np.sqrt(j.sizea*j.sizeb); x,y=j['meana']-np.average(j['meana'],weights=w),j['meanb']-np.average(j['meanb'],weights=w); return np.average(x*y,weights=w),len(j)
ag=lambda q:q.groupby('pitcher').e.agg(['mean','size'])
print('true spread between pitchers, inches (halves of games; 40 touched each half), after his fastball, rise and break are held; 24-25, 2026, and from 24-25 to 2026')
sd=lambda c:np.sign(c)*np.sqrt(abs(c)); SD={}
for k in range(6):
    o=[]
    for per in (0,1): q=E[(E.k==k)&(E.per==per)]; c,n=pairs(ag(q[q.h==0]),ag(q[q.h==1])); o.append('%.2f (%d)'%(sd(c),n)); SD[k,per]=sd(c)
    c,n=pairs(ag(E[(E.k==k)&(E.per==0)]),ag(E[(E.k==k)&(E.per==1)])); print('  %s %s | carried %.2f (%d)'%(KN[k],'  '.join(o),sd(c),n))
for a,b in ((0,1),(0,3),(1,3),(0,5),(1,5)):
    c,n=pairs(ag(E[(E.k==a)&(E.per==0)&(E.h==0)]),ag(E[(E.k==b)&(E.per==0)&(E.h==1)])); print('  the same pitcher, %s with %s: true correlation %.2f (%d pitchers)'%(KN[a],KN[b],c/(SD[a,0]*SD[b,0]),n))
SZ=json.load(open('out/sizes.json')); rng=np.random.default_rng(8); print('luck of a cell\'s direction, 10th middle 90th: swings redrawn | PITCHERS redrawn | hitters redrawn (all of 2024-25); the gate\'s size')
Z=pd.read_pickle('/root/w/lead.pkl'); Z=Z[(Z.bat_speed>=50)&(Z.c>0)&Z.ad.notna()&Z.yr.isin((2024,2025))]; PR=['RvR','RvL','LvL','LvR']; pr=((~Z.R)*2+(~Z.same.astype(bool))*1).values
for k in range(6):
    for p in range(4):
        z=SZ.get('%s %s'%(PR[p],['four-seam','sinker','cutter','slider','curve','change'][k])); 
        if z is None: continue
        q=Z[(Z.k==k).values&(pr==p)]; o=[]
        for key in (None,'pitcher','batter'):
            r=[]; g=pd.factorize(q[key])[0] if key else None; ad=q.ad.values; ix=[np.flatnonzero(g==i) for i in range(g.max()+1)] if key else None
            for _ in range(120): s=rng.integers(0,len(ad),len(ad)) if key is None else np.concatenate([ix[i] for i in rng.integers(0,len(ix),len(ix))]); r.append(np.quantile(ad[s],[.1,.5,.9]))
            o.append(T(np.std(r,axis=0),'%.2f'))
        print('  %-10s %s %s | %s | %s | size %s | %d pitchers, half the balls from %d'%(['four-seam','sinker','cutter','slider','curve','change'][k],PR[p],*o,T(z,'%.2f'),q.pitcher.nunique(),(q.pitcher.value_counts(normalize=True).cumsum()<.5).sum()+1),flush=True)
