# 7b2f34 (703), part 3: MLB with its years, t9 (base), its null pair's shift, t10. * past two errors from MLB; MOVED past two errors from t9 and past the null shift.   python3 -I -W ignore read34.py 1|2|3|4
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib34 import *; from multiprocessing import Pool
AR=['t9','t9n','t10']; TU=lambda d:d.turn; FO=lambda d:d.out1; NO=lambda d:~(d.went|d.out1|d.wild); HI=lambda d:d.hit; E1=lambda d:d.err; LED=lambda d:d[d.out2]; al=lambda d:pd.Series(True,index=d.index)
def line(n,A,B):
    b,nu,t=[B[a] for a in AR]; D=t[0]-A[0]; e=np.hypot(A[1],t[1]); Z=t[0]-b[0]; e2=np.hypot(t[1],b[1]); ns=nu[0]-b[0]; f=lambda v,x:f0(v) if x>12 else f1(v)
    print('%-34s MLB %.1f (%s) %.1f | t9 %.1f null %+.1f | t10 %.1f (%s) %.1f: %+.1f%s%s'%(n,A[0],f(A[2],A[0]),A[1],b[0],ns,t[0],f(t[2],t[0]),t[1],D,'*' if abs(D)>2*e else '',' MOVED' if abs(Z)>2*e2 and abs(Z)>abs(ns) else ''))
def row(n,M,O,k,q,sub=lambda d:d):
    a=sub(M[k(M)]); B={x:sub(O[x][k(O[x])]) for x in AR}
    if len(a)<40: print('%-34s MLB %d balls: few'%(n,len(a))); return
    if min(len(b) for b in B.values())>39: line(n,pc(a,q),{x:pc(B[x],q) for x in AR})
def gu(n,M,O,q,x,wn,k=1.):
    A=rM(M,q(M),lambda d:x(d)*1.); B={a:rO(o,q(o).values,(x(o)*1.).values,o[wn].values) for a,o in O.items()}; s=lambda t:(k*t[0],k*t[1],[k*z for z in t[2]]); line(n,s(A),{a:s(b) for a,b in B.items()})
sp=lambda p,i:(lambda d:(d.end==p)&(d.ev>=EV[i][0])&(d.ev<EV[i][1])); fr=lambda d:d.end.between(3,6)
if __name__=='__main__':
    PT=sys.argv[1]; proof(AR); M0=mlb34(); m6=mlb26(); O0={a:ours34(m6,a) for a in AR}; M=F1(M0); O={a:F1(o) for a,o in O0.items()}; rc=CUTS(M); R=lambda *a,**k:row(a[0],M,O,*a[1:],**k)
    if PT=='1':
        print('PITCHER, first only: PINNED'); R('went',P_,W1); R('out at second of gone',P_,O2,won); R('turned of lead out',P_,TU,LED)
        print('UNFITTED'); [R('went '+en[i],sp(1,i),W1) for i in range(3)]; R('double plays',P_,TU); [R('double plays '+en[i],sp(1,i),TU) for i in range(3)]; [R('turned '+en[i],sp(1,i),TU,LED) for i in range(3)]; [R('out at second '+en[i],sp(1,i),O2,won) for i in range(3)]
        R('first only out',P_,FO); [R('first only out '+en[i],sp(1,i),FO) for i in range(3)]; R('nobody out',P_,NO); R('error on the throw there',P_,lambda d:d.wild); [R('went, runner '+t,lambda d,j=j:P_(d)&(th(d,rc)==j),W1) for j,t in enumerate(('slow','middle','fast'))]
        print('CATCHER, first only: PINNED'); R('went',C_,W1); print('UNFITTED'); R('double plays',C_,TU); R('first only out',C_,FO); R('nobody out',C_,NO); print('  ours gone, outs, turned: '+'; '.join('%s %d %d %d'%(a,o[C_(o)].went.sum(),o[C_(o)].out2.sum(),o[C_(o)].turn.sum()) for a,o in O.items())+' | MLB 18 14 5')
    if PT=='2':
        print('double plays he starts, of 100 chances, 699\'s ruler (MLB\'s mix)'); fa=lambda d:(d.bases%2==1)&(d.outs<2)&P_(d); gu('every state with first',M0,O0,fa,TU,'wf'); gu('  first only',M0,O0,lambda d:fa(d)&(d.bases==1),TU,'wf'); gu('turned of lead out, every state',M0,O0,lambda d:fa(d)&d.out2,TU,'wf')
        print('as it is counted, no mix'); MM=DP1(M0); OO={a:DP1(o) for a,o in O0.items()}
        for t,b in (('every state',0),('first only',1),('first and second',3),('first and third',5),('full',7)):
            k=lambda d,b=b:P_(d)&((d.bases==b)|(b==0)); row(t+': double plays',MM,OO,k,TU); row('  went',MM,OO,k,W1); row('  turned of lead out',MM,OO,k,TU,LED)
        row('catcher, every state: double plays',MM,OO,C_,TU); row('  went',MM,OO,C_,W1)
    if PT=='3':
        print('THE FOUR, first only'); R('went',fr,W1); R('out at second',fr,O2,won); R('double plays',fr,TU)
        for p in P4: R(nm[p]+' went',lambda d,p=p:d.end==p,W1); R(nm[p]+' double plays',lambda d,p=p:d.end==p,TU)
        print("relay, seconds ours is early on MLB's batters, by man"); Z=relM(m6)
        for p in (0,)+P4:
            g=lambda d:d if p==0 else d[d.man==p]; r=[]
            for a in AR: w=relO(O0[a]); w=w[(w.flat==0)&(w.lostfc==0)]; r.append((shift(g(Z),g(w)),np.std([shift(g(Z),g(w[w.y==s])) for s in SE],ddof=1)/2))
            print('  %-8s t9 %+.3f (%.3f) null %+.3f | t10 %+.3f (%.3f), moved %+.3f'%((nm[p] if p else 'the four',)+r[0]+(r[1][0]-r[0][0],)+r[2]+(r[2][0]-r[0][0],)))
        gu('infield hits of 1,000, bat',M0,O0,al,lambda d:d.end.between(1,6)&d.hit,'wb',10)
    if PT=='4':
        for n,x in (('hits',HI),('errors',E1),('outs',lambda d:~d.hit&~d.err)): gu('pitcher '+n+' of 1,000, fair',M0,O0,al,lambda d,x=x:P_(d)&x(d),'wf',10)
        gu('pitcher had of 1,000, fair',M0,O0,al,P_,'wf',10); lv=lambda d:(d.la>=0)&(d.la<10); gu('level, 0 to 10: his hits of 1,000',M0,O0,al,lambda d:lv(d)&P_(d)&d.hit,'wf',10); gu('level: he had of 1,000',M0,O0,al,lambda d:lv(d)&P_(d),'wf',10)
