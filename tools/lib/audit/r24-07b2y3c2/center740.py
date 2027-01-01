# 7b2y3c2 (740): why center still drops too many with y5. Diagnosis after the rows were seen; nothing is built from it. MLB's outfielders one by one: the word's rate on MLB's own mix of chances beside what they dropped, and the mixes.   python3 -I -W ignore center740.py > out/center740.txt   (after read740.py)
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode=True; sys.path.insert(0,H+'/../r24-07b2y3c')
from shares736 import *
H=os.path.dirname(os.path.abspath(__file__)); D=json.load(open(H+'/arms/y5.json'))['ERR.drop']; lev=lambda g,b:D['out'][g]*D['outBall']['popup' if b=='pop' else b][g]
def mix(x): return ' '.join('%s%s %.3f'%(b,'+' if g else '-',((x.g==g)&x.ball.eq(b)).mean()) for g in (0,1) for b in AIR)
M=mlb(); M,c=side(M); j=tracked(M); cf=c[~c.foul]; x=j[~j.foul&j.pos.ge(7)&j.ft.notna()].copy(); x['g']=(x.ft>=80)*1; x['e']=[lev(g,b) for g,b in zip(x.g,x.ball)]; x['w']=np.where(x.D,x.ball.map({b:W(cf[cf.ball.eq(b)],x[x.ball.eq(b)],[7,8,9]) for b in AIR}),1.)
O=[]
for a in ('y5','y5n'): o=pd.read_pickle('/root/w/o736-%s.pkl'%a); o=o[o.k0.eq('a')&(o.foul==0)&(o.fair==1)&o.ball.isin(AIR)&o.pos.ge(7)].copy(); o['ft']=np.hypot(*(np.array(o.p.tolist(),float)-np.array(o.st.tolist(),float)).T); O.append(o)
o=pd.concat(O); o['g']=(o.ft>=80)*1; o['D']=o.what.eq('drop'); o['e']=[lev(g,b) for g,b in zip(o.g,o.ball)]
print('- run under 80 ft, + 80 or more; shares of fair chances')
for p in (7,8,9):
    a=x[x.pos.eq(p)]; b=o[o.pos.eq(p)]; f=cf[cf.pos.eq(p)]; n=f.D.sum(); print('%s MLB dropped %.2f (%.2f) of 1,000, %d drops; the word on MLB\'s mix %.2f; the word on ours %.2f; ours dropped %.2f'%(PN[p],1000*f.D.mean(),1000*n**.5/len(f),n,1000*a.e.mean(),1000*b.e.mean(),1000*b.D.mean())); print('   MLB  %s'%mix(a)); print('   ours %s'%mix(b))
    for g in (0,1): u=a[a.g.eq(g)]; k=u.w[u.D].sum(); print('   MLB %s: %.2f (%.2f) [%s] of 1,000, %d drops; the word there %.2f'%(('under 80','80 or more')[g],1000*k/u.w.sum(),1000*k/u.w.sum()/max(u.D.sum(),1)**.5,' '.join('%.1f'%(1000*z.w[z.D].sum()/z.w.sum()) for _,z in u.groupby('y')),u.D.sum(),1000*u.e.mean()))
