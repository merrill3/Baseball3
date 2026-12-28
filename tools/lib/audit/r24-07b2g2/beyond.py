# 7b2g2 part 1: how far pitchers and hitters differ in misses beyond what the pitch does (speed, gap, place, movement, extension, count, hand): true spread of misses less the curve, points of 100, seasons of 60 swings up.
from g2 import *; import pickle; B,K=pickle.load(open('/root/w/g2-miss%s.pkl'%YY[0],'rb')); KN.update(K); S={'MLB':real(),'m9':played('m9'),'r1':played('r1')}
for D in S.values():
    D['told']=0.
    for t in range(8): i=(D.t==t).values; D.loc[i,'told']=100*says(D[i],B[t],t)
    D['x']=D.miss-D.told
def tr(x,w,c,least=60): g=x.groupby(['yr',w])[c].agg(['mean','var','size']); g=g[g['size']>=least]; return np.sqrt(max(0,g['mean'].var()-(g['var']/g['size']).mean())),g['mean'].std()/np.sqrt(2*len(g)),len(g)
for w in ('pitcher','batter'):
    print('\n%s: true spread, all of it / what the pitches say (the curve) / beyond the pitches (error)'%w)
    for t in range(8): print('  %s '%NT8[t]+' | '.join('%s %.1f / %.1f / %.1f (%.1f; %d)'%(n,tr(D[D.t==t],w,'miss')[0],D[D.t==t].groupby(['yr',w]).told.agg(['mean','size']).query('size>=60')['mean'].std(),*tr(D[D.t==t],w,'x')) for n,D in S.items()))
M=S['MLB']; M['us']=M.groupby(['yr','pitcher','t']).vz.transform('mean'); M['uh']=M.groupby(['yr','pitcher','t']).tow.transform(lambda v:v.mean()); 
print('\nmisses less the curve by how far a pitch drops past this pitcher\'s own usual for the type, in: under -4, -4 -2, -2 0, 0 2, 2 4, over 4')
for n in ('MLB','m9'):
    D=S[n]; D['dv']=D.vz-D.groupby(['yr','pitcher','t']).vz.transform('mean')
    for t in (0,3,5,6): x=D[D.t==t]; print('  %-4s %s %s'%(n,NT8[t],T(x.groupby(pd.cut(x.dv,[-99,-4,-2,0,2,4,99])).x.mean().values,'%+5.1f')))
