# 7b2r5p step 1b: why does the reader expect twice our outs? On the game's own seconds first.   python3 -W ignore outs.py
from zero import *
N=O[(O.steal==0)&(O.outs<3)].copy(); N['two']=N.outs==2
for n,q in (('u2',N[~N.two]),('two out',N[N.two])):
    t=q[q.tried==1]; m=t['true'].values; pr=lambda U:((1/(1+np.exp(np.clip((m[:,None]+U*G2[None])/.07,-60,60))))@W2)
    print(n,len(t),'tries, outs %.1f'%(100*t.out.mean()),'| expected on the game\'s seconds with luck 0 %.1f, .34 %.1f'%(100*pr(0).mean(),100*pr(.34).mean()))
    for a,b in ((-9,-.4),(-.4,-.2),(-.2,0),(0,.2),(.2,.4),(.4,.8),(.8,9)): k=(m>=a)&(m<b); print('   %+.1f to %+.1f: %4d tries, out %5.1f, expected .34 %5.1f'%(a,b,k.sum(),100*t.out.values[k].mean() if k.any() else 0,100*pr(.34)[k].mean() if k.any() else 0))
