# 7b2f30 (699), chosen AFTER rows were seen: line drives caught at launch 0 to 10 by the play mark (our season files call every ball under 10 degrees "ground", so read30.py's row says 0); where his double plays come from; whose the hits through the middle are.   python3 -I -W ignore after30.py t5 t5n t6 t7 t7b
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); import read30 as R; from lib30 import *; from multiprocessing import Pool
def one(a):
    if a=='MLB': return R.liners(a)
    return both29(a)
if __name__=='__main__':
    A=sys.argv[1:]
    with Pool(3) as p: Z=p.map(one,['MLB']+A,chunksize=1)
    ML=Z[0]; ML=ML[ML.la<9.5]; m=Z[1][0]; al=slice(None)
    def row(n,M,B):
        e6=B['t6']; s='%-34s MLB %.2f (%s) null %+.2f'%(n,M[0],' '.join('%.2f'%v for v in M[2]),B['t5n'][0]-B['t5'][0])
        for a in ('t6','t7','t7b'): s+=' | %s %.2f %+.2f(%.2f)'%(a,B[a][0],B[a][0]-M[0],np.hypot(M[1],B[a][1]))
        for a in ('t7','t7b'): s+=' | %s-t6 %+.2f(%.2f)'%(a,B[a][0]-e6[0],np.hypot(B[a][1],e6[1]))
        print(s)
    O={a:z[1] for a,z in zip(A,Z[1:])}
    q=lambda d:(d.lb==3)&(d.ev>=70); row('caught by anyone, 0 to 9.5, 70 up',rM(ML,ML.la>=0,lambda d:d.c),{a:rO(o,q(o).values,(o.kind==5).values*1.,o.w.values) for a,o in O.items()})
    for i,n in ((1,'him'),(0,'all others')): row('  of them by '+n+' (ours only)',(np.nan,0,[np.nan]),{a:rO(o,q(o).values,((o.kind==5)&((o.end==1)==bool(i))).values*1.,o.w.values) for a,o in O.items()})
    for o in O.values(): o['turn']=o.code==5; o['fc']=o.code==6
    m['fc']=m.e=='force_out'; dp=lambda d:(d.bases%2==1)&(d.outs<2)&(d.end==1)
    B=[('all',lambda d:d.ev>0)]+[(LS[i],lambda d,i=i:d.lb==i) for i in range(4)]+[('under 70 mph',lambda d:d.ev<70),('70 to 90',lambda d:(d.ev>=70)&(d.ev<90)),('90 up',lambda d:d.ev>=90)]
    print('double plays of 100 chances he had')
    for n,f in B: k=lambda d:dp(d)&f(d); row('  %s (MLB n %d)'%(n,k(m).sum()),rM(m,k(m),lambda d:d.turn*1.),{a:rO(o,k(o).values,o.turn.values*1.,o.w.values) for a,o in O.items()})
    print('of 100 such chances'); 
    for n,g in (('hit or error',lambda d:d.hit|d.err),('one out only, at another base',lambda d:d.fc),('the rest (one out)',lambda d:~d.hit&~d.err&~d.fc&~d.turn)): row('  '+n,rM(m,dp(m),lambda d:g(d)*1.),{a:rO(o,dp(o).values,g(o).values*1.,o.w.values) for a,o in O.items()})
    x=lambda d:dp(d)&(d.turn|d.fc); row('  turned, of 100 with the lead out',rM(m,x(m),lambda d:d.turn*1.),{a:rO(o,x(o).values,o.turn.values*1.,o.w.values) for a,o in O.items()})
    print('hits of 1,000 low balls, 0 to 10 through the middle')
    for n,f in (('his',lambda d:d.end==1),('not his',lambda d:d.end!=1)):
        g=lambda d:((d.lb==3)&(d.spr==1)&d.hit&f(d))*10.; row('  '+n,rM(m,al,g),{a:rO(o,al,g(o).values,o.w.values) for a,o in O.items()})
