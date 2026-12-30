# 7b2f20 (688), after the rows were seen: is the guard's drift the lever's; who and hits on MLB's own mix; 683's soft chops (under 85).   python3 -I -W ignore after20.py
import os,sys,io,contextlib; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); sys.argv=[sys.argv[0],'t3e','t5b','t5']
with contextlib.redirect_stdout(io.StringIO()): from read20 import *
X=dict(D); 
for a in ('t3e',):
    o=X[a]; f=o.la>-35.5
    for n,g in (('all',f),('under 50',f&(o.ev<50)),('50 to 70',f&(o.ev>=50)&(o.ev<70)),('steeper than -35',~f)): 
        p=g&(o.rim>o.vin)&(o.b1>0); need=2/7*(o.rim-o.vin); cut=p&(need>.05*1.33*o.down); print('%s %s: the skin faster than the ball at the first bounce on %.2f of 100; the limit binds on %.2f, taking %.1f ft/s (median)'%(a,n,100*p[g].mean(),100*cut[g].mean(),(need-.05*1.33*o.down)[cut].median()))
f=lambda d:d[(d.la>-35.5)&(d.man>0)]
def se(v): return np.mean([v]),0
for a,b in ((0,50),(50,70)):
    print('flat, feet had %d-%d, mean by season: '%(a,b)+' | '.join('%s %.1f (%.1f)'%(k,(q:=[f(d)[(f(d).ev>=a)&(f(d).ev<b)&(f(d).y==y)].r.mean() for y in sorted(d.y.unique())]) and np.mean(q),np.std(q,ddof=1)/np.sqrt(len(q))) for k,d in X.items()))
print('flat hits of 100 by season: '+' | '.join(k+' '+' '.join('%.2f'%(100*d.hit[(d.la>-35.5)&(d.y==y)].mean()) for y in sorted(d.y.unique())) for k,d in X.items()))
LB=[-65.5,-50.5,-35.5,-15]; cell=lambda d:np.digitize(d.la,LB)*10+np.digitize(d.ev,[30,40,45,50,55]); M=X['MLB']
for z in (50,60):
    m=M[(M.ev<z)&(M.man>0)]; w=cell(m).pipe(pd.Series) if 0 else pd.Series(cell(m)).value_counts(normalize=True)
    for k in ('t3e','t5b','t5'):
        d=X[k]; d=d[(d.ev<z)&(d.man>0)]; c=pd.Series(cell(d),index=d.index); g=c.value_counts(normalize=True); W=c.map(w).fillna(0)/c.map(g)
        print('under %d on MLB\'s mix, %-4s'%(z,k)+' '.join('%s %.1f (MLB %.1f)'%(MA[j],100*(W*(d.man==j)).sum()/W.sum(),100*(m.man==j).mean()) for j in (1,2,3,5))+' | h+e %.1f (%.1f)'%(100*(W*d.he).sum()/W.sum(),100*m.he.mean()))
for k,d in X.items(): print('chops under 85, of 1,000 low: %s '%k+' '.join('%s %.1f'%(MA[j],1000*(d.chop&(d.ev<85)&(d.man==j)).mean()) for j in range(1,7)))
for k,d in X.items(): print('steep (-51) under 70, h+e of 100 by speed %s '%k+' '.join('%.1f (n %d)'%(100*d.he[(d.la<=-50.5)&(d.s==j)&(d.ev<70)].mean(),((d.la<=-50.5)&(d.s==j)&(d.ev<70)).sum()) for j in range(4)))
