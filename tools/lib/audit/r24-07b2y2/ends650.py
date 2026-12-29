# 7b2y2: what follows an error on a grounder, MLB's shares by kind and thrower, forced or not; the throws to third and home counted with tags; an infield hit's wild throw.   python3 -I -W ignore ends650.py > out/ends650.txt     (after fit650.py; adds to fit.json)
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2y')
from lib645 import *
g=pd.read_pickle('/root/w/g.pkl'); OUT=json.load(open('/root/w/r650/fit.json')); x=g[g.k.eq('first')].copy(); x['occ']=x.occ.astype(int); A={}
def sh(d,i,forced=None):
    d=d[(d.occ&(1<<(i-1)))>0]
    if forced is not None and i>1: f=(d.occ&((1<<(i-1))-1))==(1<<(i-1))-1; d=d[f==forced]
    r=d['r%d'%i].astype(float).fillna(i)-i; r=r[r>=0]; return [round(float((r==k).mean()),3) if len(r) else 0 for k in range(0,5-i)],len(r)
KI=[('F',x.E.eq('F')),('T1 P',x.E.eq('T')&x.b1.eq(1)&(x.by==1)),('T1',x.E.eq('T')&x.b1.eq(1)&(x.by!=1)),('T2',x.E.eq('T')&x.b1.gt(1)),('C1',x.E.eq('C')&x.b1.eq(1)),('C2',x.E.eq('C')&x.b1.gt(1))]
print('of 100: bases moved (stays, one, two, ..); [plays]')
for n,m in KI:
    d=x[m]; b=[round(float((d.bt==i).mean()),3) for i in (1,2,3)]; A[n]={'bat':b,'on1':sh(d,1)[0]}; print('%-5s batter %s [%d]; man on first %s [%d]'%(n,b,len(d),*sh(d,1)))
    for i in (2,3):
        for f in (True,False): s,c=sh(d,i,f); A[n]['on%d%s'%(i,'f' if f else '')]=s if c>=20 else None; A[n]['on%dall'%i]=(lambda q:q[0] if q[1]>=20 else None)(sh(d,i)); print('        on %d, %s: %s [%d]'%(i,'forced' if f else 'free',s,c))
for p in (2,3,4,5,6): d=x[x.E.eq('T')&x.b1.eq(1)&(x.by==p)]; A['T1 bat '+PN[p]]=[round(float((d.bt==i).mean()),3) for i in (1,2,3)]; print('  batter on a throw to first by %s: %s [%d]'%(PN[p],A['T1 bat '+PN[p]],len(d)))
print('\ndo they move together? the man on first took two or more, and the batter took second (of 100): together, and as it would be if apart, and if one draw ruled both')
for n,m in KI[:1]+[('T to first',x.E.eq('T')&x.b1.eq(1)),('T to second',x.E.eq('T')&x.b1.gt(1))]:
    d=x[m&((x.occ&1)>0)&((x.occ&2)==0)]; a=(d.r1.astype(float)>=3); b=d.bt>1; print('  %-12s [%d] one %.1f other %.1f together %.1f  apart %.1f  one draw %.1f'%(n,len(d),100*a.mean(),100*b.mean(),100*(a&b).mean(),100*a.mean()*b.mean(),100*min(a.mean(),b.mean())))
    e=x[m&((x.occ&2)>0)]; a=e.r2.astype(float)>=4; b=e.bt>1; print('      man on second home, batter to second: %.1f %.1f together %.1f apart %.1f one draw %.1f'%(100*a.mean(),100*b.mean(),100*(a&b).mean(),100*a.mean()*b.mean(),100*min(a.mean(),b.mean())))
# --- throws to third and home, tags and forces alike: the runner put out there first, by a throw
s=g.ev.str.replace(r'[!?#]','',regex=True); print('\nthrows to third and home of 1,000: the first out made there by a throw (force or tag), or lost')
for ba,rg in ((3,r'^FC.*[.;]2X3\((\d)\d+\)|^(\d)\d+\(2\)'),(4,r'^FC.*[.;]3XH\((\d)\d+\)|^(\d)\d+\(3\)')):
    o=s.str.contains(rg)&~g.k.eq('first'); w=g.k.eq('first')&g.b1.eq(ba); t=w&g.E.eq('T'); c=w&g.E.eq('C'); n=(o|t|c).sum(); print('  to %d: outs %d, wild %d, catch missed %d: wild %.1f, missed %.1f; by year wild %s; by who %s'%(ba,o.sum(),t.sum(),c.sum(),1000*t.sum()/n,1000*c.sum()/n,' '.join('%.0f'%(1000*t[g.y==y].sum()/(o|t|c)[g.y==y].sum()) for y in (2024,2025,2026)),{PN[p]:(int(t[g.pos==p].sum()),int((o|t|c)[g.pos==p].sum())) for p in range(1,7)})); OUT['to%d'%ba]=[t.sum()/n,c.sum()/n]
# --- an infield hit on the ground with a throw away
h=g[g.k.eq('hit')&g.E.eq('T')&(g.by==g.pos)&g.events.eq('single')]; h=h.assign(occ=h.occ.astype(int)); n=g.hit.astype(bool)&g.events.isin(['single','double','triple']); print('\ninfield hits on the ground %d, a throw by who had it away %d (%.1f of 1,000); the batter at 1 2 3 after: nobody on %s [%d], somebody on %s [%d]'%(n.sum(),(g.k.eq('hit')&g.E.eq('T')&(g.by==g.pos)).sum(),1000*(g.k.eq('hit')&g.E.eq('T')&(g.by==g.pos)).sum()/n.sum(),[round(100*(h[h.occ==0].bt==i).mean()) for i in (1,2,3)],(h.occ==0).sum(),[round(100*(h[h.occ>0].bt==i).mean()) for i in (1,2,3)],(h.occ>0).sum()))
print('  man on first after (stays, one, two, three): %s [%d]; what he does on an infield hit without an error: %s'%(*sh(h,1),sh(g[n&g.k.isna()].assign(occ=lambda d:d.occ.astype(int)),1)[0]))
OUT['after']=A; json.dump(OUT,open('/root/w/r650/fit.json','w'))
