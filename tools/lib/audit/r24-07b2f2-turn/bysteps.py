# 7b2f2: seconds by the angle, in our own clock with NO rule for the pick-up at all (0 s for everyone): what it lacks for our runners to go as often as Savant's estimate says (the way to the ball, and the level), as often as MLB's do, and the difference (what the angle does that the distances don't tell). Every play, not only those in doubt; each its own weight.   python3 -W ignore bysteps.py [15,105,least,most]
from lib48 import *
S=eval('('+sys.argv[1]+')') if len(sys.argv)>1 else (15,105,0,0); E=[0,20,40,60,80,100,120,181]; print('spec',S)
for k,parts in (('b2',(('low',lambda d:d.low==1),('14 up',lambda d:d.low==0),('low, inside 32',lambda d:(d.low==1)&(d.p.abs()<32)),('low, lines',lambda d:(d.low==1)&(d.p.abs()>=38)))),('s13',(('low',lambda d:d.low==1),)),('s2h',(('low',lambda d:d.low==1),))):
    D=side('sixd',k,lambda d:d); D=D[np.isfinite(clock(D,k,S))]
    for n,f in parts:
        d=D[f(D)]; print('\n%s, %s: degrees | to Savant\'s estimate (ours now > Savant) | to what MLB did | the rest | plays'%(KN[k],n)); 
        for u,v in list(zip(E,E[1:]))+[(0,181)]:
            q=d[(d.A>=u)&(d.A<v)]; m=clock(q,k,S); a=late(q,k,m,q.pp.values); b=late(q,k,m,q.tr.values); print('  %3d-%-3d %s | %s | %+5.2f'%(u,v,cellL(a),cellL(b),b[0]-a[0]))
