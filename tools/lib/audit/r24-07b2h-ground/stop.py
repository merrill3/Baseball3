# 7b2h (553): MLB's infielders as the stopwatch, no fielder of ours: Savant's tracked plays (start spot, ball's way, stopped or by). Whether a ball gets by goes by the feet to the side and the seconds he had; so an arm's clock is right if balls of every launch and speed get by equally at the same feet and the same seconds. Each arm sets the rule on its own flat balls (launch -5 to 5, 80 mph up), then: how many seconds LONGER (+) or SHORTER (-) than the arm says MLB's steeper balls must take, for as many to get by as did (error).
#   python3 -I -W ignore stop.py COPY ARM .. [YEARS=2026]     Seconds: the arm's ball to the feet from home where he stood. 2B 3B SS 1B, each its own level; feet: the ball's line from his spot (15 ft cells, spread).
import pandas as pd,numpy as np,sys,subprocess,os
Y=next((tuple(map(int,a[6:].split(','))) for a in sys.argv if a[:6]=='YEARS='),(2024,2025)); C,*N=[a for a in sys.argv[1:] if a[:6]!='YEARS=']; H=os.path.dirname(os.path.abspath(__file__))
j=pd.read_pickle('/root/w/j.pkl'); j=j[j.y.isin(Y)&(j.launch_angle<10)].reset_index(drop=True); q=np.random.default_rng(5); u=lambda v,k:v+k+q.uniform(-7.5,7.5,len(j)); sx,sy,ix,iy=u(j.sx,7),u(j.sy,-6.5),u(j.ix,7),u(j.iy,-6.5)
j['deep']=np.hypot(sx,sy); j['feet']=j.deep*np.sin(np.arctan2(ix,iy)-np.arctan2(sx,sy)); j['by']=((j.hit==1)&(j.hit_location>=7))*1.; j['la']=j.launch_angle+q.uniform(-.5,.5,len(j)); j['ev']=j.launch_speed
A=pd.read_pickle('/root/w/oaa.pkl'); A=A[A.y.isin(Y)&(A.way!='Back')]; K=lambda d,e:d.pos*1000+np.clip(d[e]//5,0,24)+10000*(d.hit>0); j['w']=K(j.assign(m=j.mph),'m').map(K(A,'ev').value_counts()/K(j.assign(m=j.mph),'m').value_counts()).fillna(0)   # joined plays stand for all of Savant's
f='/root/w/t/stop'; np.c_[j.ev,j.la,j.attack_angle.fillna(9.),j.deep].astype('f4').tofile(f+'.in'); J_=[subprocess.Popen(['node',H+'/when.js',C,f+'.in','%s-%s.out'%(f,n),n]) for n in N]; assert not any(p.wait() for p in J_); W=np.stack([np.fromfile('%s-%s.out'%(f,n),'f4').astype(float) for n in N],1)
P=pd.get_dummies(j.pos).values.astype(float); a=j.feet.abs().values; toward=np.where(j.pos.isin([4,6]),j.feet,0)*np.where(j.pos==4,1,-1)
def X(t): t=np.clip(t,.5,4); return np.c_[P,a/10,(a/10)**2,t[:,None]*P,(t**2)[:,None],t*a/10,toward/10]
def fit(M,y,w):
    b=np.zeros(M.shape[1])
    for _ in range(40):
        p=1/(1+np.exp(-np.clip(M@b,-30,30))); Hs=(M*(w*p*(1-p))[:,None]).T@M+1e-4*np.eye(len(b)); s=np.linalg.solve(Hs,M.T@(w*(y-p))-1e-4*b); b+=s
        if abs(s).max()<1e-7: break
    return b
CE=((70,80,-30,-15),(70,80,-15,-5),(80,90,-30,-15),(80,90,-15,-5),(80,90,5,10),(90,100,-60,-30),(90,100,-30,-20),(90,100,-20,-10),(90,100,-10,-5),(90,100,5,10),(100,125,-30,-20),(100,125,-20,-10),(100,125,-10,-5),(80,90,-5,5),(90,100,-5,5),(100,125,-5,5))
y,w=j.by.values,j.w.values; base=j.la.between(-5,5)&(j.ev>=80); R={n:[] for n in N}; print(Y,'plays',len(j),'set on',int(base.sum())); B={}
for k,n in enumerate(N): B[n]=fit(X(W[:,k])[base],y[base],w[base])
pr=lambda n,t,m:1/(1+np.exp(-np.clip(X(t)[m]@B[n],-30,30)))
print('mph, launch: plays; by, of 100 | arm: its seconds (middle), seconds MLB\'s ball must take beyond it (error)')
for c in CE:
    m=((j.ev>=c[0])&(j.ev<c[1])&(j.la>=c[2])&(j.la<c[3])).values; o=' %3d-%3d %3d to %3d: %5d %4.1f |'%(*c,m.sum(),100*np.average(y[m],weights=w[m]))
    for k,n in enumerate(N):
        t=W[:,k]; g=m&(t<90)
        if (t[m]>90).mean()>.1: o+=' %-7s never %2.0f       |'%(n,100*(t[m]>90).mean()); continue
        s=np.average(y[g],weights=w[g]); D=np.arange(-1,1.01,.02); v=np.array([np.average(pr(n,t+d,g),weights=w[g]) for d in D]); i=np.abs(v-s).argmin(); sl=abs(v[min(i+3,100)]-v[max(i-3,0)])/.12; e=np.sqrt(s*(1-s)/g.sum()*1.3)/max(sl,1e-3); o+=' %-7s %.2f %+.2f (%.2f) |'%(n,np.median(t[g]),D[i],e); R[n].append((c,D[i],e))
    print(o)
for n in N: v=np.array([x[1] for x in R[n] if x[0][2:]!=(-5,5)]); print('  %-7s off, root mean square, steeper cells it reaches: %.2f s (%d cells)'%(n,np.sqrt((v**2).mean()),len(v)))
