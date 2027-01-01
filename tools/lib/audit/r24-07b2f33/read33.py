# 7b2f33 (702), part 3: MLB with its years, t8 (base), its null pair's shift, t9. * past two errors from MLB; MOVED past two errors from t8 and past the null shift.   python3 -I -W ignore read33.py 1|2|3 [t9]
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib33 import *
PT=sys.argv[1]; T=sys.argv[2] if len(sys.argv)>2 else 't9'; AR=['t8','t8n',T]; proof(AR); M0=mlb27(); m6=mlb26(); O0={a:ours33(m6,a) for a in AR}
FO=lambda d:d.out1; NO=lambda d:~(d.went|d.out1|d.wild)
def line(n,A,B):
    b,nu,t=[B[a] for a in AR]; D=t[0]-A[0]; e=np.hypot(A[1],t[1]); Z=t[0]-b[0]; e2=np.hypot(t[1],b[1]); ns=nu[0]-b[0]
    print('%-26s MLB %.1f (%s) %.1f | t8 %.1f null %+.1f | %s %.1f (%s) %.1f: %+.1f%s%s'%(n,A[0],f0(A[2]) if A[0]>12 else f1(A[2]),A[1],b[0],ns,T,t[0],f0(t[2]) if t[0]>12 else f1(t[2]),t[1],D,'*' if abs(D)>2*e else '',' MOVED' if abs(Z)>2*e2 and abs(Z)>abs(ns) else ''))
    return A[0],b[0],t[0],nu[0]
def row(n,q,k,wn=False):
    f=lambda d:(lambda z:won(z) if wn else z)(d[k(d)]); a=f(M); return line(n,pc(a,q),{x:pc(f(O[x]),q) for x in AR}) if len(a)>39 and len(f(O[T]))>39 else None
sp=lambda l,h:(lambda d:(d.ev>=l)&(d.ev<h)); fr=lambda d:d.end.between(3,6); three=lambda d:d.end.isin([4,5,6])
if PT=='1':
    M=F1(M0); O={a:F1(o) for a,o in O0.items()}; rc=CUTS(M); RT=lambda d:th(d,rc)
    print('PINNED: went'); [row(nm[p]+' '+en[i],W1,lambda d,p=p,i=i:(d.end==p)&sp(*EV[i])(d)) for p in (4,5,6) for i in (0,1)]
    for i in range(3):
        a,_,b=[row('  runner '+t+' '+en[i],W1,lambda d,i=i,j=j:fr(d)&sp(*EV[i])(d)&(RT(d)==j)) for j,t in enumerate(('slow','middle','fast'))]; print('    fast less slow: MLB %+.1f, t8 %+.1f (null %+.1f), %s %+.1f'%(b[0]-a[0],b[1]-a[1],b[3]-a[3],T,b[2]-a[2]))
    KM=masks(M,rc); N=nine(M,M.went.values*1.,KM); print('misfit of the nine, played:',' '.join('%s %.1f'%(a,mis(N,nine(O[a],O[a].went.values*1.,masks(O[a],rc)))) for a in AR),'|',T,'errors off:',' '.join('%+.1f'%z for z in Z9(N,nine(O[T],O[T].went.values*1.,masks(O[T],rc)))))
    row('out at second, the four',O2,fr,1); print('UNFITTED: out at second of 100 gone'); [row('  runner '+t,O2,lambda d,j=j:fr(d)&(RT(d)==j),1) for j,t in enumerate(('slow','middle','fast'))]; [row('  '+en[i],O2,lambda d,i=i:fr(d)&sp(*EV[i])(d),1) for i in range(3)]; [row('  '+nm[p],O2,lambda d,p=p:d.end==p,1) for p in P4]; [row('  %d to %d ft'%(a,b),O2,lambda d,a=a,b=b:fr(d)&(d.d2>=a)&(d.d2<b),1) for a,b in ((0,20),(20,40),(40,70),(70,200))]
    print('went, all and 90 up'); row('the four',W1,fr); [row('  the four '+en[i],W1,lambda d,i=i:fr(d)&sp(*EV[i])(d)) for i in range(3)]; row('90 up, the three',W1,lambda d:three(d)&(d.ev>=90)); [row('  '+nm[p]+' 90 up',W1,lambda d,p=p:(d.end==p)&(d.ev>=90)) for p in P4]
    print('went by feet from second (MLB thirds)')
    for p in P4:
        q=np.percentile(M.d2[M.end==p],[33.3,66.7]); [row('  %s %s'%(nm[p],('under %.0f'%q[0],'%.0f to %.0f'%tuple(q),'%.0f up'%q[1])[j]),W1,lambda d,j=j:(d.end==p)&(np.digitize(d.d2,q)==j)) for j in range(3)]
    print("went by the batter's seconds to first (each side's own thirds), runner in the middle half")
    def bt(d):
        mlb='r1' in d; r=d.r1 if mlb else d.spd.where(d.inf==1); lo,hi=np.nanpercentile(M.r1[fr(M)],[25,75]); k=r.between(lo,hi)&fr(d); s=(d.h2f if mlb else d.tbat.where(d.inf==1)); c=np.nanpercentile(s[k],[33.3,66.7]); return np.where(k&s.notna(),np.digitize(s,c),-1)
    [row('  batter '+t+' '+en[i],W1,lambda d,i=i,j=j:sp(*EV[i])(d)&(bt(d)==j)) for i in range(3) for j,t in ((2,'slow'),(1,'middle'),(0,'fast'))]
    print('first only, nobody out'); [row('  first only '+en[i],FO,lambda d,i=i:fr(d)&sp(*EV[i])(d)) for i in range(3)]; [row('  nobody '+en[i],NO,lambda d,i=i:fr(d)&sp(*EV[i])(d)) for i in range(3)]
    for a in AR:
        for n,o in (('first only, the four',O[a][fr(O[a])]),('every state, any man',O0[a])): l=o[o.lostrace]; print(a,n+': gone',int(o.went.sum()),'| race lost',len(l),'(%.2f of 100), scored a fielder\'s choice'%(100*len(l)/o.went.sum()),int((l.lostfc==1).sum()),'| flat',int(o.flat.sum()),'| every play lost at second, of 100 a fielder\'s choice: %.1f'%(100*((l.lostfc==1).sum()+o.flat.sum())/max(1,len(l)+o.flat.sum())))
if PT=='2':
    TU=lambda d:d.turn; un=lambda d:(d.outs<2)&d.bases.isin([1,3,5,7]); M=M0[un(M0)]; O={a:o[un(o)] for a,o in O0.items()}
    for t,b in (('first only',1),('first and second',3),('first and third',5),('full',7)):
        print('double plays of 100 chances,',t); [row('  '+nm[p],TU,lambda d,p=p:(d.bases==b)&(d.end==p)) for p in P4]; row('  the four',TU,lambda d:(d.bases==b)&fr(d))
if PT=='3':
    M,O=M0,O0; HI=lambda d:d.hit; E1=lambda d:d.err
    print("relay, seconds ours is early on MLB's batters, by man (695's ruler)"); Z=relM(m6)
    for p in (0,)+P4:
        g=lambda d:d if p==0 else d[d.man==p]; r=[]
        for a in AR:
            w=relO(O0[a]); w=w[(w.flat==0)&(w.lostfc==0)]; v=shift(g(Z),g(w)); ss=[shift(g(Z),g(w[w.y==s])) for s in SE]; r.append((v,np.std(ss,ddof=1)/2))
        print('  %-8s t8 %+.3f (%.3f) null %+.3f | %s %+.3f (%.3f), moved %+.3f'%((nm[p] if p else 'the four',)+r[0]+(r[1][0]-r[0][0],T)+r[2]+(r[2][0]-r[0][0],)))
    def gu(n,q,x,wn,k=1.):
        A=rM(M,q(M),lambda d:x(d)*1.); B={a:rO(o,q(o).values,(x(o)*1.).values,o[wn].values) for a,o in O.items()}; s=lambda t:(k*t[0],k*t[1],[k*z for z in t[2]]); line(n,s(A),{a:s(b) for a,b in B.items()})
    al=lambda d:pd.Series(True,index=d.index)
    for p in P4: gu(nm[p]+' hits of 1,000, bat',al,lambda d,p=p:(d.end==p)&d.hit,'wb',10)
    for p in P4: gu(nm[p]+' errors of 100 had',lambda d,p=p:d.end==p,E1,'wf')
    gu('infield hits of 1,000, bat',al,lambda d:d.end.between(1,6)&d.hit,'wb',10)
    for n,x in (('hits',HI),('errors',E1)): gu('pitcher '+n+' of 1,000, fair',al,lambda d,x=x:(d.end==1)&x(d),'wf',10)
    gu('pitcher had of 1,000, fair',al,lambda d:d.end==1,'wf',10)
