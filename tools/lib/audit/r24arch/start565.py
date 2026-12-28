# The architect's check of 561's start (561a): Savant's 90 ft running splits (a batter's time at every 5 ft from contact), fitted player by player
# with (A) our rule, a steady 20 ft/s per second up to top speed, and (B) an exponential approach to top speed with time constant tau.
# Free for each player in both: top speed and the wait before the first step. Told: the miss in ms, and what each says a runner already
# leading off (no swing) needs for 90 and 180 ft.
import pandas as pd,numpy as np
from scipy.optimize import least_squares
d=pd.concat([pd.read_csv('/root/w/splits/rs-%d.csv'%y) for y in (2024,2025)]); C=[c for c in d.columns if c.startswith('seconds_since_hit_') and c!='seconds_since_hit_000']
X=np.array([int(c[-3:]) for c in C],float); T=d[C].astype(float).values; ok=~np.isnan(T).any(1); T=T[ok]
def tA(x,v,t0,a):  # time to cover x from rest: a steady a up to v
    xa=v*v/(2*a); return t0+np.where(x<xa,np.sqrt(2*x/a),v/a+(x-xa)/v)
def tB(x,v,t0,tau):  # x(t)=v(t-tau(1-exp(-t/tau))), solved for t
    t=x/v+tau
    for _ in range(40): f=v*(t-tau*(1-np.exp(-t/tau)))-x; t=t-f/np.maximum(v*(1-np.exp(-t/tau)),1e-3)
    return t0+t
def fit(f,k,sk=1):
    R=[];P=[]
    for r in T[::sk]:
        s=least_squares(lambda p:f(X,p[0],p[1],k)-r,[27,.3]); R.append(s.fun); P.append(s.x)
    R=np.array(R); return (R**2).mean()**.5*1000,np.array(P),R
for k in (16,20,24,30): m,P,R=fit(tA,k,4); print('A steady %2d ft/s2: miss %5.1f ms | top speed middle %.1f | wait %.2f | by distance 5 15 30 60 90 ft: %s'%(k,m,np.median(P[:,0]),np.median(P[:,1]),' '.join('%+.0f'%(1000*R[:,i].mean()) for i in (0,2,5,11,17))))
best=None
for k in (.5,.6,.7,.74,.8,.9,1.0): 
    m,P,R=fit(tB,k,4); print('B tau %.2f s:        miss %5.1f ms | top speed middle %.1f | wait %.2f | by distance: %s'%(k,m,np.median(P[:,0]),np.median(P[:,1]),' '.join('%+.0f'%(1000*R[:,i].mean()) for i in (0,2,5,11,17))))
# both free: the spread of tau among players
S=[]
for r in T[::2]:
    s=least_squares(lambda p:tB(X,p[0],p[1],p[2])-r,[27,.2,.74],bounds=([15,-1,.2],[40,2,2])); S.append(s.x)
S=np.array(S); print('B, tau free for each: tau 10 25 50 75 90: %s | wait %s | top %s'%(' '.join('%.2f'%x for x in np.percentile(S[:,2],[10,25,50,75,90])),' '.join('%.2f'%x for x in np.percentile(S[:,1],[10,50,90])),' '.join('%.1f'%x for x in np.percentile(S[:,0],[10,50,90]))))
for v in (25,27,29):
    a=[float(tA(np.array([x]),v,0,20)[0]) for x in (90.,180.)]; b=[float(tB(np.array([x]),v,0,.74)[0]) for x in (90.,180.)]
    print('from rest at top speed %d: 90 ft ours %.2f, exponential %.2f (%+.2f) | 180 ft %.2f, %.2f (%+.2f)'%(v,a[0],b[0],b[0]-a[0],a[1],b[1],b[1]-a[1]))
# Second pass: the top speed is not free but the player's own sprint speed (Savant's, the same season); free: the wait, and the rule's one number.
print('--- top speed held at his sprint speed')
R=[]
for y in (2024,2025):
    a=pd.read_csv('/root/w/splits/rs-%d.csv'%y); b=pd.read_csv('/root/w/sprint-%d.csv'%y)[['player_id','sprint_speed']]; m=a.merge(b,on='player_id'); R.append(m)
m=pd.concat(R); T2=m[C].astype(float).values; V=m.sprint_speed.astype(float).values; ok=~np.isnan(T2).any(1)&~np.isnan(V); T2=T2[ok]; V=V[ok]; print(len(V),'batter-seasons')
def fit2(f,k):
    R=[];W=[]
    for r,v in zip(T2,V):
        s=least_squares(lambda p:f(X,v,p[0],k)-r,[.2]); R.append(s.fun); W.append(s.x[0])
    R=np.array(R); return (R**2).mean()**.5*1000,np.median(W),R
for k in (12,14,16,20): mm,w,R=fit2(tA,k); print('A steady %2d: miss %5.1f ms | wait %.2f | by distance 5 15 30 60 90: %s'%(k,mm,w,' '.join('%+.0f'%(1000*R[:,i].mean()) for i in (0,2,5,11,17))))
for k in (.6,.7,.74,.8,.9): mm,w,R=fit2(tB,k); print('B tau %.2f: miss %5.1f ms | wait %.2f | by distance: %s'%(k,mm,w,' '.join('%+.0f'%(1000*R[:,i].mean()) for i in (0,2,5,11,17))))
S=[]
for r,v in zip(T2,V):
    s=least_squares(lambda p:tB(X,v,p[0],p[1])-r,[.2,.74],bounds=([-1,.2],[2,2])); S.append(s.x)
S=np.array(S); print('B, tau free for each, top speed his own: tau 10 25 50 75 90: %s | wait 10 50 90: %s | tau against sprint speed r %.2f'%(' '.join('%.2f'%x for x in np.percentile(S[:,1],[10,25,50,75,90])),' '.join('%.2f'%x for x in np.percentile(S[:,0],[10,50,90])),np.corrcoef(S[:,1],V)[0,1]))
S2=[]
for r,v in zip(T2,V):
    s=least_squares(lambda p:tA(X,v,p[0],p[1])-r,[.2,16],bounds=([-1,5],[2,60])); S2.append(s.x)
S2=np.array(S2); print('A, the pace free for each: ft/s2 10 50 90: %s | wait %s'%(' '.join('%.1f'%x for x in np.percentile(S2[:,1],[10,50,90])),' '.join('%.2f'%x for x in np.percentile(S2[:,0],[10,50,90]))))
