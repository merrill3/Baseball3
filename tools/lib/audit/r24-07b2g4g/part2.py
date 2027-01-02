# 7b2g4g (752) part 2: missed, foul, fair by bat speed over the hitter's own mean.   python3 -I -B -W ignore part2.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib752 import *
m,o=both(); S={}
for base in ('all','touched'):
    M,U=prep(m,base),prep(o,base); S[base]=(M,U); print('\n== own mean over %s swings. kept: MLB %d, ours %d'%(base,len(M),len(U))); row('step',STEP,'%+5d')
    for n,q in (('MLB',M),('ours',U)):
        row(n+' share of swings',[100*(q.k==s).mean() for s in STEP])
        for j in range(3): t=steps(100.*(q.res==j).values,q); row('%s %s'%(n,RES[j]),t[:,0]); row('   error',t[:,1])
        f=q[q.res>0].reset_index(drop=True); t=steps(100.*(f.res==1).values,f); row(n+' foul of touched',t[:,0])
        print('   from the mean to +6, points (error):',' | '.join('%s %+.1f (%.1f)'%(RES[j],*rise(100.*(q.res==j).values,q)) for j in range(3)),' || from -6 to the mean:',' | '.join('%s %+.1f (%.1f)'%(RES[j],*rise(100.*(q.res==j).values,q,-6,0)) for j in range(3)))
M,U=S['all']; T1=M.assign(res=np.where(M.tip,1,M.res)); t=steps(100.*(T1.res==0).values,T1); print('\nfoul tips as fouls'); row('MLB missed',t[:,0]); print('   rise to +6 %+.1f (%.1f)'%rise(100.*(T1.res==0).values,T1))
k=np.where(m.tip,3,m.res); full=pd.Series(k).groupby([m.y.values,k]).size(); k2=np.where(M.tip,3,M.res); kept=pd.Series(k2).groupby([M.y.values,k2]).size(); w=(full/kept).reindex(pd.MultiIndex.from_arrays([M.y.values,k2])).values; w=w/w.mean(); print('each kind weighted back to its full count (untracked swings like the tracked of their kind)')
for j in range(3): row('MLB '+RES[j],steps(100.*(M.res==j).values,M,w)[:,0])
print('\n== held: inside kind, speed class, side, height, two strikes'); row('step',STEP,'%+5d')
for n,q in (('MLB',M),('ours',U)):
    for j in range(3): b,r=held(100.*(q.res==j).values,q); row('%s %s'%(n,RES[j]),b); print('     mean to +6: %+.1f (%.1f)'%r)
print('\n== miss share by cut and step; rise from the mean to +6 (error), and from -6 to the mean'); row('step',STEP,'%+5d')
C=[('fastballs',lambda q:q.kind==0),('breaking',lambda q:q.kind==1),('off-speed',lambda q:q.kind==2)]+[(VN[j],lambda q,j=j:q.v==j) for j in range(6)]+[(n,lambda q,j=j:q.sd==j) for j,n in enumerate(('outside','middle','inside'))]+[(n,lambda q,j=j:q.ht==j) for j,n in enumerate(('low','mid height','high'))]+[('under two strikes',lambda q:~q.two),('two strikes',lambda q:q.two)]
for n,f in C:
    for a,q in (('MLB ',M),('ours ',U)):
        x=q[f(q)].reset_index(drop=True); y=100.*(x.res==0).values; row(a+n,steps(y,x)[:,0]); print('       %+.1f (%.1f) | %+.1f (%.1f)'%(*rise(y,x),*rise(y,x,-6,0)))
print('\n== of 100 swings, hit 95 up (all launches, misses in the base; ours as written and losses paid)'); row('step',STEP,'%+5d')
for n,q,c in (('MLB',M,'ev'),('ours as written',U,'ev'),('ours paid',U,'evp')): y=100.*(q[c]>=95).values; t=steps(y,q); row(n,t[:,0]); row('   error',t[:,1])
