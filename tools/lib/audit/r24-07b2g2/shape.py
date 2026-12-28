# 7b2g2 part 1: the shape of misses. MLB | m9 on MLB's pitches (bench) | m9's seasons less MLB's hitters on those same pitches (kinds.py's curve), by gap, height, side, count, speed, rise; the spread between hitters and pitchers by type.   python3 -W ignore shape.py [2026]
from g2 import *; import pickle; M=real(); E=pd.read_pickle('/root/w/g2-bench%s.pkl'%YY[0]); B,K=pickle.load(open('/root/w/g2-miss%s.pkl'%YY[0],'rb')); KN.update(K); S={a:played(a) for a in ('m9','r1')}
E['sl']=E.k>=3
for D in (M,E,*S.values()):
    D['told']=0.
    for t in range(8): i=(D.t==t).values; D.loc[i,'told']=100*says(D[i],B[t],t)
    D['cl']=D.t.map({0:'four-seam',1:'sinker',2:'cutter',3:'slider',4:'sweeper',5:'curve',6:'change',7:'splitter'})
def by(n,col,edges,sel,lab=''):
    print('\n%s%s, by %s %s'%(n,lab,col,edges)); print('   MLB missed             '+T([M[sel(M)&M[col].between(a,b,inclusive='left')].miss.mean() for a,b in zip(edges,edges[1:])],'%6.1f')); 
    for m,D in (('bench m9 less MLB',E),('m9 seasons less curve',S['m9']),('r1 seasons less curve',S['r1'])):
        o=[]
        for a,b in zip(edges,edges[1:]): x=D[sel(D)&D[col].between(a,b,inclusive='left')]; o.append((x.miss-x.told).mean() if len(x)>300 else np.nan)
        print('   %-22s '%m+T(o,'%+6.1f'))
    print('   share of swings, %s: %s | MLB %s'%('m9',T([100*(S['m9'][sel(S['m9'])][col].between(a,b,inclusive='left')).mean() for a,b in zip(edges,edges[1:])],'%5.1f'),T([100*(M[sel(M)][col].between(a,b,inclusive='left')).mean() for a,b in zip(edges,edges[1:])],'%5.1f')))
f=lambda t:(lambda D:D.t==t)
for t in (0,): by(NT8[t],'v',[88,91,93,95,97,99,104],f(t)); by(NT8[t],'vz',[5,10,13,15,17,19,24],f(t)); by(NT8[t],'gap',[-4,-1.5,-.5,.5,1.5,4],f(t)); by(NT8[t],'tow',[-20,-12,-6,0,6,12,20],f(t))
for t in (0,3,5,6): by(NT8[t],'z',[.5,1.2,1.8,2.4,3.,3.6,4.4],f(t)); by(NT8[t],'ins',[-1.6,-.9,-.4,0,.4,.9,1.6],f(t))
for t in (3,5,6,7): by(NT8[t],'gap',[2,5,7,9,11,13,16,21],f(t))
by('change','tow',[-22,-17,-13,-8,8,13,17,22],f(6)); by('change','vz',[-6,-1,2,5,8,12,17],f(6))
for t in (0,3,6): 
    for D in (M,E,*S.values()): D['cnt']=D.strikes*4+D.balls
    by(NT8[t],'cnt',list(range(0,13)),f(t),' (0-0 1-0 2-0 3-0 0-1 .. 3-2)')
print('\n## all kinds by the gap under his usual fastball'); by('all','gap',GB,lambda D:D.t>=0)
def tr(x,least): g=x.groupby(['yr','who']).miss.agg(['mean','var','size']); g=g[g['size']>=least]; return np.sqrt(max(0,g['mean'].var()-(g['var']/g['size']).mean())),len(g)
def q3(x,least): g=x.groupby(['yr','who']).agg(m=('miss','mean'),v=('miss','var'),n=('miss','size'),t=('told','mean')); g=g[g.n>=least]; tv=max(0,g.m.var()-(g.v/g.n).mean()); s=np.sqrt(tv/g.m.var()) if tv else 0; return g.m.mean()+s*(g.m-g.m.mean()).quantile([.1,.5,.9]).values
for w in ('batter','pitcher'):
    print('\n## true spread between %ss in misses of 100, by type (seasons of 60 swings up); and at the 10th, middle, 90th with luck taken out'%w)
    for t in range(8):
        r=[]
        for D in (M,S['m9'],S['r1']): D['who']=D[w]; x=D[D.t==t]; r.append((*tr(x,60),T(q3(x,60),'%.1f')))
        print('  %s MLB %.1f (%d) %s | m9 %.1f (%d) %s | r1 %.1f %s'%(NT8[t],*r[0],*r[1],r[2][0],r[2][2]))
