# 7b2h (553): how long the ball took to where an MLB infielder had it, by the batters' own legs: bases empty, 2B 3B SS, one tracked play to one ball. Each batter's seconds to first are Savant's (running_splits); the share who beat the throw at each speed says when the throw came. Less the throw's flight (feet / 110 a second) it is the ball's seconds plus the fielder's hands (H, unknown, the same for every ball if our clock is right).
#   python3 -I -W ignore clock.py COPY ARM .. [YEARS=2026]     H by cell for each arm: the clock is right where H is level from cell to cell
import pandas as pd,numpy as np,glob,sys,subprocess,os
from scipy.stats import norm; from scipy.optimize import minimize
Y=next((tuple(map(int,a[6:].split(','))) for a in sys.argv if a[:6]=='YEARS='),(2024,2025)); C,*N=[a for a in sys.argv[1:] if a[:6]!='YEARS=']; H=os.path.dirname(os.path.abspath(__file__))
S=pd.concat([pd.read_csv(f,encoding='utf-8-sig').assign(y=int(f[-8:-4])) for f in glob.glob('/root/w/lb/split-*.csv')]).rename(columns={'player_id':'batter','seconds_since_hit_090':'T1'}); S['L']=S.bat_side.eq('L')
q=pd.read_pickle('/root/w/q.pkl'); q=q[q.y.isin(Y)&(q.how==1)&q.pos.between(4,6)&(q.b==0)&(q.err==0)].copy(); print('plays',len(q),end=' '); q=q.merge(S[['batter','y','T1','L']].drop_duplicates(['batter','y']),on=['batter','y']); q['T1']=q.T1.astype(float); print('with the batter\'s time',len(q))
r=np.random.default_rng(9); x,z=q.cx+r.uniform(-7.5,7.5,len(q)),q.cy+r.uniform(-7.5,7.5,len(q)); q['d']=np.hypot(x,z); q['thr']=np.hypot(x-63.64,z-63.64)/110
f='/root/w/t/when'; np.c_[q.ev,q.lj,q.aa,q.d].astype('f4').tofile(f+'.in'); J_=[subprocess.Popen(['node',H+'/when.js',C,f+'.in','%s-%s.out'%(f,n),n]) for n in N]; assert not any(p.wait() for p in J_); W=np.stack([np.fromfile('%s-%s.out'%(f,n),'f4').astype(float) for n in N],1); 
for j,n in enumerate(N): q['t_'+n]=W[:,j]
h=q.hit.values.astype(float)
CE=[(40,60,-91,-30),(40,60,-30,-5),(60,70,-91,-30),(60,70,-30,-15),(60,70,-15,-5),(60,70,-5,10),(70,80,-91,-30),(70,80,-30,-15),(70,80,-15,-5),(70,80,-5,10),(80,90,-91,-30),(80,90,-30,-15),(80,90,-15,10),(90,100,-91,-15),(90,100,-15,10),(100,125,-91,10)]
def H_(d,off,s,b0):   # H: with P(hit) = b0 + (1 - b0) Phi((off + H - T1) / s): b0 hits that are no race (knocked down, no throw); its error
    a=(off-d.T1.values); y=d.hit.values.astype(bool); G=np.arange(-3,3.01,.02); p=b0+(1-b0)*norm.cdf((a[:,None]+G)/s); v=-np.where(y[:,None],np.log(p),np.log1p(-p+1e-12)).sum(0); k=v.argmin(); lo,hi=max(k-5,0),min(k+5,len(v)-1); e=(v[hi]+v[lo]-2*v[k])/.01; return G[k],1/np.sqrt(max(e,1e-6)),v[k]
def sub(c): return q[(q.ev>=c[0])&(q.ev<c[1])&(q.la>=c[2])&(q.la<c[3])]
# s and b0: one of each, from the batters' speed inside the cells, on MLB alone (no clock of ours: within a cell 70 ft a second)
CD=[d for d in map(sub,CE) if len(d)>60 and d.hit.sum()>8]
def tot(s,b0): return sum(H_(d,d.thr.values+(d.d.values-d.d.mean())/70,s,b0)[2] for d in CD)
SG=[(s,b0) for s in (.2,.25,.3,.35,.4,.5) for b0 in (0,.02,.03,.04,.05)]
from multiprocessing import Pool
with Pool(4) as P: TT=P.starmap(tot,SG)
s,b0=SG[int(np.argmin(TT))]; print('spread of a play\'s time %.2f s, hits that are no race %.2f; how much worse the others fit (log likelihood):'%(s,b0),' '.join('%.2f/%.2f %+.0f'%(*g,t-min(TT)) for g,t in zip(SG,TT)))
print('mph, launch: plays, hits of 100, feet (middle) | MLB\'s clock: ball + hands, s (error) | then for each arm its ball\'s seconds there (middle), and what that leaves for the hands; "." when over 10 of 100 never get there'); R={n:[] for n in N}
for c in CE:
    d=q[(q.ev>=c[0])&(q.ev<c[1])&(q.la>=c[2])&(q.la<c[3])]
    if len(d)<60 or d.hit.sum()<8: print('  %d-%d, %d to %d: %d plays, too few hits'%(*c,len(d))); continue
    A=H_(d,d.thr.values,s,b0); o='  %3d-%3d, %3d to %3d: %5d %4.1f %4.0f | %.2f (%.2f) |'%(*c,len(d),100*d.hit.mean(),d.d.median(),A[0],A[1])
    for n in N:
        t=d['t_'+n].values; g=t<90; share=(~g).mean()
        if share>.1: o+=' %-7s .  never %2.0f |'%(n,100*share); continue
        B=H_(d[g],(d.thr.values+t)[g],s,b0); o+=' %-7s %.2f %+.2f |'%(n,np.median(t[g]),B[0]); R[n].append((c,B[0],B[1]))
    print(o)
for n in N: k=[x for x in R[n]]; v=np.array([x[1] for x in k]); e=np.array([x[2] for x in k]); w=1/e**2; m=(v*w).sum()/w.sum(); print('  %-7s hands, all cells %.2f; scatter past its error %.2f s over %d cells; under 80 mph %.2f, over %.2f'%(n,m,np.sqrt(max(0,np.average((v-m)**2,weights=w)-len(v)/w.sum())),len(v),*[np.average(v[i],weights=w[i]) for i in (np.array([x[0][1]<=80 for x in k]),np.array([x[0][1]>80 for x in k]))]))
