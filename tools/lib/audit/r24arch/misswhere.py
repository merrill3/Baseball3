# Why misses sit at the wrong height: pitches, swings at them and misses a swing, by height and type, ours beside MLB's (state.md 510c).   python3 -I misswhere.py SEASONDIR ..
import numpy as np,sys,os; from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import whole as W
Z=np.array([-9,1,1.5,2,2.5,3,3.5,9])
def one(p):
    d=W.load(p); d=d[(d.bunt!=1)&d.plate_z.notna()]; R={}
    for t in W.T: q=d[d.pitch_type==t]; f=lambda x:np.histogram(x.plate_z,Z)[0].astype(float); R[t]=np.array([f(q),f(q[q.swing==1]),f(q[q.whiff==1])])
    return R
if __name__=='__main__':
    P=[f'/root/b3-audit/ruled/pitches-{y}-*.tsv.gz' for y in(2024,2025,2026)]
    with Pool(3) as p: M,O=(sum_ for sum_ in [p.map(one,P),p.map(one,[a+'/pitches-*.tsv.gz' for a in sys.argv[1:]])])
    print('height, ft: under 1, 1, 1.5, 2, 2.5, 3, 3.5 up | then the share of misses under 1.5 ft: MLB, ours, ours with MLB\'s pitches, swings, misses a swing in turn')
    for t in W.T:
        m,o=sum(x[t] for x in M),sum(x[t] for x in O); a=lambda x:(x[0]/x[0].sum(),x[1]/x[0],x[2]/x[1]); A,B=a(m),a(o); s=lambda p,w,h:(lambda v:100*v[:2].sum()/v.sum())(p*w*h)
        print('%s  %4.0f %4.0f | pitches %3.0f, swings %3.0f, misses a swing %3.0f'%(t,s(*A),s(*B),s(A[0],B[1],B[2]),s(B[0],A[1],B[2]),s(B[0],B[1],A[2])))
        for n,i in(('pitches',0),('swings',1),('misses',2)): print('    %-8s MLB'%n,' '.join('%3.0f'%(100*v) for v in A[i]),' ours',' '.join('%3.0f'%(100*v) for v in B[i]))
