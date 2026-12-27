from lib7 import *
m=mlb(); m=m[m.la.notna()]; o=ours('/root/w/rec/now-104.f32','/root/w/rec/now-105.f32')
for n,a,b in KIND:
    M=[m[(m.y==y)&m.fair&m.la.ge(a)&m.la.lt(b)] for y in (2024,2025,2026)]; O=o[o.fair&o.la.ge(a)&o.la.lt(b)]
    print(n,'MLB  ',show(M[1].p)); print(n,'ours ',show(O.p),'wrong %.1f  (off the bat %.1f)'%(tv(H(O.p),sum(H(x.p) for x in M)),tv(H(O.p0),sum(H(x.p) for x in M))),'off bat',show(O.p0))
    for R in (1,0): print('   side','LR'[R],'mean MLB %.1f ours %.1f'%(np.mean([x.p[x.R==R].mean() for x in M]),O.p[O.R==R].mean()))
print('\nours: share of ALL touched; r 0 glanced, 1 foul in ball.js',o.r.value_counts(normalize=True).round(3).to_dict())
F=np.arange(-48,49,4)
for a,b in ((-45,-20),(-20,-5),(-5,8),(8,20),(20,35)):
    q=o[(o.u>=a)&(o.u<b)]; print('turn',a,b)
    for lo in range(-30,31,5):
        w=q[q.ad.between(lo,lo+5,inclusive='left')]; h=np.histogram(w.p[w.fair],F)[0]/max(len(w),1)*100; print('%4d'%lo,' '.join('%4.1f'%x for x in h),'| glanced %3.0f by line %3.0f'%(100*(w.r==0).mean(),100*(w.r==1).mean()),len(w))
Q=lambda v:' '.join('%6.1f'%x for x in np.nanpercentile(v,[1,5,10,25,50,75,90,95,99]))
print('\nof balls touched (1 5 10 25 50 75 90 95 99)')
for n,a,b in KIND:
    for c in ('ad','aa','u','z','ins','ev','hin','bat_speed'):
        for nm,D in (('MLB ',m[m.ad.notna()]),('ours',o)): w=D[D.la.ge(a)&D.la.lt(b)&D.fair]; print('%-10s %-4s %s fair'%(n,c,nm),Q(w[c]),'sd %.2f'%w[c].std())
