# 7b2g4d (737): chosen AFTER parts 0 to 3 were seen.   python3 -I -B -W ignore after.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib737 import *
a,f,o=mlb(),fouls(),us(); G=a.game.nunique(); g=o.groupby('y').game.nunique().sum(); w=1/f[['la','ev']].notna().all(axis=1).mean(); bips(o,a)
print('a. 95 up a game: touched, in play | MLB (untracked fouls spread), ours')
for lo,hi,n in LG+((-99,99,'all'),):
    k=lambda q:(q.ev>=95)&(q.la>=lo)&(q.la<hi); m=k(a).sum()/G; u=(k(o)&o.fair).sum()/g; print('  %-9s MLB %.1f %.1f | ours %.1f %.1f | ours in play if MLB\'s share of them went foul %.1f'%(n,m+w*k(f).sum()/G,m,k(o).sum()/g,u,k(o).sum()/g*m/(m+w*k(f).sum()/G)))
d=them(); c=cuts(d); z=np.load(W+'/z737.npy'); N=json.load(open(W+'/out737.f32.names')); o=o[~o.high].reset_index(drop=True); b=band(o,c)
print('b. fair low, ours less MLB at the raw level, 95 up: deep (bands 2, 3), front (4, 5); then speed lost')
D=d[d.fair&(d.la<10)]; M=table(D.ev.values,D.lost.values,band(D,c),D.y.values)
for v in ('proof','F_bat_mlb','B_end','C_along_depth','D_across_depth','I_offcenter'):
    i=N.index(v); la=np.round(z[i][0]); k=(la<10)&o.fair.values&(np.abs(z[i][0])<90); t=table(z[i][1][k],np.clip(z[i][2][k],0,.7),b[k],o.y.values[k]); r=[t[j][0]-M[j][0] for j in range(6)]; l=[t[j][2]-M[j][2] for j in range(6)]; print('  %-15s %+.1f %+.1f | %+.3f %+.3f'%(v,(r[1]+r[2])/2,(r[3]+r[4])/2,(l[1]+l[2])/2,(l[3]+l[4])/2))
print('c. where along the bat (inches) ours is met, fair low, 10 50 90 by band:',' | '.join(T(np.percentile(o.spot[o.fair&(o.la<10)&(b==j)],[10,50,90]),'%.0f') for j in range(6)))
