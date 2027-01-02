import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/turn'); from steps import *
m=mlb(); o=ours()
def both(nm,M,U,kinds=True):
    print('==',nm,'| kept MLB %d ours %d'%(len(M),len(U)))
    show('MLB all',M,True,False); show('ours all',U,False,False)
    if kinds:
        for k,kn in enumerate(('fast','break','off')): show('MLB '+kn,M[M.kind==k],True,False); show('ours '+kn,U[U.kind==k],False,False)
# floors
for fl in (0,40,50,60):
    both('floor %d, within 10'%fl,prep(m,floor=fl),prep(o,floor=fl))
# no 10-mph limit, floor 0: steps clipped; what lies under -10
M0=prep(m,floor=0,lim=999); U0=prep(o,floor=0,lim=999)
for n,q in (('MLB',M0),('ours',U0)):
    lo=q[q.d<-10]; hi=q[q.d>10]; print(n,'floor 0 no limit: share of swings under -10: %.2f (miss/foul/fair of them %s) ; over +10: %.2f (%s) ; within-unit SD %.2f'%(100*len(lo)/len(q),fmt(100*np.bincount(lo.res,minlength=3)/max(len(lo),1)),100*len(hi)/len(q),fmt(100*np.bincount(hi.res,minlength=3)/max(len(hi),1)),q.d.std()))
# swing length cuts (MLB only; ours has no swing length): 
for nm,f in (('sl>=5.5',lambda q:q.sl>=5.5),('sl>=6.0',lambda q:q.sl>=6.0),('sl 6.0-8.5',lambda q:(q.sl>=6)&(q.sl<=8.5)),('sl within 1 ft of unit-kind mean',None)):
    if f is None:
        g=m[m.bs>=50].groupby(['unit','kind']).sl.transform('mean'); x=m[m.bs>=50]; x=x[(x.sl-g).abs()<=1]
    else: x=m[f(m)]
    M=prep(x); print('== MLB only,',nm,'kept',len(M)); show('MLB all',M,True,False)
    for k,kn in enumerate(('fast','break','off')): show('MLB '+kn,M[M.kind==k],True,False)
# tips as fouls, blocked out
M=prep(m.assign(res=np.where(m.tip,1,m.res))); print('== tips as fouls'); show('MLB all',M,True,False); [show('MLB '+kn,M[M.kind==k],True,False) for k,kn in enumerate(('fast','break','off'))]
M=prep(m[~m.blocked]); print('== blocked out'); show('MLB all',M,True,False)
# by year
for y in (2024,2025,2026): M=prep(m[m.y==y]); show('MLB %d'%y,M,True,False)
