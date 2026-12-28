# 7b2r5d part 1, more: coming in, the throw's length and speed, apart and together; what is left of the luck.   python3 -W ignore come.py > out/come.txt
#   sizes are seconds ON THE CLOCK (plus: the throw takes longer than part A says)
from base import *
M=mlb(); M['fast']=M.v-27.5; M['len']=(M.far-300)/100; c=np.cos(np.radians(M.ang)); M['inft']=np.clip(c,0,1)*np.minimum(M.ran,90)/90; M['backft']=np.clip(-c,0,1)*np.minimum(M.ran,90)/90; M['speedin']=c*np.minimum(M.ran/M.h,28)/28; M['come']=c*np.minimum(M.ran,90)/90; M['hi']=(M.la>50)*1.; M['set']=(M.ran/M.h<10)*1.
M['short']=np.minimum(M.far-270,0)/100; A,B=M[M.year<2026].reset_index(drop=True),M[M.year==2026].reset_index(drop=True)
L=[(),('come',),('inft',),('backft',),('speedin',),('len',),('short',),('come','len'),('inft','len'),('speedin','len'),('come','hi'),('come','set'),('come','fast'),('len','fast'),('come','len','fast'),('come','len','fast','hi')]
def job(a): w,X,s=a; d=dict(a=A,b=B)[w]; d=d if s is None else redraw(d,0,s); return fit(d,X=[d[k].values for k in X])
def on(d,v,X): return -nll(d.m.values+v[0]+sum(k*d[x].values for k,x in zip(v[3:],X)),d.ask.values+v[1],d.went.values.astype(bool),d.o.values.astype(bool),v[2])
if __name__=='__main__':
    J=[(w,X,s) for w in 'ab' for X in L for s in [None]+list(range(10))]
    with Pool(4) as p: R=dict(zip(J,p.map(job,J,4)))
    v0,l0=R[('a',(),None)]; m0=R[('b',(),None)]
    for X in L:
        v,l=R[('a',X,None)]; e=np.std([R[('a',X,s)][0] for s in range(10)],0); u,k=R[('b',X,None)]; f=np.std([R[('b',X,s)][0] for s in range(10)],0)
        print('%-24s 24-25: %s | home at 0 %.2f asks %+.2f luck %.2f (%.2f) | %+.1f points; on 2026 as they are %+.1f || 2026 its own: %s luck %.2f, %+.1f'%('+'.join(X) or 'nothing more',' '.join('%+.2f (%.2f)'%z for z in zip(v[3:],e[3:])),.42+v[0],v[1],v[2],e[2],l-l0,on(B,v,X)-on(B,v0,()),' '.join('%+.2f (%.2f)'%z for z in zip(u[3:],f[3:])),u[2],k-m0[1]))
    print('\nOnly flies he ran in on (under 45 degrees), by feet run: seconds over the price at which half go; tries; outs of tries')
    for d,n in ((M,'MLB'),(ours(),'ours')):
        for a,b in ((0,30),(30,50),(50,70),(70,200)): k=d[(d.ang<45)&(d.ran>=a)&(d.ran<b)]; q=k[k.s.between(-.6,.6)]; print('  %-5s %3d to %3d ft: %4d flies, caught at %.0f ft, tries %.0f, outs of tries %.1f | within .6 s: %d, seconds %+.2f, tries %.0f'%(n,a,b,len(k),k.far.median(),100*k.went.mean(),100*k.o.sum()/max(1,k.went.sum()),len(q),q.s.mean(),100*q.went.mean()))
