# 7b2y3c2 (740): MLB's outfield drops of 1,000 fair chances by the run AND the kind of ball, and the test of plan.md. 736's reader and its set; counts only.   python3 -I -W ignore two740.py > out/two740.txt
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2y3c')
from shares736 import *
KIND=['line','fly','pop']; OUTF=[7,8,9]
if __name__=='__main__':
    A0=mlb(); M,c=side(A0); print('proof, balls in play a game: MLB %.2f'%(len(A0)/M.game_pk.nunique())); j=tracked(M); cf=c[~c.foul&c.pos.isin(OUTF)]; x=j[~j.foul&j.pos.isin(OUTF)&j.ft.notna()].copy()
    w={b:W(cf[cf.ball.eq(b)],x[x.ball.eq(b)],OUTF) for b in KIND}; x['w']=np.where(x.D,x.ball.map(w),1.); x['g']=(x.ft>=80)*1; print('fair chances %d, tracked %d, drops %d; weight on a tracked drop: %s (736, all kinds: %.2f)'%(len(cf),len(x),x.D.sum(),' '.join('%s %.2f'%q for q in w.items()),W(cf,x,OUTF)))
    def rt(d): # rate, counting error, the house's error, years, drops, chances (weighed)
        k=d.w[d.D].sum(); n=(~d.D).sum()+k; r=1000*k/max(n,1); ce=r/np.sqrt(max(d.D.sum(),1)); yy=[1000*z.w[z.D].sum()/max(1,z.w.sum()) for _,z in d.groupby('y')]; return r,ce,max(ce,np.std(yy,ddof=1)/np.sqrt(len(yy))),yy,int(d.D.sum()),n
    def sh(q): return '%5.2f (%.2f; counting %.2f) [%s] drops %d of %d'%(q[0],q[2],q[1],' '.join('%.1f'%v for v in q[3]),q[4],q[5])
    print('\nA. by the run in bands and the kind (for the shape)')
    for b in KIND:
        for lo,hi in ((0,20),(20,40),(40,60),(60,80),(80,100),(100,200)): print('  %-4s %3d to %3d: %s'%(b,lo,hi,sh(rt(x[x.ball.eq(b)&x.ft.ge(lo)&x.ft.lt(hi)]))))
    G=['under 80','80 or more']; print('\nB. the two-way table')
    for g in (0,1):
        for b in KIND+[None]: print('  %-10s %-4s: %s'%(G[g],b or 'all',sh(rt(x[x.g.eq(g)&(x.ball.eq(b) if b else True)]))))
    for b in KIND: print('  any run    %-4s: %s; share run 80 or more %.3f'%(b,sh(rt(x[x.ball.eq(b)])),x[x.ball.eq(b)].g.mean()))
    print('\nC. the test. 1: who stands (30 drops; else joined to the neighbour in launch)'); cells={}
    for g in (0,1):
        C=[[b] for b in KIND]; n=lambda q:x[x.g.eq(g)&x.ball.isin(q)].D.sum()
        while len(C)>1 and min(map(n,C))<30:
            i=min(range(len(C)),key=lambda i:n(C[i])); k=i-1 if i==len(C)-1 or (i>0 and n(C[i-1])<=n(C[i+1])) else i; C[k:k+2]=[C[k]+C[k+1]]
        cells[g]=C; print('  %s: %s'%(G[g],', '.join('+'.join(q)+' %d'%n(q) for q in C)))
    print('  2: each against the rest of its run group'); adds=False
    for g in (0,1):
        for q in cells[g]:
            if len(cells[g])<2: continue
            a=rt(x[x.g.eq(g)&x.ball.isin(q)]); r=rt(x[x.g.eq(g)&~x.ball.isin(q)]); e=np.hypot(a[2],r[2]); z=(a[0]-r[0])/e; adds|=abs(z)>2; print('  %-10s %-8s %.2f, the rest %.2f: x%.2f, %+.2f errors (counting alone %+.2f)'%(G[g],'+'.join(q),a[0],r[0],a[0]/r[0],z,(a[0]-r[0])/np.hypot(a[1],r[1]))+'; by year '+' '.join('%.1f/%.1f'%v for v in zip(a[3],r[3])))
    print('  the kind of ball adds something past the run:',adds); import itertools
    kinds=max(cells.values(),key=len); print('  3: run x kind, kinds',['+'.join(q) for q in kinds])
    N=np.array([[x[x.g.eq(g)&x.ball.isin(q)].w.sum() for q in kinds] for g in (0,1)]); K=np.array([[x[x.g.eq(g)&x.ball.isin(q)&x.D].w.sum() for q in kinds] for g in (0,1)]); R=K.sum(1)/N.sum(1); Q=np.ones(len(kinds))
    for _ in range(500): Q=K.sum(0)/(N*R[:,None]).sum(0); R=K.sum(1)/(N*Q).sum(1)
    F=1000*np.outer(R,Q); cross=False
    for g in (0,1):
        for i,q in enumerate(kinds): a=rt(x[x.g.eq(g)&x.ball.isin(q)]); z=(a[0]-F[g,i])/a[2]; cross|=a[4]>=30 and abs(z)>2; print('  %-10s %-8s %.2f, run x kind %.2f: %+.2f errors'%(G[g],'+'.join(q),a[0],F[g,i],z)+'; by year '+' '.join('%.1f'%v for v in a[3]))
    print('  a standing cell past two errors from run x kind:',cross,'(a cell under 30 drops is printed and decides nothing)'); split=[g for g in (0,1) if len(cells[g])>1]
    if len(split)<2: print('  only %s splits: run x kind has nothing to be tested on. plan.md step 1: the other run group is one cell, multiplier 1'%', '.join(G[g] for g in split))
    for nm,T in (('by plan.md',[[1000*x[x.g.eq(g)&x.ball.isin(q)&x.D].w.sum()/x[x.g.eq(g)&x.ball.isin(q)].w.sum() for s in cells[g] for q in [s]] for g in (0,1)]),):
        out={}
        for g in (0,1):
            n=[x[x.g.eq(g)&x.ball.isin(q)].w.sum() for q in cells[g]]; mean=sum(a*b for a,b in zip(T[g],n))/sum(n)
            for q,v in zip(cells[g],T[g]):
                for k in q: out.setdefault(k,[1,1])[g]=round(float(v/mean),3)
        print('  %s, multipliers with mean 1 in each run group [under 80, 80 or more]: %s'%(nm,json.dumps(out)))
    m=F/(1000*K.sum(1)/N.sum(1))[:,None]; print('  for the eye, one multiplier a kind would be: '+json.dumps({'+'.join(q):[round(float(m[g,i]),2) for g in (0,1)] for i,q in enumerate(kinds)}))
