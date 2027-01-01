# 7b2f38b (707b), part 3 item 2: read37.py's rows with t12b as the base, its null, t13 (made from read37.py), and out at second by the runner's third.   python3 -I -W ignore read38b.py 1|2|3|4
import os,sys; H_=os.path.dirname(os.path.abspath(sys.argv[0])); sys.path[:0]=[H_,H_+'/../r24-07b2f37',H_+'/../r24-07b2f34']; import read34; from read34 import *; from lib37 import *
NEW=os.environ.get('NEW','t13'); AR=read34.AR=['t12b','t12bn',NEW]; import io,contextlib
def cap(f):
    def g(*a,**k):
        b=io.StringIO()
        with contextlib.redirect_stdout(b): f(*a,**k)
        print(b.getvalue().replace('t10 ',NEW+' ').replace('| t9 ','| t12b ',1),end='')
    return g
PT=sys.argv[1]; proof(AR); M0=mlb36(); m6=mlb26(); O0={a:ours37(m6,a) for a in AR}; M=FD(M0); O={a:FD(o) for a,o in O0.items()}; rc=CUTS(F1(M0)); R=cap(lambda n,k,q,sub=lambda d:d:row(n,M,O,k,q,sub)); G=cap(gu); SF=lambda d:d.self
band=lambda p,lo_,hi_,a=0,b=200:(lambda d:pd.Series(ck(d,p,a,b,lo_,hi_),index=d.index)); IF3=lambda d:d.end.between(4,6)
if PT=='1':
    print('PINNED, two of 100 chances under 30 ft'); [R(nm[p]+' '+t,band(p,0,30,a,b),TU) for p,t,a,b in ROW]; [R(nm[p]+' both',band(p,0,30),TU) for p in (4,6)]; print('two at 30 to 45 ft'); [R(nm[p]+' '+t,band(p,30,45,a,b),TU) for p,t,a,b in ROW]
    print('double plays in all'); R('the four',fr,TU); [R(nm[p],lambda d,p=p:d.end==p,TU) for p in P4]
    print('705: gone under 30 ft'); [R(nm[p]+' '+t,band(p,0,30,a,b),W1) for p,t,a,b in ROW]
    print('UNFITTED: himself of gone under 30 ft'); [(R(nm[p]+' both speeds',band(p,0,30),SF,won),[R(nm[p]+' '+t,band(p,0,30,a,b),SF,won) for t,a,b in SPD]) for p in (4,6)]
    print('out at second of gone'); [R('four, %d-%d ft'%(a,b),lambda d,a=a,b=b:fr(d)&(d.d2>=a)&(d.d2<b),O2,won) for a,b in ((0,30),(30,60),(60,90),(90,300))]; [R(nm[p],lambda d,p=p:d.end==p,O2,won) for p in P4]; [R(nm[p]+' under 30 ft',band(p,0,30),O2,won) for p in (4,6)]
    print('out at second of gone by the runner third (slow, middle, fast)'); [R(w+' runner third %d'%t,lambda d,f=f,t=t:pd.Series(f(d).values&(th(d,rc)==t),index=d.index),O2,won) for w,f in (('four',fr),('pitcher',P_)) for t in (0,1,2)]
    print('went by man'); [R(nm[p]+' went',lambda d,p=p:d.end==p,W1) for p in (4,6)]
    print('slopes, went, fast less slow runner (the four)')
    for i,(a,b) in enumerate(EV):
        def sl(d): t=th(d,rc); k=four(d)&(d.ev>=a).values&(d.ev<b).values; g=d.went.values*1.; y=d.y.values; u,v=val(g[k&(t==0)],y[k&(t==0)]),val(g[k&(t==2)],y[k&(t==2)]); return '%+.1f (%.1f)'%(v[0]-u[0],np.hypot(u[1],v[1]))
        print('  '+en[i],'MLB',sl(M),'|',' '.join(x+' '+sl(O[x]) for x in AR))
if PT=='2':
    print('turned of out, by what he did: read only'); [R(nm[p]+' turned of out, '+w,band(p,0,30),TU,lambda d,v=v:d[d.out2&(d.self==v)]) for p in (4,6) for w,v in (('himself',True),('fed',False))]
    print("relay, seconds to take off our arrival to turn as many as MLB (plus: ours is late)"); mz=M0; Z=relM(m6)
    zm=relM(M0)
    for p in (4,6):
        for w,v in (('fed',False),('himself',True)):
            f=lambda z:z[(z.man==p)&(z.self==v)&(z.d2<45)]; r=[]
            for a in AR:
                q=relO(O0[a]); q=q[(q.flat==0)&(q.lostfc==0)&~q.air]; r.append((shift(f(zm),f(q)),np.std([shift(f(zm),f(q[q.y==s])) for s in SE],ddof=1)/2,len(f(q))) if len(f(q))>99 else None)
            print('  %s, %s, under 45 ft: MLB %d | '%(nm[p],w,len(f(zm))),' | '.join('%s %+.3f (%.3f) %d'%((a,)+x) if x else a+' few' for a,x in zip(AR,r)))
if PT=='3':
    al_=lambda d:pd.Series(True,index=d.index); print('GUARDS'); [R(nm[p]+' went',lambda d,p=p:d.end==p,W1) for p in (3,5)]; R('pitcher went',P_,W1); R('pitcher out at second of gone',P_,O2,won); R('pitcher turned of lead out',P_,TU,LED)
    for p in P4: [G(nm[p]+' '+n+' of 1,000, bat',M0,O0,al_,lambda d,p=p,x=x:(d.end==p)&x(d),'wb',10) for n,x in (('hits',HI),('errors',E1))]
    G('infield hits of 1,000, bat',M0,O0,al_,lambda d:d.end.between(1,6)&d.hit,'wb',10)
if PT=='4':
    print('OTHER STATES, read only (MLB gone = any base ahead)'); MM=DP1(M0); MM=MM[~MM.air]; OO={a:DP1(o) for a,o in O0.items()}; OO={a:o[~o.air] for a,o in OO.items()}
    for t,b in (('first and second',3),('first and third',5),('full',7)):
        for p in (4,6): cap(row)(t+': '+nm[p]+' double plays',MM,OO,lambda d,p=p,b=b:(d.bases==b)&(d.end==p),TU)
