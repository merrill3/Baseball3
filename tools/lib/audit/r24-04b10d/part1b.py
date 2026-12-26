# 4b10d part 1, second half: how far out front the ball is met (inches) by strikes beside the direction; the lean by thirds of hitters (chase, misses); the pooled lean by count.   part1b.py   (reads part1.py's pickle; chase from RULED)
import sys; from swings import *
D=pd.read_pickle('/root/w/mlbsw.pkl'); s,g=D.s.values,D.g.values; k=D.b.values*3+s
def shift(d,col):
    r=[]
    for i in range(3):
        q=d[d.g==i]; w=weights(q,q.s.values,q.s.values==2); m=[np.average(q[col].values[j],weights=w[j]) for a in range(3) for j in [(q.s.values==a)&(w>0)]]; r.append('%s %+.2f %+.2f'%(GN[i],m[1]-m[0],m[2]-m[0]))
    return ' | '.join(r)
print('same places, one strike and two less none. Direction, degrees:',shift(D,'ad')); q=D[D.iy.notna()]; print('  inches out front where bat and ball meet or pass:',shift(q,'iy'),'| contact only:',shift(q[~q.miss],'iy'))
print('  by type, direction:',' '.join('%s %+.1f %+.1f;'%(T[t],*[np.average(u.ad.values[u.s==a],weights=w[u.s==a])-np.average(u.ad.values[u.s==0],weights=w[u.s==0]) for a in (1,2)]) for t in range(8) for u in [D[D.t==t].reset_index(drop=True)] for w in [weights(u,u.s.values,u.s.values==2)]))
# pooled by count: every type's two-strike places, equal shares by type mix
w=weights(D,k,s==2); a=np.array([np.average(D.ad.values[k==j],weights=w[k==j]) for j in range(12)]); n=np.bincount(k,minlength=12); a-=(a*n).sum()/n.sum(); print('pooled lean by count, degrees from the average swing:',' '.join('%d-%d %+.1f'%(j//3,j%3,a[j]) for j in range(12)))
# hitters: chase rate on the other half of the games
import pandas as pd
def ch(p): d=pd.read_csv(p,sep='\t',usecols=['game_pk','batter','swing','plate_x','plate_z']); d=d[((d.plate_x.abs()>.83)|(d.plate_z<1.6)|(d.plate_z>3.5))&d.plate_x.notna()]; d['h']=d.game_pk%2; return d.groupby(['batter','h']).swing.agg(['sum','size'])
if __name__=='__main__':
    with Pool(4) as P: c=pd.concat(P.map(ch,sorted(glob.glob(sys.argv[1]+'/pitches-*')))).groupby(level=[0,1]).sum()
    D['h']=(D.game%2).astype(int); m=D.groupby(['bat','h']).miss.agg(['sum','size']); D['o']=1-D.h
    for nm,x in (('chases',c),('misses',m)):
        r=(x['sum']/x['size'])[x['size']>=300]; r=(r-r.groupby(level=1).transform('mean')); j=pd.MultiIndex.from_arrays([D.bat.astype(int),D.o]); r.index=pd.MultiIndex.from_tuples([(int(p),int(q)) for p,q in r.index]); v=r.reindex(j).values; e=np.nanquantile(v,[0,1/3,2/3,1]); print('thirds of hitters by',nm,'(fewest first), one and two strikes less none:'); [print('   ',shift(D[(v>=l)&(v<=u)],'ad'),'| misses',shift(D[(v>=l)&(v<=u)].assign(miss=lambda z:100.*z.miss),'miss')) for l,u in zip(e,e[1:])]
