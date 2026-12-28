# 7b2r4 (561), part 2 (d): what the start's shape costs a runner, by the two laws: ours (20 ft/s per second to top speed) and an exponential of MLB's own 90-ft splits (Savant's running splits, batters, 5 ft at a time).   python3 -I -W ignore startshape.py
import pandas as pd,numpy as np
P=pd.concat([pd.read_csv('/root/w/lb/split-%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in (2024,2025,2026)]); S=pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in (2024,2025,2026)])[['player_id','y','sprint_speed','competitive_runs']]
P=P.merge(S,on=['player_id','y'],suffixes=('','_s')); P=P[P.competitive_runs>=25]; D=np.arange(5,95,5); T=P[['seconds_since_hit_%03d'%d for d in D]].values; v=P.sprint_speed.values
a=20.; ours=lambda d,V,v0:np.where(d<=(V*V-v0*v0)/(2*a),(np.sqrt(v0*v0+2*a*d)-v0)/a,(V-v0)/a+(d-(V*V-v0*v0)/(2*a))/V)
def expo(d,V,v0,tau):   # speed V-(V-v0)e^(-t/tau); seconds to d feet
    t=np.asarray(d/V+tau*.8,float)
    for _ in range(30): e=np.exp(-t/tau); t=t-(V*t-tau*(V-v0)*(1-e)-d)/(V-(V-v0)*e)
    return t
print('batter-seasons with 25 runs or more:',len(P),'| speed 10 50 90: %.1f %.1f %.1f'%tuple(np.percentile(v,(10,50,90))))
for n,m in (('all',v>0),('slow, under 26.5',v<26.5),('26.5 to 28.5',(v>=26.5)&(v<28.5)),('fast, 28.5 up',v>=28.5)):
    L=(T[m]-D/v[m][:,None]).mean(0); V=v[m].mean(); best=min(((sum(((expo(D[1:],V,0,t)-D[1:]/V+b)-L[1:])**2),t,b) for t in np.arange(.4,1.3,.01) for b in [np.mean(L[1:]-(expo(D[1:],V,0,t)-D[1:]/V))]))
    bo=np.mean(L[1:]-(ours(D[1:],V,0)-D[1:]/V)); rm=lambda f,b:1000*np.sqrt(np.mean((f+b-L[1:])**2)); print('%-18s seconds behind a running start at 10 20 30 40 60 90 ft: MLB %s | exponential tau %.2f, off the mark at %.2f s (misses by %.0f ms) | ours off at %.2f s (misses by %.0f ms)'%(n,' '.join('%.2f'%L[list(D).index(q)] for q in (10,20,30,40,60,90)),best[1],best[2],rm(expo(D[1:],V,0,best[1])-D[1:]/V,best[2]),bo,rm(ours(D[1:],V,0)-D[1:]/V,bo)))
ta=[]
for i in range(len(P)): 
    L=T[i]-D/v[i]; ta.append(min((np.var((expo(D[1:],v[i],0,t)-D[1:]/v[i])-L[1:]),t) for t in np.arange(.3,1.5,.05))[1])
print('tau by batter-season, 10 25 50 75 90:',' '.join('%.2f'%q for q in np.percentile(ta,(10,25,50,75,90))))
print('\nwhat that shape costs (s more than ours), at 27.5 ft/s, tau .65 .75 .85')
for n,d,v0 in (('off first to third (164 ft, moving at 5)',164,5.),('off second to home (160.5 ft, moving at 5)',160.5,5.),('the same from a stand',160.5,0.),('off first to home',254,5.),('a tag-up, from the bag',90,0.),('from halfway, moving at 11 (49.5 ft)',49.5,11.),('batter, from the box to second',180,0.)): print('  %-44s ours %.2f s | %s'%(n,ours(np.array(float(d)),27.5,v0),' '.join('%+.2f'%(expo(float(d),27.5,v0,t)-ours(np.array(float(d)),27.5,v0)) for t in (.65,.75,.85))))
