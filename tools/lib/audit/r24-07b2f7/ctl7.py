# 7b2f7 (624): the plays run again's controls on the remade worlds, both readings: zero, and a known difference beside what the two legs differ by simply played on the same rows (exact feet 2.5, 5 mph, direction 8 degrees).   run.py ctl7.py
import sys; sys.argv=['man.py','READ']; exec(open('man.py').read().split("if __name__")[0]); f3=lambda v:s4(v,'%+.1f'); YS=((2024,),(2025,),(2024,2025),(2026,)); P_,T_=rows('Pd'),rows('Td')
for r,(u,w) in (('put right',('Ud','Wd')),('as written',('Uw','Ww'))):
    A,B=rows(u),rows(w); print('==',r,'| third short second, of 100 (error)')
    for y in YS:
        z0,z1=read(u,'P0','d',y,m=A),read(w,'v0','d',y,m=B); k0=[a[0]-b[0] for a,b in zip(read(u,'v0','d',y,m=A),z0)]; k1=[a[0]-b[0] for a,b in zip(z1,read(w,'P0','d',y,m=B))]; t=[]
        for p in (5,6,4):
            ky=lambda m:pd.Series(np.digitize(m.true,OW)*1000+(np.digitize(m.ev,EV))*100+((m.g+50)//8).astype(int),m.index); a,b=[m[(m.pos==p)&m.y.isin(y)] for m in (P_,T_)]; ra,rb=(1-a.st).groupby(ky(a)).agg(['mean','size']),(1-b.st).groupby(ky(b)).agg(['mean','size']); j=ra.join(rb,lsuffix='a',rsuffix='b'); j=j[j.sizeb>=5]; t.append(100*np.average(j.meanb-j.meana,weights=j.sizea))
        print('  %-13s zero: P0 on its own %s; today\'s on its own %s | known, today\'s less P0: simply played %s; read on P0\'s rows %s, on today\'s %s | of itself %s'%('-'.join(map(str,y)),sh(z0),sh(z1),f3(t),f3(k0),f3(k1),s4([(a+b)/2/c for a,b,c in zip(k0,k1,t)],'%.2f')))
