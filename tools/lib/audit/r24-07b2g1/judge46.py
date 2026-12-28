# 7b2g1 part 3: the bat's own rows on played seasons, Montreal left out, MLB 2024-25 (and 2026).   python3 -W ignore judge46.py "SEEDS" ARM ..   (first arm: the one deltas are read against in print only)
from lib46 import *
MT=json.load(open('/root/w/parks.json'))['id'].index('MTL'); SE=sys.argv[1]; m=real(); m6=real((2026,)); C=json.load(open('arms/r2.json'))['SWING.steer']; F={'MLB':m,'2026':m6}
for a in sys.argv[2:]: d=ours(a,SE); d=d[d.fair&(d.park!=MT)&d.la.notna()].copy(); d['ad']=d.ad+(d['lean']/C['bat']); F[a]=d
print('balls in play',{n:len(d) for n,d in F.items()},'| the direction carries Swing Path\'s own pull (owner\'s choice), as the ball does')
for lab,z in (('middle',.5),('10th',.1),('25th',.25),('75th',.75),('90th',.9)):
    for c in ('ad','aa','front') if z==.5 else ('ad','aa'):
        for R in (True,False):
            M=[S(m,R)[S(m,R).k==k][c].quantile(z) for k in range(6)]; print('%-6s %-5s %s MLB %s'%(lab,c,'RL'[not R],T(M,'%5.1f')),*[' | %s %s worst %.1f'%(n,T(v,'%+5.1f'),max(map(abs,v))) for n,d in list(F.items())[1:] for v in [[S(d,R)[S(d,R).k==k][c].quantile(z)-M[k] for k in range(6)]]])
B=[(10,14),(14,18),(18,22),(22,26),(26,30),(30,35),(35,40)]
print('climb, 88 mph up, launch',' '.join('%d-%d'%b for b in B))
for n,d in F.items():
    q=[q5(d[(d.la>=a)&(d.la<b)&(d.ev>=88)].aa) for a,b in B]; r=[]; w=[]
    for a,b in B: e=d[(d.la>=a)&(d.la<b)&(d.ev>=88)]; r.append(e[(e.p>=35)&(e.p<=45)].aa.median()-e[(e.p>=-45)&(e.p<-35)].aa.median()); w.append(len(e))
    e=d[(d.ev>=88)&d.la.between(10,40)]; print('   %-6s span %s | middle %s | opposite line to pull line %s, all %.1f | middles by landing, 10 degrees each %s'%(n,T([x[4]-x[0] for x in q],'%5.1f'),T([x[2] for x in q],'%5.1f'),T(r,'%5.1f'),np.average(r,weights=w),T([e[(e.p>=a)&(e.p<a+10)].aa.median() for a in range(-45,45,10)],'%5.1f')))
print('tie: climb on direction, slope and left over, all fair; direction on front; climb on front')
for n,d in F.items(): print('   %-6s'%n,' | '.join('%s %.2f, %.1f; %.2f, %.1f; %.2f, %.1f'%('RL'[not R],*[v for x,y in (('ad','aa'),('front','ad'),('front','aa')) for b in [np.polyfit(S(d,R)[x],S(d,R)[y],1)] for v in (b[0],(S(d,R)[y]-np.polyval(b,S(d,R)[x])).std())]) for R in (True,False)))
print('hitters and swings, pitch kind out: direction; climb; front | direction with climb across hitters | speeds and places: direction middles less MLB, worst cell of 300 up')
for n,d in F.items():
    g=d.groupby(['batter','y']).agg(a=('ad','mean'),b=('aa','mean'),n=('ad','size')); g=g[g.n>=150]; o=[]
    for R in (True,False): o.append(' '.join('%s %.2f %.1f'%(c,*split(S(d,R),c,('k',),least=100)[:2]) for c in ('ad','aa','front')))
    cell=lambda e,R:e[e.R==R].groupby([e.k>2,e.release_speed//4*4,(e.z//.6)]).agg(ad=('ad','median'),aa=('aa','median'),n=('ad','size')); w=[]
    for R in (True,False): j=cell(m,R).join(cell(d,R),rsuffix='_'); j=j[(j.n>=300)&(j.n_>=300)]; w.append('%s dir %.1f (worst %.1f) climb %.1f (worst %.1f)'%('RL'[not R],np.average((j.ad_-j.ad).abs(),weights=j.n),(j.ad_-j.ad).abs().max(),np.average((j.aa_-j.aa).abs(),weights=j.n),(j.aa_-j.aa).abs().max()))
    print('   %-6s R %s | L %s | %.2f | %s'%(n,*o,np.corrcoef(g.a,g.b)[0,1],'; '.join(w)))
print('launch by kind, mean less MLB; low share less MLB'); [print('   %-6s'%n,' || '.join('%s | %s'%(T([S(d,R)[S(d,R).k==k].la.mean()-S(m,R)[S(m,R).k==k].la.mean() for k in range(6)],'%+5.1f'),T([100*((S(d,R)[S(d,R).k==k].la<10).mean()-(S(m,R)[S(m,R).k==k].la<10).mean()) for k in range(6)],'%+5.1f')) for R in (True,False))) for n,d in F.items()]
