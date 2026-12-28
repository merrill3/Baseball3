# 7b2f7 (624a): the as-written ruler's mend read on our own plays: each arm with the errors of its own world. WORLD:ARM ..; and what the two legs truly differ by on the same rows.   run.py mend7.py Uw:P0 Vw:v0 Yw:v0 Ww:P0
import sys; V_=sys.argv[1:]; sys.argv=['man.py','READ']; exec(open('man.py').read().split("if __name__")[0]); P_,T_=rows('Pd'),rows('Td')
for y in ((2024,),(2025,),(2024,2025),(2026,)):
    t=[]
    for A,B in ((P_,T_),(T_,P_)):
        o=[]
        for p in (5,6,4):
            ky=lambda m:pd.Series(np.digitize(m.true,OW)*1000+(np.digitize(m.ev,EV))*100+((m.g+50)//8).astype(int),m.index); a,b=[m[(m.pos==p)&m.y.isin(y)] for m in (A,B)]; ra,rb=(1-a.st).groupby(ky(a)).agg(['mean','size']),(1-b.st).groupby(ky(b)).agg(['mean','size']); j=ra.join(rb,lsuffix='a',rsuffix='b'); j=j[j.sizeb>=5]; o.append(100*np.average(j.meanb-j.meana,weights=j.sizea))
        t.append(s4(o,'%+.1f'))
    print('-'.join(map(str,y)),'|',' | '.join('%s: %s'%(v,sh(read(*v.split(':'),'d',y))) for v in V_),'|| truly: today\'s on P0\'s rows',t[0],'; P0 on today\'s',t[1])
