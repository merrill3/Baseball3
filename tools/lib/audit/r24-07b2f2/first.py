# 7b2f2, B against C: the runner on first as a second clock. A runner on first only: of 100 low hits an outfielder has, doubles up; of 100 of those, the runner scored; and triples of 100 hits, bases empty. MLB | ours, three years.   python3 -W ignore first.py LOW HIGH
from lib import *; W=[('line -47 to -42',-47,-42),('-42 to -38',-42,-38),('-38 to -32',-38,-32),('left gap',-24,-10),('right gap',10,24),('32 to 38',32,38),('38 to 42',38,42),('42 to 47',42,47)]
for k,n,t in (('low',sys.argv[1],'launch under 14'),('high',sys.argv[2],'14 to 28')):
    L=mlb(k); O=ours(n,L); O['w']=O.sp; L['w']=L.p; O['sc']=O.r1==4; O['outs']=L.outs_when_up.values[O.i.astype(int)]; L['sc']=L.post_bat_score>L.bat_score; L['outs']=L.outs_when_up; f=lambda d,b:d[(d.b==b)&d.h.between(1,3)&(d.pos>=7)&(d.la<28)]
    print('\n'+t+'            runner on first: doubles up (balls) | he scored on a double or triple: under two out, two out (balls) || nobody on: doubles up, triples')
    for w,a,b in W:
        r='%-16s'%w
        for nm,d in (('MLB ',L),('ours',O)):
            x,e=[q[(q.w>=a)&(q.w<b)] for q in (f(d,1),f(d,0))]; y=x[x.h==2]; u=[y[y.outs<2],y[y.outs==2]] if nm=='MLB ' else [y,y[:0]]; r+=' %s %3.0f (%3d) | %s || %3.0f %4.1f  '%(nm,100*(x.h>1).mean(),len(x),' '.join('%3.0f (%3d)'%(100*q.sc.mean(),len(q)) if len(q)>9 else '  .      ' for q in u),100*(e.h>1).mean(),100*(e.h==3).mean())
        print(r)
