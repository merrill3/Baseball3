# 7b2f48 (717): part 3, each group's mean of squared errors off MLB, today's game and t14 with their null copies; the spread from 35 splits of an arm's eight seasons; group G's read-only rows.   python3 -I -W ignore near48.py near | other
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib48 import *; from itertools import combinations
if sys.argv[1]=='near':
    M=T48('MLB'); A={a:T48(a) for a in ('none','nonen','t14','t14n')}; g=M['g']; GS='ABCDEF'
    def num(yv,sm): a=yv.mean(1); e=np.maximum(sm,yv.std(1,ddof=1)/np.sqrt(yv.shape[1])); z=(a-M['lv'])/np.hypot(e,M['er']); return np.array([(z[g==G]**2).mean() for G in GS])
    off=lambda t:(t['lv']-M['lv'])/np.hypot(t['er'],M['er']); V={a:np.array([(off(t)[g==G]**2).mean() for G in GS]) for a,t in A.items()}; S={}
    for a,b in (('none','nonen'),('t14','t14n')):
        y=np.c_[A[a]['yv'],A[b]['yv']]; sm=(A[a]['sm']+A[b]['sm'])/2; d=[num(y[:,list(c)],sm)-num(y[:,[i for i in range(8) if i not in c]],sm) for c in combinations(range(8),4) if 0 in c]; S[a]=np.sqrt((np.array(d)**2).mean(0))
    print('group | today, its null copy, spread of a difference | t14, its null copy, spread | today less t14, in spreads of the larger')
    for i,G in enumerate(GS): print('%s | %.1f %.1f (%.1f) | %.1f %.1f (%.1f) | %+.1f, %.1f'%(G,V['none'][i],V['nonen'][i],S['none'][i],V['t14'][i],V['t14n'][i],S['t14'][i],V['none'][i]-V['t14'][i],(V['none'][i]-V['t14'][i])/max(S['none'][i],S['t14'][i])))
    z0,z1=off(A['none']),off(A['t14']); w=[i for i in range(len(g)) if abs(z1[i])>abs(z0[i]) and abs(z1[i])>2]; print('rows past two in t14 and further off than today:','; '.join('%s %s %+.1f for %+.1f'%(g[i],M['n'][i],z1[i],z0[i]) for i in w))
    print('rows nearer in t14:',' '.join('%s %d of %d'%(G,(abs(z1)<abs(z0))[g==G].sum(),(g==G).sum()) for G in GS))
else:
    m=M48(); O={a:O48(a) for a in ('none','t14')}; print('double plays of 100 had, catches out of both, under two outs, read only: MLB | today | t14')
    for t,b in (('first and second',3),('first and third',5),('full',7)):
        for p,n in MP:
            f=lambda d:d[(d.bases==b)&(d.outs<2)&(d.end==p)&~d.air.astype(bool)]; r=[(lambda x:pc(x,lambda q:q.turn))(f(d)) for d in (m,O['none'],O['t14'])]; print('%-17s %-8s'%(t,n),' | '.join('%.1f (%.1f)'%(v[0],v[1]) for v in r),'*' if abs(r[2][0]-r[0][0])>2*np.hypot(r[2][1],r[0][1]) else '')
    for a in O: b=[[float(v) for v in open(W+'s31/%s-%d.f32.b'%(a,s)).read().split()] for s in SE]; print(a,'runs a team-game %.3f (%s)'%(sum(v[2] for v in b)/sum(v[0] for v in b)/2,' '.join('%.2f'%(v[2]/v[0]/2) for v in b)))
