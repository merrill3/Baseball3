# 7b2f31 (700), part 3: MLB with its years, t7b (base), its null pair's shift, t8. * past two errors from MLB; MOVED past two errors from t7b and past the null shift.   python3 -I -W ignore read31.py 1|2|3 [t8]
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib31 import *
PT=sys.argv[1]; T=sys.argv[2] if len(sys.argv)>2 else 't8'; AR=['t7b','t7bn',T]; M0=mlb27(); m6=mlb26(); O0={a:ours31(m6,a) for a in AR}
W1=lambda d:d.went; O2=lambda d:d.out2; FO=lambda d:d.out1; NO=lambda d:~(d.went|d.out1|d.wild)
def line(n,A,B):
    b,nu,t=[B[a] for a in AR]; D=t[0]-A[0]; e=np.hypot(A[1],t[1]); Z=t[0]-b[0]; e2=np.hypot(t[1],b[1]); ns=nu[0]-b[0]
    print('%-26s MLB %.1f (%s) %.1f | t7b %.1f null %+.1f | %s %.1f (%s) %.1f: %+.1f%s%s'%(n,A[0],f0(A[2]) if A[0]>12 else f1(A[2]),A[1],b[0],ns,T,t[0],f0(t[2]) if t[0]>12 else f1(t[2]),t[1],D,'*' if abs(D)>2*e else '',' MOVED' if abs(Z)>2*e2 and abs(Z)>abs(ns) else ''))
    return A[0],b[0],t[0],nu[0]
def row(n,q,k,wn=False):
    f=lambda d:(lambda z:won(z) if wn else z)(d[k(d)]); a=f(M); return line(n,pc(a,q),{x:pc(f(O[x]),q) for x in AR}) if len(a)>39 and len(f(O[T]))>39 else None
sp=lambda l,h:(lambda d:(d.ev>=l)&(d.ev<h)); four=lambda d:d.end.between(3,6)
if PT in '12':
    M=F1(M0); O={a:F1(o) for a,o in O0.items()}; rc=np.nanpercentile(M.r1[four(M)],[33.3,66.7]); RT=lambda d:np.where(d.r1.isna(),-1,np.digitize(d.r1,rc)) if 'r1' in d else np.where(d.inf!=1,-1,np.digitize(d.spd,rc))
if PT=='1':
    print('pinned and by speed: went'); [row(nm[p]+' '+en[i],W1,lambda d,p=p,i=i:(d.end==p)&sp(*EV[i])(d)) for p in P4 for i in range(3)]; [row('the four '+en[i],W1,lambda d,i=i:four(d)&sp(*EV[i])(d)) for i in range(3)]; row('the four, all',W1,four)
    print('won of 100 gone'); row('the four',O2,four,1); [row('  '+en[i],O2,lambda d,i=i:four(d)&sp(*EV[i])(d),1) for i in range(3)]; [row('  '+nm[p],O2,lambda d,p=p:d.end==p,1) for p in P4]; [row('  runner '+t,O2,lambda d,j=j:four(d)&(RT(d)==j),1) for j,t in enumerate(('slow','middle','fast'))]; [row('  %d to %d ft'%(a,b),O2,lambda d,a=a,b=b:four(d)&(d.d2>=a)&(d.d2<b),1) for a,b in ((0,20),(20,40),(40,70),(70,200))]
    print('went by feet from second (MLB thirds)')
    for p in P4:
        q=np.percentile(M.d2[M.end==p],[33.3,66.7]); [row('  %s %s'%(nm[p],('under %.0f'%q[0],'%.0f to %.0f'%tuple(q),'%.0f up'%q[1])[j]),W1,lambda d,j=j:(d.end==p)&(np.digitize(d.d2,q)==j)) for j in range(3)]
    print('went at 90 up by feet'); 
    for p in (4,5,6):
        q=np.percentile(M.d2[M.end==p],[33.3,66.7]); [row('  %s %d'%(nm[p],j),W1,lambda d,j=j:(d.end==p)&(d.ev>=90)&(np.digitize(d.d2,q)==j)) for j in range(3)]
    print('went by the runner, cuts %.1f %.1f'%tuple(rc))
    for i in range(3):
        a=row('  slow '+en[i],W1,lambda d,i=i:four(d)&sp(*EV[i])(d)&(RT(d)==0)); b=row('  fast '+en[i],W1,lambda d,i=i:four(d)&sp(*EV[i])(d)&(RT(d)==2)); print('    fast less slow: MLB %+.1f, t7b %+.1f, %s %+.1f'%(b[0]-a[0],b[1]-a[1],T,b[2]-a[2]))
    print('first only, nobody'); [row('  first only '+en[i],FO,lambda d,i=i:four(d)&sp(*EV[i])(d)) for i in range(3)]; [row('  nobody '+en[i],NO,lambda d,i=i:four(d)&sp(*EV[i])(d)) for i in range(3)]
    for a in AR: o=O[a][four(O[a])]; z=F1(O0[a]); allst=O0[a][(O0[a].outs<2)&four(O0[a])]; print(a,'of the four gone: lost by the race (singles)',int(o.lostrace.sum()),'flat',int(o.flat.sum()),'of',int(o.went.sum()),'| every state: race',int(allst.lostrace.sum()),'flat',int(allst.flat.sum()),'of',int(allst.went.sum()))
if PT=='2':
    TU=lambda d:d.turn; un=lambda d:(d.outs<2)&d.bases.isin([1,3,5,7]); M=M0[un(M0)]; O={a:o[un(o)] for a,o in O0.items()}
    for t,k in (('first only',lambda d:d.bases==1),('first and second',lambda d:d.bases==3),('first and third',lambda d:d.bases==5),('full',lambda d:d.bases==7)):
        print('double plays of 100 chances,',t); [row('  '+nm[p],TU,lambda d,p=p:k(d)&(d.end==p)) for p in P4]; row('  the four',TU,lambda d:k(d)&four(d)); row('  went to second',W1,lambda d:k(d)&four(d))
if PT=='3':
    M,O=M0,O0; HI=lambda d:d.hit; E1=lambda d:d.err
    print("relay, seconds ours is early on MLB's batters, by man (695's ruler)"); Z=relM(m6); S={}
    for p in (0,)+P4:
        g=lambda d:d if p==0 else d[d.man==p]; r=[]
        for a in AR:
            w=relO(O0[a]); w=w[w.flat==0]; v=shift(g(Z),g(w)); ss=[shift(g(Z),g(w[w.y==s])) for s in SE]; r.append((v,np.std(ss,ddof=1)/2))
        print('  %-8s t7b %+.3f (%.3f) null %+.3f | %s %+.3f (%.3f), moved %+.3f'%((nm[p] if p else 'the four',)+r[0]+(r[1][0]-r[0][0],T)+r[2]+(r[2][0]-r[0][0],)))
    def gu(n,q,x,wn,k=1.):   # of 100 (k 10: of 1,000)
        A=rM(M,q(M),lambda d:x(d)*1.); B={a:rO(o,q(o).values,(x(o)*1.).values,o[wn].values) for a,o in O.items()}; s=lambda t:(k*t[0],k*t[1],[k*z for z in t[2]]); line(n,s(A),{a:s(b) for a,b in B.items()})
    al=lambda d:pd.Series(True,index=d.index)
    for p in P4: gu(nm[p]+' hits of 1,000, bat',al,lambda d,p=p:(d.end==p)&d.hit,'wb',10)
    for p in P4: gu(nm[p]+' errors of 100 had',lambda d,p=p:d.end==p,E1,'wf')
    gu('infield hits of 1,000, bat',al,lambda d:d.end.between(1,6)&d.hit,'wb',10); gu('all hits of 1,000 low, bat',al,HI,'wb',10)
    for n,x in (('hits',HI),('errors',E1)): gu('pitcher '+n+' of 1,000, fair',al,lambda d,x=x:(d.end==1)&x(d),'wf',10)
    gu('pitcher had of 1,000, fair',al,lambda d:d.end==1,'wf',10)
