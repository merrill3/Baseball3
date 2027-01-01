# 7b2f35 (704): part 3 (balls with no race, 90 up) and part 2 (short under 75).   python3 -I -W ignore more35.py 3|2
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib35 import *
M,O=load(); AP=AR+('pooled',); W1=lambda d:d.went
def line(n,q,x=W1,need=40):
    a=pc(M[q(M)],x); B={k:pc(O[k][q(O[k])],x) for k in AP}; t,p=B['t9'],B['pooled']; s=lambda b:'*' if abs(b[0]-a[0])>2*np.hypot(a[1],b[1]) else ''
    print('  %-24s MLB %.1f (%s) %.1f | t8 %.1f null %+.1f | t9 %.1f (%s) %.1f: %+.1f%s | pooled %.1f: %+.1f%s | n %d %d'%(n,a[0],f0(a[2]) if a[0]>12 else f1(a[2]),a[1],B['t8'][0],B['t8n'][0]-B['t8'][0],t[0],f0(t[2]) if t[0]>12 else f1(t[2]),t[1],t[0]-a[0],s(t),p[0],p[0]-a[0],s(p),q(M).sum(),q(O['pooled']).sum()))
fr=lambda d:d.end.between(3,6); thr=lambda d:d.end.between(4,6); up=lambda d:d.ev>=90
if sys.argv[1]=='3':
    o=O['t9']; z=o[fr(o)&(o.inf!=1)]; print('t9, the four, rows with no race: %d; of them caught in the air %d; caught in the air but with a race %d'%(len(z),z.air.sum(),((o.k==5)&(o.inf==1)&fr(o)).sum()),'| the rest by how decided:',z.k[~z.air].value_counts().to_dict(),'| gone to second among them',int(z.went.sum()))
    a=M[fr(M)]; print('MLB, the four: caught in the air %d, of them 702 counted as gone to second %d (double plays on a caught ball); search file calls a caught one a ground ball %d'%(a.air.sum(),(a.air&a.went).sum(),(a.air&~a.lined).sum()))
    AIR=lambda d:d.air; print('CAUGHT IN THE AIR, of 100')
    for (l,h),e in zip(EV,en): line('the four '+e,lambda d:fr(d)&(d.ev>=l)&(d.ev<h),AIR)
    for p in P4: line(nm[p]+' 90 up',lambda d:(d.end==p)&up(d),AIR)
    print('WENT at 90 up, all as 702'); R=[('the three',thr),('the four',fr)]+[(nm[p],lambda d,p=p:d.end==p) for p in P4]
    for n,q in R: line(n,lambda d:q(d)&up(d))
    print('WENT at 90 up, caught in the air out of both')
    for n,q in R: line(n,lambda d:q(d)&up(d)&~d.air)
    print('by speed, the three, caught out of both')
    for l,h in ((90,95),(95,100),(100,105),(105,130)): line('%d to %d'%(l,h),lambda d:thr(d)&(d.ev>=l)&(d.ev<h)&~d.air)
    print('by runner third, the four, 90 up, caught out of both'); rc=np.nanpercentile(M.r1[fr(M)],[33.3,66.7])
    for j,t in enumerate(('slow','middle','fast')): line('runner '+t,lambda d:fr(d)&up(d)&~d.air&d.rs.notna()&(np.digitize(d.rs,rc)==j))
    print('the other bands, the four, caught out of both')
    for (l,h),e in list(zip(EV,en))[:2]: line(e,lambda d:fr(d)&(d.ev>=l)&(d.ev<h)&~d.air)
if sys.argv[1]=='2':
    S=lambda d:(d.end==6)&(d.ev<75)&~d.air; M['self_']=M.out2&(M.men==np.where(M.turn,2,1))
    for o in O.values(): o['self_']=o.went&(o.car2==1)
    print('SHORT under 75, caught out of both'); line('all',S)
    print('by the ball (judged): direction'); D=(-50,-15,-9,-3,3,50)
    for a,b in zip(D,D[1:]): line('%d to %d deg'%(a,b),lambda d:S(d)&(d.g>=a)&(d.g<b))
    print('exit speed')
    for a,b in ((0,55),(55,65),(65,70),(70,75)): line('%d to %d mph'%(a,b),lambda d:S(d)&(d.ev>=a)&(d.ev<b))
    print('launch')
    for a,b in ((-90,-30),(-30,-15),(-15,-5),(-5,10)): line('%d to %d'%(a,b),lambda d:S(d)&(d.la>=a)&(d.la<b))
    q=np.percentile(M.d2[M.end==6],[33.3,66.7]); print('feet from second (not judged), thirds at %.0f, %.0f'%tuple(q)); FT=[(n,lambda d,j=j:np.digitize(d.d2,q)==j) for j,n in enumerate(('near','middle','far'))]
    for n,k in FT: line(n,lambda d:S(d)&k(d))
    print('took it to the bag himself, of 100 balls')
    for n,k in [('all',lambda d:d.ev>0)]+FT: line(n,lambda d:S(d)&k(d),lambda d:d.self_)
    print('near, every speed, by himself'); line('near',lambda d:(d.end==6)&~d.air&FT[0][1](d),lambda d:d.self_)
    print('what became of the ball, of 100: second, first out, hit, error, other')
    for n,k in [('all',lambda d:d.ev>0)]+FT:
        for t,d in (('MLB',M),('pooled',O['pooled'])):
            e=d[S(d)&k(d)]; g=e.went; w=[g,~g&e.out1,~g&~e.out1&e.hit,~g&~e.out1&~e.hit&e.err]; print('  %-7s %-7s'%(n,t),' '.join('%.1f'%(100*x.mean()) for x in w),'%.1f'%(100*(1-sum(w).mean())))
    p=O['pooled']; e=p[S(p)&(p.inf==1)]; bar=.0936+.0318*e.td2/10; print("ours, t9's belief only: seconds seen less his bar (10 50 90), and his run and wait")
    e=e[(e.y>=20+631)]; bar=.0936+.0318*e.td2/10
    for n,k in [('all',lambda d:d.ev>0)]+FT: r=e[k(e)]; print('  %-7s seen %s | bar %.2f | less bar %s | had it at %.2f, ready %.2f, throw %.2f, cover %.2f later than the ball could be | diving/fumbled %.1f'%(n,pct(r.seen),bar[k(e)].mean(),pct(r.seen-bar[k(e)]),r.T0_.mean(),r.rdy.mean(),r.fl.mean(),np.maximum(0,r.cv-r.rdy-r.fl).mean(),100*(r.up_-r.T0_>.01).mean()))
