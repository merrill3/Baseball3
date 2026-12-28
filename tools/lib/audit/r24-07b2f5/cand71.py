# 571, part 4 and 5: each candidate alone against g4 on the same balls: the batter's second at the lines and in the gaps, the other way of the pair (runners on the same balls), and where he has it against MLB's mark.   python3 -W ignore cand71.py NAME..
from lib71 import *; from multiprocessing import Pool
def get71(n):
    q=pd.read_pickle('/root/w9/q71-%s.pkl'%n); q=all61.same_event(q) if hasattr(all61,'same_event') else q; return q[0] if isinstance(q,tuple) else q
def rt(z,k,o): 
    d=Data(z); a,e={'b2':(.121,.17),'s13':(.45,.33),'d1h':(-.05,.17) if o==2 else (.16,.5) if o==1 else (.6,.5),'s2h':(-.05,.17)}[k]; return d.rate(curves(0,.001,e,a,0,.01))[0]
def one(n):
    q=get71(n); s='%-10s'%n
    for y,ys in Y:
        x=q[q.y.isin(ys)&(q.full==0)]; s+='\n   %-6s'%y
        for k,o,t,m in (('b2',None,'left <10',(x.p<=-38)&(x.la<10)),('b2',None,'right <10',(x.p>=38)&(x.la<10)),('b2',None,'left 10-20',(x.p<=-38)&x.la.between(10,20)),('b2',None,'right 10-20',(x.p>=38)&x.la.between(10,20)),('b2',None,'lines 20 up',(x.p.abs()>=38)&(x.la>20)),('b2',None,'gaps <10',x.p.abs().between(12,38)&(x.la<10)),('b2',None,'gaps 10-20',x.p.abs().between(12,38)&x.la.between(10,20)),('s13',2,'1st to 3rd, gaps',x.p.abs().between(12,38)&(x.la<20)),('s13',2,'1st to 3rd, lines',(x.p.abs()>=38)&(x.la<20)),('d1h',2,'1st home, lines <10',(x.p.abs()>=38)&(x.la<10)),('d1h',2,'1st home, lines 10-20',(x.p.abs()>=38)&x.la.between(10,20)),('d1h',2,'1st home, gaps',(x.p.abs()<38)&(x.la<20))):
            z=x[m&(x.kind==k)]; z=z[z.outs==o] if o is not None else z; z=z.sort_values('id').copy(); z['m']=new(z); s+=' | %s %.0f > %.0f'%(t,100*z.groupby('id').tried.first().mean(),rt(z,k,o))
        s+='\n          where he has it, 10 50 90 ft, MLB\'s mark > ours:'
        for t,m in (('gaps, center <10',(x.p.abs()<38)&(x.la<10)),('95 mph up',(x.p.abs()<38)&(x.la<10)&(x.ev>=95)),('left <10',(x.p<=-38)&(x.la<10)),('right <10',(x.p>=38)&(x.la<10)),('lines 10-20',(x.p.abs()>=38)&x.la.between(10,20))): z=x[m&(x.kind=='b2')]; s+=' | %s %s > %s, off the wall %.0f'%(t,pc(z.far,z.w,(10,50,90),'%.0f'),pc(np.hypot(z.x,z.yy),z.w,(10,50,90),'%.0f'),100*((z.wall>0)*z.w).sum()/z.w.sum())
    return s
if __name__=='__main__':
    with Pool(4) as p: 
        for r in p.imap(one,sys.argv[1:]): print(r,flush=True)
