# 7b2f40 (709): part 3. 1 = his plays (pinned, then unfitted), t13 and the arm beside MLB; 2 = the guards beside the null pair (read34.py's rows, catches out); 3 = other states and runs, read only. Counts only.   NEW=t14 python3 -I -W ignore read40.py 1|2|3
import os,sys; H_=os.path.dirname(os.path.abspath(sys.argv[0])); sys.path[:0]=[H_,H_+'/../r24-07b2f34']; import read34; from read34 import *; from lib40 import *; import io,contextlib
PT=sys.argv[1]; NEW=sys.argv[2] if len(sys.argv)>2 else 't14'; AR=['t13',NEW] if PT=='1' else ['t13','t13n',NEW]; read34.AR=['t13','t13n',NEW]; proof(AR)
if PT=='1':
    M=hisM(); O={a:hisO(our40(a)) for a in AR}; print('balls: MLB %d; '%len(M)+', '.join('%s %d'%(a,len(o)) for a,o in O.items())); al_=lambda d:pd.Series(True,index=d.index)
    print('tries at the tag, outs of them, of balls he took himself: %d, %d, %d'%(O[NEW].tried.sum(),O[NEW].got.sum(),HB(O[NEW]).sum()))
    def ln(n,f,q):
        A=sh(M[f(M)],q(M[f(M)])); B=[sh(o[f(o)],q(o[f(o)])) for o in O.values()]; D=B[1][0]-A[0]; e=np.hypot(A[1],B[1][1]); y=lambda v:' '.join('%.0f'%z for z in v)
        print('%-30s MLB %.1f (%s) %.1f | t13 %.1f | %s %.1f (%s) %.1f: %+.1f, %.1f errors%s'%(n,A[0],y(A[2]),A[1],B[0][0],NEW,B[1][0],y(B[1][2]),B[1][1],D,abs(D)/e,'*' if abs(D)>2*e else ''))
    b=lambda c,x,y:(lambda d:(d[c]>=x)&(d[c]<y)); TW=lambda d:d.k.isin([3,4])
    print('PINNED'); [ln('second first, %d-%d ft'%z,b('d1',*z),G2) for z in BD]; ln('second too, of himself',HB,lambda d:d.k==4); ln('two, of second first',G2,lambda d:d.k==3)
    print('UNFITTED'); [ln(n,al_,lambda d,i=i:d.k==i) for i,n in enumerate(K)]; ln('second first, both',al_,G2); ln('HIS DOUBLE PLAYS',al_,TW); ln('out at second of gone for him',G2_:=lambda d:(d.went|d.q0.eq(1)) if 'q0' in d else d.went&~(d.k==4),lambda d:d.k.isin([2,3]))
    for z in EV3: ln('  double plays, %d-%d mph'%z,b('ev',*z),TW)
    for z in EV3: ln('  second too of himself, %d-%d'%z,lambda d,z=z:HB(d)&b('ev',*z)(d),lambda d:d.k==4)
    for z in EV3: ln('  two of second first, %d-%d'%z,lambda d,z=z:G2(d)&b('ev',*z)(d),lambda d:d.k==3)
    print('of 100 in each row, MLB/t13/%s (* past two errors): '%NEW+'; '.join(K))
    for c,cu in (('ev',EV3),('d1',BD+[(45,300)])):
        for z in cu:
            f=b(c,*z); X=[d[f(d)] for d in (M,)+tuple(O.values())]; print('%-10s n %s |'%('%s %d-%d'%((c,)+z),' '.join(str(len(x)) for x in X)),' | '.join('%.0f/%.0f/%.0f%s'%(a[0],q[0],r[0],'*' if abs(a[0]-r[0])>2*np.hypot(a[1],r[1]) else '') for a,q,r in ([sh(x,x.k==i) for x in X] for i in range(7))))
    sys.exit()
def cap(f):
    def g(*a,**k):
        b=io.StringIO()
        with contextlib.redirect_stdout(b): f(*a,**k)
        print(b.getvalue().replace('t10 ',NEW+' ').replace('| t9 ','| t13 ',1),end='')
    return g
M0=mlb36(); m6=mlb26(); O0={a:ours37(m6,a) for a in AR}; G=cap(gu); ALL=lambda d:pd.Series(True,index=d.index)
if PT=='2':
    M=FD(M0); O={a:FD(o) for a,o in O0.items()}; R=cap(lambda n,k,q,sub=lambda d:d:row(n,M,O,k,q,sub)); at=lambda p:(lambda d:d.end==p); SF=lambda d:d.self; nr=lambda p:(lambda d:(d.end==p)&(d.d2<30))
    for p in (4,5,6): R(nm[p]+' went',at(p),W1); R(nm[p]+' double plays',at(p),TU)
    for p in (4,6): R(nm[p]+' himself of gone, <30 ft',nr(p),SF,won)
    R('the four, double plays',fr,TU); R('pitcher went',P_,W1); R('pitcher out at second of gone',P_,O2,won); R('pitcher turned of lead out',P_,TU,LED)
    for p in P4: [G(nm[p]+' '+n+' of 1,000, bat',M0,O0,ALL,lambda d,p=p,x=x:(d.end==p)&x(d),'wb',10) for n,x in (('hits',HI),('errors',E1))]
    G('infield hits of 1,000, bat',M0,O0,ALL,lambda d:d.end.between(1,6)&d.hit,'wb',10)
if PT=='3':
    print('OTHER STATES, read only: his rows'); D=lambda d:(lambda x:x[~x.air])(DP1(d)); MM=D(M0); OO={a:D(o) for a,o in O0.items()}
    for t,b in (('first and second',3),('first and third',5),('full',7)):
        k=lambda d,b=b:(d.bases==b)&(d.end==3); cap(row)(t+': his double plays',MM,OO,k,TU); cap(row)(t+': went (any base ahead, MLB)',MM,OO,k,W1)
    for a in AR: b=[[float(v) for v in open(W+'s31/%s-%d.f32.b'%(a,s)).read().split()] for s in SE]; print(a,'runs a team-game %.3f (%s), errors a game %.3f'%(sum(v[2] for v in b)/sum(v[0] for v in b)/2,' '.join('%.2f'%(v[2]/v[0]/2) for v in b),sum(v[1] for v in b)/sum(v[0] for v in b)))
