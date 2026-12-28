# 608, proof 3: MLB's flies through the built game's parts, by set of years; the asking is the built tagupAsk's own (out/asks-*.json).   python3 -W ignore proof3.py > out/proof3.txt
import sys,os,json; H_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H_+'/..',H_+'/../../r24-07b2r5h',H_+'/../../r24-07b2r5j']
from habit import *; from fit import play2,rows; from proof2 import PC,HOME
g=FORMS['behind by 3+, 4th on (ruled)']; A={k:json.load(open(H_+'/out/asks-%s.json'%k)) for k in ('a8','h8')}
ask=lambda d,k:np.array([A[k]['%d,%d,%d'%(min(i,9),max(-10,min(10,-x)),o)] for i,x,o in zip(d.inn.astype(int),d['diff'].astype(int),d.outs.astype(int))])
def one(a):
    w,k,s=a; d=SET[w]; x=play2(d,PC,HOME,ask(d,k)-d.ask.values,0.,.34,reps=80,seed=s); q=np.tile(g(d).values,80); return [100*x.went.values[q].mean(),100*x.went.values[~q].mean(),100*x.went.mean(),100*x.o.values[q].sum()/x.went.values[q].sum(),100*x.o.sum()/x.went.sum()]
SET={'2024-25':M[M.year<2026].reset_index(drop=True),'2026':M[M.year==2026].reset_index(drop=True),'all three':M}
if __name__=='__main__':
    J=[(w,k,s) for w in SET for k in A for s in range(5,17)]
    with Pool(4) as p: R=dict(zip(J,p.map(one,J)))
    d=M; print('the built asking less the frame\'s own price: a8 %s, h8 %s'%tuple(sorted({round(x,3) for x in ask(d,k)-d.ask.values}) for k in A))
    print('tries of 100 (error of the made plays); outs of 100 tries')
    for w,d in SET.items():
        q=g(d).values; f=lambda k:100*d.went[k].mean(); l=lambda k:np.sqrt(f(k)*(100-f(k))/k.sum()); a=~q|q
        print('  %-9s MLB  behind 3+ %.1f (luck %.1f) [%d]; others %.1f (%.1f); all %.1f (%.1f)'%(w,f(q),l(q),q.sum(),f(~q),l(~q),f(a),l(a)))
        for k in A: v=np.array([R[(w,k,s)] for s in range(5,17)]); m=v.mean(0); e=v.std(0,ddof=1)/12**.5; print('            %-4s behind 3+ %.1f (%.1f) %+.1f; others %.1f %+.1f; all %.2f %+.2f | outs %.1f, all %.1f'%(k,m[0],e[0],m[0]-f(q),m[1],m[1]-f(~q),m[2],m[2]-f(a),m[3],m[4]))
