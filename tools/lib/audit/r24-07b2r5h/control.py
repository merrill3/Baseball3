# 7b2r5h part 1: the reader's control on our own seasons, where the truth is known.   python3 -W ignore control.py > out/control.txt
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2r5f']
import two; from two import *; from dist import prb
from multiprocessing import Pool
def shape(d): d=d.copy(); d['D3']=np.hypot(d.x,d.y_); return prep(d)
U=ours(); U=U[U.spare==U.pos].reset_index(drop=True); U['late']=0.; U=shape(U); true=U.own.values; FR=('home','S','U','a'); N3=3017
def known(seed,S,Un): # our flies, a man's choice and the race played again with lucks of known size on the TRUE seconds
    r=np.random.default_rng(seed); J=(U.est-U.true).values; n=len(U); d=U.copy(); t=true+S*r.standard_normal(n); go=t+r.permutation(J)>U.ask.values; f=t+Un*r.standard_normal(n); d['went']=go; d['o']=go&(r.random(n)>1/(1+np.exp(-np.clip(f/.07,-60,60)))); return d
def job(a):
    k,S,Un,seed=a; d=U if k=='own' else known(seed,S,Un)
    if k=='small' or (k=='own' and seed is not None): d=d.iloc[np.random.default_rng(900+(seed or 0)).integers(0,len(d),N3 if k=='small' else len(d))].reset_index(drop=True)
    v,l=read(d,FR); return v,(d.o.sum())
if __name__=='__main__':
    e=true-U.m.values; f=lambda x:'%s; mean %+.3f sd %.3f (error %.3f)'%(pct(x,'%+.2f'),x.mean(),x.std(),x.std()/np.sqrt(2*len(x)))
    print('(a) true seconds less the read ones, 10 25 50 75 90 (%d flies, seeds 549 to 554)'%len(U)); print('  all    '+f(e))
    for p,n in ((7,'left'),(8,'center'),(9,'right')): k=(U.pos==p).values; print('  %-6s '%n+f(e[k]))
    k=np.abs(U.s.values)<.6; print('  within .6 s of the price '+f(e[k])); own=ruler(U,spot=False)[0].values; print('  of it: his true spot %.3f; his start, back to the bag and the rest %.3f'%((own-U.m.values).std(),(true-own).std()))
    da=(thrown(U.D3.values,U.arm.values-1.5)-thrown(U.D3.values,U.arm.values+1.5)).mean()/3; dv=.0124*10
    print('(b) by hand (guesses): a season arm off by 1.0 mph %.3f s; a sprint speed off by .3 ft/s %.3f s; all together with (a) %.3f'%(da,dv*.3,np.sqrt(e.var()+da**2+(dv*.3)**2)))
    print('577\'s "ours .00, .24": half go at, width. With the reader %+.3f, %.3f; with the truth %+.3f, %.3f; his own error put in the game: sd %.3f'%(*prb(U.s.values,U.went.values*1.),*prb(true-U.ask.values,U.went.values*1.),(U.est-U.true).std()))
    J=[('own',0,0,None)]+[('own',0,0,s) for s in range(12)]+[(k,S,Un,s) for S,Un in ((0.,0.),(.33,0.),(0.,.34),(.33,.34)) for k in ('whole','small') for s in range(16)]
    with Pool(4) as p: R=p.map(job,J,2)
    show=lambda q:' '.join('%s %.2f (%.2f)'%(n,np.mean([v[0][n] for v in q]),np.std([v[0][n] for v in q])) for n in FR)+' | outs %.0f'%np.mean([v[1] for v in q])
    print('(c) the reader on our seasons as they were played; the game holds home .42, seen %.2f by (a), unseen 0, asks 0'%e.std()); v=R[0][0]; print('  read: '+' '.join('%s %.2f'%(n,v[n]) for n in FR)+' | errors '+' '.join('%.2f'%np.std([q[0][n] for q in R[1:13]]) for n in FR))
    print('(d) lucks of known size put on our flies, then read (the middle of 16 and their spread); seen should come back as the size with (a) added in squares'); i=13
    for S,Un in ((0.,0.),(.33,0.),(0.,.34),(.33,.34)):
        for k in ('whole','small'): print('  put in: seen %.2f (%.2f) unseen %.2f, %-5s: %s'%(S,np.hypot(S,e.std()),Un,'8,276' if k=='whole' else '3,017',show(R[i:i+16]))); i+=16
