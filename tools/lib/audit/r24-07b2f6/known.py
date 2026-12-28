# 7b2f6i (598): a known difference on the ruler: the other legs less its own, beside what the two legs differ by when every ball is simply played (their own rows).   python3 -W ignore known.py
import sys; sys.argv=['man.py','READ']; exec(open('man.py').read().split("if __name__")[0])
was=lambda q,y:np.array([100*(1-q.st[(q.pos==p)&q.y.isin(y)]).mean() for p in (5,6,4)])
for y in ((2024,2025),(2026,)):
    for c in 'dn':
        A,B=rows('U'+c),rows('W'+c); d=was(B,y)-was(A,y); f=lambda w,a,b,m:s4([p[0]-q[0] for p,q in zip(read(w,a,c,y,m=m),read(w,b,c,y,m=m))],'%+.1f'); print(y,c,'today less P0: simply played',s4(d,'%+.1f'),'| on P0\'s rows',f('U'+c,'v0','P0',A),'| on today\'s rows',f('W'+c,'v0','P0',B))
print('the gap to "simply played" is the mix of rows: longer legs put more far balls he HAD on his own list. Simply played, laid on P0\'s rows (exact feet 2.5, 5 mph, direction 8 degrees); and the ruler with exact places')
for y in ((2024,2025),(2026,)):
    for c in 'dn':
        P,T=[rows(z+c) for z in 'PT']; o=[]
        for p in (5,6,4):
            ky=lambda m:pd.Series(np.digitize(m.true,OW)*1000+(np.digitize(m.ev,EV))*100+((m.g+50)//8).astype(int),m.index); a,b=[m[(m.pos==p)&m.y.isin(y)] for m in (P,T)]; ra,rb=(1-a.st).groupby(ky(a)).agg(['mean','size']),(1-b.st).groupby(ky(b)).agg(['mean','size']); j=ra.join(rb,lsuffix='a',rsuffix='b'); j=j[j.sizeb>=5]; o.append(100*np.average(j.meanb-j.meana,weights=j.sizea))
        X=rows('X'+c); f=[u[0]-v[0] for u,v in zip(read('X'+c,'v0',c,y,m=X),read('X'+c,'P0',c,y,m=X))]; print(y,c,'simply played on P0\'s rows',s4(o,'%+.1f'),'| ruler, exact places',s4(f,'%+.1f'))
