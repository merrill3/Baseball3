# Doubles and triples a team-game by kind: MLB's, MLB's hitters on balls like ours (15 nearest by speed, launch, direction), ours: is what is left our balls or our field? Denver, New Mexico and Montreal out (state.md 521).   SCR=.. python3 own25.py DIR,DIR
import sys; sys.path.insert(0,'tools/lib/audit/r24-04b25'); from read25 import *; from scipy.spatial import cKDTree
b=balls('balls'); G=2*b.game_pk.nunique(); o=seasons(sys.argv[1]); g=2*pd.concat([pd.read_csv(p,sep='\t',usecols=['game_pk','home_team']) for x in sys.argv[1].split(',') for p in glob.glob(x+'/pitches-*')]).query("home_team not in ('MTL','NM')").groupby('home_team').game_pk.nunique().sum()
g=2*len(set()) or g; o=o[(o.pull.abs()<=45)&o.la.notna()]; X=lambda d:np.c_[d.ev,d.la*1.2,d.pull*.5]; r=cKDTree(X(b)).query(X(o),k=15,workers=4)[1]; k=b.k.values
for j in(1,2,3,4): o['m%d'%j]=(k[r]==j).mean(1)
print('a team-game: doubles MLB, on our balls, ours | triples | balls MLB, ours')
R=lambda c,e:cut(c,e)
for l,m in R('la',[-90,0,10,15,20,25,30,40,60,91])+R('ev',[0,70,80,90,95,100,105,130])+R('pull',[-45,-30,-15,0,15,30,45.1])+[('all',lambda d:d.k>=0)]:
    p,q=b[m(b)],o[m(o)]; print('  %-16s %.3f %.3f %.3f | %.3f %.3f %.3f | %.2f %.2f'%(l,(p.k==2).sum()/G,q.m2.sum()/g,(q.k==2).sum()/g,(p.k==3).sum()/G,q.m3.sum()/g,(q.k==3).sum()/g,len(p)/G,len(q)/g))
h=lambda d:d[(d.ev>=95)&d.la.between(25,50)]; p,q=h(b),h(o); s=q[['m1','m2','m3']].sum(axis=1).sum()/(1-q.m4).sum(); print('hard flies that stay in: MLB %.4f, on our balls %.4f, ours %.4f'%(p.k[p.k<4].gt(0).mean(),s,q.k[q.k<4].gt(0).mean()))
p,q=[d[d.la>=35] for d in(p,q)]; print('  35 to 50 degrees: MLB %.4f, on our balls %.4f, ours %.4f'%(p.k[p.k<4].gt(0).mean(),q[['m1','m2','m3']].sum(axis=1).sum()/(1-q.m4).sum(),q.k[q.k<4].gt(0).mean()))
