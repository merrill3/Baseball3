# 7b2f57 (745): three looks after count57.py: the "deflected by" rows against t16f's (722); the mark's direction against the track's on hits and outs; the chop's pin with the tracked squares spread, on fit20.py's own balls. Counts only.   python3 -I -W ignore more57.py
import os,sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2f19'); import numpy as np,pandas as pd; W='/root/w/'
O=open(H+'/out/more57.txt','w')
def say(*a): s=' '.join(str(x) for x in a); print(s); O.write(s+'\n')
m=pd.read_pickle(W+'f48-MLB.pkl'); dg=lambda x,y:np.degrees(np.arctan2(x,y)); r=np.random.default_rng(57); J=lambda n:r.uniform(-7.5,7.5,n)
w=dg(m.x,m.z); k=m.tx.notna()&m.x.notna(); t=dg(m.tx,m.ty); ST=((-99,-27),(-27,-9),(-9,9),(9,27),(27,99))
say('The mark\'s direction less the track\'s, degrees, by the track\'s strip (error; middle size of the gap; balls):')
for n,q in (('had by an infielder, no hit',k&m.man.between(3,6)&(m.pos==m.man)&~m.hit),('hits through to the outfield',k&(m.end>=7)&m.hit)):
    o=[]
    for a,b in ST: d=(w-t)[q&(t>=a)&(t<b)]; o.append('%+.1f (%.2f; %.1f; %d)'%(d.mean(),d.std()/len(d)**.5,d.abs().median(),len(d)))
    say('  %s: %s'%(n,' | '.join(o)))
d=m[m.of&(m.man<7)]; say('balls the word sends to an outfielder:',len(d),'hits',int(d.hit.sum()),'| by man',d.man.value_counts().sort_index().to_dict())
import importlib; L19=importlib.import_module('lib19'); M=L19.mlb(); M=M[(M.ev<70)&(M.la<=-36)]; M=M.assign(r=np.hypot(M.x,M.yy)); M=M[(M.man>0)&M.r.notna()]
q=m[(m.ev<70)&(m.la<=-36)&(m.man>0)&m.x.notna()&(m.e!='home_run')].copy(); q['r']=np.hypot(q.x,q.z); ok=q.man.between(3,6)&(q.pos==q.man)&q.tx.notna(); q['t']=np.hypot(q.tx+J(len(q)),q.ty+J(len(q))); g=(q.t-q.r)[ok].groupby(q.man[ok]).mean(); q['n']=np.where(ok,q.t,q.r+q.man.map(g).fillna(0)); say('\nchops: fit20.py\'s balls %d, mine %d'%(len(M),len(q)))
P=[10,50,90]; pc=lambda v:np.percentile(v,P); rn=np.random.default_rng(1)
def er(v,y): v=np.asarray(v); y=np.asarray(y); return np.maximum(np.std([pc(rn.choice(v,len(v))) for _ in range(60)],0),np.std([pc(v[y==u]) for u in sorted(set(y))],0,ddof=1)/3**.5)
c1=c2=N=0
for lo,hi in ((-50.5,-36),(-65.5,-50.5),(-99,-65.5)):
    for c,e in ((0,40),(40,50),(50,60),(60,70)):
        cut=lambda z:z[(z.la<=hi)&(z.la>lo)&(z.ev>=c)&(z.ev<e)]; z,f=cut(q),cut(M); o,n,s,b=pc(z.r),pc(z.n),er(z.r,z.y),er(z.n,z.y); x=(n-o)/s; c1+=(abs(x)>1).sum(); c2+=(abs(x)>2).sum(); N+=3
        say('  %g to %g, %d to %d mph: fit20 %s | old %s | new %s | %s errors'%(lo,hi,c,e,' '.join('%.0f'%u for u in pc(f.r)),' '.join('%.0f (%.1f)'%u for u in zip(o,s)),' '.join('%.0f (%.1f)'%u for u in zip(n,b)),' '.join('%+.1f'%u for u in x)))
say('  of %d numbers past one error %d, past two %d'%(N,c1,c2))
