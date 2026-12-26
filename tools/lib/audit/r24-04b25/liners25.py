# Liners (8 to 28 degrees): singles, doubles, triples and where they are picked up, MLB beside tosses (state.md 521).   SCR=.. python3 liners25.py NAME.. (SCR/m/NAME.f32 of lin.f32)
import sys; sys.path.insert(0,'tools/lib/audit/r24-04b25'); from read25 import *
b=balls('lin'); b['r']=np.hypot(b.hc_x-126,205-b.hc_y)*2.375; b['dg']=np.where(b.hc_x<126,-1,1)*b.pull.abs(); b['w']=b.dg.abs()
Z=[('MLB',b)]
for n in sys.argv[1:]: t=toss(S+'/m/%s.f32'%n,b); t=t.join(b[['dg','w']],on='i'); t['r']=np.hypot(t.x,t.y); Z.append((n,t))
R=cut('la',[8,12,15,20,24,28]); W=[('mid 0..12',lambda d:d.w<12),('gap 12..24',lambda d:d.w.between(12,24)),('corner man 24..34',lambda d:d.w.between(24,34)),('LF 34+',lambda d:d.dg<-34),('RF 34+',lambda d:d.dg>34)]; E=cut('ev',[0,80,90,95,100,105,130])
for k,n in((1,'1B'),(2,'2B'),(3,'3B')):
    tab('%s for 100'%n,Z,R+W+E+[('all',lambda d:d.k>=0)],lambda x:100*(x.k==k).mean(),'%.2f')
H=[(n,d[d.k.between(1,3)&(d.ev>90)&(d.r>150)]) for n,d in Z]
for q in(.1,.25,.5,.75,.9): tab('depth q%s, 90+ mph'%q,H,W,lambda x:x.r.quantile(q),'%.0f')
print('misfit, 1B 2B 3B over 5 launch x 5 way x 3 speed cells, 100ths rms:')
for n,d in Z[1:]:
    s=w=0
    for l,m in R:
        for l2,m2 in W:
            for e1,e2 in((0,90),(90,100),(100,130)):
                f=lambda d:d[m(d)&m2(d)&d.ev.between(e1,e2,inclusive='left')]
                p,q=f(b),f(d)
                for k in(1,2,3): x=(p.k==k).mean()-(q.k==k).mean(); s+=len(p)*x*x; w+=len(p)
    print(n,round(100*(s/w)**.5,2))
