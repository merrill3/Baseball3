# 7b2f9 (651): do our men stand on MLB's average spots in the arm the level is read on? Mean and scatter of starts by side and first held or not; and the balls' speed in it.   python3 -I -W ignore spots.py
import sys; sys.path.insert(0,'.'); from lib651 import *
j=mlb(); j['st']=state(j.bases); A={a:ours(a)[0] for a in ('hbfw','tight')}
print('degrees from the middle, feet from home, scatter across and deep (ft; MLB\'s with the square\'s 4.3 out): MLB | today | with MLB\'s scatter   [each man over the balls he had, or was charged with (MLB); over every low ball (ours)]')
for p in (5,6,4,3):
    for s in 'RL':
        for t in (0,1):
            m=j[(j.pos==p)&(j.stand==s)&(j.st==t)]; f=lambda x,y:(lambda c,r:'%+6.1f %5.1f %4.1f %4.1f'%(c.mean(),r.mean(),*[v for v in ((r.mean()*np.radians(c-c.mean())).std(),r.std())]))(dg(x,y),np.hypot(x,y)); q=lambda a:(lambda z:f(z['x%d'%p],z['y%d'%p]))(A[a][(A[a].L==(s=='L'))&(state(A[a].bases)==t)]); print('  %s v %s %s n %5d  %s | %s | %s'%(PO[p],s,'held' if t else 'open',len(m),f(m.stx,m.sty),q('hbfw'),q('tight')))
