# 7b2g2a 5: scratch seasons 104 to 107: exit speed's fit (the gate's), squared up, homers of fair, misses, fouls, launch; each arm less MLB, and less g8 with its error (pairs of seeds).   python3 -W ignore seas.py [2026] ARM ..
from g3 import *; EB=np.r_[0,40:121:5]; M=real(); m=fair(M); sq=lambda x:100*(x.kp>=.8).mean(); SI_=[-2,-.85,-.28,.28,.85,2]; rows={}
def meas(D,x): 
    o={'exit fit':wrong(x.ev,m.ev,EB)}; o.update({'exit %d'%(100*q):x.ev.quantile(q) for q in (.1,.25,.5,.75,.9)}); o['95 up']=100*(x.ev>=95).mean(); o['hard flies']=100*((x.ev>=95)&x.la.between(20,40)).mean(); o['squared up']=sq(x)
    for a,b,l in zip(SI_,SI_[1:],('out off','outer third','middle third','inner third','in off')): o['sq '+l]=sq(x[x.ins.between(a,b)])
    for t in range(8): o['sq '+NT8[t]]=sq(x[x.t==t])
    o['bat on fair, middle']=x.bat.median()
    for t in range(8): o['miss '+NT8[t]]=100*(D[D.t==t].c==0).mean()
    T_=D[D.c>0]; o['fouls of touched']=100*(T_.c==1).mean(); o['fouls, in off']=100*(T_[T_.ins.between(.85,2)].c==1).mean(); o['fouls, inner third']=100*(T_[T_.ins.between(.28,.85)].c==1).mean()
    for a,b in ((-90,10),(10,25),(25,50),(50,90)): o['launch %d to %d'%(a,b)]=100*x.la.between(a,b).mean()
    return o
B=meas(M,m); A=[a for a in AR3[1:] if a!='2026']; Z={}
for a in A: Z[a]=pd.DataFrame({s:(lambda D:meas(D,fair(D)))(played(a,[s])) for s in range(104,108)}); D=played(a,range(104,108)); Z[a]['all']=pd.Series(meas(D,fair(D)))
print('%-20s %8s'%('','MLB')+''.join('%12s'%a for a in A)+''.join('   %s-g8 (error)'%a for a in A[1:]))
S4_=[104,105,106,107]
for r in B: print('%-20s %8.2f'%(r,B[r])+''.join('%12s'%('%.2f'%Z[a]['all'][r] if r=='exit fit' else '%+.2f'%(Z[a]['all'][r]-B[r])) for a in A)+''.join('   %+6.2f (%.2f)'%((lambda q:(q.mean(),q.std(ddof=1)/2))(Z[a].loc[r,S4_]-Z[A[0]].loc[r,S4_])) for a in A[1:]))
