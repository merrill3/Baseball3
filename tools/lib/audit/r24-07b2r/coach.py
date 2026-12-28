# 7b2r (549), Part 1.2 (the coach) and 2.7 (our rule on MLB's plays, both ways).   python3 -W ignore coach.py
from same49 import *
d=same('o'); d['ask']=100.*d.ugo; d['m']=100.*d.tried
print("MLB's own plays, 2021 to 2026, of 100 (ours: our rule, our field): both go | MLB goes, ours holds | MLB holds, ours goes | both hold | agree | plays")
for k in ('s13','s2h','d1h'):
    for n,m in (('all',d.outs>=0),('none out',d.outs==0),('one out',d.outs==1),('two out',d.outs==2)):
        x=d[(d.kind==k)&m]; f=lambda c:100*x.w[c].sum()/x.w.sum(); a,b,c,e=f((x.tried==1)&x.ugo),f((x.tried==1)&~x.ugo),f((x.tried==0)&x.ugo),f((x.tried==0)&~x.ugo); print('  %-26s %-9s %5.1f | %5.1f | %5.1f | %5.1f | %5.1f | %d'%(KN[k],n,a,b,c,e,a+e,x.ab.nunique()))
print('\nThe coach: at the same seconds to spare on our clock, of 100: tried (out of 100 tries)')
B=[-9,-.6,-.3,0,.3,.6,.9,1.2,1.5,2]
for o,m in (('under two out',d.outs<2),('two out',d.outs==2)):
    print(' '+o)
    for i,(l,h) in enumerate(zip(B[:-1],B[1:])):
        r=[]
        for k in ('s13','s2h','d1h'):
            x=d[(d.kind==k)&m&d.u_true.between(l,h)]; y=x[x.tried==1]; r.append('%s %3.0f (%4.1f)'%(k,np.average(x.m,weights=x.w),100*np.average(y.out,weights=y.w)))
        print('   %5.1f to %4.1f: '%(l,h)+' | '.join(r))
