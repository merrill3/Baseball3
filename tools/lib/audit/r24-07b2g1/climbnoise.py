# (one hitter, one kind of pitch, one side: his stance is taken out, for the place in front counts from his body)
# 7b2g1 part 1.4: the error in Savant's readings, by a witness: among one hitter's balls, his usual (free of error), the part of this swing the other readings see too, and the part only this reading has. On ours, which carry no error, every part must count alike: that is the control.   python3 -W ignore climbnoise.py "ARM" "SEEDS"
from lib46 import *
def lin(Y,A): A=np.c_[np.ones(len(A)),A]; b=np.linalg.lstsq(A,Y,rcond=None)[0]; return b[1:],np.sqrt(np.diag(np.linalg.inv(A.T@A))*(Y-A@b).var())[1:]
F={'MLB 2024-25':real(),'MLB 2026':real((2026,))}
for a in sys.argv[1].split(): F[a]=ours(a,sys.argv[2]); F[a]=F[a][F[a].fair]; F[a]['ad']=F[a].ad+0.
for n,m in F.items():
    m=m[m.p.notna()&m.bat_speed.notna()&(m.p.abs()<47)].copy(); N=m.groupby(['batter','y']).ad.transform('size'); m=m[N>=150]; m=m[m.groupby(['batter','y','R','k']).ad.transform('size')>=15]; m['L']=~m.R*1.; g=m.groupby(['batter','y','R','k'])
    for c in ('aa','ad','front','ins','z','release_speed','la','p'): N=g[c].transform('size'); m[c+'0']=(g[c].transform('sum')-m[c])/(N-1); m[c+'1']=m[c]-m[c+'0']
    for c in ('aa','ad'): X=np.c_[np.ones(len(m)),m.front1,m.z1,m.ins1,m.release_speed1]; b=np.linalg.lstsq(X,m[c+'1'],rcond=None)[0]; m[c+'S']=X@b; m[c+'R']=m[c+'1']-m[c+'S']
    m['lost']=1-m.ev/(1.23*m.bat_speed+.2116*m.release_speed); f=lambda b,s:'his usual %.2f, seen %.2f, its own %.2f (errors %.2f %.2f %.2f)'%(*b[:3],*s[:3])
    print('%s: the climb swing to swing %.2f, seen %.2f, its own %.2f | direction %.2f, seen %.2f, its own %.2f'%(n,m.aa1.std(),m.aaS.std(),m.aaR.std(),m.ad1.std(),m.adS.std(),m.adR.std()))
    for lim in (.03,.06): q=m[m.lost<lim]; b,s=lin(q.la.values,q[['aa0','aaS','aaR','release_speed','z','ins','L']].values); print('   launch of square balls (lost under %.2f, %d) for a degree of climb: %s | its own against the rest %.2f'%(lim,len(q),f(b,s),b[2]/b[0]))
    q=m[(m.lost<.06)&m.la.between(-5,35)]; b,s=lin(q.p.values,q[['ad0','adS','adR','ins','aa','la','L']].values); print('   direction of square balls (%d) for a degree of the bat\'s: %s | its own against the rest %.2f'%(len(q),f(b,s),b[2]/b[0]))
    h='hit_distance_sc' in m
    q=m[(m.lost<.06)&(m.ev>=95)]
    for lo,hi in ((-5,5),(5,12),(12,20)): e=q[(q.aa>=lo)&(q.aa<hi)]; print('      balls 95 up lost under .06 with the bat read climbing %d to %d: their launch 10 50 90 %s'%(lo,hi,T(e.la.quantile([.1,.5,.9]))))
