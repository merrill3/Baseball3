# 7b2g2 parts 3 to 5: the bat's direction by height (pair and kind held), and a tired pitcher.   python3 -W ignore height.py [2026]
from g2 import *; M=real(); E=pd.read_pickle('/root/w/g2-bench%s.pkl'%YY[0]); A={'MLB':M[M.bat>=50],'bench':E[E.bat>=50],'m9':played('m9'),'r1':played('r1')}; ed=[.8,1.5,1.9,2.3,2.7,3.1,3.6,4.2]
for lab,ts in (('four-seam, sinker',(0,1)),('cutter',(2,)),('slider, sweeper, curve',(3,4,5)),('change, splitter',(6,7))):
    for nm,ok in (('touched',lambda D:D.c>0),('fair and low',lambda D:(D.c==2)&(D.la<10))):
        print('\n%s, %s: direction by height %s, less MLB (each type and pair weighed as MLB has them)'%(lab,nm,ed)); r={}
        for n,D in A.items():
            x=D[ok(D)&D.t.isin(ts)&D.ad.notna()]; m=A['MLB']; m=m[ok(m)&m.t.isin(ts)&m.ad.notna()]; o=[]
            for a,b in zip(ed,ed[1:]):
                w=m[m.z.between(a,b)].groupby(['t','pr']).size(); g=x[x.z.between(a,b)].groupby(['t','pr']).ad.median(); w=w[w>=60].reindex(g.index).fillna(0); o.append((w*g).sum()/w.sum() if w.sum()>0 else np.nan)
            r[n]=np.array(o); print('  %-6s %s'%(n,T(r[n]-(0 if n=='MLB' else r['MLB']),'%+6.1f')))
print('\n## a tired pitcher: the usual fastball doesn\'t tire, his pitch does. Fastballs by mph under his usual, slow pitches by how far today\'s fastball is under his usual')
D=pd.read_pickle('/root/w/g2-in.pkl'); D['down']=D.usual-D.ff; print('  ours: down (usual less today\'s four-seamer) by fade 0 .5 1 2 4: %s'%T(D.groupby(pd.cut(D.fade,[-.01,0,.5,1,2,9])).down.mean().values,'%.2f'),'shares',T(D.fade.groupby(pd.cut(D.fade,[-.01,0,.5,1,2,9])).size().values/len(D)*100,'%.0f'))
print('  ours, ms: slow pitches (t 3 up) at the same gap to the usual, by down: ',T(D[D.t>=3].groupby(pd.cut(D.down,[-9,-1,0,1,2,9])).tm.median().values,'%+.1f'),' n ',D[D.t>=3].groupby(pd.cut(D.down,[-9,-1,0,1,2,9])).size().values)
f_=M[M.t==0]; f_=f_.assign(e=f_.v-f_.groupby(['pitcher','yr']).v.transform('mean')); g_=f_.groupby(['game_pk','pitcher']).e.agg(['sum','size'])
m=M[(M.c>0)&(M.bat>=50)&(M.nfb>=50)].join(g_,on=['game_pk','pitcher']); own=(m.t==0)*(m.v-m.groupby(['pitcher','yr']).v.transform('mean')); m=m[m['size']>=6].copy()
m['tdn']=-m['sum']/m['size']   # mph today's four-seamers (those swung at) are under his season's
for lab,q in (('slow pitches',m[m.t>=3]),):
    q=q[q.tdn.abs()<4].copy(); ty=pd.get_dummies(q.t*4+q.pr).values.astype(float); X=np.c_[ty,q.v-88,q.fb-94,q.tdn,q.ins,q.z-2.4,q.vz/5,q.tow/10,q.strikes==2,q.balls].astype(float); g=pd.factorize(q.pitcher)[0]; XI=np.linalg.pinv(X.T@X); b=XI@(X.T@q.front.values); j=ty.shape[1]; e=q.front.values-X@b; S_=pd.DataFrame(X*e[:,None]).groupby(g).sum().values; V=XI@(S_.T@S_)@XI
    print('  MLB %s touched, inches in front: a mph faster pitch %+.3f (%.3f); a mph harder usual fastball %+.3f (%.3f); a mph today\'s four-seamers are under his usual %+.3f (%.3f); sd of that %.2f mph; n %d'%(lab,b[j],V[j,j]**.5,b[j+1],V[j+1,j+1]**.5,b[j+2],V[j+2,j+2]**.5,q.tdn.std(),len(q)))
    print('  if hitters time today\'s fastball the last is minus the second; if his usual, zero')
