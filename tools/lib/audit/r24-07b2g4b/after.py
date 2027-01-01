# 7b2g4b (731): chosen AFTER parts 1 to 5 were seen, to find where the soft miss sits: by fielder, by how far the rule aims past the line, by both slopes in each band; the gap of swings at the rule's own slopes; the reading error doubled.   python3 -I -W ignore after.py (after part12.py)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib731 import *
m,o=mlb(),ours(); m=m[~m.high&m.la.notna()&m.ev.notna()&m.p.notna()&(m.la<10)].reset_index(drop=True); P=pd.read_pickle(W+'/p12.pkl'); D=m[P['hb']].reset_index(drop=True); tr,be=P['tr'],P['be']; O=o[~o.high&(o.la<10)].reset_index(drop=True); D['off'],O['off']=-D.u,-O.u
C=json.load(open(H+'/../r24-07b2pt1/arms/joined.json'))['SWING.steer']; sf=lambda x:3*np.log1p(np.exp(x/3)); mid=C['A']+C['bat']*D.ad+C['inside']*D.ins-C['topped']*D.u-(C['under']-C['topped'])*sf(D.u)
BB=((-99,55,'under 55'),(55,65,'55 to 65'),(65,75,'65 to 75'),(75,95,'75 to 95'),(95,199,'95 up')); ev=D.ev.values
print('a. by who had it (both sides): n, real middle, bench middle, share pulled past 0 of 100 real, bench (a sign, which no home-plate point can move much)')
for a,b,n in BB:
    for g,t in (((2,),'catcher'),((1,),'pitcher'),((3,4,5,6),'infielders'),((0,7,8,9),'outfield')):
        i=(ev>=a)&(ev<b)&D.man.isin(g).values
        if i.sum()>300: print('  %-9s %-10s n %6d | %5.1f %5.1f | %.0f %.0f'%(n,t,i.sum(),np.median(tr[:,i]),np.median(be[:,i]),100*(tr[:,i]>0).mean(),100*(be[:,i]>0).mean()))
print('b. by where the rule\'s bell is aimed before its map (the lines are at -35 and 51): share of 100, real 10 50 90, bench 10 50 90')
for a,b,n in BB:
    for x,y in ((-199,10),(10,30),(30,51),(51,199)):
        i=(ev>=a)&(ev<b)&((mid>=x)&(mid<y)).values; k=(ev>=a)&(ev<b)
        if i.sum()>300: print('  %-9s %4d to %3d %5.1f | %s | %s'%(n,x,y,100*i.sum()/k.sum(),T(np.percentile(tr[:,i],[10,50,90])),T(np.percentile(be[:,i],[10,50,90]))))
print('c. degrees to pull a degree, the same fit on the same balls: real | bench (direction, attack over launch, a foot inside)'); G={}
for a,b,n in BB:
    i=(ev>=a)&(ev<b); X=np.column_stack([np.ones(i.sum()),D.ad[i],D.off[i],D.ins[i]]); f=lambda y:np.linalg.lstsq(X,y,rcond=None)[0][1:]; r,q=f(tr[:,i].mean(0)),f(be[:,i].mean(0)); yr=D.y.values[i]; e=np.std([np.linalg.lstsq(X[yr==k],tr[:,i].mean(0)[yr==k],rcond=None)[0][1:] for k in (2024,2025,2026)],0,ddof=1)/3**.5; G[n]=q; print('  %-9s %s (%s) | %s | sd of the ball real %.1f bench %.1f'%(n,T(r,'%6.3f'),T(e,'%.3f'),T(q,'%6.3f'),tr[:,i].std(),be[:,i].std()))
print('d. ours less MLB, attack over launch: 10 50 90 each, and mean gaps at the bench\'s own slopes (direction, attack over launch, inside, together)')
for R,s in S2:
    for a,b,n in (BB[3],BB[4]):
        i=(ev>=a)&(ev<b)&(D.R==R).values; k=((O.ev>=a)&(O.ev<b)&(O.R==R)).values; g=[(O[c][k].mean()-D[c][i].mean())*G[n][j] for j,c in enumerate(('ad','off','ins'))]; print('  %-5s %-9s MLB %s ours %s | %s | %+.1f'%(s,n,T(np.percentile(D.off[i],[10,50,90])),T(np.percentile(O.off[k],[10,50,90])),T(g,'%+.1f'),sum(g)))
    i=(ev<75)&(D.R==R).values; k=((O.ev<75)&(O.R==R)).values; print('  %-5s under 75  MLB %s ours %s'%(s,T(np.percentile(D.off[i],[10,50,90])),T(np.percentile(O.off[k],[10,50,90]))))
S=O[O.ev<65].reset_index(drop=True); r=np.random.default_rng(5); K=S.copy(); K['ad']+=r.normal(0,7.6,len(K)); K['u']-=r.normal(0,7.2,len(K)); x,y=bench(S,[{}],4)[0][0],bench(K,[{}],4)[0][0]; print('e. twice the reading error drawn on ours under 65 mph moves the bench\'s 10 25 50 75 90 by',T(np.percentile(y,Q)-np.percentile(x,Q),'%+.1f'))
