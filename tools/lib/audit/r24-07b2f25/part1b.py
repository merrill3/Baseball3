# 7b2f25 (694), after rows were seen: feet from home is itself what the man did (ours runs in at everything), so the same balls by the BAT alone: exit speed x launch, ours put on MLB's mix; hits of 1,000 low balls by who had them, no place, no clock.   python3 -I -W ignore part1b.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib25 import *
A=placed(mlb()); A['man']=np.where(A.of&(A.man<7),8,A.man); o=legs(); nm=dict(N4); EB=[50,60,70,75,80,85,90,95,100,105]; LB=[-50,-40,-30,-20,-10,-5,0,5]; k=lambda d:np.digitize(d.ev,EB)*10+np.digitize(d.la,LB)
A['k'],o['k']=k(A),k(o); w=(A.groupby('k').size()/len(A))/(o.groupby('k').size()/len(o)); o['w']=o.k.map(w).fillna(0); tot=o.w.sum(); ny=A.groupby('y').size()
S=o[o.man.between(3,6)&(o.t>0)].groupby('k').t.agg(['median','size']); print('ours, seconds to an infielder, middle, share 2.09 s up, by exit speed:',' '.join('%s %.2f %.0f%%;'%(e,x.t.median(),100*(x.t>=2.09).mean()) for e,x in o[o.man.between(3,6)&(o.t>0)].groupby(np.digitize(o[o.man.between(3,6)&(o.t>0)].ev,EV))))
bands=[('under 60',lambda d:d.ev<60),('60',lambda d:(d.ev>=60)&(d.ev<70)),('70',lambda d:(d.ev>=70)&(d.ev<80)),('80',lambda d:(d.ev>=80)&(d.ev<90)),('90 up',lambda d:d.ev>=90),('all',lambda d:d.ev>0)]
print('balls he had, and hits, of 1,000 low balls: MLB (hits by year; error) | ours | ours less MLB (error); then hits of 100 he had')
for t,f in bands:
    print(t)
    for p in nm:
        a,b=A[f(A)&(A.man==p)],o[f(o)&(o.man==p)]; H=[1000*(a.hit&(a.y==y)).sum()/ny[y] for y in Y]; h=1000*a.hit.sum()/len(A); hs=[1000*(x.w*x.hit).sum()/o[o.y==s].w.sum() for s,x in b.groupby('y')]; g=1000*(b.w*b.hit).sum()/tot; e=np.sqrt(max(np.var(H,ddof=1)/3,h/len(A)*1000)+max(np.var(hs,ddof=1)/4,g/len(o)*1000)); print('  %-7sballs %.1f, %.1f | hits %.2f (%s) | %.2f | %+.2f (%.2f) | of 100: %.1f, %.1f'%(nm[p],1000*len(a)/len(A),1000*b.w.sum()/tot,h,' '.join('%.2f'%x for x in H),g,g-h,e,100*a.hit.mean(),100*(b.w*b.hit).sum()/b.w.sum()))
print('the four and the rest, hits of 1,000 low balls by who had it, all speeds: pitcher, catcher, outfield: MLB',' '.join('%.1f'%(1000*A.hit[i].sum()/len(A)) for i in (A.man==1,A.man==2,A.man>=7)),'ours',' '.join('%.1f'%(1000*(o.w*o.hit)[i].sum()/tot) for i in (o.man==1,o.man==2,o.man>=7)))
