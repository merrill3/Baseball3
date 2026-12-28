# 7b2g2 part 1: misses by kind: whose are they, the bat's or the pitches'? MLB; m9 on MLB's pitches (bench); m9 in our seasons; and what MLB's own hitters would miss on OUR pitches (a smooth curve of the pitch, fitted on MLB, type by type).   DUMP=dump-r1.json python3 -W ignore kinds.py [2026]
from g2 import *; M=real(); S={a:played(a) for a in ('m9','r1')}
F=M.sample(frac=1,random_state=900).reset_index(drop=True); E=pd.concat([benchm9(F.iloc[q*100000:(q+1)*100000].reset_index(drop=True),2000+q) for q in range(len(F)//100000)]); E.to_pickle('/root/w/g2-bench%s.pkl'%(YY[0]))
B={}; rows=[]
for t in range(8): m=M[M.t==t]; B[t]=logit(m,m.miss.values/100,t)
json.dump({str(t):list(B[t]) for t in B},open('/root/w/g2-miss%s.json'%YY[0],'w')); pickle=__import__('pickle'); pickle.dump((B,KN),open('/root/w/g2-miss%s.pkl'%YY[0],'wb'))
print('## %s; missed of 100 swings'%(YY,)); print('%-46s %s'%('',' '.join('%6s'%n for n in NT8+['all'])))
def line(n,f): v=[f(t) for t in range(8)]; print('%-46s %s'%(n,T(v,'%6.2f'))); return np.array(v)
sh=np.array([(M.t==t).mean() for t in range(8)]); w=lambda D:np.array([(D.t==t).mean() for t in range(8)])
def al(n,v,s): print('   all, by its own mix: %.2f; by MLB\'s mix %.2f'%((v*s).sum(),(v*sh).sum()))
a=line('MLB',lambda t:M[M.t==t].miss.mean()); al('',a,sh); b=line('m9 on MLB\'s pitches (bench)',lambda t:E[E.t==t].miss.mean()); al('',b,w(E))
res={}
for n in S:
    x=S[n]; x['told']=0.
    for t in range(8): i=x.t==t; x.loc[i,'told']=100*says(x[i],B[t],t)
    u=line('%s in our seasons'%n,lambda t:x[x.t==t].miss.mean()); al('',u,w(x)); g=x.groupby(['yr','t']).miss.mean().unstack(); line('   its error',lambda t:g[t].std()/6**.5); v=line('MLB\'s hitters on those pitches (the curve)',lambda t:x[x.t==t].told.mean()); al('',v,w(x)); res[n]=(u,v)
u,v=res['m9']; print(); line('m9 less MLB, seasons',lambda t:u[t]-a[t]); line('  the pitches\' part (curve on ours less MLB)',lambda t:v[t]-a[t]); line('  the bat\'s part on our pitches',lambda t:u[t]-v[t]); line('  the bat\'s part on MLB\'s pitches (bench)',lambda t:b[t]-a[t]); print('mix of swings, ours %s | MLB %s'%(T(100*w(S['m9']),'%5.1f'),T(100*sh,'%5.1f')))
print('\n## which part of the pitch: MLB\'s curve on our pitches with one thing given MLB\'s spread (rank for rank, inside the type); how far the misses move')
x=S['m9']; Z={}
for n in ('v','gap','ins','z','vz','tow','ext','count','seen','place (ins and z)','same'):
    o=[]
    for t in range(8):
        y=x[x.t==t].sample(min(60000,(x.t==t).sum()),random_state=1).copy(); m=M[M.t==t]; b0=100*says(y,B[t],t).mean()
        if n in ('v','gap','ins','z','vz','tow','ext'): r=y[n].rank(pct=True,method='first').values-.5/len(y); y[n]=np.quantile(m[n],r)
        else:
            c={'count':['balls','strikes'],'seen':['seen'],'same':['same','R']}.get(n)
            if c:   # weigh ours to MLB's shares
                p=m.groupby(c).size()/len(m); q=y.groupby(c).size()/len(y); wt=(p/q).reindex(pd.MultiIndex.from_frame(y[c]) if len(c)>1 else y[c[0]]).fillna(0).values
            else: gr=lambda D:np.clip(((D.ins+2.1)/.3).astype(int),0,13)*20+np.clip((D.z/.3).astype(int),0,16); p=gr(m).value_counts(normalize=True); q=gr(y).value_counts(normalize=True); wt=(p/q).reindex(gr(y)).fillna(0).values
            o.append(100*np.average(says(y,B[t],t),weights=wt)-b0); continue
        o.append(100*says(y,B[t],t).mean()-b0)
    print('   %-20s %s'%(n,T(o,'%+6.2f')))
print('\n## the pitches swung at, ours | MLB: 10 50 90')
for t in range(8):
    y,m=x[x.t==t],M[M.t==t]; print('  %s '%NT8[t]+' | '.join('%s %s | %s'%(n,T(y[n].quantile([.1,.5,.9]),'%.1f'),T(m[n].quantile([.1,.5,.9]),'%.1f')) for n in ('v','gap','ins','z','vz','tow'))+' | out of the zone %.1f %.1f; two strikes %.1f %.1f; seen before %.1f %.1f'%tuple(100*f(D) for f in (lambda D:((D.ins.abs()>.83)|(D.z>3.4)|(D.z<1.6)).mean(),lambda D:(D.strikes==2).mean(),lambda D:(D.seen>0).mean()) for D in (y,m)))
