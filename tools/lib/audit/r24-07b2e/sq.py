# Part 1.9: speed kept by the bat's direction at one angle between ball and bat (u), flies 18 to 40; and by what else goes with the direction: place inside, height, depth, pitch. Which carries it?   python3 sq.py
from lib7e import *
m=have(big()); m6=have(big((2026,))); o=have(our(*G4)); o=o[o.meant>-900]; o['depth']=o.front
for d in (m,m6): d['depth']=d.intercept_ball_minus_batter_pos_y_inches
F={}; 
for n,d in (('MLB',m),('26',m6),('ours',o)): d['kept']=100*d.ev/(1.2242*d.bat_speed+.2018*d.release_speed); d['u']=d.la-d.aa; F[n]=d[d.fair&d.la.between(18,40)&(d.bat_speed>55)].copy()
BA=[-60,-14,-6,1,8,15,60]; BU=[-5,5,12,18,24,30,40]
for nm,q in (('median kept',lambda s:s.median()),('of 100, kept 90 up',lambda s:100*(s>=90).mean()),('share of the flies',None)):
    print(nm,'| rows: u',BU,'; columns: direction',BA)
    for i in range(6):
        r=[]
        for n in F: z=F[n]; k=z.u.between(BU[i],BU[i+1]); r.append(' '.join('%5.1f'%((q(z.kept[k&z.ad.between(a,b)]) if (k&z.ad.between(a,b)).sum()>60 else np.nan) if q else 100*(k&z.ad.between(a,b)).mean()) for a,b in zip(BA,BA[1:])))
        print('  %3d %3d '%(BU[i],BU[i+1]),' | '.join(r))
# what carries it: speed kept on direction, u's curve, place, height, depth, pitch speed, type, climb; standard steps of MLB
print('\nkept, least squares, a standard step each (MLB\'s), error about .05 (24-25), .07, .03')
V=['ad','ins','z','depth','release_speed','aa','bat_speed','la']
for vs in (['ad'],['ad','u-curve'],['ad','u-curve','ins','z'],['ad','u-curve','ins','z','release_speed','bat_speed'],['depth','u-curve','ins','z','release_speed','bat_speed']):
    for n in F:
        z=F[n].dropna(subset=V); X=[np.ones(len(z))]; 
        for v in vs:
            if v=='u-curve': X+=[z.u/10,(z.u/10)**2,(z.u/10)**3]
            else: X+=[(z[v]-m[v].mean())/F['MLB'][v].std()]
        X=np.array(X).T; b=np.linalg.lstsq(X,z.kept.values,rcond=None)[0]; e=z.kept-X@b; print('%-60s %-5s'%('+'.join(vs),n),' '.join('%s %+.2f'%(v,c) for v,c in zip([v for v in vs if v!='u-curve'],[b[1+sum(3 if w=='u-curve' else 1 for w in vs[:i])] for i,v in enumerate(vs) if v!='u-curve'])),'| left %.2f'%e.std())
